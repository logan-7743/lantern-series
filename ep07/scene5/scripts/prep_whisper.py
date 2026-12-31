# Row 12 two-shot (whisper3.png, drawn OPEN): one edit call gives a HALF-open and a CLOSED mouth.   build -> gen/crops/wh_*.png + jobs8.json     split -> crops for prep_patches.py whisper_open whisper_half_open
import sys, json, numpy as np, cv2
from PIL import Image
from prep_crops import CROPS, A, S
KS = ['whisper_half_open', 'whisper_open']; TL = 760; P = [(4, 132), (772, 132)]
if sys.argv[1] == 'build':
    sh = Image.new('RGB', (1536, 1024), (128, 128, 128)); mk = np.full((1024, 1536), 255, np.uint8)
    for k, (X, Y) in zip(KS, P):
        _, (x0, y0, s), (cx, cy, rx, ry, an) = CROPS[k]; f = TL / s
        c = Image.open(A + 'whisper3.png').convert('RGB').crop((x0, y0, x0 + s, y0 + s)); c.resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}_base.png'); sh.paste(c.resize((TL, TL), Image.LANCZOS), (X, Y))
        cv2.ellipse(mk, (round(X + (cx - x0) * f), round(Y + (cy - y0) * f)), (round(rx * f), round(ry * f)), an, 0, 360, 0, -1, cv2.LINE_AA)
    sh.save(A + 'crops/wh_base.png'); Image.fromarray(np.dstack([np.zeros((1024, 1536, 3), np.uint8), mk]), 'RGBA').save(A + 'crops/wh_mask.png')
    pv = np.array(sh); cs, _ = cv2.findContours((mk < 128).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(pv, cs, -1, (255, 0, 0), 2); Image.fromarray(pv).save(S + 'qc/crops.jpg')
    open(S + 'prompts/whisper_mouths.txt', 'w').write("Two copies, side by side, of the same close-up crop of an anime man's open mouth, on a grey sheet. Edit ONLY the transparent ellipse in each copy; everything outside stays pixel-identical: same position, skin, shadow edge, line art, light. "
        "LEFT copy: the mouth is only slightly open, in the middle of a quiet word: a narrow dark opening about one third as high as now, a hint of upper teeth, both corners in the same places, tense lips. "
        "RIGHT copy: the mouth is CLOSED, lips pressed together in fear: one thin dark line slanting between the same two corners, slightly turned down, a small shadow under the lower lip, relaxed width, NOT puckered. Exactly one mouth per copy, nothing left of the old open mouth. No text.")
    json.dump([{'out': A + 'crops/wh_out.png', 'prompt': '@' + S + 'prompts/whisper_mouths.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [A + 'crops/wh_base.png'], 'mask': A + 'crops/wh_mask.png', 'fidelity': 'high'}], open(S + 'scripts/jobs8.json', 'w'), indent=1)
else:
    o = Image.open(A + 'crops/wh_out.png').convert('RGB')
    for k, (X, Y) in zip(KS, P): o.crop((X, Y, X + TL, Y + TL)).resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}.png')
