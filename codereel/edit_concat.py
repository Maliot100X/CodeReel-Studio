"""CodeReel Studio - final edit pass through Concat (jub0t/Concat), driven over its JSON-RPC API.

Transport: `concat-cli api` (built from source in vendor/Concat) - one JSON-RPC 2.0 request per line on stdin,
one response per line on stdout, export progress as events. Same methods the Concat window and `concat --mcp` use.

Recipe (build_edit): project.create -> project.setVideo (platform frame, 30 fps) -> media.import (scenes, narration,
music) -> addClipsInSequence (scene clips, muted) -> frameClip fill -> addTransitionClip at every cut ->
narration + music on their own lanes -> music volume keys (ducking under speech) -> placeCaptions (burned
captions) -> project.save -> export.run (h264) -> export.done.
"""
import json, os, subprocess, sys, threading, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
from .config import CONCAT_DIR as CONCAT_SRC
CLI = Path(os.environ.get("CONCAT_CLI", CONCAT_SRC / "src" / "target" / "release" / "concat-cli"))
ORT_LIB = CONCAT_SRC / "onnxruntime-linux-x64-1.28.0" / "lib"
FFMPEG_LIB = CONCAT_SRC / "ffmpeg-dev" / "lib"


class ConcatError(RuntimeError):
    pass


