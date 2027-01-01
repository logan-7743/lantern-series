#!/bin/bash
# prev.sh NAME t1,t2,...   preview frames -> qc/NAME.jpg (contact sheet)
source "$(dirname "$0")/env.sh"; cd "$S"; mkdir -p $T/pv; rm -f $T/pv/$1_*; $PY scripts/render.py $T/pv/$1 --preview $2 $3 && $PY scripts/sheet.py qc/$1 3 4 $T/pv/$1_*.jpg
