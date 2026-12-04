set -u
LIB=/workspace/anim-kits/lemo-opuscar
# newsreel wikimedia + github
NR=$LIB/styles/newsreel/demo
mkdir -p $NR/raw/photoplay $NR/raw/map
# photoplay steps
python3 - <<'PY'
import json,urllib.request,os
from pathlib import Path
UA='Mozilla/5.0 (Macintosh) lemo-opuscar-demo/1.0'
here=Path('/workspace/anim-kits/lemo-opuscar/styles/newsreel/demo')
for line in open(here/'SOURCES.jsonl'):
    r=json.loads(line)
    url=r['url']
    dest=here/r['file']
    if r['name']=='goodmorning':
        continue
    if 'archive.org' in url:
        continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size>0:
        print('have', r['name']); continue
    print('GET', r['name'], flush=True)
    try:
        req=urllib.request.Request(url, headers={'User-Agent':UA})
        data=urllib.request.urlopen(req, timeout=180).read()
        dest.write_bytes(data)
        print('OK', r['name'], len(data))
    except Exception as e:
        print('FAIL', r['name'], type(e).__name__, e)
PY
# city-symphony remaining non-archive
python3 - <<'PY'
import json,urllib.request
from pathlib import Path
UA='Mozilla/5.0 (Macintosh) lemo-opuscar-demo/1.0'
here=Path('/workspace/anim-kits/lemo-opuscar/styles/city-symphony/demo')
for line in open(here/'SOURCES.jsonl'):
    r=json.loads(line)
    url=r['url']
    dest=here/r['file']
    if dest.exists() and dest.stat().st_size>0:
        print('have', r['name']); continue
    if 'archive.org' in url:
        print('SKIP-IA', r['name']); continue
    dest.parent.mkdir(parents=True, exist_ok=True)
    print('GET', r['name'], url[:120], flush=True)
    try:
        req=urllib.request.Request(url, headers={'User-Agent':UA})
        data=urllib.request.urlopen(req, timeout=300).read()
        dest.write_bytes(data)
        print('OK', r['name'], len(data))
    except Exception as e:
        print('FAIL', r['name'], type(e).__name__, e)
PY
echo REMAINING_DONE
