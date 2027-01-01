#!/bin/bash
# one still per row that changes in the milder version -> qc/bili/   (only row 7: other words, same picture)
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
source "$(dirname "$0")/env.sh"; export T; cd $S/scripts; mkdir -p ../qc/bili $T/capb; find ../qc/bili -name '*.jpg' -delete
$PY subs.py $T/bili.subs.json --bili > /dev/null
$PY - <<'P'
import os, re
T = os.environ['T']
s = open('captions.py').read(); s = s[:s.index("cmd = [")].replace("e8s7/caps/", "e8s7/capb/")
import sys; sys.argv = ['x', T + '/bili.subs.json', 'a', 'b', 'c']; exec(s)
P
$PY render.py ../qc/bili/r --preview 18.0,19.8 --bili
$PY - <<'P'
import glob, json
from PIL import Image
T = __import__('os').path.join(__import__('os').environ.get('LANTERN_TMP') or __import__('tempfile').gettempdir() + '/lantern') + '/e8s7/'; C = json.load(open(T + 'bili.subs.json'))['cues']
for p in sorted(glob.glob('../qc/bili/r_*.jpg')):
    t = float(p[:-4].split('_')[-1]); im = Image.open(p).convert('RGBA')
    for c in C:
        if c['start'] <= t <= c['end']: im.alpha_composite(Image.open(f"{T}capb/cue{c['i']:02d}.png"))
    im.convert('RGB').save(p, quality=90)
P
$PY sheet.py ../qc/bili/sheet 2 1 ../qc/bili/r_*.jpg