class ConcatSession:
    """One `concat-cli api` process; requests are answered in order, events are collected."""

    def __init__(self, log_path=None):
        if not CLI.exists():
            raise ConcatError(f"concat-cli not built: {CLI} (run setup.sh)")
        env = dict(os.environ)
        env["LD_LIBRARY_PATH"] = f"{FFMPEG_LIB}:{ORT_LIB}:{env.get('LD_LIBRARY_PATH', '')}"
        self.log = open(log_path or os.devnull, "a")
        self.proc = subprocess.Popen([str(CLI), "api"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=self.log, text=True, bufsize=1, env=env)
        self.next_id = 0
        self.events = []
        self.transcript = []

    def _read(self):
        line = self.proc.stdout.readline()
        if not line:
            raise ConcatError("concat-cli api exited (see edit log)")
        msg = json.loads(line)
        self.transcript.append(msg)
        return msg

    def call(self, method, **params):
        self.next_id += 1
        rid = self.next_id
        req = {"jsonrpc": "2.0", "id": rid, "method": method, "params": params}
        self.transcript.append(req)
        self.proc.stdin.write(json.dumps(req) + "\n")
        self.proc.stdin.flush()
        while True:
            msg = self._read()
            if msg.get("id") == rid:
                if "error" in msg:
                    raise ConcatError(f"{method}: {msg['error']}")
                return msg["result"]
            self.events.append(msg)

    def edit(self, path, command):
        return self.call("edit.apply", path=str(path), command=command)

    def wait_job(self, job, on_progress=None, timeout=7200):
        t0 = time.time()
        for ev in list(self.events):
            if ev.get("params", {}).get("job") == job and ev.get("method") in ("export.done", "export.failed"):
                return ev
        while time.time() - t0 < timeout:
            msg = self._read()
            p = msg.get("params", {})
            if p.get("job") != job:
                self.events.append(msg)
                continue
            if msg.get("method") == "export.progress" and on_progress:
                on_progress(p)
            if msg.get("method") in ("export.done", "export.failed"):
                return msg
        raise ConcatError("export timed out")

    def close(self):
        try:
            self.proc.stdin.close()
            self.proc.wait(timeout=30)
        except Exception:
            self.proc.kill()
        self.log.close()


FLICKS = 705_600_000  # Concat's document stores times in flicks (1/705,600,000 s)


def _clips(view):
    """Clips on the showing timeline, in seconds: [{id, mediaId, lane, start, duration, kind}]."""
    p = view["project"]
    showing = p["view"]["showing"]
    lanes = {k for k, v in p["lanes"].items() if v.get("sequence") == showing}
    out = []
    for cid, it in p["items"].items():
        if it.get("lane") not in lanes:
            continue
        content = it.get("content", {})
        kind = next(iter(content), "")
        mid = content.get("media", {}).get("media") if kind == "media" else None
        out.append({"id": cid, "mediaId": mid, "lane": it["lane"], "kind": kind,
                    "start": it.get("start", 0) / FLICKS, "duration": it.get("len", 0) / FLICKS})
    return sorted(out, key=lambda c: (c["start"], c["id"]))


def _media_id(view, file):
    if view.get("createdId"):
        return view["createdId"]
    for mid, m in view["project"]["media"].items():
        if os.path.realpath(m.get("path", "")) == os.path.realpath(file):
            return mid
    raise ConcatError(f"media not found after import: {file}")


def duck_keys(speech, total, low=0.22, high=0.6, ramp=0.25):
    """Volume keys (seconds, gain) for a music bed: `high` between speech, `low` under it.
    Speech spans closer than 2*ramp are merged so the bed does not pump between words."""
    merged = []
    for s, e in sorted(speech):
        if merged and s - merged[-1][1] < 2 * ramp:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    keys = [(0.0, high)]
    for s, e in merged:
        keys += [(max(0.0, s - ramp), high), (max(0.0, s), low), (min(total, e), low), (min(total, e + ramp), high)]
    keys.append((total, high))
    out = []
    for t, v in keys:
        if out and t - out[-1][0] < 0.01:
            out[-1] = (max(out[-1][0], t), v)
        else:
            out.append((t, v))
    return out


def build_edit(*, workdir, name, scenes, width, height, fps=30, narration=None, music=None, captions=(),
               speech_spans=(), scene_ins=None, scene_durations=None, transition="concat.dissolve", transition_len=0.6, output, crf=18,
               caption_style=None, caption_offset_y=None, log=None, progress=None):
    """Assemble and export one platform cut with Concat. Returns a dict with the transcript and result."""
    workdir = Path(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    s = ConcatSession(log_path=log)
    try:
        info = s.call("version")
        proj = workdir / name
        if proj.exists():
            import shutil
            shutil.rmtree(proj)
        s.call("project.create", location=str(workdir), name=name)
        s.call("project.setVideo", path=str(proj), video={"width": width, "height": height, "rateNum": fps, "rateDen": 1})
        scene_ids = []
        for f in scenes:
            scene_ids.append(_media_id(s.call("media.import", path=str(proj), file=str(f)), f))
        view = s.edit(proj, {"op": "addClipsInSequence", "mediaIds": scene_ids, "start": 0})
        clips = sorted([c for c in _clips(view) if c["mediaId"] in scene_ids], key=lambda c: c["start"])
        if scene_ins:
            for c, cut in zip(list(clips), scene_ins):
                if cut and cut > 1e-3:
                    s.edit(proj, {"op": "trimClip", "clipId": c["id"], "edge": "start", "delta": cut, "ripple": True})
            view = s.call("project.get", path=str(proj))
            clips = sorted([c for c in _clips(view) if c["mediaId"] in scene_ids], key=lambda c: c["start"])
        if scene_durations:
            for c, want in zip(list(clips), scene_durations):
                if want and c["duration"] - want > 1e-3:
                    s.edit(proj, {"op": "trimClip", "clipId": c["id"], "edge": "end", "delta": want - c["duration"], "ripple": True})
            view = s.call("project.get", path=str(proj))
            clips = sorted([c for c in _clips(view) if c["mediaId"] in scene_ids], key=lambda c: c["start"])
        cmds = []
        for c in clips:
            cmds.append({"op": "frameClip", "clipId": c["id"], "framing": "fill"})
            cmds.append({"op": "updateClip", "clipId": c["id"], "patch": {"muted": True}})
        s.edit(proj, {"op": "batch", "commands": cmds})
        total = max(c["start"] + c["duration"] for c in clips)
        cuts = [c["start"] for c in clips[1:]]
        for i, cut in enumerate(cuts):
            s.edit(proj, {"op": "addTransitionClip", "transitionId": transition if isinstance(transition, str) else transition[i % len(transition)],
                          "name": f"T{i + 1}", "start": max(0.0, cut - transition_len / 2), "duration": transition_len})
        audio = {}
        for role, f in (("narration", narration), ("music", music)):
            if not f:
                continue
            mid = _media_id(s.call("media.import", path=str(proj), file=str(f)), f)
            view = s.edit(proj, {"op": "addClipAtFirstFree", "mediaId": mid, "start": 0})
            clip = next(c for c in _clips(view) if c["id"] == view["createdId"])
            if clip["duration"] > total + 1e-3:
                s.edit(proj, {"op": "trimClip", "clipId": clip["id"], "edge": "end", "delta": total - clip["duration"]})
                clip["duration"] = total
            audio[role] = clip
        if "music" in audio:
            m = audio["music"]
            keys = duck_keys(speech_spans, m["duration"])
            cmds = [{"op": "setClipKey", "clipId": m["id"], "property": "volume", "at": min(1.0, t / m["duration"]), "value": v}
                    for t, v in keys]
            cmds.append({"op": "updateClip", "clipId": m["id"], "patch": {"fadeOut": 1.0}})
            s.edit(proj, {"op": "batch", "commands": cmds})
        if captions:
            style = {"fontSize": 0.045 if height > width else 0.06, "fontWeight": 800, "color": "#ffffff",
                     "strokeColor": "#000000", "strokeWidth": 0.006, "shadow": True, "maxWidth": 0.86, "textCase": "upper"}
            style.update(caption_style or {})
            look = {"style": style, "offsetY": caption_offset_y if caption_offset_y is not None else (0.22 if height > width else 0.36)}
            cues = [{"start": a, "duration": max(0.2, b - a), "text": t} for a, b, t in captions]
            s.edit(proj, {"op": "placeCaptions", "look": look, "cues": cues})
        s.call("project.save", path=str(proj))
        doc = s.call("project.get", path=str(proj))
        started = s.call("export.run", path=str(proj), output=str(output), crf=crf, codec="h264", preset="medium")
        end = s.wait_job(started["job"], on_progress=progress)
        if end["method"] != "export.done":
            raise ConcatError(f"export failed: {end['params'].get('error')}")
        s.call("project.close", path=str(proj))
        return {"concat": info, "project": str(proj), "output": str(output), "timeline": _clips(doc),
                "done": end["params"], "transcript": s.transcript}
    finally:
        s.close()
