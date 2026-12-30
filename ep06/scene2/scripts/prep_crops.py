# Mouth patches, all eleven in ONE edit call (budget): square crops round each closed mouth line are laid out on a 4 x 3 sheet with one transparent ellipse each.
# prep_crops.py build  -> gen/crops/sheet_base.png + sheet_mask.png + prompt + jobs_mouths.json      prep_crops.py split -> gen/crops/<k>.png (then run prep_patches.py)
# CROPS[k] = (drawing, (x0, y0, size), (cx, cy, rx, ry, angle)); mouth lines measured with mouthzoom.py (source px).
import sys, json, math
import numpy as np, cv2
from PIL import Image
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene2/'; A = S + 'gen/'
LINE = {'siyu': (984, 383, 1021, 388), 'kneel': (922, 261, 941, 265), 'glare': (548, 608, 694, 599), 'nosight': (537, 301, 586, 297), 'three': (974, 367, 1099, 365),
        'teach': (535, 330, 602, 325), 'warden': (961, 235, 1031, 236), 'wrong2': (508, 260, 553, 257), 'thumb2': (447, 253, 513, 243), 'run2': (696, 321, 738, 318), 'offer2': (464, 292, 500, 287)}
WHO = {'siyu': "young woman, dry and flat, small mouth half open", 'kneel': "young woman, flat, very small mouth half open", 'glare': "young man, furious, shouting through bared upper teeth, mouth wide open",
       'nosight': "young man, alarmed, calling out, mouth open", 'three': "stubbled older man talking fast, mouth half open, ONE upper front tooth missing", 'teach': "stubbled older man explaining, mouth half open, ONE upper front tooth missing",
       'warden': "stubbled older man calling out, mouth open, ONE upper front tooth missing", 'wrong2': "young man, protesting, mouth open", 'thumb2': "young man, happy, mouth open in a big grin, corners still turned up",
       'run2': "young man, shouting, mouth wide open", 'offer2': "young man, polite, mouth slightly open"}
CROPS = {}
for k, (xa, ya, xb, yb) in LINE.items():
    w = math.hypot(xb - xa, yb - ya); rx = 0.62 * w + 6; ry = max(0.52 * rx, 11); 
    if k == 'offer2': rx = 23
    cx, cy = (xa + xb) / 2, (ya + yb) / 2 + 0.16 * ry; s = int(max(3.7 * rx, 130)); CROPS[k + '_open'] = (k, (int(cx - s / 2), int(cy - s / 2), s), (cx, cy, rx, ry, math.degrees(math.atan2(yb - ya, xb - xa))))
TL = 336; GAP = 5
def pos(i): return GAP + (i % 4) * (TL + GAP), GAP + (i // 4) * (TL + GAP)
if __name__ == '__main__':
    ks = list(CROPS)
    if sys.argv[1] == 'build':
        sh = Image.new('RGB', (1536, 1024), (128, 128, 128)); mk = np.full((1024, 1536), 255, np.uint8)
        for i, k in enumerate(ks):
            src, (x0, y0, s), (cx, cy, rx, ry, an) = CROPS[k]; X, Y = pos(i); f = TL / s
            c = Image.open(A + src + '.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)); c.resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}_base.png')
            sh.paste(c.resize((TL, TL), Image.LANCZOS), (X, Y))
            cv2.ellipse(mk, (round(X + (cx - x0) * f), round(Y + (cy - y0) * f)), (round(rx * f), round(ry * f)), an, 0, 360, 0, -1, cv2.LINE_AA)
        sh.save(A + 'crops/sheet_base.png'); Image.fromarray(np.dstack([np.zeros((1024, 1536, 3), np.uint8), mk]), 'RGBA').save(A + 'crops/sheet_mask.png')
        pv = np.array(sh); cs, _ = cv2.findContours((mk < 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(pv, cs, -1, (255, 0, 0), 1); Image.fromarray(pv).save(S + 'qc/crops.jpg')
        t = ("Attached is a grid of ELEVEN separate close-up crops of anime faces (4 columns, 3 rows; the last cell is empty grey). Edit ONLY the transparent ellipse in each crop. Everything outside the ellipses stays pixel-identical: same grid, "
             "same positions, same skin, stubble, line art and light. In EACH crop the closed mouth is replaced by ONE OPEN mouth of the same person, speaking: a dark opening with a hint of the upper teeth, thin clean dark outline, natural lower lip. The open mouth spans the FULL width of "
             "the old closed mouth line, both corners exactly where they were, not shifted; the whole mouth with its lower lip fits well inside the ellipse with skin below it; nothing of the old closed line remains; exactly one mouth per crop. Row by row, left to right: "
             + "; ".join(f"({i + 1}) {WHO[CROPS[k][0]]}" for i, k in enumerate(ks)) + ". No text.")
        open(S + 'prompts/mouths.txt', 'w').write(t)
        json.dump([{'out': A + 'crops/sheet_out.png', 'prompt': '@' + S + 'prompts/mouths.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [A + 'crops/sheet_base.png'], 'mask': A + 'crops/sheet_mask.png', 'fidelity': 'high'}],
                  open(S + 'scripts/jobs_mouths.json', 'w'), indent=1)
    else:
        o = Image.open(A + 'crops/sheet_out.png').convert('RGB')
        for i, k in enumerate(ks):
            X, Y = pos(i); o.crop((X, Y, X + TL, Y + TL)).resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}.png')
