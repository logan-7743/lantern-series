# One attached board per pairing keeps a candidate at about US$0.075: the two men on top, the roof at night below.   usage: refsheet.py   (writes cand/refs/)
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import REF, CAND
from PIL import Image
o = lambda f: Image.open(REF + f + '.png').convert('RGB')
def fit(im, w, h):
    k = min(w / im.width, h / im.height); return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
ST = [('stoneface', (555, 30, 880, 1010)), ('stoneface', (1000, 160, 1450, 760))]
B = {'luye': [('luye', (90, 15, 480, 1010)), ('luye', (960, 15, 1440, 620))],
     'logan': [('logan_roof', (35, 10, 430, 1000)), ('logan_roof', (600, 25, 850, 215)), ('logan_roof', (985, 15, 1430, 620))],
     'bai': [('baishifu', (75, 0, 400, 1020)), ('baishifu', (930, 10, 1450, 700))]}
for k, a in B.items():
    s = Image.new('RGB', (1536, 1024), (190, 190, 193)); x = 6
    for n, b in a: c = fit(o(n).crop(b), 300, 620); s.paste(c, (x, 8)); x += c.width + 12
    x = 1536 - 6
    for n, b in ST[::-1]: c = fit(o(n).crop(b), 300, 620); x -= c.width; s.paste(c, (x, 8)); x -= 12
    g = fit(o('set_roof_night').crop((0, 230, 1536, 1024)), 760, 390); s.paste(g, (388, 634)); s.save(CAND + f'refs/{k}.png')
