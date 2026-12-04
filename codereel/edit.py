"""Stage 8 — Edit pass, one project per platform frame. Primary: Concat (concat-cli api, a separate AGPL program driven
over JSON-RPC). Fallback: ffmpeg with the same recipe. Recipe: scenes in order (trimmed to shot lengths, fill-framed,
muted unless keep_scene_audio) -> transitions at cuts -> narration lines at their times (voice filters) -> music bed or
the scenes' own sound, ducked under speech -> Whisper captions (captions.place, platform style) -> export h264/aac."""
import shutil
from pathlib import Path
from .config import CONCAT_CLI, FPS
from .edit_concat import ConcatSession, _clips, _media_id
from .util import jsave, log, run

RAMP = 0.25


def _duck(clip, speech, high, low):
    st, d = clip["start"], clip["duration"]
    ks = [(0.0, high)]
    for a, b in speech:
        a, b = a - st, b - st
        if b < 0 or a > d:
            continue
        ks += [(max(0, a - RAMP), high), (max(0, a), low), (min(d, b), low), (min(d, b + RAMP), high)]
    ks.append((d, high))
    return [{"op": "setClipKey", "clipId": clip["id"], "property": "volume", "at": round(min(1, t / d), 4), "value": g} for t, g in ks]


def concat_edit(*, workdir, name, size, scenes, lines, words, music=None, keep_scene_audio=False,
                transitions=("concat.whip-pan", "concat.light-leak-transition", "concat.dissolve"), caption_style=None, output):
    """scenes: [{file, in, dur}]; lines: [{id, wav, start, dur}]; words: {line_id: [{w,s,e}]}"""
    W, H = size
    tall = H > W
    proj = Path(workdir) / name
    if proj.exists():
        shutil.rmtree(proj)
    s = ConcatSession(log_path=str(Path(workdir) / f"{name}.concat.log"))
    E = lambda c: s.edit(proj, c)
    try:
        s.call("project.create", location=str(workdir), name=name)
        s.call("project.setVideo", path=str(proj), video={"width": W, "height": H, "rateNum": FPS, "rateDen": 1})
        t, vids = 0.0, []
        for sc in scenes:
            mid = _media_id(s.call("media.import", path=str(proj), file=str(sc["file"])), sc["file"])
            v = E({"op": "addClipAtFirstFree", "mediaId": mid, "start": t})
            c = next(x for x in _clips(v) if x["id"] == v["createdId"])
            if sc.get("in", 0) > 1e-3:
                E({"op": "trimClip", "clipId": c["id"], "edge": "start", "delta": sc["in"]})
            have = c["duration"] - sc.get("in", 0)
            if have - sc["dur"] > 1e-3:
                E({"op": "trimClip", "clipId": c["id"], "edge": "end", "delta": sc["dur"] - have})
            vids.append(c["id"])
            t += min(have, sc["dur"])
        total = t
        cmds = [{"op": "frameClip", "clipId": c, "framing": "fill"} for c in vids]
        if not keep_scene_audio:
            cmds += [{"op": "updateClip", "clipId": c, "patch": {"muted": True}} for c in vids]
        E({"op": "batch", "commands": cmds})
        cuts, acc = [], 0.0
        for sc in scenes[:-1]:
            acc += sc["dur"]
            cuts.append(acc)
        for i, cut in enumerate(cuts):
            E({"op": "addTransitionClip", "transitionId": transitions[i % len(transitions)], "name": f"T{i + 1}", "start": max(0, cut - 0.3), "duration": 0.6})
        bed = []
        if keep_scene_audio:
            view = s.call("project.get", path=str(proj))
            for c in vids:
                v = E({"op": "detachAudio", "clipId": c})
            view = s.call("project.get", path=str(proj))
            vl = {x["lane"] for x in _clips(view) if x["id"] in vids}
            bed = [x for x in _clips(view) if x["kind"] == "media" and x["lane"] not in vl]
        elif music:
            mid = _media_id(s.call("media.import", path=str(proj), file=str(music)), music)
            v = E({"op": "addClipAtFirstFree", "mediaId": mid, "start": 0})
            c = next(x for x in _clips(v) if x["id"] == v["createdId"])
            if c["duration"] > total + 1e-3:
                E({"op": "trimClip", "clipId": c["id"], "edge": "end", "delta": total - c["duration"]})
                c["duration"] = total
            bed = [c]
        nar = []
        for l in lines:
            mid = _media_id(s.call("media.import", path=str(proj), file=str(l["wav"])), l["wav"])
            v = E({"op": "addClipAtFirstFree", "mediaId": mid, "start": l["start"]})
            nar.append((l, v["createdId"]))
        E({"op": "batch", "commands": [{"op": "updateClip", "clipId": cid, "patch": {"filters": [{"id": "concat.enhance-voice"}, {"id": "concat.loudness"}],
                                                                                     "fadeIn": 0.04, "fadeOut": 0.12, "volume": 1.3}} for _, cid in nar]})
        speech = [(l["start"], l["start"] + l["dur"]) for l in lines]
        high, low = (1.0, 0.35) if keep_scene_audio else (0.6, 0.2)
        if bed:
            cmds = sum((_duck(b, speech, high, low) for b in bed), [])
            cmds += [{"op": "updateClip", "clipId": bed[0]["id"], "patch": {"fadeIn": 0.8}}, {"op": "updateClip", "clipId": bed[-1]["id"], "patch": {"fadeOut": 2.0}}]
            E({"op": "batch", "commands": cmds})
        style = caption_style or ("concat.pop" if tall else "concat.karaoke")
        for l, cid in nar:
            w = words.get(l["id"], [])
            if not w:
                continue
            seg = [{"start": w[0]["s"], "end": w[-1]["e"], "text": " ".join(x["w"] for x in w),
                    "words": [{"start": x["s"], "end": x["e"], "text": x["w"]} for x in w]}]
            s.call("captions.place", path=str(proj), clipId=cid, segments=seg, placement="bottom", size="medium" if tall else "large",
                   style=style, **({"layout": {"charsPerLine": 12, "linesPerScreen": 2}} if tall else {}))
        s.call("project.save", path=str(proj))
        jsave(Path(workdir) / f"{name}.project.json", s.call("project.get", path=str(proj)))
        st = s.call("export.run", path=str(proj), output=str(output), crf=18, codec="h264", preset="medium")
        end = s.wait_job(st["job"])
        if end["method"] != "export.done":
            raise RuntimeError(f"Concat export failed: {end['params']}")
        s.call("project.close", path=str(proj))
        return {"editor": "concat", "project": str(proj), "output": str(output), "total": total}
    finally:
        s.close()


