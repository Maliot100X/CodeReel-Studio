set -e
export LIB=/workspace/anim-kits/lemo-opuscar
export WHISPER_MODEL=small
HERE=$LIB/styles/newsreel/demo
OUTDIR=$(cd "$HERE/.." && pwd)
PY=$LIB/.venv/bin/python
cd "$LIB"
date
echo "== asr_check with model small (official retry when base.en mishears)"
"$PY" core/tts/asr_check.py "$HERE/voice/lines.json" "$HERE/voice/out" --lang en --model small
echo "== readcheck / subcheck"
node core/render/readcheck.mjs "$HERE"
node "$HERE/tools/subcheck.mjs" "$HERE"
echo "== events + picture"
node core/render/events.mjs "$HERE"
node core/render/video.mjs "$HERE" --fps 24 --workers 3 --out "$HERE/out/video.mp4"
echo "== mix / mux"
"$PY" "$HERE/audio/mix.py"
python3 "$HERE/tools/cues.py"
"$PY" core/render/srt.py "$HERE/out/cues.json" "$OUTDIR/newsreel.srt"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$OUTDIR/newsreel.mp4" 24 7
echo "== final asr / poster / small"
"$PY" "$HERE/tools/final_asr.py" "$OUTDIR/newsreel.mp4"
node core/render/still.mjs "$HERE" 30.2 --q nosub=1 --prefix poster_ --out "$HERE/out" >/dev/null
cp "$HERE/out/poster_30.2.jpg" "$OUTDIR/poster.jpg"; mkdir -p "$HERE/stills"; cp "$OUTDIR/poster.jpg" "$HERE/stills/styleframe.jpg"
ffmpeg -v error -y -i "$OUTDIR/newsreel.mp4" -vf scale=1280:-2 -c:v libx264 -crf 24 -preset slow -c:a aac -b:a 128k -movflags +faststart "$OUTDIR/newsreel-small.mp4"
echo "done: $OUTDIR/newsreel.mp4"
echo NEWSREEL_BUILD_RC=0
date
