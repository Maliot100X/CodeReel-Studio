cd /workspace/anim-kits/lemo-opuscar
for s in $(ls styles | rg -v '^(README.md|_template)$'); do sh plugin/skills/lemo-opuscar/scripts/setup.sh demo $s >/dev/null 2>&1 && echo "demo ok $s" || echo "demo FAIL $s"; done
echo DEMOS_DONE
for s in $(ls styles | rg -v '^(README.md|_template)$'); do
  d=styles/$s/demo
  [ -d $d ] || { echo "nodemo $s"; continue; }
  for f in $d/tools/fetch_fonts.py $d/fetch_fonts.py $d/tools/fetch_fonts.sh $d/fonts/fetch.sh; do
    if [ -f $f ]; then (cd $d && case $f in *.py) .venv_py=1; /workspace/anim-kits/lemo-opuscar/.venv/bin/python ${f#$d/} ;; *) sh ${f#$d/} ;; esac) >/tmp/fontlog_$s.txt 2>&1 && echo "fonts ok $s ($f)" || echo "fonts FAIL $s ($f): $(tail -1 /tmp/fontlog_$s.txt)"; fi
  done
done
echo FONTS_DONE
