# The one board attached to every candidate (keeps a call at about US$0.075): Logan left, Tie Lan right, the yard below.   usage: refsheet.py   (writes cand/refs/board_day.png, board_night.png)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import REF, CAND
from PIL import Image
o = lambda f: Image.open(REF + f + '.png').convert('RGB')
def fit(im, w, h): k = min(w / im.width, h / im.height); return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
L = [('logan_fight', (60, 10, 440, 1010)), ('logan_fight', (985, 15, 1430, 620))]; T = [('tielan_kit', (1000, 80, 1430, 640)), ('tielan_kit', (80, 30, 400, 970))]
for s in ('day', 'night'):
    b = Image.new('RGB', (1536, 1024), (190, 190, 193)); x = 10
    for n, q in L: c = fit(o(n).crop(q), 400, 640); b.paste(c, (x, 8)); x += c.width + 14
    x = 1526
    for n, q in T[::-1]: c = fit(o(n).crop(q), 400, 575 if n == 'tielan_kit' and q[0] == 80 else 480); x -= c.width; b.paste(c, (x, 8 + (640 - c.height if q[0] == 80 else 0))); x -= 14      # she is drawn at her true size beside him: 160 cm against 178
    b.paste(fit(o('set_yard_' + s), 560, 370), (488, 652)); b.save(CAND + f'refs/board_{s}.png')
