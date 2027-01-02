# Does any teaching card or lantern-view text share screen space with a caption that is up at the same time?   usage: card_overlap.py SUBS.json
# Uses the real layers: the ui9 cards as shots.py places them, and the caption drawn with the fonts and rows of captions.py. Exit 1 on an overlap.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import render as S      # render.py loads shots.py
from times import *  # noqa
HEI = '/System/Library/Fonts/STHeiti Medium.ttc'; SONG = '/System/Library/Fonts/Supplemental/Songti.ttc'
fz = ImageFont.truetype(HEI, 58); fp = ImageFont.truetype(SONG, 30, index=1); fe = ImageFont.truetype(SONG, 32, index=1); fs = ImageFont.truetype(HEI, 26)
D = ImageDraw.Draw(Image.new('RGB', (8, 8)))
def capbox(c):
    b = []
    tag = c['s'] + ('  ·  English audio' if c.get('en_audio') else '')
    for txt, f, y, sw in ((tag, fs, 1080 - 238, 3), (''.join(k['t'] for k in c['tokens']), fz, 1080 - 200, 4), (c['py'], fp, 1080 - 128, 4), (c['en'], fe, 1080 - 84, 4)):
        x = (1920 - D.textlength(txt, font=f)) / 2; b.append(D.textbbox((x, y), txt, font=f, stroke_width=sw))
    return min(q[0] for q in b), min(q[1] for q in b), max(q[2] for q in b), max(q[3] for q in b)
def box(lay):
    ys, xs = np.where(lay[..., 3] > 0.02); return int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
def scaled(b, k, dx, dy): return tuple(int(round(v)) for v in (b[0] * k + dx, b[1] * k + dy, b[2] * k + dx, b[3] * k + dy))
UI = [('card 1.5', box(S.CARD_5), CARD5, POLI0), ('card 1.8', scaled(box(S.CARD_8), S.K8, 990, 16), CARD8, HORR0), ('card 1.10', box(S.CARD_10), CARD10, SACK0), ('card 1.13', box(S.CARD_13), CARD13, MUTT0),
      ('hud 1.3', box(S.HUD3), HUD0, TRIO0), ('status', box(S.STAT), WIDE0, TRIO0), ('title', box(S.TITLE), TITLE0, T_END)]
bad = 0; M = 14      # margin in px: the pop overshoots a little
for n, b, a, z in UI:
    print(f'{n:10s} {a:6.2f}-{z:6.2f} ({z - a:.2f} s) box {b}')
    for c in json.load(open(sys.argv[1]))['cues']:
        if min(z, c['end']) + 1 / 24 <= max(a, c['start']): continue
        if c.get('big'): continue      # the giant opening caption: no card is up then
        q = capbox(c); hit = b[0] - M < q[2] and q[0] < b[2] + M and b[1] - M < q[3] and q[1] < b[3] + M; bad += hit
        print('    ', 'OVERLAP' if hit else 'clear  ', c['zh'], f"{c['start']:.2f}-{c['end']:.2f}", tuple(int(v) for v in q))
print('overlaps:', bad); sys.exit(1 if bad else 0)
