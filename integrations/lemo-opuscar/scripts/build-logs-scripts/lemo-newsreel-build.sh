set -u
export LIB=/workspace/anim-kits/lemo-opuscar
cd "$LIB/styles/newsreel/demo"
date
sh build.sh
echo NEWSREEL_BUILD_RC=$?
date
