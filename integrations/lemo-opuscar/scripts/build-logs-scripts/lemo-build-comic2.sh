export LIB=/workspace/anim-kits/lemo-opuscar WHISPER_COMPUTE_TYPE=float32
cd $LIB/styles/comic-history && date && sh demo/build.sh; echo COMIC_BUILD_RC=$?; date
