# Mouth patches, all eight in ONE edit call (budget): square crops round each closed mouth line are laid out on a 4 x 3 sheet with one transparent ellipse each.
# prep_crops.py build  -> gen/crops/sheet_base.png + sheet_mask.png + prompt + jobs_mouths.json      prep_crops.py split -> gen/crops/<k>.png (then run prep_patches.py)
# CROPS[k] = (drawing, (x0, y0, size), (cx, cy, rx, ry, angle)); mouth lines measured with mouthzoom.py (source px).
import sys, os, json, math
import numpy as np, cv2
from PIL import Image
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene6/'; A = S + 'gen/'
# closed mouth lines measured with zoom.py on the drawings the renderer uses (layers/key_*.png)
LINE = {'si_rope': (742, 422, 801, 425.5), 'bai_face': (759, 547, 889, 536), 'si_name': (669, 631, 811, 662), 'ly15': (657, 603, 784, 665), 'lg16': (525, 591, 703, 553), 'hard': (869, 405, 943, 405), 'ly_away': (1094, 359, 1149, 370), 'fold': (767, 187, 820, 188.5)}
KOB = (1082, 146, 1134, 151)
WHO = {'si_rope': "young woman, SCREAMING an order, mouth wide open", 'bai_face': "old man, one short calm word, mouth a little open, beard untouched", 'si_name': "young woman, crying out in terror, mouth wide open", 'ly15': "young man, tired and quiet, small mouth a little open",
       'lg16': "young man, tired crooked half smile, mouth half open", 'hard': "young man, now SHOUTING for joy, a big open shout instead of the clenched teeth", 'ly_away': "young man, uneasy, small mouth half open", 'wrist': "young man, asking a polite question, small mouth half open", 'fold': "young man, gentle, small smile, mouth a little open",
       'kob': "this one is the other way round: the open laughing mouth becomes a CLOSED-TEETH grin of the same width, a slim row of teeth, clean skin where the lower part of the open mouth was"}
def srcp(k): p = A + f'layers/key_{k}.png'; return p if os.path.exists(p) else A + k + '.png'
if '--wrist' in sys.argv: LINE = {'wrist': (784, 352.5, 852, 354)}
CROPS = {}
for k, (xa, ya, xb, yb) in LINE.items():
    w = math.hypot(xb - xa, yb - ya); rx = 0.62 * w + 6; ry = max(0.52 * rx, 11); 
    cx, cy = (xa + xb) / 2, (ya + yb) / 2 + 0.16 * ry; s = int(max(3.7 * rx, 130)); CROPS[k + '_open'] = (k, (int(cx - s / 2), int(cy - s / 2), s), (cx, cy, rx, ry, math.degrees(math.atan2(yb - ya, xb - xa))))
_x, _y = (KOB[0] + KOB[2]) / 2, 156
if '--wrist' not in sys.argv: CROPS['kob_shut'] = ('kob', (int(_x - 65), int(_y - 65), 130), (_x, _y, 32, 15, 4))
TL = 336; GAP = 5
def pos(i): return GAP + (i % 4) * (TL + GAP), GAP + (i // 4) * (TL + GAP)
if __name__ == '__main__':
    ks = list(CROPS)
    if sys.argv[1] == 'build':
        sh = Image.new('RGB', (1536, 1024), (128, 128, 128)); mk = np.full((1024, 1536), 255, np.uint8)
        for i, k in enumerate(ks):
            src, (x0, y0, s), (cx, cy, rx, ry, an) = CROPS[k]; X, Y = pos(i); f = TL / s
            c = Image.open(srcp(src)).convert('RGB').crop((x0, y0, x0 + s, y0 + s)); c.resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}_base.png')
            sh.paste(c.resize((TL, TL), Image.LANCZOS), (X, Y))
            cv2.ellipse(mk, (round(X + (cx - x0) * f), round(Y + (cy - y0) * f)), (round(rx * f), round(ry * f)), an, 0, 360, 0, -1, cv2.LINE_AA)
        sh.save(A + 'crops/sheet_base.png'); Image.fromarray(np.dstack([np.zeros((1024, 1536, 3), np.uint8), mk]), 'RGBA').save(A + 'crops/sheet_mask.png')
        pv = np.array(sh); cs, _ = cv2.findContours((mk < 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(pv, cs, -1, (255, 0, 0), 1); Image.fromarray(pv).save(S + 'qc/crops.jpg')
        t = ("Attached is " + ('one close-up crop of an anime face at the top left of an empty grey sheet' if '--wrist' in sys.argv else 'a grid of NINE separate close-up crops of anime faces (4 columns, 3 rows; the last places are empty grey)') + ". Edit ONLY the transparent ellipse in each crop. Everything outside the ellipses stays pixel-identical: same grid, "
             "same positions, same skin, stubble, line art and light. In EACH crop, unless the list says otherwise, the closed mouth is replaced by ONE OPEN mouth of the same person, speaking: a dark opening with a hint of the upper teeth, thin clean dark outline, natural lower lip. The open mouth spans the FULL width of "
             "the old closed mouth line, both corners exactly where they were, not shifted; the whole mouth with its lower lip fits well inside the ellipse with skin below it; nothing of the old closed line remains; exactly one mouth per crop. Row by row, left to right: "
             + "; ".join(f"({i + 1}) {WHO[CROPS[k][0]]}" for i, k in enumerate(ks)) + ". No text.")
        open(S + 'prompts/mouths.txt', 'w').write(t)
        json.dump([{'out': A + 'crops/sheet_out' + ('_w' if '--wrist' in sys.argv else '') + '.png', 'prompt': '@' + S + 'prompts/mouths.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [A + 'crops/sheet_base.png'], 'mask': A + 'crops/sheet_mask.png', 'fidelity': 'high'}],
                  open(S + 'scripts/jobs_mouths.json', 'w'), indent=1)
    else:
        o = Image.open(A + 'crops/sheet_out' + ('_w' if '--wrist' in sys.argv else '') + '.png').convert('RGB')
        for i, k in enumerate(ks):
            X, Y = pos(i); o.crop((X, Y, X + TL, Y + TL)).resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}.png')
