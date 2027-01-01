#!/bin/bash
# preview frames -> contact sheets.  usage: pv.sh name t1,t2,... [--bili]
source "$(dirname "$0")/env.sh"; mkdir -p $T/pv_$1; find $T/pv_$1 -name '*.jpg' -delete
$PY $S/scripts/render.py $T/pv_$1/p --preview $2 $3 && $PY $S/scripts/sheet.py $T/pv_$1/sheet 3 4 $T/pv_$1/p_*.jpg; ls $T/pv_$1/sheet*
