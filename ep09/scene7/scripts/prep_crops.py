# Mouth patches, all in ONE edit call (budget): square crops round each closed mouth line are laid out on a 5 x 3 sheet with one transparent ellipse each.
# prep_crops.py build  -> gen/crops/sheet_base.png + sheet_mask.png + prompt + jobs_mouths.json      prep_crops.py split -> gen/crops/<k>.png (then run prep_patches.py)
# CROPS[k] = (drawing, (x0, y0, size), (cx, cy, rx, ry, angle)); mouth lines measured with mouthzoom.py (source px).
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, os, json, math
import numpy as np, cv2
from PIL import Image
S = _R + '/ep09/scene7/'; A = S + 'gen/'; Q = 'ep09/scene7/'      # Q: job files hold paths from the project root
# closed mouth lines measured with zoom.py on the drawings the renderer uses (layers/key_*.png)
LINE = {'tl_stand': (632, 235, 666, 240), 'log_shut': (641, 486, 744, 515), 'log_open': (982, 534, 1158, 517), 'siyu': (786, 380, 833, 375), 'tl_sky': (727, 463, 800, 463), 'log_back': (978, 237, 1040, 245), 'bai': (462, 287, 522, 294), 'tl_end': (745, 423, 816, 435), 'K1': (709, 195, 730, 195), 'K3': (699, 336, 717, 336)}
WHO = {'tl_stand': "calm young woman, speaking quietly, small mouth a little open", 'log_shut': "young man seen from the side, whispering to himself, mouth a little open", 'log_open': "young man, excited, speaking, mouth half open", 'siyu': "young woman, startled, calling out, mouth half open",
       'tl_sky': "calm young woman lying down, speaking quietly, small mouth a little open", 'log_back': "young man, embarrassed and smiling: the clenched teeth become an open speaking mouth, half open", 'bai': "old man, dry, speaking, mouth a little open, chin tuft untouched", 'tl_end': "calm young woman, speaking quietly, small mouth a little open",
       'K1': "calm young woman, small mouth a little open", 'K3': "calm young woman, small mouth a little open", 'inside': "young man in profile facing left, SHOUTING with his mouth wide open: the jaw drops, the profile line of the lips opens into a clear dark open mouth with upper teeth",
       'insTL': "NOT an open mouth: young woman, the same CLOSED mouth but perfectly straight and neutral, the smile at the corner is gone", 'tripTL': "NOT a mouth: young woman's eye and eyebrow in profile; the same eye opened a little wider in surprise, white showing above the iris, the eyebrow raised slightly",
       'tripMO': "young woman in profile facing right, startled, lips parted, a small gasp", 'smile': "NOT an open mouth: the same CLOSED mouth of the calm young woman, only the corner at the viewer's left lifted very slightly, the faintest beginning of a smile"}
def srcp(k): p = A + f'layers/key_{k}.png'; return p if os.path.exists(p) else A + k + '.png'
CROPS = {}
for k, (xa, ya, xb, yb) in LINE.items():
    w = math.hypot(xb - xa, yb - ya); rx = 0.62 * w + 6; ry = max(0.52 * rx, 11); 
    cx, cy = (xa + xb) / 2, (ya + yb) / 2 + 0.16 * ry; s = int(max(3.7 * rx, 130)); CROPS[k + '_open'] = (k, (int(cx - s / 2), int(cy - s / 2), s), (cx, cy, rx, ry, math.degrees(math.atan2(yb - ya, xb - xa))))
def special(k, src, cx, cy, rx, ry, an=0): s = int(max(3.7 * rx, 130)); CROPS[k + '_open'] = (src, (int(cx - s / 2), int(cy - s / 2), s), (cx, cy, rx, ry, an))
special('inside', 'inside', 806, 349, 17, 16); special('insTL', 'inside', 768, 266, 11, 8); special('tripTL', 'trip', 499, 226, 18, 15); special('tripMO', 'trip', 516, 263, 11, 11)
xs_ = CROPS['tl_end_open']; CROPS['smile_open'] = ('tl_end',) + xs_[1:]
x_ = CROPS['log_back_open']; CROPS['log_back_open'] = ('log_back', x_[1], (1009, 244, 42, 25, 7))
TL = 300; GAP = 6
def pos(i): return GAP + (i % 5) * (TL + GAP), GAP + (i // 5) * (TL + GAP)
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
        t = ("Attached is " + 'a grid of ' + str(len(ks)) + ' separate close-up crops of anime faces (5 columns, 3 rows; the last places are empty grey)' + ". Edit ONLY the transparent ellipse in each crop. Everything outside the ellipses stays pixel-identical: same grid, "
             "same positions, same skin, stubble, line art and light. In EACH crop, unless the list says otherwise, the closed mouth is replaced by ONE OPEN mouth of the same person, speaking: a dark opening with a hint of the upper teeth, thin clean dark outline, natural lower lip. The open mouth spans the FULL width of "
             "the old closed mouth line, both corners exactly where they were, not shifted; the whole mouth with its lower lip fits well inside the ellipse with skin below it; nothing of the old closed line remains; exactly one mouth per crop. Row by row, left to right: "
             + "; ".join(f"({i + 1}) {WHO[k[:-5]]}" for i, k in enumerate(ks)) + ". No text.")
        open(S + 'prompts/mouths.txt', 'w').write(t)
        json.dump([{'out': 'crops/sheet_out.png', 'prompt': '@' + Q + 'prompts/mouths.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [Q + 'gen/crops/sheet_base.png'], 'mask': Q + 'gen/crops/sheet_mask.png', 'fidelity': 'high'}], open(S + 'scripts/jobs_mouths.json', 'w'), indent=1)
    else:
        o = Image.open(A + 'crops/sheet_out' + '.png').convert('RGB')
        for i, k in enumerate(ks):
            X, Y = pos(i); o.crop((X, Y, X + TL, Y + TL)).resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}.png')
