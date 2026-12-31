# Mouth patches, all eight in ONE edit call (budget): square crops round each closed mouth line are laid out on a 4 x 3 sheet with one transparent ellipse each.
# prep_crops.py build  -> gen/crops/sheet_base.png + sheet_mask.png + prompt + jobs_mouths.json      prep_crops.py split -> gen/crops/<k>.png (then run prep_patches.py)
# CROPS[k] = (drawing, (x0, y0, size), (cx, cy, rx, ry, angle)); mouth lines measured with mouthzoom.py (source px).
import sys, os, json, math
import numpy as np, cv2
from PIL import Image
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene4/'; A = S + 'gen/'
LINE = {'si_canvas': (659, 386, 704, 385), 'thumb': (1019, 317, 1108, 332), 'ly_glove': (728, 566, 866, 565), 'si_shout': (540, 504, 617, 485), 'bai': (997, 434, 1098, 412), 'towel': (431, 413, 466, 408), 'towel_bai': (1068, 350, 1138, 356), 'knee_face': (634, 430, 702, 413)}
SRC = {'towel_bai': 'towel', 'bai': 'bai_w', 'si_shout': 'si_shout_m'}          # the clean drawing each crop is cut from
WHO = {'si_canvas': "young woman shouting an order, small mouth wide open", 'thumb': "blond young man, happy, corners turned up, mouth open mid-word", 'ly_glove': "young man with a small cocky grin, speaking low, mouth half open", 'si_shout': "young woman screaming in alarm, mouth wide open",
       'bai': "old man, calm, speaking, mouth half open; the grey goatee stays", 'towel': "young woman, frightened, very small mouth slightly open", 'towel_bai': "old man, one quiet word, mouth slightly open; the grey goatee stays", 'knee_face': "blond young man in pain, forcing out one word, mouth half open"}
def srcp(k): p = A + f'layers/key_{k}.png'; return p if os.path.exists(p) else A + k + '.png'
CROPS = {}
for k, (xa, ya, xb, yb) in LINE.items():
    w = math.hypot(xb - xa, yb - ya); rx = 0.62 * w + 6; ry = max(0.52 * rx, 11); 
    cx, cy = (xa + xb) / 2, (ya + yb) / 2 + 0.16 * ry; s = int(max(3.7 * rx, 130)); CROPS[k + '_open'] = (SRC.get(k, k), (int(cx - s / 2), int(cy - s / 2), s), (cx, cy, rx, ry, math.degrees(math.atan2(yb - ya, xb - xa))))
CROPS['towel_eyes'] = ('towel', (1004, 162, 186), (1102, 256, 78, 27, 2))      # his eyes, for row 19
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
        t = ("Attached is a grid of NINE separate close-up crops of anime faces (4 columns, 3 rows; the last three places are empty grey). Edit ONLY the transparent ellipse in each crop. Everything outside the ellipses stays pixel-identical: same grid, "
             "same positions, same skin, stubble, line art and light. In crops 1 to 8 the closed mouth is replaced by ONE OPEN mouth of the same person, speaking: a dark opening with a hint of the upper teeth, thin clean dark outline, natural lower lip. The open mouth spans the FULL width of "
             "the old closed mouth line, both corners exactly where they were, not shifted; the whole mouth with its lower lip fits well inside the ellipse with skin below it; nothing of the old closed line remains; exactly one mouth per crop. Crop 9 has no mouth: it is an old man's eyes under thick black brows; keep eyelids, brows and size, but both dark irises have moved: now he looks to the VIEWER'S RIGHT, both irises at the right end of the eye slits, white on the left. Row by row, left to right: "
             + "; ".join(f"({i + 1}) {WHO[k[:-5]]}" for i, k in enumerate(ks[:-1])) + ". No text.")
        open(S + 'prompts/mouths.txt', 'w').write(t)
        json.dump([{'out': A + 'crops/sheet_out.png', 'prompt': '@' + S + 'prompts/mouths.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [A + 'crops/sheet_base.png'], 'mask': A + 'crops/sheet_mask.png', 'fidelity': 'high'}],
                  open(S + 'scripts/jobs_mouths.json', 'w'), indent=1)
    else:
        o = Image.open(A + 'crops/sheet_out.png').convert('RGB')
        for i, k in enumerate(ks):
            X, Y = pos(i); o.crop((X, Y, X + TL, Y + TL)).resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}.png')
