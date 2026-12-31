#!/bin/bash
# one still per row that changes in the milder version -> qc/bili/   (blood off, 鹰哥, rows 17 and 19 with their own captions)
source "$(dirname "$0")/env.sh"; cd $S/scripts; mkdir -p ../qc/bili $T/capb; find ../qc/bili -name '*.jpg' -delete
$PY subs.py $T/bili.subs.json --bili > /dev/null
$PY - <<'P'
import os, re
T = os.environ['T'] if 'T' in os.environ else '/private/tmp/claude-501/s/727487045136/scratchpad/e7s6'
s = open('captions.py').read(); s = s[:s.index("cmd = [")].replace("e7s6/caps/", "e7s6/capb/")
import sys; sys.argv = ['x', T + '/bili.subs.json', 'a', 'b', 'c']; exec(s)
P
$PY render.py ../qc/bili/r --preview 1.0,4.4,7.05,10.2,14.6,25.5,38.4,43.0,45.8,52.0,55.2,59.8,61.7 --bili
$PY - <<'P'
import glob, json
from PIL import Image
T = '/private/tmp/claude-501/s/727487045136/scratchpad/e7s6/'; C = json.load(open(T + 'bili.subs.json'))['cues']
for p in sorted(glob.glob('../qc/bili/r_*.jpg')):
    t = float(p[:-4].split('_')[-1]); im = Image.open(p).convert('RGBA')
    for c in C:
        if c['start'] <= t <= c['end']: im.alpha_composite(Image.open(f"{T}capb/cue{c['i']:02d}.png"))
    im.convert('RGB').save(p, quality=90)
P
$PY sheet.py ../qc/bili/sheet 4 4 ../qc/bili/r_*.jpg