def ffmpeg_edit(*, workdir, name, size, scenes, lines, srt, music=None, keep_scene_audio=False, output, **_):
    """Same recipe with ffmpeg: scale+crop fill, xfade-free hard cuts, delayed narration, sidechain ducking, burned SRT."""
    W, H = size
    args, fl = [], []
    for i, sc in enumerate(scenes):
        args += ["-ss", str(sc.get("in", 0)), "-t", str(sc["dur"]), "-i", str(sc["file"])]
        fl.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1[v{i}]")
    n = len(scenes)
    fl.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[vc]")
    style = "FontName=DejaVu Sans,Bold=1,Outline=3,Shadow=1,Alignment=2," + ("FontSize=14,MarginV=70" if H > W else "FontSize=20,MarginV=40")
    fl.append(f"[vc]subtitles={srt}:force_style='{style}'[vout]")
    k = n
    if keep_scene_audio:
        fl.append("".join(f"[{i}:a]" for i in range(n)) + f"concat=n={n}:v=0:a=1[bed]")
    elif music:
        args += ["-i", str(music)]
        fl.append(f"[{k}:a]volume=0.6[bed]")
        k += 1
    for j, l in enumerate(lines):
        args += ["-i", str(l["wav"])]
        fl.append(f"[{k + j}:a]adelay={int(l['start'] * 1000)}:all=1[n{j}]")
    fl.append("".join(f"[n{j}]" for j in range(len(lines))) + f"amix=inputs={len(lines)}:normalize=0,volume=1.3,asplit=2[nar][sc]")
    if keep_scene_audio or music:
        fl.append("[bed][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[ducked]")
        fl.append("[ducked][nar]amix=inputs=2:normalize=0[aout]")
    else:
        fl.append("[nar]anull[aout]")
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", *args, "-filter_complex", ";".join(fl), "-map", "[vout]", "-map", "[aout]",
         "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", output],
        log_file=Path(workdir) / f"{name}.ffmpeg.log")
    return {"editor": "ffmpeg", "output": str(output)}


def edit(editor="concat", **kw):
    if editor == "concat":
        if not CONCAT_CLI.exists():
            log("Concat not built — using the ffmpeg fallback editor")
        else:
            try:
                return concat_edit(**{k: v for k, v in kw.items() if k != "srt"})
            except Exception as e:
                log(f"Concat edit failed ({e}); using the ffmpeg fallback editor")
    return ffmpeg_edit(**kw)
