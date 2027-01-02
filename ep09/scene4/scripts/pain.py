# The chosen hold (cand/single_leg_A.png) with pain in his face: one masked edit of a 180 px crop, pasted back inside the same mask with a hard edge.   usage: pain.py build JOBS.json | paste
# build -> gen/crops/pain_base.png, pain_mask.png      paste -> gen/single_pain.png (rows 8 on) and gen/single.png (row 6: only the red forehead)
import os, sys, json, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import E, G, S3
X, Y, N = 780, 200, 180; F = 1024 / N
POLY = [(858, 276), (862, 265), (900, 262), (912, 268), (915, 284), (908, 300), (901, 320), (893, 330), (885, 340), (872, 338), (858, 326), (853, 300)]
A = Image.open(E + 'cand/single_leg_A.png').convert('RGB')
def mask(): m = np.zeros((1024, 1024), np.uint8); cv2.fillPoly(m, [np.int32([((x - X) * F, (y - Y) * F) for x, y in POLY])], 255, cv2.LINE_AA); return m
def red(a):                                                                     # the mark of the jab, under the fringe
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); u = (xx - 897) * .94 + (yy - 268) * .34; v = -(xx - 897) * .34 + (yy - 268) * .94; m = np.clip(1.15 - np.sqrt((u / 15) ** 2 + (v / 8.5) ** 2), 0, 1)
    sk = ((a[..., 0] - a[..., 2] > .22) & (a[..., 0] > .55)).astype(np.float32); hair = ((a[..., 1] - a[..., 2] > .24)).astype(np.float32); m = (m * sk * (1 - hair) * .6)[..., None]; return a * (1 - m) + np.clip(a * np.float32([1.10, .62, .60]), 0, 1) * m
if __name__ == '__main__':
    if sys.argv[1] == 'build':
        A.crop((X, Y, X + N, Y + N)).resize((1024, 1024), Image.LANCZOS).save(G + 'crops/pain_base.png'); m = mask(); Image.fromarray(np.dstack([np.zeros((1024, 1024, 3), np.uint8), 255 - m]), 'RGBA').save(G + 'crops/pain_mask.png')
        t = ("Close-up of an anime man's face pressed against a black shirt. Edit ONLY the transparent area, his face; everything outside stays pixel-identical. Same man, same head angle, same skin tone, same clean line art and light. He is now in sharp PAIN, as from a cracked rib: the eyebrows are pulled hard together and their inner ends pushed UP, "
             "his eye is squeezed tightly shut with deep creases at the outer corner, the nose is wrinkled, deep folds run from the nose to the corner of the mouth, and the mouth is a wide GRIMACE with clenched white teeth showing, the corner pulled far back and down. Exactly one mouth, exactly where the mouth was. No glasses, no blood, no tears, no text.")
        open(S3 + 'prompts/pain.txt', 'w').write(t); json.dump([{'out': 'crops/pain_out.png', 'prompt': t, 'size': '1024x1024', 'quality': 'medium', 'refs': [G + 'crops/pain_base.png'], 'mask': G + 'crops/pain_mask.png', 'fidelity': 'high'}], open(sys.argv[2], 'w'))
    else:
        a = np.array(A).astype(np.float32) / 255; Image.fromarray((red(a) * 255 + .5).astype(np.uint8)).save(G + 'single.png')
        o = np.array(Image.open(G + 'crops/pain_out.png').convert('RGB').resize((N, N), Image.LANCZOS)).astype(np.float32) / 255; m = cv2.resize(cv2.dilate(mask(), np.ones((9, 9))), (N, N), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
        b = a[Y:Y + N, X:X + N]; ring = (cv2.dilate((m[..., 0] > .5).astype(np.uint8), np.ones((9, 9))) > 0) & (m[..., 0] < .1); o = np.clip(o * (b[ring].mean(0) / o[ring].mean(0)), 0, 1); a[Y:Y + N, X:X + N] = b * (1 - m) + o * m
        Image.fromarray((red(a) * 255 + .5).astype(np.uint8)).save(G + 'single_pain.png')
