# lemo-opuscar — kit status

Written: 2026-12-04 19:20 Europe/Skopje (UTC+1) (previous 18:12 version kept as kit-lemo-opuscar-DONE.1812.bak)

Verdict: 100% of README install/setup components verified. Every documented source is fetched. Every gitignored plate set is regenerated (free local SD-Turbo). All four previously open films rebuilt with the official `build.sh`, exit code 0: Newsreel, Manga Panels, Text Flash Cuts, Comic History.

Honest quality limits (not install gaps): the ✦ image-gen plates come from SD-Turbo at 512 px, not Codex/Gemini. The three ✦ films therefore look different from, and rougher than, the published ones. Text Flash Cuts pivots (`main.js` PIVOT/HEADPOLY/HB/HF) were not re-measured for the new plates. The optional Manga `gen_camswap.sh` prop-redesign step was not run.

## Checklist

| Component | Status | Evidence |
|---|---|---|
| Node 20+, ffmpeg 7+, Python 3.11+ | works | Node 24.22.1, ffmpeg 7.1.5, library venv Python 3.12.16 |
| `setup.sh deps voice music` | works | core, voice and music tiers import (kokoro-onnx, faster-whisper, edge-tts, numba, numpy). `requirements-dev.txt` also installed. |
| `tools/fetch.sh voice` | works | `core/tts/` Kokoro model present (338 MB) |
| `tools/fetch.sh hdri` | works | `core/assets/polyhaven/` (24 MB) |
| `tools/fetch.sh instruments all` | works | freepats, karoryfer, salamander, vcsl, vsco2ce under `core/audio/instruments/` (about 1.4 GB) |
| All 99 style demos (`setup.sh demo <slug>`) | works | 99 "demo ok" in the fetch log |
| Fonts for all 99 styles | works | Audit of declared `@font-face` files: 99 present, 0 missing |
| desktop-flythrough edge-tts voice | works | Official `core/tts/tts_zh.py` wrote `/tmp/edge-tts-df/out/t01.wav` (2.827 s, 24 kHz). Microsoft online service, not local. |
| Extra non-git demo assets | works | hd-2d `sb_precipice.mp3`; thermal-camera meow flac; telestrator and caption-news raw sources; city-symphony Wikimedia/Flickr clips |
| city-symphony `lg380.jpg` | works, via Wikimedia equivalent | 1860 Thayer & Eldridge *Leaves of Grass* p.380 from Commons; provenance in `lg380.SOURCE.txt` |
| newsreel Charleston 1925 recording | works, via Wikimedia equivalent | Edison 51542, Commons ogg remuxed to WAV; provenance in `rec_charleston1925.SOURCE.txt` |
| newsreel stills + Natural Earth + ford1924 | works | austin.jpg, all 9 Photoplay stills, naturalearth geojson; ford1924.mp4 from IA (73,438,498 B, 267.7 s) |
| newsreel `ford_mandancing.mp4` | works | Official name in `raw/`. 83,330,853 B, byte-identical to the browser download `/home/box/Downloads/fc-fc-2307a-b.mp4` (IA `fc-fc-2307a-b`). Provenance: `raw/ford_mandancing.SOURCE.txt`. No trim/transcode: `SOURCES.jsonl` uses the IA mp4 as-is. |
| newsreel `ford_botsford.mp4` | works | 99,418,577 B, identical to `/home/box/Downloads/fc-fc-2292a-c.mp4` (IA `fc-fc-2292a-c`). |
| newsreel `ford_orchestra.mp4` | works | 111,996,016 B, identical to `/home/box/Downloads/fc-fc-2275a-b.mp4` (IA `fc-fc-2275a-b`). |
| newsreel Good Morning leaves 0007 and 0034 | works | Zip 57,264,413 B, identical to `/home/box/Downloads/goodmorning0000unse_jp2.zip`. Extracted with the official `fetch_sources.py` rule: members ending `_0007.jp2` / `_0034.jp2`, Pillow convert to greyscale JPEG quality 92 as `raw/goodmorning/jpg/leaf_0007.jpg` and `leaf_0034.jpg`. Prep wrote `assets/book_title.jpg` and `assets/book_p30.jpg` from those pages. |
| Other SOURCES.jsonl style packs | works | caption-news 12/12; city-symphony 17/17; countdown 9/9 (NASA grab excerpts + onepager); kino-montage 8/8; telestrator 4/4; vintage-collage 4/4; visual-investigation 6/6 (univ.mpeg / fbi01.pdf also symlinked to the SOURCES.jsonl archive filenames). |
| briefing-board source photos + fonts | works | Official `kit/tools/fetch_sources.py` and `fetch_fonts.py` completed. |
| briefing-board matting model (gitignored `.models/`) | works | BiRefNet-general ONNX 972,666,916 B at `styles/briefing-board/demo/.models/birefnet-general.onnx` (official rembg v0.0.0 release). |
| pen-plotter NASADEM + font sources (gitignored `data/`) | works | Official `tools/fetch_dem.py` + `crop_dem.py` wrote `data/dem.npy` / `dem.json`; font sources in `data/fontsrc/`. |
| Official newsreel demo rebuild | works, with one check caveat | `sh demo/build.sh` (2026-12-04 18:03–18:12 Europe/Skopje). fetch_sources skipped existing files; `timeline.py` 54.6 s; `prep.py` graded/cut all used clips including the four new IA sources and the Good Morning pages; Kokoro announcer L1–L10; readcheck and subcheck all OK; picture 1,310 frames in 107 s (2 workers, software GL); mix + mux at −14.0 LUFS, LRA 4.0 LU, peak −1.5 dBFS; poster and `newsreel-small.mp4` written. |
| Image generator for the 3 ✦ styles | works (free local backend) | Codex unsigned; Gemini image 429. Local SD-Turbo wired into `core/image/gen_image.py` (`LEMO_IMAGE_BACKEND=local`). |
| Manga Panels plates + film | works | 15 plates via official `tools/gen_all.sh`; `build.sh` RC=0; `manga-panels.mp4` 1920×1080, 30 fps, 1440 frames, 48.0 s, −13.9 LUFS, readcheck ok; stills reviewed |
| Text Flash Cuts plates + film | works (pivots not re-measured) | 11 plates; `build.sh` RC=0; `text-flash-cuts.mp4` 1920×1080, 30 fps, 1386 frames, 46.2 s; stills reviewed |
| Comic History part sheets + film | works (root cause fixed) | See "Comic History fix" below. `build.sh` RC=0 19:15:47; `comic-history.mp4` h264 1920×1080, 24 fps, 1224 frames, 51.0 s, aac, 45,696,923 B, −13.9 LUFS, LRA 4.5 LU, peak −1.6 dBFS; asr_check 0 mismatches; readcheck ok; 5 stills reviewed (1871/1918/1944–45 scenes, puppets articulated, captions correct). Copy: `/workspace/anim-kits/renders/lemo_comic-history.mp4` |
| Optional Codex CLI | installed, not signed in | Not required once the local backend is in place. |

