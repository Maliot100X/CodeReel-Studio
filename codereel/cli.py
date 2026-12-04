"""codereel — one-click storytelling video generator (CLI). See docs/ARCHITECTURE.md §4."""
import argparse, json, os, shutil, subprocess, sys, time
from pathlib import Path
from . import align, edit, master, music, qa, story, timing, voice
from .config import CONCAT_CLI, JOBS, KITS, LEMO_PY, PLATFORMS, ROOT, UPSTREAMS, VENV_PY, CHROME, FPS, key_state, platforms
from .kits import ADAPTERS
from .kits.base import write_commands
from .util import jload, jsave, log, stage_done


def _brief(a):
    b = {"seconds": a.seconds, "mode": a.mode, "style": a.style}
    if a.topic:
        b["topic"] = a.topic
    elif a.story_file:
        txt = Path(a.story_file).read_text()
        at = []
        rows = []
        for ln in txt.splitlines():  # optional "@12.5 line" pins a line to a time
            ln = ln.strip()
            if ln.startswith("@") and " " in ln:
                t, ln = ln[1:].split(" ", 1)
                at.append(float(t))
            if ln:
                rows.append(ln)
        b.update(text=" ".join(rows), verbatim=bool(a.verbatim or at))
        if at and len(at) == len(rows):
            b["lines_at"] = at
            b["lines_verbatim"] = rows
    elif a.transcript_file:
        b["text"] = Path(a.transcript_file).read_text()
    elif a.url:
        b["url"] = a.url
    else:
        raise SystemExit("give one of --topic, --story-file, --transcript-file, --url")
    return b


def _job(a):
    name = a.job or time.strftime("job-%Y%m%d-%H%M%S")
    j = JOBS / name
    for d in ("story", "voice", "scenes", "subs", "edit", "final", "qa", "logs"):
        (j / d).mkdir(parents=True, exist_ok=True)
    return j


def cmd_story(a):
    j = _job(a)
    b = _brief(a)
    st = story.build(b, j / "story")
    jsave(j / "brief.json", {k: v for k, v in b.items() if k != "text"})
    stage_done(j, "story", {"engine": st["engine"], "shots": len(st["shots"]), "validation": st["validation"]})
    log(f"story: {len(st['shots'])} shots via {st['engine']} → {j / 'story/story.json'} (validation: {st['validation']})")
    return j, st


def _render_size(kit, plat):
    if kit in ("mg", "cab"):
        return (1920, 1080)
    return PLATFORMS[plat]["size"]


def cmd_plan(a, j=None, st=None, dur=None):
    """Dry run of stage 5: the exact kit command for every shot, written to scenes/commands.sh + plan.json."""
    if j is None:
        j, st = cmd_story(a)
    dur = dur or {s["line"]: s["est_dur"] for s in st["shots"]}
    tm = timing.fit(st, dur, j / "story")
    plat = platforms(a.platform)[0]
    plans = []
    for s, r in zip(st["shots"], tm["rows"]):
        shot = {**s, "dur": r["shot_dur"]}
        ad = ADAPTERS[s["kit"]]
        plans.append(ad.plan(j, shot, _render_size(s["kit"], plat), FPS, j / "scenes" / f"{s['id']}.mp4"))
    cf = write_commands(j, plans)
    after = {"subtitles": "faster-whisper words → subs/words.json, captions.srt",
             "music": "codereel/music.py bed → music.wav (mode 1–5) — or the scenes' own sound",
             "edit": [f"{p}: Concat project {PLATFORMS[p]['size'][0]}x{PLATFORMS[p]['size'][1]} → edit/{p}.mp4 (fallback ffmpeg)" for p in platforms(a.platform)],
             "master": "two-pass loudnorm -14 LUFS / -1.5 dBTP → final/<platform>.mp4 + .srt",
             "qa": "Render QA gate → qa/<platform>.json/.md"}
    jsave(j / "scenes/plan.json", {"mode": st["mode"], "timing": tm, "shots": plans, "after_render": after})
    stage_done(j, "plan", {"commands": str(cf), "shots": len(plans)})
    log(f"plan (dry run): {len(plans)} shots, kits {sorted({p['kit'] for p in plans})} → {cf}")
    return j, st, plans


