#!/usr/bin/env bash
# Concat (jub0t/Concat, AGPL-3.0) — built from its pinned source exactly as its CI does. Usage: install.sh <concat_dir> <repo_root>
set -euo pipefail; C="$1"; ROOT="$2"
[ -x "$C/src/target/release/concat-cli" ] && { echo "ok   concat-cli already built"; exit 0; }
command -v cargo >/dev/null || [ -x "$HOME/.cargo/bin/cargo" ] || curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --default-toolchain none
export PATH="$HOME/.cargo/bin:$PATH"
cd "$C"
[ -d ffmpeg-dev ] || { scripts/ci/fetch.sh ffmpeg-linux64 ffmpeg.tar.xz && mkdir -p ffmpeg-dev && tar -xf ffmpeg.tar.xz -C ffmpeg-dev --strip-components=1; }  # BtbN FFmpeg 8.1 (libopenh264)
ls -d onnxruntime-linux-x64-* >/dev/null 2>&1 || scripts/ci/onnxruntime.sh linux-x64                                                                   # ONNX Runtime 1.28.0
. "$ROOT/vendor/concat-env.sh"
(cd src && cargo build --release -p concat-cli)          # Rust 1.95 (rust-toolchain in the repo); ~9 min on 4 cores
"$C/src/target/release/concat-cli" --version
