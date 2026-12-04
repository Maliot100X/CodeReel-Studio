#!/usr/bin/env python3
"""Concat full-feature edit of ONE delivered film: /workspace/anim-kits/renders/mg15_story_30s.mp4.

Every step goes through Concat's JSON-RPC API (concat-cli api). Each feature attempt is recorded
as used-ok / used-failed(error) in renders/concat_full_flow.features.json. Two projects are built
from the same recipe: 16:9 (1920x1080) and 9:16 (1080x1920).
Inputs besides the film: the 6 narration lines in tests/out/fullflow/voice/ (Kokoro TTS via
lemo-opuscar's own core/tts/tts.py) and their faster-whisper word times (whisper_words.json)."""
import json, sys, time, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from codereel.edit_concat import ConcatSession, ConcatError, _clips, _media_id

FILM = Path("/workspace/anim-kits/renders/mg15_story_30s.mp4")
WORK = ROOT / "tests/out/fullflow"
VOICE = WORK / "voice"
OUT = ROOT / "renders"
WORDS = json.loads((WORK / "whisper_words.json").read_text())
# narration line -> timeline start (s), chosen against the film's beats (storm 10, wave 15.5, windows 18, beam 20.7, title 27)
VO_AT = {"l1": 1.6, "l2": 10.2, "l3": 12.9, "l4": 17.9, "l5": 21.0, "l6": 27.6}
DUR = json.loads((VOICE / "dur.json").read_text())

FEATURES = {}


def feat(name, fn, *a, **k):
    try:
        r = fn(*a, **k)
        FEATURES.setdefault(name, {"status": "used-ok"})
        return r
    except Exception as e:  # record, keep going
        FEATURES[name] = {"status": "used-failed", "error": str(e)[:400]}
        print(f"  !! {name}: {e}", flush=True)
        return None


def wait(s, job, done, failed, timeout=1800):
    for ev in list(s.events):
        p = ev.get("params", {})
        if p.get("job") == job and ev.get("method") in (done, failed):
            return ev
    t0 = time.time()
    while time.time() - t0 < timeout:
        m = s._read()
        if m.get("params", {}).get("job") == job and m.get("method") in (done, failed):
            return m
        s.events.append(m)
    raise ConcatError(f"{done} timeout")


def lane_clips(s, proj, lane):
    return sorted([c for c in _clips(s.call("project.get", path=str(proj))) if c["lane"] == lane], key=lambda c: c["start"])


