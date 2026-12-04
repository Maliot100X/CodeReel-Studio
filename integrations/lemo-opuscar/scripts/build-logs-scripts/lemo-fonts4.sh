cd /workspace/anim-kits/lemo-opuscar
LIB=$PWD; PY=$LIB/.venv/bin/python; export LIB
GF=https://github.com/google/fonts/raw/main/ofl
dl(){ [ -s "$2" ] || { mkdir -p "$(dirname "$2")"; curl -sfL -o "$2" "$1" || { echo "FAIL $1"; rm -f "$2"; }; }; }
SC="$GF/notosanssc/NotoSansSC%5Bwght%5D.ttf"
H=$PWD/styles/pip-simulation/demo; mkdir -p $H/fonts/src
dl "$GF/inter/Inter%5Bopsz,wght%5D.ttf" $H/fonts/Inter-VF.ttf; dl "$SC" $H/fonts/src/NotoSansSC-VF.ttf; $PY $H/make_fonts.py 2>&1|tail -2
H=$PWD/styles/pop-art/demo; mkdir -p $H/fonts
dl "$GF/anton/Anton-Regular.ttf" $H/fonts/anton_Anton-Regular.ttf; dl "$GF/archivoblack/ArchivoBlack-Regular.ttf" $H/fonts/archivoblack_ArchivoBlack-Regular.ttf
$PY $H/tools/font_subset.py 2>&1|tail -3
H=$PWD/styles/security-xray/demo; mkdir -p $H/fonts/src
for w in Regular Medium; do dl "$GF/ibmplexmono/IBMPlexMono-$w.ttf" $H/fonts/IBMPlexMono-$w.ttf; done
dl "$SC" $H/fonts/src/NotoSansSC-VF.ttf; $PY $H/make_fonts.py 2>&1|tail -2
H=$PWD/styles/silhouette-rhythm/demo; mkdir -p $H/fonts/src
dl "$GF/anton/Anton-Regular.ttf" $H/fonts/src/Anton-Regular.ttf; dl "$GF/barlowcondensed/BarlowCondensed-Medium.ttf" $H/fonts/src/BarlowCondensed-Medium.ttf; dl "$SC" $H/fonts/src/NotoSansSC-VF.ttf; $PY $H/make_fonts.py 2>&1|tail -2
H=$PWD/styles/thermal-camera/demo; mkdir -p $H/fonts/src
for w in Regular Medium; do dl "$GF/ibmplexmono/IBMPlexMono-$w.ttf" $H/fonts/IBMPlexMono-$w.ttf; done
dl "$GF/inter/Inter%5Bopsz,wght%5D.ttf" $H/fonts/Inter.ttf; dl "$SC" $H/fonts/src/NotoSansSC-VF.ttf; $PY $H/make_fonts.py 2>&1|tail -2
# newsreel fonts only
H=$PWD/styles/newsreel/demo; mkdir -p $H/fonts
G=https://raw.githubusercontent.com/google/fonts/main/ofl
dl "$G/limelight/Limelight-Regular.ttf" $H/fonts/Limelight-Regular.ttf
dl "$G/oswald/Oswald%5Bwght%5D.ttf" "$H/fonts/Oswald[wght].ttf"
dl "$G/notosanssc/NotoSansSC%5Bwght%5D.ttf" $H/fonts/NotoSansSC-VF.ttf
dl "$G/notoserifsc/NotoSerifSC%5Bwght%5D.ttf" $H/fonts/NotoSerifSC-VF.ttf
echo FONTS4_DONE
