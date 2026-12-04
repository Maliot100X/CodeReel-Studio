ZIP=/workspace/anim-kits/lemo-opuscar/styles/newsreel/demo/raw/goodmorning/goodmorning0000unse_jp2.zip
OUT=/workspace/anim-kits/lemo-opuscar/styles/newsreel/demo/raw/goodmorning
for i in $(seq 1 80); do
  if grep -q 'IA4_DONE\|OK .*goodmorning0000unse_jp2.zip' /workspace/anim-kits/logs/lemo-ia4.log && [ -f "$ZIP" ]; then
    # wait until size stable
    s1=$(stat -c%s "$ZIP"); sleep 3; s2=$(stat -c%s "$ZIP")
    if [ "$s1" = "$s2" ] && [ "$s1" -gt 1000000 ]; then
      python3 - <<PY
import zipfile, io, os
from pathlib import Path
zpath=Path("$ZIP")
out=Path("$OUT")
jpg=out/"jpg"
jpg.mkdir(parents=True, exist_ok=True)
# official fetch_sources: leaves 0007 and 0034
wanted={"0007","0034"}
with zipfile.ZipFile(zpath) as z:
    names=z.namelist()
    hits=[]
    for n in names:
        bn=Path(n).name
        for w in list(wanted):
            if w in bn and (bn.endswith('.jp2') or bn.endswith('.jpg')):
                hits.append((w,n,bn))
                wanted.discard(w)
    print('hits', hits)
    print('remaining', wanted)
    # try PIL or ffmpeg/convert for jp2
    for w,n,bn in hits:
        data=z.read(n)
        dest_jp2=out/bn
        dest_jp2.write_bytes(data)
        dest_jpg=jpg/f"leaf_{w}.jpg"
        # also common official names
        # try pillow or pdftoppm alternatives
        print('extracted', bn, len(data))
print('names sample', names[:8], 'count', len(names))
PY
      echo GM_EXTRACT_TRY
      exit 0
    fi
  fi
  sleep 10
done
echo GM_TIMEOUT
