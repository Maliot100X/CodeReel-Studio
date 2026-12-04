#!/usr/bin/env bash
# Concat integration check for CodeReel Studio. Exit 0 only if every check passes.
set -u
cd "$(dirname "$0")/.."
source vendor/concat-env.sh
CLI=vendor/Concat/src/target/release/concat-cli APP=vendor/Concat/src/target/release/concat
pass=0 fail=0
ok(){ echo "PASS  $1"; pass=$((pass+1)); }; bad(){ echo "FAIL  $1"; fail=$((fail+1)); }
[ -x "$CLI" ] && ok "concat-cli built ($($CLI --version 2>/dev/null))" || bad "concat-cli missing"
[ -x "$APP" ] && ok "concat desktop app built" || bad "concat app missing"
$CLI api '{"method":"version"}' 2>/dev/null | grep -q '"apiVersion":"0.2"' && ok "JSON-RPC api: version" || bad "JSON-RPC api: version"
n=$($CLI api '{"method":"catalogue.list","kind":"transition"}' 2>/dev/null | python3 -c 'import json,sys;print(len(json.load(sys.stdin)["result"]))' 2>/dev/null)
[ "${n:-0}" -ge 20 ] && ok "transition catalogue: $n packages" || bad "transition catalogue"
t=$(printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"codereel","version":"0.1"}}}' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | timeout 60 "$APP" --mcp headless 2>/dev/null | python3 -c 'import json,sys
for l in sys.stdin:
  d=json.loads(l)
  if d.get("id")==2: print(len(d["result"]["tools"]))' 2>/dev/null)
[ "${t:-0}" -ge 40 ] && ok "MCP server (concat --mcp headless): $t tools" || bad "MCP server"
[ -f docs/concat-hub/CONCAT-HUB-DOCS.md ] && [ "$(ls docs/concat-hub/html | wc -l)" -ge 150 ] && ok "Concat Hub docs mirrored ($(ls docs/concat-hub/html | wc -l) pages)" || bad "docs mirror"
python3 tests/concat_edit_demo.py > tests/out/check_demo.txt 2>&1 && ok "edit demo exported" || bad "edit demo (see tests/out/check_demo.txt)"
f=tests/out/concat_demo_16x9.mp4
read -r w h fr nb < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames -of csv=p=0 "$f" | tr ',' ' ')
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); a=$(ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$f")
[ "$w" = 1920 ] && [ "$h" = 1080 ] && [ "$fr" = 30/1 ] && [ "$a" = aac ] && python3 -c "import sys; sys.exit(0 if abs($d-15.5)<0.05 else 1)" \
  && ok "ffprobe: ${w}x${h} ${fr} ${nb} frames, $a, ${d}s" || bad "ffprobe: ${w}x${h} ${fr} $a ${d}s"
bl=$(ffmpeg -v info -i "$f" -vf blackdetect=d=0.3:pix_th=0.05 -an -f null - 2>&1 | grep -c black_start)
[ "$bl" = 0 ] && ok "no black segments ≥0.3 s" || bad "black segments: $bl"
echo "----- $pass passed, $fail failed"
[ "$fail" = 0 ]
