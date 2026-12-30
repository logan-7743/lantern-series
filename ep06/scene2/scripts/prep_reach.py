# Row 9, the hand shooting in: cuts the monkey's hand out of gen/reach.png as ONE rigid piece (moved by render.py, never bent) over gen/reach_plate.png (the same drawing without the hand).
# -> gen/layers/reach_bg.png, gen/layers/reach_hand.png (RGBA).  The plate is only used where the hand was, so face and glasses stay pixel-identical.
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene2/gen/'
a = np.array(Image.open(G + 'reach.png').convert('RGB')); p = np.array(Image.open(G + 'reach_plate.png').convert('RGB'))
z = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(z, [np.int32([(850, 120), (1060, 20), (1300, 0), (1536, 0), (1536, 150), (1330, 310), (1220, 410), (1060, 410), (900, 330)])], 1)
# hand matte: GrabCut from a hand-placed sure area
gc = np.where(z > 0, cv2.GC_PR_BGD, cv2.GC_BGD).astype(np.uint8)
pr = np.zeros_like(z); cv2.fillPoly(pr, [np.int32([(880, 190), (1030, 60), (1190, 40), (1330, 0), (1536, 0), (1536, 130), (1380, 270), (1260, 275), (1200, 380), (1085, 385), (1020, 355), (930, 300)])], 1); gc[pr > 0] = cv2.GC_PR_FGD
for pts in ([(900, 183), (985, 118), (1060, 92), (1150, 88)], [(948, 285), (1000, 205), (1060, 170), (1180, 140)], [(1040, 340), (1075, 240), (1130, 200), (1200, 170)], [(1110, 360), (1160, 290), (1230, 230)], [(1200, 180), (1300, 150), (1400, 100), (1530, 40)], [(1250, 220), (1380, 190), (1500, 80)]):
    cv2.polylines(gc, [np.int32(pts)], False, cv2.GC_FGD, 16)
cv2.grabCut(cv2.cvtColor(a, cv2.COLOR_RGB2BGR), gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
m = ((gc == 1) | (gc == 3)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + np.argmax(st[1:, 4])).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); al = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8)
za = cv2.GaussianBlur(cv2.erode(z, np.ones((9, 9), np.uint8), borderValue=1).astype(np.float32), (0, 0), 3)[..., None]
bg = a * (1 - za) + p * za
def degold(x):      # ONE gold barrel, on his RIGHT temple arm: take the gold off the other hinge
    q = np.zeros(z.shape, np.uint8); cv2.fillPoly(q, [np.int32([(962, 451), (983, 445), (984, 465), (964, 470)])], 1)
    h = cv2.cvtColor(x.clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV); hot = ((h[..., 0] >= 14) & (h[..., 0] <= 34) & (h[..., 1] > 120)).astype(np.uint8) & q
    k = cv2.GaussianBlur(hot.astype(np.float32), (0, 0), 0.6)[..., None]; return x * (1 - k) + x.mean(2, keepdims=True) * 0.5 * np.array([0.94, 0.98, 1.06]) * k
bg = degold(bg); Image.fromarray(bg.clip(0, 255).astype(np.uint8)).save(G + 'layers/reach_bg.png')
Image.fromarray(np.dstack([a, (al * 255).astype(np.uint8)])).save(G + 'layers/reach_hand.png'); print('hand px', int(m.sum()))
c = np.full(a.shape, (255, 0, 255), np.float32); c = c * (1 - al[..., None]) + a * al[..., None]
Image.fromarray(np.hstack([bg, c]).clip(0, 255).astype(np.uint8)).save('/private/tmp/claude-501/s/727487045136/scratchpad/e6s2/reach_chk.jpg')
