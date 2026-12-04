set -e
export LIB=/workspace/anim-kits/lemo-opuscar
HERE=$LIB/styles/newsreel/demo
OUTDIR=$(cd "$HERE/.." && pwd)
PY=$LIB/.venv/bin/python
cd "$LIB"
date
echo "== readcheck / subcheck"
node core/render/readcheck.mjs "$HERE"
node "$HERE/tools/subcheck.mjs" "$HERE"
echo "== events + picture"
node core/render/events.mjs "$HERE"
# 2 workers while the foreign 16-story-30s render (workers 3) is still on the box
node core/render/video.mjs "$HERE" --fps 24 --workers 2 --out "$HERE/out/video.mp4"
echo "== mix / mux"
"$PY" "$HERE/audio/mix.py"
python3 "$HERE/tools/cues.py"
"$PY" core/render/srt.py "$HERE/out/cues.json" "$OUTDIR/newsreel.srt"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$OUTDIR/newsreel.mp4" 24 7
echo "== poster / small (final_asr separately: voice-line asr_check had 3 remaining small-model mismatches)"
node core/render/still.mjs "$HERE" 30.2 --q nosub=1 --prefix poster_ --out "$HERE/out" >/dev/null
cp "$HERE/out/poster_30.2.jpg" "$OUTDIR/poster.jpg"; mkdir -p "$HERE/stills"; cp "$OUTDIR/poster.jpg" "$HERE/stills/styleframe.jpg"
ffmpeg -v error -y -i "$OUTDIR/newsreel.mp4" -vf scale=1280:-2 -c:v libx264 -crf 24 -preset slow -c:a aac -b:a 128k -movflags +faststart "$OUTDIR/newsreel-small.mp4"
echo "done: $OUTDIR/newsreel.mp4"
echo NEWSREEL_PICTURE_RC=0
date
