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
_n = box(S.NAME_L)
UI = [('card 8.6', box(S.CARD_L), CARD_PEI, ANS0), ('counter', box(S.COUNTER), COUNT, TIEMA0), ('prediction', _n, NAME, STAND0)]
# writing on props: the phone's text and the two lenses, as the camera shows them at the end of each shot (the lowest line of each)
def on(name, pts):
    a, b = S.C[name]; out = []
    for c in (a, b): M = S.view(np.zeros((1024, 1536, 3), np.float32), *c)[1]; out += [S.pt(M, *p) for p in pts]
    return tuple(int(f(q[i] for q in out)) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1)))
def on_scr(y0, y1, x0=50, x1=950):           # rows of the shared 1000x1500 picture on his phone
    q = S.Q['phone']; h = 1000 * S.Q['phone_ratio']; o = (h - 1500) / 2; f = lambda x, y: (q[0][0] + (q[1][0] - q[0][0]) * x / 1000, q[0][1] + (q[3][1] - q[0][1]) * (y + o) / h); return [f(x0, y0), f(x1, y1)]
UI += [('voice msg', on('phone', on_scr(180, 1080)), PHONE0, FACE0), ('voice end', on('done', on_scr(180, 1080)), DONE0, MOM0), ('ticket', on('tick', on_scr(0, 1380)), TICK0, SIYU0), ('lenses', on('glas', S.Q['lensL'] + S.Q['lensR']), LIT, STAND0)]
bad = 0; M = 14      # margin in px: the pop overshoots a little
for n, b, a, z in UI:
    print(f'{n:10s} {a:6.2f}-{z:6.2f} ({z - a:.2f} s) box {b}')
    for c in json.load(open(sys.argv[1]))['cues']:
        if min(z, c['end']) + 1 / 24 <= max(a, c['start']): continue
        q = capbox(c); hit = b[0] - M < q[2] and q[0] < b[2] + M and b[1] - M < q[3] and q[1] < b[3] + M; bad += hit
        print('    ', 'OVERLAP' if hit else 'clear  ', c['zh'], f"{c['start']:.2f}-{c['end']:.2f}", tuple(int(v) for v in q))
print('overlaps:', bad); sys.exit(1 if bad else 0)