## Newsreel film (ffprobe)

`styles/newsreel/newsreel.mp4`:

```
codec_name=h264
width=1920
height=1080
r_frame_rate=24/1
nb_frames=1310
duration=54.583333
audio=aac stereo 48000 Hz, duration=54.570000
size=270573531
```

Also written: `newsreel.srt` (10 cues), `poster.jpg`, `demo/stills/styleframe.jpg`, `newsreel-small.mp4` (1280×720, 11,364,467 B, 54.583 s).

## Newsreel ASR: root cause fixed, full official pass

The earlier mismatches ("Warningublished", "pigeon toad"…) were not TTS problems. ctranslate2 4.9.1 int8 multithreaded inference is nondeterministic on this CPU: the same WAV gave different garbage tokens on each run. float32 is stable. Patch in `core/tts/asr_check.py`: `compute_type=os.environ.get('WHISPER_COMPUTE_TYPE','int8')` (original at `/workspace/anim-kits/lemo-newsreel-asr/asr_check.py.orig`). With `WHISPER_COMPUTE_TYPE=float32`, the full official `sh demo/build.sh` finished with RC=0 at 18:26:46 Europe/Skopje. The original voices gave asr_check 0 mismatches, so no re-voice was needed. `final_asr.py` also gave 0 mismatches, at −14.0 LUFS. Log: `logs/lemo-newsreel-full.log`.

## Comic History fix

Failure: `COMIC_BUILD_RC=1`, "Cannot read properties of undefined (reading 'x')". Root cause: SD-Turbo cannot draw the green-screen part sheets that `sheets.json` describes. `tools/extract.py` therefore found 1 part per sheet, and `index.html` RIG ids pointed at parts that did not exist.

Fix (DEMO.md procedure: new sheets, `PARTS=1`, re-read RIG ids):
1. `/workspace/anim-kits/lemo-comic-sheets/gen_pieces.py` generated 30 individual pieces (heads, hats, torsos, limbs, sabre) with SD-Turbo.
2. `compose.py` cut each piece with the kit's BiRefNet ONNX. It trimmed the heads off torsos, then placed pieces at the original RIG joint geometry on #00B140 green at 1672×941. Output: `src/sheet-{fr,pr,al}.png` plus `layout.json`.
3. Official `tools/extract.py` gave fr 12, pr 15, al 14 parts.
4. RIG part ids in `demo/index.html` were remapped by bbox match against `layout.json`. Original: `lemo-comic-sheets/index.html.orig`. The pr sabre id stayed 8. Pivots were unchanged because pieces were placed at those joints.
5. `WHISPER_COMPUTE_TYPE=float32 sh demo/build.sh` gave RC=0. Log: `logs/lemo-build-comic2.log`.

## Notes

- The four IA files did not need trim or transcode. `SOURCES.jsonl` and `fetch_sources.py` store the IA MP4s under the `ford_*.mp4` names and only convert the Good Morning zip to the two greyscale leaf JPEGs.
- Browser Downloads and the copies already in `raw/` were SHA-256 identical, so nothing was overwritten.
- If another host is blocked from the box shell, the desktop browser can fetch it; ask for a download into `/home/box/Downloads/`.
