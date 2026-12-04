set -u
LOG=/workspace/anim-kits/logs
# visual-investigation official fetch lines
(
  cd /workspace/anim-kits/lemo-opuscar/styles/visual-investigation/demo
  FT="python3 -I tools/footage.py"
  [ -f raw/univ.mpeg ] || $FT fetch archive:1937-05-10_Special_Release_Zeppelin_Explodes/1937-05-10_Special_Release_Zeppelin_Explodes.mpeg --name univ
  [ -f raw/fbi01.pdf ] || $FT fetch "archive:HindenburgFBI/Hindenburg 01.pdf" --name fbi01
  [ -f raw/pasq.jpg ] || $FT fetch "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/18/Hindenburg_burning%2C_1937.jpg/3840px-Hindenburg_burning%2C_1937.jpg" --name pasq --page "https://commons.wikimedia.org/wiki/File:Hindenburg_burning,_1937.jpg" --license "Public domain (U.S. Navy photo)" --credit "Gus Pasquarella, U.S. Navy"
  [ -f raw/nh57973.png ] || $FT fetch "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0c/NH_57973_Airship_HINDENBURG_Disaster%2C_6_May_1937.png/3840px-NH_57973_Airship_HINDENBURG_Disaster%2C_6_May_1937.png" --name nh57973 --page "https://commons.wikimedia.org/wiki/File:NH_57973_Airship_HINDENBURG_Disaster,_6_May_1937.png" --license "Public domain (U.S. Navy, NHHC NH 57973)" --credit "U.S. Navy / NHHC"
  [ -f raw/nara518856.jpg ] || $FT fetch "https://upload.wikimedia.org/wikipedia/commons/0/05/German_airship_%22Hindenburg%22_at_Lakehurst%2C_New_Jersey._-_NARA_-_518856.jpg" --name nara518856 --page "https://commons.wikimedia.org/wiki/File:German_airship_%22Hindenburg%22_at_Lakehurst,_New_Jersey._-_NARA_-_518856.jpg" --license "Public domain (U.S. Navy / NARA 518856, U.S. federal government work)" --credit "U.S. Navy, Naval Air Station Lakehurst; National Archives (NAID 518856)"
  [ -f raw/usgs1947.pdf ] || $FT fetch "https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/NJ/24000/NJ_Lakehurst_254519_1947_24000_geo.pdf" --name usgs1947 --page "https://ngmdb.usgs.gov/topoview/" --license "Public domain (USGS, U.S. federal government work)" --credit "U.S. Geological Survey, Lakehurst NJ 1:24,000 quadrangle, 1947"
  echo VISUAL_DONE
) > $LOG/lemo-src-visual.log 2>&1
echo visual_rc=$?
# briefing-board (path is demo/kit)
(
  cd /workspace/anim-kits/lemo-opuscar/styles/briefing-board/demo
  python3 kit/tools/fetch_sources.py
  python3 kit/tools/fetch_fonts.py
  echo BRIEFING_DONE
) > $LOG/lemo-src-briefing.log 2>&1
echo briefing_rc=$?
# countdown remaining official grabs + onepager
(
  cd /workspace/anim-kits/lemo-opuscar/styles/countdown/demo
  [ -f raw/live4k.mp4 ]   || python3 tools/grab.py "KSC-20260401-VP-JCR01-0001-Artemis_II_Live_Launch_Coverage_4K-M19183" orig 20105 75 live4k --copy
  [ -f raw/fr1.mp4 ]      || python3 tools/grab.py "KSC-20260401-MH-GEB01-0002-Artemis_II_Launch_Firing_Room_1_LCC_Rover-M19183" large 330 45 fr1
  [ -f raw/uas.mp4 ]      || python3 tools/grab.py "KSC-20260401-MH-JMB01-0001-Artemis_II_Launch_UAS_4K-M19183" large 0 41.9 uas --copy
  [ -f raw/osb.mp4 ]      || python3 tools/grab.py "KSC-04012026-C4829" orig 28 34 osb
  [ -f raw/slscam.mp4 ]   || python3 tools/grab.py "KSC-20260401-MH-AJN01-0001-Artemis_II_Launch_ISO_SLS_Launch_Vehicle_Camera_Switched_Feed_720p" orig 0 75 slscam --copy
  [ -f raw/orioncam.mp4 ] || python3 tools/grab.py "art002m1200912222_Liftoff_1" large 0 53.8 orioncam --copy
  [ -f raw/banana.mp4 ]   || python3 tools/grab.py "KSC-20260401-MH-CSH01-0002-Artemis_II_Launch_Banana_Creek-M19183.mp4" large 0 42.7 banana --copy
  [ -f raw/onepager.jpg ] || python3 tools/footage.py fetch "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Artemis_II_One_pager_082725_508_%281974822455374%29.pdf/page1-3840px-Artemis_II_One_pager_082725_508_%281974822455374%29.pdf.jpg" \
    --name onepager --out raw --force --page "https://commons.wikimedia.org/wiki/File:Artemis_II_One_pager_082725_508_(1974822455374).pdf" \
    --license "Public domain (NASA)" --credit NASA --title "Artemis II one-pager (NASA fact sheet AIIFS-08.27.25), page 1"
  echo COUNTDOWN_DONE
) > $LOG/lemo-src-countdown-rest.log 2>&1
echo countdown_rc=$?
# pen-plotter font sources + DEM (official tools)
(
  cd /workspace/anim-kits/lemo-opuscar/styles/pen-plotter/demo
  HERE=$(pwd)
  mkdir -p "$HERE/data/fontsrc"
  SRC="$HERE/data/fontsrc"
  GF=https://github.com/google/fonts/raw/main/ofl
  RS=https://github.com/isdat-type/Relief-SingleLine/raw/main
  PY=${PY:-/workspace/anim-kits/lemo-opuscar/.venv/bin/python}
  [ -f "$SRC/NotoSansSC-VF.ttf" ]   || curl -sfL -o "$SRC/NotoSansSC-VF.ttf"   "$GF/notosanssc/NotoSansSC%5Bwght%5D.ttf"
  [ -f "$SRC/NotoSerifSC-VF.ttf" ]  || curl -sfL -o "$SRC/NotoSerifSC-VF.ttf"  "$GF/notoserifsc/NotoSerifSC%5Bwght%5D.ttf"
  [ -f "$SRC/OFL-NotoSansSC.txt" ]  || curl -sfL -o "$SRC/OFL-NotoSansSC.txt"  "$GF/notosanssc/OFL.txt"
  [ -f "$SRC/OFL-NotoSerifSC.txt" ] || curl -sfL -o "$SRC/OFL-NotoSerifSC.txt" "$GF/notoserifsc/OFL.txt"
  [ -f "$SRC/ReliefSingleLine.svg" ] || curl -sfL -o "$SRC/ReliefSingleLine.svg" "$RS/fonts/open_svg/ReliefSingleLineSVG-Regular.svg"
  [ -f "$SRC/OFL-ReliefSingleLine.txt" ] || curl -sfL -o "$SRC/OFL-ReliefSingleLine.txt" "$RS/OFL.txt"
  [ -f "$HERE/data/dem.npy" ] || { "$PY" -I "$HERE/tools/fetch_dem.py"; "$PY" -I "$HERE/tools/crop_dem.py"; }
  echo PEN_DONE
) > $LOG/lemo-src-pen.log 2>&1
echo pen_rc=$?
echo REST_DONE
