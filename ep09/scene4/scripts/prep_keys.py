# 铁兰's moves (scene 2's K set, grey neutral light) moved into this scene's late orange light: gen/layers/key_K*.png.   usage: prep_keys.py      The figure is not redrawn, only graded.
import os, sys, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import E, G
SH = E + 'scene2/gen/shared/'
def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
for k in ('K1_jab', 'K3_dip', 'K4_overhand'):
    a = rd(SH + k + '.png'); h, w = a.shape[:2]; u8 = (cv2.GaussianBlur(a, (0, 0), 1) * 255).astype(np.uint8)
    # wall: flood from the top corners over the smooth grey; the figure's dark outline and skin stop it
    edge = cv2.dilate(cv2.Canny(u8, 30, 70), np.ones((3, 3), np.uint8)); lum = u8.mean(2); sat = u8.max(2).astype(int) - u8.min(2)
    ok = ((lum > 52) & (lum < 130) & (sat < 22)).astype(np.uint8); ok[675:] = 0; ok = cv2.morphologyEx(ok, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(ok); wall = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 300]).astype(np.uint8)
    fig = 1 - wall; fig[675:] = 0; n, lab, st, _ = cv2.connectedComponentsWithStats(fig); wall = 1 - np.isin(lab, [i for i in range(1, n) if st[i, 4] > 5000]).astype(np.uint8); wall[675:] = 0
    m = cv2.GaussianBlur(wall.astype(np.float32), (0, 0), .8)[..., None]
    l = a.mean(2, keepdims=True); X = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]
    r = np.random.default_rng(3); tex = cv2.resize(cv2.GaussianBlur(r.normal(0, 1, (h // 6, w // 6)).astype(np.float32), (0, 0), 5), (w, h)); tex = tex / tex.std() * .010
    wl = np.clip(l * np.float32([2.75, 2.15, 1.55]) * (1.12 - .42 * X) + tex[..., None] * np.float32([1, .8, .6]), 0, 1)      # the sunlit plaster, falling off to the right
    f = np.clip(a * np.float32([1.07, .98, .87]) + np.float32([.012, .006, 0]), 0, 1)
    o = f * (1 - m) + wl * m; Image.fromarray((o * 255 + .5).astype(np.uint8)).save(G + f'layers/key_{k}.png')
