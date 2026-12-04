cd /workspace/anim-kits/lemo-opuscar/styles
export LIB=/workspace/anim-kits/lemo-opuscar
for s in telestrator caption-news; do (cd $s/demo && sh tools/fetch_sources.sh) > /workspace/anim-kits/logs/lemo-src-$s.log 2>&1; echo "$s rc=$?" >> /workspace/anim-kits/logs/lemo-sources.status; done
(cd city-symphony/demo && $LIB/.venv/bin/python tools/fetch_sources.py) > /workspace/anim-kits/logs/lemo-src-city-symphony.log 2>&1; echo "city-symphony rc=$?" >> /workspace/anim-kits/logs/lemo-sources.status
echo ALLDONE >> /workspace/anim-kits/logs/lemo-sources.status