def build(aspect):
    W, H = (1920, 1080) if aspect == "16x9" else (1080, 1920)
    tall = H > W
    name = f"full_flow_{aspect}"
    proj = WORK / name
    if proj.exists():
        import shutil; shutil.rmtree(proj)
    s = ConcatSession(log_path=str(WORK / f"{name}.log"))
    E = lambda cmd: s.edit(proj, cmd)
    try:
        s.call("project.create", location=str(WORK), name=name)
        feat("project.setVideo (canvas %s)" % aspect, s.call, "project.setVideo", path=str(proj),
             video={"width": W, "height": H, "rateNum": 30, "rateDen": 1})
        feat("media.probe", s.call, "media.probe", path=str(FILM))
        fid = _media_id(s.call("media.import", path=str(proj), file=str(FILM)), FILM)
        FEATURES["media.import"] = {"status": "used-ok"}
        view = E({"op": "addClipAtFirstFree", "mediaId": fid, "start": 0})
        v = view["createdId"]; vlane = next(c["lane"] for c in _clips(view) if c["id"] == v)
        # --- split edit: detach the film's sound so picture and sound cut at different points (L-cut)
        view = feat("detachAudio (split edit)", E, {"op": "detachAudio", "clipId": v})
        a = next(c for c in _clips(view) if c["kind"] == "media" and c["lane"] != vlane)
        alane = a["lane"]
        # --- cuts + trims: drop source 9.5-9.9 from the picture, 9.9-10.3 from the sound (both 0.4 s) -> sound overhangs the cut by 0.4 s
        feat("splitClips (cut)", E, {"op": "splitClips", "clipIds": [v], "time": 9.5})
        v1, v2 = lane_clips(s, proj, vlane)[:2]
        feat("trimClip start ripple (trim)", E, {"op": "trimClip", "clipId": v2["id"], "edge": "start", "delta": 0.4, "ripple": True})
        E({"op": "splitClips", "clipIds": [a["id"]], "time": 9.9})
        a1, a2 = lane_clips(s, proj, alane)[:2]
        E({"op": "trimClip", "clipId": a2["id"], "edge": "start", "delta": 0.4, "ripple": True})
        v2 = lane_clips(s, proj, vlane)[1]
        E({"op": "splitClips", "clipIds": [v2["id"]], "time": 19.5})
        v1, v2, v3 = lane_clips(s, proj, vlane)[:3]
        # --- speed ramp on the calm opening: 1.25x -> 0.75x -> 1.25x keeps its length (mean 1.0)
        feat("setClipSpeedCurve (speed ramp)", E, {"op": "setClipSpeedCurve", "clipId": v1["id"], "ripple": True,
             "curve": [{"at": 0, "speed": 1.25}, {"at": 0.5, "speed": 0.75}, {"at": 1, "speed": 1.25}]})
        v1, v2, v3 = lane_clips(s, proj, vlane)[:3]
        FEATURES["setClipSpeedCurve (speed ramp)"]["note"] = f"V1 length after ramp {v1['duration']:.3f}s"
        # --- freeze frame on the title card (2 s hold)
        r = feat("clips.freeze (freeze frame)", s.call, "clips.freeze", path=str(proj), clipId=v3["id"], time=round(v3["start"] + v3["duration"] - 0.25, 3), duration=2.0)
        vids = lane_clips(s, proj, vlane)
        hold = next((c for c in vids if c["kind"] != "media" or c["mediaId"] != fid), None) if r else None
        if r:
            hold = next(c for c in vids if abs(c["start"] - round(v3["start"] + v3["duration"] - 0.25, 3)) < 0.02)
        total = max(c["start"] + c["duration"] for c in vids)
        # --- framing: 16:9 fill, 9:16 fit on a blurred copy of itself
        fr = "fit" if tall else "fill"
        feat(f"frameClip ({fr})", E, {"op": "batch", "commands": [{"op": "frameClip", "clipId": c["id"], "framing": fr} for c in vids]})
        if tall:
            tl = s.call("project.get", path=str(proj))["project"]["view"]["showing"]
            feat("setTimelineBackground blur", E, {"op": "setTimelineBackground", "timelineId": tl, "background": {"kind": "blur", "amount": 0.6}})
        # --- color grade / looks / effects per act
        night = [{"id": "concat.adjust", "params": {"temperature": 6100, "contrast": 12, "saturation": 10, "exposure": 0.1, "shadows": 8}},
                 {"id": "concat.teal-orange"}, {"id": "concat.vignette", "params": {"strength": 0.3}}, {"id": "concat.film-grain", "params": {"amount": 0.15}}]
        storm = [{"id": "concat.moody"}, {"id": "concat.curves"}, {"id": "concat.chromatic-aberration"}, {"id": "concat.halation"}]
        dawn = [{"id": "concat.golden-hour"}, {"id": "concat.white-balance"}, {"id": "concat.glow"}, {"id": "concat.vignette", "params": {"strength": 0.25}}]
        feat("updateClip videoEffects (filters: adjust, teal-orange, moody, golden-hour; effects: vignette, film-grain, curves, chromatic-aberration, halation, white-balance, glow)",
             E, {"op": "batch", "commands": [
                 {"op": "updateClip", "clipId": v1["id"], "patch": {"videoEffects": night}},
                 {"op": "updateClip", "clipId": v2["id"], "patch": {"videoEffects": storm}},
                 {"op": "updateClip", "clipId": v3["id"], "patch": {"videoEffects": dawn}}] +
                 ([{"op": "updateClip", "clipId": hold["id"], "patch": {"videoEffects": dawn}}] if hold else [])})
        feat("setEffectKey (vignette rides 0.15->0.5)", E, {"op": "batch", "commands": [
            {"op": "setEffectKey", "clipId": v1["id"], "entry": 2, "key": "strength", "at": 0, "value": 0.15},
            {"op": "setEffectKey", "clipId": v1["id"], "entry": 2, "key": "strength", "at": 1, "value": 0.5}]})
        # --- zoom / keyframes (Ken Burns push-in, pull-out)
        feat("setClipKey scale/offsetX (zoom keyframes)", E, {"op": "batch", "commands": [
            {"op": "setClipKey", "clipId": v1["id"], "property": "scale", "at": 0, "value": 1.0},
            {"op": "setClipKey", "clipId": v1["id"], "property": "scale", "at": 1, "value": 1.12, "ease": [0.4, 0, 0.6, 1]},
            {"op": "setClipKey", "clipId": v1["id"], "property": "offsetX", "at": 1, "value": -0.02},
            {"op": "setClipKey", "clipId": v3["id"], "property": "scale", "at": 0, "value": 1.08},
            {"op": "setClipKey", "clipId": v3["id"], "property": "scale", "at": 1, "value": 1.0}]})
        # --- stabilize the storm act
        feat("setClipStabilize", E, {"op": "setClipStabilize", "clipId": v2["id"], "stabilize": {"smoothness": 0.4, "maxZoom": 1.1}})
        # --- transitions on the two cuts
        feat("addTransitionClip concat.whip-pan", E, {"op": "addTransitionClip", "transitionId": "concat.whip-pan", "name": "Whip", "start": v2["start"] - 0.25, "duration": 0.5})
        feat("addTransitionClip concat.light-leak-transition", E, {"op": "addTransitionClip", "transitionId": "concat.light-leak-transition", "name": "Leak", "start": v3["start"] - 0.3, "duration": 0.6})
        # --- adjustment layers (flash on the wave hit, light leak on the relight) + blend/opacity
        r = feat("addLayerClip concat.flash", E, {"op": "addLayerClip", "effectId": "concat.flash", "name": "Wave flash", "start": 15.2, "duration": 0.35})
        r = feat("addLayerClip concat.light-leak", E, {"op": "addLayerClip", "effectId": "concat.light-leak", "name": "Relight leak", "start": 21.0, "duration": 2.5})
        if r:
            feat("updateClip blend screen + opacity (layer)", E, {"op": "updateClip", "clipId": r["createdId"], "patch": {"blend": "screen", "opacity": 0.7}})
        # --- narration: 6 Kokoro lines on their own lane, voice filters, fades
        nar = []
        for k, t in VO_AT.items():
            f = VOICE / f"{k}.wav"
            mid = _media_id(s.call("media.import", path=str(proj), file=str(f)), f)
            vw = E({"op": "addClipAtFirstFree", "mediaId": mid, "start": t})
            nar.append((k, vw["createdId"], t))
        chain = [{"id": "concat.enhance-voice"}, {"id": "concat.loudness"}]
        feat("updateClip filters audio (enhance-voice, loudness, plate reverb on last line)", E, {"op": "batch", "commands": [
            {"op": "updateClip", "clipId": cid, "patch": {"filters": chain + ([{"id": "concat.plate"}] if k == "l6" else []), "fadeIn": 0.04, "fadeOut": 0.12, "volume": 1.5}}
            for k, cid, _ in nar]})
        # --- ducking: the film's own soundtrack dips under every line; fades in/out
        speech = [(t, t + DUR[k]) for k, _, t in nar]
        def keys(clip, low=0.38, high=1.2, ramp=0.25):
            st, d = clip["start"], clip["duration"]
            ks = [(0.0, high)]
            for a0, b0 in speech:
                a0, b0 = a0 - st, b0 - st
                if b0 < 0 or a0 > d:
                    continue
                ks += [(max(0, a0 - ramp), high), (max(0, a0), low), (min(d, b0), low), (min(d, b0 + ramp), high)]
            ks.append((d, high))
            return [{"op": "setClipKey", "clipId": clip["id"], "property": "volume", "at": round(min(1, t / d), 4), "value": g} for t, g in ks]
        a1, a2 = lane_clips(s, proj, alane)[:2]
        feat("setClipKey volume (ducking)", E, {"op": "batch", "commands": keys(a1) + keys(a2)})
        feat("updateClip fadeIn/fadeOut (audio fades)", E, {"op": "batch", "commands": [
            {"op": "updateClip", "clipId": a1["id"], "patch": {"fadeIn": 1.0}},
            {"op": "updateClip", "clipId": a2["id"], "patch": {"fadeOut": 2.5}}]})
        feat("addLayerClip sound concat.hall (sound layer)", E, {"op": "addLayerClip", "effectId": "concat.hall", "name": "Hall tail", "start": 27.4, "duration": total - 27.4, "sound": True})
        # --- titles + sticker on the held end frame, with entrance/exit motion and a styled word
        tstart = hold["start"] if hold else total - 2.0
        title = feat("addTextClip (title)", E, {"op": "addTextClip", "start": tstart + 0.2, "duration": total - tstart - 0.2, "above": True,
                     "offsetY": 0.40 if not tall else 0.30,
                     "style": {"content": "A CODEREEL \u00d7 CONCAT EDIT", "fontSize": 0.028 if not tall else 0.03, "fontWeight": 800,
                               "color": "#fff4e0", "strokeColor": "#000000", "strokeWidth": 0.002, "shadow": True}})
        if title:
            tid = title["createdId"]
            feat("styleTextRange (one word in amber)", E, {"op": "styleTextRange", "clipId": tid, "start": 13, "end": 19, "patch": {"color": "#ffb347", "fontWeight": 900}})
            feat("updateClip motion (title entrance rise / exit fade)", E, {"op": "updateClip", "clipId": tid, "patch": {"motion": {"in": {"kind": "rise", "seconds": 0.5}, "out": {"kind": "fade", "seconds": 0.4}}}})
        shp = feat("addShapeClip (line sticker)", E, {"op": "addShapeClip", "name": "Underline", "above": True, "start": tstart + 0.4, "duration": total - tstart - 0.4,
                   "style": {"kind": "line", "width": 0.22 if not tall else 0.4, "stroke": "#ffb347", "strokeWidth": 0.004}})
        if shp:
            E({"op": "setClipTransform", "clipId": shp["createdId"], "offsetY": 0.435 if not tall else 0.325})
            E({"op": "updateClip", "clipId": shp["createdId"], "patch": {"motion": {"in": {"kind": "zoom-in", "seconds": 0.4}}}})
            FEATURES["setClipTransform"] = {"status": "used-ok"}
        # --- captions
        if not tall:
            # Concat's own whisper.cpp (base.en) hears each line, captions.place lays them in the Karaoke style
            segs_all = []
            for k, cid, t in nar:
                st = feat("captions.transcribe (Concat whisper.cpp base.en)", s.call, "captions.transcribe", path=str(proj), clipId=cid, model="base.en", language="en")
                if not st:
                    continue
                ev = wait(s, st["job"], "captions.done", "captions.failed")
                if ev["method"] != "captions.done":
                    FEATURES["captions.transcribe (Concat whisper.cpp base.en)"] = {"status": "used-failed", "error": json.dumps(ev["params"])[:300]}
                    continue
                segs = ev["params"].get("segments", [])
                segs_all.append((k, segs))
                feat("captions.place style concat.karaoke", s.call, "captions.place", path=str(proj), clipId=cid, segments=segs,
                     placement="bottom", size="large", style="concat.karaoke")
            (WORK / "concat_whisper_segments.json").write_text(json.dumps(segs_all, indent=1))
        else:
            # faster-whisper words (CodeReel's Whisper) -> captions.place in the Pop style, two keywords lit
            for k, cid, t in nar:
                w = WORDS[k]
                seg = [{"start": w[0]["s"], "end": w[-1]["e"], "text": " ".join(x["w"] for x in w),
                        "words": [{"start": x["s"], "end": x["e"], "text": x["w"], "keyword": x["w"].strip(".,").lower() in ("storm", "light", "home")} for x in w]}]
                feat("captions.place style concat.pop (faster-whisper words, keywords)", s.call, "captions.place", path=str(proj), clipId=cid, segments=seg,
                     placement="bottom", size="medium", style="concat.pop", layout={"charsPerLine": 12, "linesPerScreen": 2})
        caps = feat("captions.list", s.call, "captions.list", path=str(proj))
        if caps:
            items = caps if isinstance(caps, list) else caps.get("captions", [])
            (WORK / f"{name}.captions.json").write_text(json.dumps(caps, indent=1))
            ops = []
            for c in items:
                for i, wd in enumerate(c.get("words", [])):
                    if wd.get("text", "").strip(".,").lower() == "lantern":
                        ops.append({"op": "setKeyword", "id": c["id"], "word": i, "on": True})
            ops.append({"op": "replace", "find": "Windows", "with": "windows", "matchCase": True, "wholeWord": True})
            if ops:
                feat("captions.edit (setKeyword + replace)", s.call, "captions.edit", path=str(proj), edits=ops)
        # --- project-level extras
        feat("project.save", s.call, "project.save", path=str(proj))
        feat("preview.frame", s.call, "preview.frame", path=str(proj), time=21.5, output=str(WORK / f"{name}_frame21.png"), width=W // 2, height=H // 2)
        feat("project.cover", s.call, "project.cover", path=str(proj), output=str(WORK / f"{name}_cover.png"), width=W // 2, height=H // 2)
        doc = s.call("project.get", path=str(proj))
        (WORK / f"{name}.project.json").write_text(json.dumps(doc, indent=1))
        out = OUT / f"concat_full_flow_{aspect}.mp4"
        st = s.call("export.run", path=str(proj), output=str(out), crf=18, codec="h264", preset="medium")
        last = [0]
        def prog(p):
            f = p.get("fraction") or p.get("progress") or 0
            if f - last[0] >= 0.1:
                last[0] = f; print(f"  export {aspect} {f:.0%}", flush=True)
        end = s.wait_job(st["job"], on_progress=prog)
        if end["method"] != "export.done":
            FEATURES[f"export.run h264 {aspect}"] = {"status": "used-failed", "error": json.dumps(end["params"])[:400]}
        else:
            FEATURES[f"export.run h264 {aspect}"] = {"status": "used-ok", "output": str(out)}
        s.call("project.close", path=str(proj))
        return out
    finally:
        s.close()


if __name__ == "__main__":
    which = sys.argv[1:] or ["16x9", "9x16"]
    for asp in which:
        print("== build", asp, flush=True)
        build(asp)
        p = OUT / f"concat_full_flow.features.{asp}.json"
        p.write_text(json.dumps(FEATURES, indent=1))
        FEATURES.clear()
    print("done")
