# No card, HUD box, comment or English strip may touch a visible caption: every overlay layer drawn during every frame of every cue is compared with the caption's text box.   usage: overlap_check.py
import sys, json; sys.argv = sys.argv[:1]
import numpy as np, render as R
from times import *
from PIL import ImageFont, ImageDraw, Image
HEI = '/System/Library/Fonts/STHeiti Medium.ttc'; SONG = '/System/Library/Fonts/Supplemental/Songti.ttc'; F = ImageFont.truetype; d = ImageDraw.Draw(Image.new('L', (8, 8)))
rec = []; old = R.comp; memo = {}
def box(l):
    if id(l) not in memo: ys, xs = np.where(l[..., 3] > .08); memo[id(l)] = (l, (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else (0, 0, 0, 0))
    return memo[id(l)][1]
def comp(img, l, *a, **k): rec.append(box(l)); return old(img, l, *a, **k)
R.comp = comp; bad = 0; n = 0; near = 9999
for c in json.load(open(S3 + 'scene5.subs.json'))['cues']:
    w = max(d.textlength(c['zh'], font=F(HEI, 58)), d.textlength(c['py'], font=F(SONG, 30, index=1)), d.textlength(c['en'], font=F(SONG, 32, index=1))); cap = (960 - w / 2 - 6, 1080 - 238 - 4, 960 + w / 2 + 6, 1080 - 40)
    for i in range(int(np.ceil(c['start'] * 24)), int(c['end'] * 24) + 1):
        rec.clear(); R.frame(i / 24); n += 1
        for b in rec:
            if b[0] < cap[2] and b[2] > cap[0]: near = min(near, cap[1] - b[3])
            if b[0] < cap[2] and b[2] > cap[0] and b[1] < cap[3] and b[3] > cap[1]: bad += 1; print('OVERLAP', c['zh'], round(i / 24, 2), b, [round(v) for v in cap])
print('frames checked', n, 'overlaps', bad, 'smallest gap above a caption, px', near)
