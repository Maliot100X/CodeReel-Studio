"""Builds docs/VIDEO-INVENTORY.md + assets/gallery/*.jpg posters (one still per film) from the EXISTING videos.
No video is created or re-encoded; the files are attached to the GitHub Release as they are."""
import hashlib, json, subprocess
from pathlib import Path
K = Path("/workspace/anim-kits"); C = Path("/workspace/codereel-studio")
# (asset name, source, kit, style, caption)
FILMS = [
 ("concat__full-flow__16x9.mp4", C/"renders/concat_full_flow_16x9.mp4", "Concat", "full feature edit", "mg15 'Keep a Light On' through Concat's full feature set: cuts, L-cut, speed ramp, freeze, grade, 7 effects, layers, transitions, Whisper karaoke captions, ducking — 16:9"),
 ("concat__full-flow__9x16.mp4", C/"renders/concat_full_flow_9x16.mp4", "Concat", "full feature edit", "same edit, 9:16 on a blurred copy of itself, Pop captions from faster-whisper words"),
 ("concat__three-kit-demo__16x9.mp4", C/"renders/concat_demo.mp4", "Concat", "multi-kit proof edit", "mg bauhaus + CAB Clawd + lemo halftone-dossier cut together in Concat with whip-pan / light-leak, captions and a ducked music bed — 16:9"),
 ("concat__three-kit-demo__9x16.mp4", C/"renders/concat_demo_9x16.mp4", "Concat", "multi-kit proof edit", "same, reframed to 9:16"),
 ("mix__combo-example.mp4", K/"renders/combo_example.mp4", "Mix-all", "combo", "first combo test using several kits"),
 ("mix__combo-example__qa-fixed.mp4", K/"renders/qa-fixed/combo_example.mp4", "Mix-all", "combo", "combo test after the QA loudness fix"),
 ("mg__16-story-30s__keep-a-light-on.mp4", K/"renders/mg15_story_30s.mp4", "mg-styles-15", "story film (16-story-30s)", "'Keep a Light On' — 30 s paper-cut story film made with the mg harness, with its own score"),
 ("mg__09-bauhaus__10s.mp4", K/"renders/mg-styles-15_09-bauhaus_10s.mp4", "mg-styles-15", "09-bauhaus", "Bauhaus style rendered on CPU (Chrome + SwiftShader)"),
 ("mg__04-3d-render__cpu-240f.mp4", K/"mg-styles-15/demos/04-3d-render/out/video_cpu_240.mp4", "mg-styles-15", "04-3d-render", "the 3D style's 240 frames rendered by Blender Cycles on CPU"),
 ("cab__clawd-fallen-star__11s.mp4", K/"renders/cab_video_full11s.mp4", "ClaudeAnimationBase", "Clawd · 'The fallen star'", "the kit's full 11 s demo rendered frame by frame on CPU (--soft-gl)"),
 ("cab__clawd-fallen-star__11s__qa-fixed.mp4", K/"renders/qa-fixed/cab_video_full11s.mp4", "ClaudeAnimationBase", "Clawd · 'The fallen star'", "same film after the QA loudness fix"),
 ("cab__clawd-demo__6s.mp4", K/"renders/claude-animation-base_clawd-demo_6s.mp4", "ClaudeAnimationBase", "Clawd", "first 6 s of the demo"),
 ("cab__clawd-demo__6s__qa-fixed.mp4", K/"renders/qa-fixed/claude-animation-base_clawd-demo_6s.mp4", "ClaudeAnimationBase", "Clawd", "6 s cut after the QA loudness fix"),
 ("cab__render-smoke-test.mp4", K/"ClaudeAnimationBase/out/video.mp4", "ClaudeAnimationBase", "Clawd", "0.3 s first render smoke test"),
 ("lemo__halftone-dossier__8s.mp4", K/"renders/lemo-opuscar_halftone-dossier_8s.mp4", "lemo-opuscar", "halftone-dossier", "8 s of the halftone-dossier style"),
 ("lemo__halftone-dossier__8s__qa-fixed.mp4", K/"renders/qa-fixed/lemo-opuscar_halftone-dossier_8s.mp4", "lemo-opuscar", "halftone-dossier", "after the QA loudness fix"),
 ("lemo__comic-history.mp4", K/"lemo-opuscar/styles/comic-history/comic-history.mp4", "lemo-opuscar", "comic-history", "the comic-history style film rebuilt on this machine (local SD-Turbo art)"),
 ("lemo__comic-history__qa-fixed.mp4", K/"renders/qa-fixed/comic-history.mp4", "lemo-opuscar", "comic-history", "after the QA loudness fix"),
 ("lemo__comic-history__render-master.mp4", K/"lemo-opuscar/styles/comic-history/demo/out/video.mp4", "lemo-opuscar", "comic-history", "the renderer's high-bitrate master"),
 ("lemo__manga-panels.mp4", K/"lemo-opuscar/styles/manga-panels/manga-panels.mp4", "lemo-opuscar", "manga-panels", "the manga-panels style film rebuilt on this machine"),
 ("lemo__manga-panels__qa-fixed.mp4", K/"renders/qa-fixed/manga-panels.mp4", "lemo-opuscar", "manga-panels", "after the QA loudness fix"),
 ("lemo__manga-panels__render-master.mp4", K/"lemo-opuscar/styles/manga-panels/demo/out/video.mp4", "lemo-opuscar", "manga-panels", "the renderer's high-bitrate master"),
 ("lemo__newsreel.mp4", K/"lemo-opuscar/styles/newsreel/newsreel.mp4", "lemo-opuscar", "newsreel", "the newsreel style film rebuilt on this machine (archival footage)"),
 ("lemo__newsreel__qa-fixed.mp4", K/"renders/qa-fixed/newsreel.mp4", "lemo-opuscar", "newsreel", "after the QA loudness fix"),
 ("lemo__newsreel__small.mp4", K/"lemo-opuscar/styles/newsreel/newsreel-small.mp4", "lemo-opuscar", "newsreel", "720p small version"),
 ("lemo__newsreel__small__qa-fixed.mp4", K/"renders/qa-fixed/newsreel-small.mp4", "lemo-opuscar", "newsreel", "720p small version after the QA loudness fix"),
 ("lemo__newsreel__render-master.mp4", K/"lemo-opuscar/styles/newsreel/demo/out/video.mp4", "lemo-opuscar", "newsreel", "the renderer's master"),
 ("lemo__text-flash-cuts.mp4", K/"lemo-opuscar/styles/text-flash-cuts/text-flash-cuts.mp4", "lemo-opuscar", "text-flash-cuts", "the text-flash-cuts style film rebuilt on this machine"),
 ("lemo__text-flash-cuts__qa-fixed.mp4", K/"renders/qa-fixed/text-flash-cuts.mp4", "lemo-opuscar", "text-flash-cuts", "after the QA loudness fix"),
 ("lemo__text-flash-cuts__render-master.mp4", K/"lemo-opuscar/styles/text-flash-cuts/demo/out/video.mp4", "lemo-opuscar", "text-flash-cuts", "the renderer's master"),
 ("stickman__B1__full-15s.mp4", K/"renders/stickman_full_15s.mp4", "stickman-video-director", "B1 minimal hand-drawn", "15 s B1 film through init → validate → preview → approve → render, with narration and captions"),
 ("stickman__B1__full-15s__qa-fixed.mp4", K/"renders/qa-fixed/stickman_full_15s.mp4", "stickman-video-director", "B1", "after the QA loudness fix"),
 ("stickman__B1__full-15s-v2.mp4", K/"renders/stickman_full_15s_v2.mp4", "stickman-video-director", "B1", "second pass of the 15 s film"),
 ("stickman__B1__full-15s-v2__qa-fixed.mp4", K/"renders/qa-fixed/stickman_full_15s_v2.mp4", "stickman-video-director", "B1", "v2 after the QA loudness fix"),
 ("stickman__B1__v2-project-film.mp4", K/"stickman-v2/project/output/film.mp4", "stickman-video-director", "B1", "the v2 project's own film output"),
 ("stickman__B1__test-11s.mp4", K/"renders/stickman_test.mp4", "stickman-video-director", "B1", "first 11 s test project"),
 ("stickman__B1__test-11s__qa-fixed.mp4", K/"renders/qa-fixed/stickman_test.mp4", "stickman-video-director", "B1", "test after the QA loudness fix"),
 ("stickman__B2__preview.mp4", K/"renders/stickman-styles/B2.mp4", "stickman-video-director", "B2 colorful", "B2 style preview"),
 ("stickman__B2__local-image-preview.mp4", K/"stickman-styles-work/b2-localimg/output/preview.mp4", "stickman-video-director", "B2 colorful", "B2 preview with locally generated (SD-Turbo) art"),
 ("stickman__B3__preview.mp4", K/"renders/stickman-styles/B3.mp4", "stickman-video-director", "B3 TV", "B3 style preview"),
 ("stickman__B4__preview.mp4", K/"renders/stickman-styles/B4.mp4", "stickman-video-director", "B4", "B4 style preview (opening hook + caption)"),
 ("stickman__B5__character-explainer.mp4", K/"renders/stickman-styles/B5.mp4", "stickman-video-director", "B5 character explainer", "B5 candidate"),
 ("stickman__B6__dynamic-meme.mp4", K/"renders/stickman-styles/B6.mp4", "stickman-video-director", "B6 dynamic meme", "B6 proof preview"),
 ("stickman__B7__fast-forward.mp4", K/"renders/stickman-styles/B7.mp4", "stickman-video-director", "B7", "B7 test built from the style's references"),
 ("stickman__B8__midas-4s.mp4", K/"renders/stickman-styles/B8.mp4", "stickman-video-director", "B8", "B8 'Midas' 4 s"),
 ("stickman__B9__whiteboard.mp4", K/"renders/stickman-styles/B9.mp4", "stickman-video-director", "B9 whiteboard", "B9 whiteboard test"),
]
rows = []
for name, src, kit, style, cap in FILMS:
    assert src.exists(), src
    p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(src)], capture_output=True, text=True).stdout)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    dur = float(p["format"]["duration"])
    poster = C / "assets/gallery" / (name[:-4] + ".jpg")
    if not poster.exists():
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{min(dur * 0.45, max(0, dur - 0.1)):.2f}", "-i", str(src), "-frames:v", "1",
                        "-vf", "scale=480:-2", "-q:v", "4", str(poster)], check=True)
    rows.append({"asset": name, "source": str(src), "kit": kit, "style": style, "caption": cap, "w": v["width"], "h": v["height"],
                 "seconds": round(dur, 2), "mb": round(src.stat().st_size / 1048576, 1), "has_audio": any(s["codec_type"] == "audio" for s in p["streams"]),
                 "sha256": hashlib.sha256(src.read_bytes()).hexdigest()})
json.dump(rows, open(C / "docs/video-inventory.json", "w"), indent=1)
print(len(rows), "films,", round(sum(r["mb"] for r in rows)), "MB")