def cmd_make(a):
    j, st = cmd_story(a)
    lines = st["lines"]
    dur = voice.synth(lines, j / "voice", a.voice, a.voice_id)
    stage_done(j, "voice", {"engine": a.voice, "seconds": sum(dur.values())})
    j, st, plans = cmd_plan(a, j, st, dur)
    if a.dry_run:
        log("dry run: kit commands written, nothing rendered")
        return 0
    tm = jload(j / "story/timing.json")
    nar = timing.narration(tm, j / "voice", j / "voice/narration.wav")
    for p in plans:
        log(f"render {p['shot']} with {p['kit']} …")
        ADAPTERS[p["kit"]].render(p)
    stage_done(j, "render")
    return _finish(a, j, st, tm, [{"file": p["out"], "in": 0, "dur": r["shot_dur"]} for p, r in zip(plans, tm["rows"])],
                   keep_scene_audio=False, render_logs=[p["log"] for p in plans])


def cmd_reedit(a):
    """Existing video in, finished platform cuts out: story lines (pinned with @time) → voice → Whisper → Concat → master → QA."""
    j, st = cmd_story(a)
    dur = voice.synth(st["lines"], j / "voice", a.voice, a.voice_id)
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video], capture_output=True, text=True).stdout)
    tm = timing.fit(st, dur, j / "story", total=total)
    return _finish(a, j, st, tm, [{"file": a.video, "in": 0, "dur": total}], keep_scene_audio=True, render_logs=None)


def _finish(a, j, st, tm, scenes, keep_scene_audio, render_logs):
    sub = align.subtitles(st, tm, j / "voice", j / "subs")
    stage_done(j, "subtitles", {"mean_wer": sub["mean_wer"]})
    bed = None if keep_scene_audio else music.bed(j / "voice/music.wav", tm["total"])
    lines = [{"id": r["line"], "wav": str(j / "voice" / f"{r['line']}.wav"), "start": r["start"], "dur": r["speech"]} for r in tm["rows"]]
    verdicts = {}
    for p in platforms(a.platform):
        e = edit.edit(a.editor, workdir=j / "edit", name=p, size=PLATFORMS[p]["size"], scenes=scenes, lines=lines, words=sub["words"],
                      music=bed, keep_scene_audio=keep_scene_audio, srt=j / "subs/captions.srt", output=j / "edit" / f"{p}.mp4")
        L = master.master(j / "edit" / f"{p}.mp4", j / "final" / f"{p}.mp4", j / "subs/captions.srt")
        rep = qa.check(j / "final" / f"{p}.mp4", p, tm["total"], words_wer=sub["mean_wer"], render_logs=render_logs, out=j / "qa" / f"{p}.json")
        verdicts[p] = rep["verdict"]
        log(f"{p}: {e['editor']} → final/{p}.mp4  {L}  QA {rep['verdict']}")
    jsave(j / "RESULT.json", {"verdicts": verdicts, "final": {p: str(j / "final" / f"{p}.mp4") for p in verdicts}})
    return 0 if all(v == "PASS" for v in verdicts.values()) else 2


def cmd_qa(a):
    rep = qa.check(a.file, a.platform if a.platform in PLATFORMS else None, out=a.out)
    print(json.dumps(rep, indent=1))
    return 0 if rep["verdict"] == "PASS" else 2


def _ok(b):
    return "PASS" if b else "FAIL"


