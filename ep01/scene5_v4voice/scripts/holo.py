# Lantern hologram of the locked triangle, drawn straight from the Blender mannequin (anatomically correct by construction).
# Logan = gold, A Biao = dim amber, the parts that teach the move highlighted: Logan's legs (the figure-four), Biao's trapped arm, Biao's head.
import numpy as np, cv2
from PIL import Image
PR = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/poseref/renders/'
POSE, CAM = 'triangle_locked', 'front_left_high'
COL = {('A', 'torso'): (0.16, 0.32, 0.78), ('A', 'head'): (0.62, 0.72, 0.96), ('A', 'arm_L'): (0.00, 0.80, 0.92), ('A', 'arm_R'): (0.04, 0.06, 0.42),
       ('A', 'leg_L'): (0.36, 0.56, 1.00), ('A', 'leg_R'): (0.36, 0.18, 0.72),
       ('B', 'torso'): (0.82, 0.12, 0.12), ('B', 'head'): (1.00, 0.68, 0.62), ('B', 'arm_L'): (1.00, 0.56, 0.00), ('B', 'arm_R'): (0.42, 0.00, 0.04),
       ('B', 'leg_L'): (1.00, 0.36, 0.50), ('B', 'leg_R'): (0.66, 0.04, 0.36)}
def load():
    m = np.array(Image.open(PR + f'{POSE}/{POSE}__{CAM}__mask.png').convert('RGB')).astype(np.float32) / 255
    line = 1 - np.array(Image.open(PR + f'{POSE}/{POSE}__{CAM}__line.png').convert('L')).astype(np.float32) / 255
    keys = list(COL); C = np.array([COL[k] for k in keys], np.float32)
    d = ((m[:, :, None, :] - C[None, None]) ** 2).sum(-1); lab = d.argmin(-1); fg = d.min(-1) < 0.02
    parts = {k: ((lab == i) & fg) for i, k in enumerate(keys)}
    return parts, line
if __name__ == '__main__':
    parts, line = load()
    def cen(p): ys, xs = np.nonzero(p); return int(xs.mean()), int(ys.mean())
    print('trapped arm', cen(parts[('B', 'arm_R')]), 'B head', cen(parts[('B', 'head')]), 'free arm', cen(parts[('B', 'arm_L')]))
    near = parts[('A', 'leg_R')] & (cv2.dilate(parts[('A', 'leg_L')].astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
    n, lab, st, cc = cv2.connectedComponentsWithStats(near.astype(np.uint8))
    print('legR-legL contacts', [(tuple(map(int, cc[i])), st[i, 4]) for i in range(1, n)])

GOLD = np.array([1.0, 0.8, 0.35], np.float32); AMB = np.array([0.95, 0.42, 0.22], np.float32); HOT = np.array([1.0, 0.25, 0.2], np.float32)
def over(img, col, a): a = np.clip(a, 0, 1)[..., None]; return img * (1 - a) + col * a
def holo_plate(parts, line, t=0.0):
    """1536x1024 hologram picture (no HUD text). t animates the shimmer."""
    H, W = line.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32) + np.array([0.02, 0.04, 0.08], np.float32)
    img += (0.06 * (1 - yy / H))[..., None] * np.array([0.2, 0.35, 0.6], np.float32)
    grid = ((xx % 64) < 1.5) | ((yy % 64) < 1.5); img = over(img, np.array([0.25, 0.45, 0.7], np.float32), grid * 0.12)
    A = sum(parts[k] for k in parts if k[0] == 'A').astype(np.float32); B = sum(parts[k] for k in parts if k[0] == 'B').astype(np.float32)
    legs = (parts[('A', 'leg_L')] | parts[('A', 'leg_R')]).astype(np.float32)
    trap = parts[('B', 'arm_R')].astype(np.float32); head = parts[('B', 'head')].astype(np.float32)
    lb = line * (cv2.dilate(B.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0); la = line * (cv2.dilate(A.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    arms = (parts[('A', 'arm_L')] | parts[('A', 'arm_R')]); la = la * np.where(cv2.dilate(arms.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0, 0.45, 1.0)
    img = over(img, AMB, B * 0.16); img = over(img, np.array([1.0, 0.62, 0.55], np.float32), head * (0.55 + 0.1 * np.sin(t * 7.0)))
    img = over(img, GOLD, A * 0.14)
    pulse = 0.5 + 0.5 * np.sin(t * 7.0)
    img = over(img, GOLD, legs * (0.32 + 0.12 * pulse))
    img = over(img, HOT, trap * (0.45 + 0.2 * pulse))
    img = over(img, AMB, cv2.GaussianBlur(lb, (0, 0), 3) * 0.5); img = over(img, np.array([1.0, 0.7, 0.5], np.float32), lb * 0.7)
    img = over(img, GOLD, cv2.GaussianBlur(la, (0, 0), 4) * 0.8); img = over(img, np.array([1.0, 0.95, 0.75], np.float32), la)
    scan = ((yy + t * 300) % 6 < 2) * 0.06; img = img * (1 - scan[..., None])
    return img
if __name__ == '__main__':
    p = holo_plate(parts, line, 0.3)
    for (x, y), c in (((787, 462), (0, 0, 1)), ((631, 267), (0, 1, 0)), ((500, 318), (1, 0, 1)), ((882, 273), (1, 1, 0))):
        cv2.circle(p, (x, y), 12, c, 3)
    cv2.imwrite('/private/tmp/claude-501/s/204119412458/scratchpad/s5holo.jpg', (np.clip(p, 0, 1)[..., ::-1] * 255).astype(np.uint8))
