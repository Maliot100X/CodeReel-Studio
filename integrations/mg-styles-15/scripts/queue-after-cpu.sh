#!/bin/bash
# Wait until this agent's remaining source fetches finish AND the foreign
# 16-story-30s render (pid 1825192, do not kill) is gone, then:
#  1) generate the 3 lemo image-style plates with local SD-Turbo
#  2) rebuild those 3 films
#  3) start the mg-styles-15 240-frame 3D CPU render at lowered samples
set -u
LOG=/workspace/anim-kits/logs
wait_pid() {
  local p=$1 n=$2
  if [ -z "$p" ]; then return 0; fi
  if ! kill -0 "$p" 2>/dev/null; then echo "$(date) $n already gone"; return 0; fi
  echo "$(date) waiting for $n pid $p"
  while kill -0 "$p" 2>/dev/null; do sleep 20; done
  echo "$(date) $n finished"
}
# rest.sh (countdown + pen)
wait_pid 1833658 lemo-src-rest
# foreign 16-story render — do not kill
wait_pid 1825192 mg-16-story-30s
# leftover ffmpeg/node from those jobs
echo "$(date) CPU wait done, starting plates" 

export LEMO_IMAGE_BACKEND=local
LIB=/workspace/anim-kits/lemo-opuscar
PY=$LIB/.venv/bin/python

# Manga Panels official gen_all (15 images, ref chain)
(
  cd $LIB/styles/manga-panels/demo
  mkdir -p gen
  sh tools/gen_all.sh
  echo MANGA_GEN_RC=$?
) > $LOG/lemo-gen-manga.log 2>&1

# Text Flash Cuts official gen_all (11 images)
(
  cd $LIB/styles/text-flash-cuts/demo
  mkdir -p gen
  sh tools/gen_all.sh
  echo TFC_GEN_RC=$?
) > $LOG/lemo-gen-tfc.log 2>&1

# Comic History official sheets, then rename to the names build.sh expects
(
  cd $LIB/styles/comic-history/demo
  mkdir -p src
  set -e
  GEN=$LIB/core/image/gen_image.py
  $PY $GEN --check
  $PY $GEN "$(python3 -c "import json;print(json.load(open('tools/sheets.json'))['sheets'][0]['prompt'])")" --aspect 16:9 --out src --name sheet-fr --timeout 360
  FR=$(ls src/sheet-fr_*.png | grep -v wrongaspect | tail -1)
  $PY $GEN "$(python3 -c "import json;print(json.load(open('tools/sheets.json'))['sheets'][1]['prompt'])")" --aspect 16:9 --out src --name sheet-pr --timeout 360
  $PY $GEN "$(python3 -c "import json;print(json.load(open('tools/sheets.json'))['sheets'][2]['prompt'])")" --aspect 16:9 --out src --name sheet-al --ref "$FR" --timeout 360
  # rename latest to the stable names build.sh looks for
  for s in fr pr al; do
    f=$(ls -t src/sheet-${s}_*.png 2>/dev/null | grep -v wrongaspect | head -1)
    [ -n "$f" ] && cp -f "$f" src/sheet-$s.png && echo "named src/sheet-$s.png from $f"
  done
  echo COMIC_GEN_RC=0
) > $LOG/lemo-gen-comic.log 2>&1
echo "$(date) plates done; starting film rebuilds"

# Rebuild films (honest: SD-Turbo plates will not match official pivots)
(
  cd $LIB/styles/manga-panels && sh demo/build.sh
  echo MANGA_BUILD_RC=$?
) > $LOG/lemo-build-manga.log 2>&1

(
  cd $LIB/styles/text-flash-cuts && sh demo/build.sh
  echo TFC_BUILD_RC=$?
) > $LOG/lemo-build-tfc.log 2>&1

(
  cd $LIB/styles/comic-history && PARTS=1 sh demo/build.sh
  echo COMIC_BUILD_RC=$?
) > $LOG/lemo-build-comic.log 2>&1
echo "$(date) film rebuilds finished; starting 3D CPU film"

# mg-styles-15 full 240-frame 3D CPU render, lowered samples
# Settings (also recorded in kit-mg-styles-15-DONE.md by a later update):
#   MG_DEVICE=NONE  (Cycles CPU; compute_device_type NONE, denoising GPU off — existing patch)
#   blender 5.1.0  work/scene.blend
#   --range 0:239  (240 frames)
#   --samples 16   (lowered from the demo default of 24; argparse default 0 means "leave scene value")
#   --pct 50       (960×540; lowered from 1920×1080 so a full 240-frame CPU film can finish on this box)
#   motion blur left ON (official demo default; --nomb not set)
#   output: demos/04-3d-render/out/frames-cpu-240/ plus encode to out/video_cpu_240.mp4 if frames succeed
MG=/workspace/anim-kits/mg-styles-15
BL=/workspace/anim-kits/tools-bin/blender-5.1.0-linux-x64/blender
OUTDIR=$MG/demos/04-3d-render/out/frames-cpu-240
mkdir -p $OUTDIR $MG/demos/04-3d-render/work
# ensure scene.blend exists
if [ ! -f $MG/demos/04-3d-render/work/scene.blend ]; then
  echo "missing scene.blend, will need sim/scene rebuild" >> $LOG/mg-3d-cpu-240.log
fi
(
  export MG_DEVICE=NONE
  cd $MG/demos/04-3d-render
  "$BL" -b work/scene.blend -P blender/render.py -- --range 0:239 --pct 50 --samples 16 --out out/frames-cpu-240
  echo BLENDER_RC=$?
  # encode if frames present
  n=$(ls out/frames-cpu-240/*.png 2>/dev/null | wc -l)
  echo FRAME_COUNT=$n
  if [ "$n" -ge 240 ]; then
    ffmpeg -y -v error -framerate 24 -i out/frames-cpu-240/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart out/video_cpu_240.mp4
    echo ENCODE_RC=$?
  fi
) > $LOG/mg-3d-cpu-240.log 2>&1
echo "$(date) QUEUE_ALL_DONE" 
