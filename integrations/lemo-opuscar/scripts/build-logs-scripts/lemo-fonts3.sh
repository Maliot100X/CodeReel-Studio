cd /workspace/anim-kits/lemo-opuscar
LIB=$PWD; PY=$LIB/.venv/bin/python; export LIB
GF=https://github.com/google/fonts/raw/main/ofl
dl(){ [ -s "$2" ] || { mkdir -p "$(dirname "$2")"; curl -sfL -o "$2" "$1" || { echo "FAIL $1"; rm -f "$2"; }; }; }
# gilded
H=$PWD/styles/gilded-illumination/demo; mkdir -p $H/fonts/src
dl "$GF/grenzegotisch/GrenzeGotisch%5Bwght%5D.ttf" $H/fonts/GrenzeGotisch.ttf
dl "$GF/uncialantiqua/UncialAntiqua-Regular.ttf" $H/fonts/UncialAntiqua-Regular.ttf
dl "$GF/imfellenglish/IMFeENrm28P.ttf" $H/fonts/IMFellEnglish.ttf
dl "$GF/imfellenglish/IMFeENit28P.ttf" $H/fonts/IMFellEnglish-Italic.ttf
dl "$GF/notoserifsc/NotoSerifSC%5Bwght%5D.ttf" $H/fonts/src/NotoSerifSC-VF.ttf
$PY $H/fonts/make_fonts.py 2>&1 | tail -2
# hd-2d
H=$PWD/styles/hd-2d/demo; mkdir -p $H/fonts
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
curl -sSf -A "$UA" 'https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&display=block' |
 awk '/\/\* latin \*\//{f=1} f&&/src:/{match($0,/https:[^)]*/); print substr($0,RSTART,RLENGTH); f=0}' |
 { i=0; while read -r u; do curl -sSfL -o "$H/fonts/h$i.woff2" "$u"; i=$((i+1)); done; }
ls $H/fonts
# instruction-manual
H=$PWD/styles/instruction-manual/demo
dl "$GF/inter/Inter%5Bopsz,wght%5D.ttf" $H/fonts/Inter-VF.ttf
sh $H/tools/fonts.sh 2>&1 | tail -3
# one-bit-dither
H=$PWD/styles/one-bit-dither/demo; mkdir -p $H/fonts/src
GF2=https://github.com/google/fonts/raw/main
g(){ dl "$2" "$H/fonts/src/$1"; }
g NotoSerifSC-VF.ttf "$GF2/ofl/notoserifsc/NotoSerifSC%5Bwght%5D.ttf"
g NotoSansSC-VF.ttf "$GF2/ofl/notosanssc/NotoSansSC%5Bwght%5D.ttf"
g Anton-Regular.ttf "$GF2/ofl/anton/Anton-Regular.ttf"
g ArchitectsDaughter-Regular.ttf "$GF2/ofl/architectsdaughter/ArchitectsDaughter-Regular.ttf"
g Newsreader-VF.ttf "$GF2/ofl/newsreader/Newsreader%5Bopsz,wght%5D.ttf"
g SpecialElite-Regular.ttf "$GF2/apache/specialelite/SpecialElite-Regular.ttf"
g LXGWWenKai-Regular.ttf https://github.com/lxgw/LxgwWenKai/releases/download/v1.522/LXGWWenKai-Regular.ttf
$PY $H/tools/subset.py 2>&1 | tail -3
echo FONTS3_DONE
