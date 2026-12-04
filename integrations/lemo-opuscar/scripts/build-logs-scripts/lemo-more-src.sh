set -u
export LIB=/workspace/anim-kits/lemo-opuscar
cd $LIB
# kino-montage official fetch
if [ ! -f styles/kino-montage/demo/raw/empires.mp4 ]; then
  (cd styles/kino-montage/demo && sh tools/fetch_sources.sh) > /workspace/anim-kits/logs/lemo-src-kino.log 2>&1
  echo kino_rc=$?
fi
# vintage-collage: URLs in SOURCES.jsonl
python3 - <<'PY' > /workspace/anim-kits/logs/lemo-src-vintage.log 2>&1
import json, os, urllib.request
from pathlib import Path
here=Path('/workspace/anim-kits/lemo-opuscar/styles/vintage-collage/demo')
UA='Mozilla/5.0 (Macintosh) lemo-opuscar-demo/1.0'
for line in (here/'SOURCES.jsonl').read_text().splitlines():
    s=json.loads(line)
    p=here/s['file']
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists() and p.stat().st_size>0:
        print('have', s['file']); continue
    print('GET', s.get('name',s['file']), s['url'][:120], flush=True)
    try:
        req=urllib.request.Request(s['url'], headers={'User-Agent':UA})
        p.write_bytes(urllib.request.urlopen(req, timeout=180).read())
        print('OK', s['file'], p.stat().st_size)
    except Exception as e:
        print('FAIL', s['file'], type(e).__name__, e)
print('VINTAGE_DONE')
PY
echo vintage_rc=$?
# visual-investigation uses footage tool $FT
(cd styles/visual-investigation/demo && sed -n 1,40p build.sh | head)
# run the fetch lines from build.sh without the rest
(
  cd styles/visual-investigation/demo
  FT=$(ls tools/footage.py tools/fetch.py 2>/dev/null | head -1)
  echo FT=$FT
  # show the wrapper
  ls tools | head
) > /workspace/anim-kits/logs/lemo-src-visual-prep.log 2>&1
# countdown footage
(cd styles/countdown/demo && python3 tools/footage.py fetch nasa:NHQ20260401_admin_0004 --name walkout_0004 --out raw --force) > /workspace/anim-kits/logs/lemo-src-countdown.log 2>&1
echo countdown_first_rc=$?
# briefing-board
(cd styles/briefing-board && python3 kit/tools/fetch_sources.py && python3 kit/tools/fetch_fonts.py) > /workspace/anim-kits/logs/lemo-src-briefing.log 2>&1
echo briefing_rc=$?
echo MORE_SRC_DONE
