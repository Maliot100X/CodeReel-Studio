# Source before building/running Concat from source (CodeReel Studio).
# Mirrors Concat's CI (.github/workflows/ci.yml): pinned Rust (rustup), BtbN LGPL FFmpeg 8.1 shared libs
# (scripts/ci/fetch.sh ffmpeg-linux64, has libopenh264 which Concat's H.264 export needs), ONNX Runtime 1.28.0
# (scripts/ci/onnxruntime.sh linux-x64), lavapipe/llvmpipe Vulkan as the software GPU.
CONCAT_ROOT="${CODEREEL_CONCAT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/Concat}"
export PATH="$HOME/.cargo/bin:$PATH"
export FFMPEG_DIR="$CONCAT_ROOT/ffmpeg-dev"
export ORT_LIB_LOCATION="$CONCAT_ROOT/onnxruntime-linux-x64-1.28.0/lib"
export ORT_PREFER_DYNAMIC_LINK=1
export LD_LIBRARY_PATH="$FFMPEG_DIR/lib:$ORT_LIB_LOCATION${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export CARGO_PROFILE_DEV_DEBUG=0
