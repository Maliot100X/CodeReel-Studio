# Concat in CodeReel Studio

[jub0t/Concat](https://github.com/jub0t/Concat) — "the free, open-source, cross-platform video editor" (AGPL-3.0-or-later,
by Jareer Abdullah / jub0t) — is CodeReel's **final editing pass**. CodeReel never edits Concat's code; it builds the
pinned upstream source and drives it as a client over the **Concat API** (JSON-RPC), which LICENSING.md treats as a
separate program talking to Concat.

## When Concat runs in the pipeline

```
story → voice → timing → kit renders (scene_XX.mp4, picture only) → Whisper subtitles → music bed
      → ★ CONCAT EDIT PASS (one Concat project per platform) ★ → master (−14 LUFS) → Render QA
```

Concat is used **once per platform cut, after every scene clip, the narration, the music bed and the caption cues exist,
and before mastering and QA**. It owns: timeline assembly, reframing to the platform frame (`frameClip fill`),
transitions between scenes (`addTransitionClip`, 28 packages), narration + music lanes, music ducking under speech
(`setClipKey volume`), burned-in captions (`placeCaptions`), and the H.264/AAC export (`export.run`).
It does **not** do loudness mastering (its export lands around −20 LUFS); CodeReel's master stage does the two-pass
`loudnorm` to −14 LUFS afterwards. If Concat is missing or an export fails, `--editor ffmpeg` runs the same recipe in ffmpeg.

## How CodeReel talks to it

| Transport | Binary | Used by CodeReel | Status on this box |
|---|---|---|---|
| JSON-RPC lines over stdin/stdout | `concat-cli api` (source build only) | **yes — default** (`codereel/edit_concat.py`) | built, verified |
| JSON-RPC over TCP/Unix socket | `concat-cli serve --json 127.0.0.1:7420` | optional, same methods | built |
| MCP over stdio | `concat --mcp headless` (desktop app) | for agents (Claude Code etc.) | see BUILD-LOG step 4 |
| gRPC | `concat-cli serve --grpc` (`grpc` feature) | not used | not built |

Python driver: `codereel/edit_concat.py` → `build_edit(...)`. One `concat-cli api` process per edit; each request waits
for its matching `id`; export progress/done arrive as events. Concat stores times in flicks (1/705,600,000 s) in the
document; commands take seconds.

### Edit recipe (exact calls)
1. `version`
2. `project.create {location, name}` → `project.setVideo {width, height, rateNum: 30, rateDen: 1}`
3. `media.import` for every scene clip, the narration and the music
4. `edit.apply addClipsInSequence {mediaIds, start: 0}`; optional `trimClip {edge: "end", ripple: true}` to exact scene lengths
5. `batch[frameClip {framing: "fill"}, updateClip {patch: {muted: true}}]` per scene (kit audio is replaced by the mix)
6. `addTransitionClip {transitionId, start: cut − len/2, duration: len}` at every cut
7. `addClipAtFirstFree` narration and music (music trimmed to the timeline)
8. `batch[setClipKey {property: "volume", at: 0..1, value}]` — 0.6 between speech, 0.22 under it, 0.25 s ramps; spans closer than 0.5 s merge
9. `placeCaptions {look: {style: TextStyle, offsetY}, cues: [{start, duration, text}]}`
10. `project.save` → `export.run {output, codec: "h264", crf: 18, preset: "medium"}` → wait for `export.done`

## Build from source (what setup.sh does, mirroring Concat's CI)

```sh
# system libraries (Concat ci.yml "System libraries")
sudo apt-get install -y pkg-config cmake clang libclang-dev libfontconfig1-dev libfreetype6-dev libxkbcommon-dev \
  libgl1-mesa-dev libgtk-3-dev libasound2-dev libvulkan1 mesa-vulkan-drivers
# pinned Rust from src/rust-toolchain.toml (1.95.0)
curl -sSf https://sh.rustup.rs | sh -s -- -y --default-toolchain none && rustup toolchain install 1.95.0
git clone https://github.com/jub0t/Concat vendor/Concat && cd vendor/Concat
bash scripts/ci/fetch.sh ffmpeg-linux64 ffmpeg.tar.xz && mkdir -p ffmpeg-dev && tar -xf ffmpeg.tar.xz -C ffmpeg-dev --strip-components=1
bash scripts/ci/onnxruntime.sh linux-x64 && ln -sf libonnxruntime.so.1.28.0 onnxruntime-linux-x64-1.28.0/lib/libonnxruntime.so
source ../concat-env.sh            # FFMPEG_DIR, ORT_LIB_LOCATION, LD_LIBRARY_PATH
cd src && cargo build --release -p concat-cli && cargo build --release -p concat
```

Why the BtbN FFmpeg and not Debian's: Concat's only software H.264 encoder is `libopenh264`
(`concat-media/src/encode.rs`); Debian's libavcodec has libx264 but not openh264, so exports fail with
`Missing { what: "encoder", name: "H.264" }`. The BtbN LGPL 8.1 build pinned in `scripts/ci/deps.lock` has it.
No GPU is needed: wgpu uses Mesa's llvmpipe/lavapipe Vulkan software adapter.

## Commands to try by hand

```sh
source vendor/concat-env.sh; C=vendor/Concat/src/target/release/concat-cli
$C api '{"method":"version"}'
$C api '{"method":"catalogue.list","kind":"transition"}'
$C probe some.mp4
python3 tests/concat_edit_demo.py            # 16:9 proof edit → tests/out/concat_demo_16x9.mp4
python3 tests/concat_edit_demo.py --vertical # 9:16 proof edit
```

## Developer docs
Concat Hub developer docs (https://concatapp.com/docs) are mirrored in `docs/concat-hub/`: 166 pages as HTML
(`html/`), extracted text (`clean/`) and one combined file `CONCAT-HUB-DOCS.md`. Re-fetch with `docs/concat-hub/mirror.sh`.
Also in the repo: `vendor/Concat/docs/MCP.md`, `src/README.md`, `.claude/skills/run-concat/SKILL.md`.
