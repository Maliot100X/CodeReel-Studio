cd /workspace/anim-kits/lemo-opuscar; PY=$PWD/.venv/bin/python
for s in $(ls styles | rg -v "README|_template"); do
  D=$PWD/styles/$s/demo; [ -d $D ] || continue; ran=""
  if [ -f $D/tools/fonts.sh ]; then ran=fonts.sh; (cd $PWD && sh $D/tools/fonts.sh "$D" "$PY") >/tmp/f_$s.log 2>&1
  elif [ -f $D/tools/fetch_fonts.sh ]; then ran=fetch_fonts.sh; sh $D/tools/fetch_fonts.sh "$D" "$PY" >/tmp/f_$s.log 2>&1
  elif [ -f $D/tools/fonts.py ]; then ran=fonts.py; (cd $D && $PY -I tools/fonts.py "$D") >/tmp/f_$s.log 2>&1
  elif [ -f $D/tools/fetch_fonts.py ]; then ran=fetch_fonts.py; (cd $D && $PY -I tools/fetch_fonts.py) >/tmp/f_$s.log 2>&1
  elif [ -f $D/kit/tools/fetch_fonts.py ]; then ran=kit_fetch; (cd $D && $PY kit/tools/fetch_fonts.py) >/tmp/f_$s.log 2>&1
  elif [ -f $D/fetch_fonts.mjs ]; then ran=fetch_fonts.mjs; (cd $D && mkdir -p fonts && node fetch_fonts.mjs) >/tmp/f_$s.log 2>&1
  elif [ -f $D/make_fonts.py ]; then ran=make_fonts.py; (cd $D && $PY make_fonts.py) >/tmp/f_$s.log 2>&1
  elif [ -f $D/tools/subset.py ]; then ran=subset.py; (cd $D && $PY -I tools/subset.py) >/tmp/f_$s.log 2>&1
  fi
  if [ -z "$ran" ]; then echo "NOSCRIPT $s"; else rc=$?; echo "ran $s $ran rc=$rc :: $(tail -1 /tmp/f_$s.log | cut -c1-150)"; fi
done
echo ALLDONE
