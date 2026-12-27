# Person masks (Depth Anything V2 small, local HF cache, Otsu on depth) for the action keys.  For each pose key 2+ (an edit OF key 1), render.py
# keeps key 1's ORIGINAL background everywhere except inside union(person(key1), person(key2)) (dilated 9 px), so the background never redraws
# between snaps.  Writes gen/fg/<key>.png (0/255).  usage: prep_fg.py [keys...]
import os, sys, numpy as np, cv2
from PIL import Image
os.environ.setdefault('HF_HUB_OFFLINE', '1')
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene5/gen/'
from transformers import pipeline
P = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf')
KEYS = sys.argv[1:] or ['kick_impact', 'kick_chamber', 'kick_buckle', 'philly_roll', 'hook_pivot', 'hook_impact', 'logan_talk', 'jab_impact',
                        'dance1', 'dance2', 'double_leg', 'level_change', 'lift', 'fly_step', 'knee_rise', 'tri_locked', 'tri_tap2', 'biao_cage', 'fly_freeze']
for k in KEYS:
    p = G + k + '.png' if os.path.exists(G + k + '.png') else '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene1/gen/' + k + '.png'
    if not os.path.exists(p): print('missing', k); continue
    a = np.array(Image.open(p).convert('RGB'))
    d = np.array(P(Image.fromarray(a))['depth'].resize((a.shape[1], a.shape[0]))).astype(np.uint8)
    t, m = cv2.threshold(d, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # drop the floor: per row, the floor depth is read off the frame edges (no fighters there); a person stands clearly in front of it
    edge = np.concatenate([d[:, :160], d[:, -160:]], 1).astype(np.float32)
    ref = cv2.GaussianBlur(np.percentile(edge, 70, axis=1).reshape(-1, 1), (1, 31), 0).ravel()
    m[(d.astype(np.float32) < ref[:, None] + 14)] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    # keep the largest connected blobs (the fighters), drop floor / fence specks
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if st[i, 4] > 0.02 * m.size: keep[lab == i] = 255
    cv2.imwrite(G + f'fg/{k}.png', keep); cv2.imwrite(G + f'fg/{k}_depth.png', d)
    print('fg', k, round(keep.mean() / 255, 3))