def cmd_doctor(a):
    rows = []
    def add(name, ok, detail=""):
        rows.append((name, ok, detail))
    for t in ("node", "ffmpeg", "ffprobe", "git"):
        add(t, bool(shutil.which(t)), shutil.which(t) or "missing")
    add("chrome", bool(CHROME), CHROME or "set MG_CHROME")
    for k, (url, pin) in UPSTREAMS.items():
        d = KITS / k if k != "Concat" else CONCAT_CLI.parents[3]
        head = subprocess.run(["git", "-C", str(d), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip() if d.exists() else ""
        add(f"upstream {k}", head.startswith(pin) or pin.startswith(head) and bool(head), f"{d} @ {head or 'absent'} (pin {pin})")
    for k in ("mg-styles-15", "ClaudeAnimationBase", "lemo-opuscar"):
        add(f"{k} node_modules", (KITS / k / "node_modules").exists())
    add("stickman skill node_modules", (KITS / "stickman-video-director/skills/directing-stickman-videos/node_modules").exists())
    add("lemo venv (Kokoro TTS)", LEMO_PY.exists(), str(LEMO_PY))
    add("codereel venv (faster-whisper, edge-tts, numpy)", subprocess.run([str(VENV_PY), "-c", "import faster_whisper, edge_tts, numpy"], capture_output=True).returncode == 0 if VENV_PY.exists() else False)
    ok = CONCAT_CLI.exists()
    ver = ""
    if ok:
        from .edit_concat import ConcatSession
        try:
            s = ConcatSession(); r_ = s.call("version"); ver = f"concat {r_.get('version') or r_.get('appVersion') or ''} api {r_.get('apiVersion', '')}"; s.close()
        except Exception as e:
            ok, ver = False, str(e)[:80]
    add("concat-cli (editor)", ok, ver or "not built → ffmpeg fallback editor is used")
    for k, v in key_state().items():
        add(f"optional key {k}", True, "set" if v else "not set (free tools used)")
    w = max(len(r[0]) for r in rows)
    for n, o, d in rows:
        print(f"{_ok(o):4}  {n:<{w}}  {d}")
    bad = [r for r in rows if not r[1]]
    print(f"----- {len(rows) - len(bad)} PASS, {len(bad)} FAIL")
    return 0 if not bad else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog="codereel", description="CodeReel Studio — topic → script → code-animated, voiced, captioned short.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    def inputs(p):
        g = p.add_mutually_exclusive_group()
        g.add_argument("--topic"); g.add_argument("--story-file"); g.add_argument("--transcript-file"); g.add_argument("--url")
        p.add_argument("--mode", type=int, default=5, choices=[1, 2, 3, 4, 5])
        p.add_argument("--style"); p.add_argument("--seconds", type=float, default=60)
        p.add_argument("--platform", default="tiktok"); p.add_argument("--job"); p.add_argument("--verbatim", action="store_true")
        p.add_argument("--voice", default=os.environ.get("CODEREEL_VOICE", "kokoro"), choices=["kokoro", "edge", "gemini", "elevenlabs", "openai"])
        p.add_argument("--voice-id"); p.add_argument("--editor", default="concat", choices=["concat", "ffmpeg"])
    for name, fn, help_ in (("story", cmd_story, "stage 1 only: story.json + STORY.md"),
                            ("plan", cmd_plan, "dry run: story + exact kit commands per shot (no render)"),
                            ("make", cmd_make, "full run (add --dry-run to stop after the kit commands)"),
                            ("reedit", cmd_reedit, "edit an EXISTING video: voice + Whisper captions + Concat + master + QA")):
        p = sub.add_parser(name, help=help_); inputs(p); p.set_defaults(fn=fn)
        if name == "make":
            p.add_argument("--dry-run", action="store_true")
        if name == "reedit":
            p.add_argument("--video", required=True)
    p = sub.add_parser("qa", help="Render QA gate on a file"); p.add_argument("--file", required=True); p.add_argument("--platform"); p.add_argument("--out"); p.set_defaults(fn=cmd_qa)
    p = sub.add_parser("doctor", help="self-check of every component"); p.set_defaults(fn=cmd_doctor)
    p = sub.add_parser("styles", help="list styles per kit"); p.set_defaults(fn=lambda a: print(json.dumps({k: story.styles(k) for k in ("mg", "cab", "lemo", "stickman")}, indent=1)) or 0)
    a = ap.parse_args(argv)
    r = a.fn(a)
    return r if isinstance(r, int) else 0


if __name__ == "__main__":
    sys.exit(main())
