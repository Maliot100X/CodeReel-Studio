cd /workspace/anim-kits/lemo-opuscar
LIB=$PWD; PY=$LIB/.venv/bin/python; export LIB
GF=https://github.com/google/fonts/raw/main/ofl
dl(){ [ -s "$2" ] || { mkdir -p "$(dirname "$2")"; curl -sfL -o "$2" "$1" || { echo "FAIL $1"; rm -f "$2"; }; }; }
# bauhaus-shapes
H=styles/bauhaus-shapes/demo; mkdir -p $H/fonts/src
dl "$GF/jost/Jost%5Bwght%5D.ttf" $H/fonts/Jost-VF.ttf
dl "$GF/notosanssc/NotoSansSC%5Bwght%5D.ttf" $H/fonts/src/NotoSansSC-VF.ttf
[ -f $H/fonts/NotoSansSC-VF-sub.woff2 ] || sh $H/subset.sh
# cel-anime-80s
H=styles/cel-anime-80s/demo; mkdir -p $H/fonts
for f in delagothicone/DelaGothicOne-Regular kanit/Kanit-BlackItalic kanit/Kanit-ExtraBoldItalic kanit/Kanit-SemiBoldItalic barlowsemicondensed/BarlowSemiCondensed-Medium barlowsemicondensed/BarlowSemiCondensed-SemiBold barlowsemicondensed/BarlowSemiCondensed-Bold; do dl "$GF/$f.ttf" "$H/fonts/${f#*/}.ttf"; done
# colored-pencil
H=styles/colored-pencil/demo; mkdir -p $H/fonts/src
dl https://raw.githubusercontent.com/lxgw/LxgwWenKai/v1.245.1/fonts/TTF/LXGWWenKai-Regular.ttf $H/fonts/src/LXGWWenKai-Regular.ttf
[ -f $H/fonts/LXGWWenKai-subset.ttf ] || $PY $H/tools/make_font.py 2>&1 | tail -2
# comic-history
H=styles/comic-history/demo; mkdir -p $H/fonts
for u in imfellenglish/IMFeENrm28P.ttf imfellenglish/IMFeENit28P.ttf imfellenglishsc/IMFeENsc28P.ttf lilitaone/LilitaOne-Regular.ttf zcoolkuaile/ZCOOLKuaiLe-Regular.ttf oldstandardtt/OldStandard-Regular.ttf oldstandardtt/OldStandard-Bold.ttf oldstandardtt/OldStandard-Italic.ttf; do dl "$GF/$u" "$H/fonts/$(basename $u)"; done
# data-physical
H=styles/data-physical/demo; node $H/tools/fonts.mjs $PWD/$H 2>&1 | tail -3
# desktop-flythrough
H=styles/desktop-flythrough/demo; mkdir -p $H/fonts
dl "$GF/instrumentsans/InstrumentSans%5Bwdth,wght%5D.ttf" $H/fonts/InstrumentSans.ttf
dl "$GF/ibmplexmono/IBMPlexMono-Medium.ttf" $H/fonts/IBMPlexMono-Medium.ttf
dl "$GF/ibmplexmono/IBMPlexMono-SemiBold.ttf" $H/fonts/IBMPlexMono-SemiBold.ttf
dl "$GF/notosanssc/NotoSansSC%5Bwght%5D.ttf" $H/tools/NotoSansSC-VF.ttf
$PY $H/tools/subset.py 2>&1 | tail -2
echo FONTS2_DONE
