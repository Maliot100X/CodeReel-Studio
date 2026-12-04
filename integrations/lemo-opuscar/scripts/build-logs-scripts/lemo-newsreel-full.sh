export LIB=/workspace/anim-kits/lemo-opuscar WHISPER_COMPUTE_TYPE=float32
cd $LIB/styles/newsreel/demo; date; sh build.sh; echo NEWSREEL_FULL_RC=$?; date
