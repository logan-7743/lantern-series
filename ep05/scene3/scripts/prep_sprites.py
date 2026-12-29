# UNUSED since v2 (the panda is drawn into the yard: gen/pov2, sleep2, back2; see mkjobs3_v2.py).  Kept for the record.
# Rigid cut-outs of the panda from the approved sheet (ep05/ref/panda.png): asleep on its back, and from behind.  They are pasted, opaque, on the
# empty set painting (ep05/ref/set_panda.png) for the wide / POV shots, so the panda in those shots IS the sheet.  out: gen/layers/sp_<name>.png (RGBA)
import numpy as np, cv2
from PIL import Image
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/'
im = np.array(Image.open(R + 'ref/panda.png').convert('RGB')).astype(np.float32) / 255
BOX = {'sleep': (0, 430, 470, 720), 'back': (830, 290, 1110, 700)}
for k, (x0, y0, x1, y1) in BOX.items():
    c = im[y0:y1, x0:x1]; mx, mn = c.max(2), c.min(2); sat = (mx - mn) / np.maximum(mx, 1e-3); lum = c.mean(2)
    bg = ((sat < 0.075) & (lum > 0.55)).astype(np.uint8)                      # the flat grey sheet background and the soft contact shadows
    n, lab = cv2.connectedComponents(bg); border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = (~np.isin(lab, list(border))).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
    fg = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8); cs, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(fg, cs, -1, 1, -1)
    fg = cv2.erode(fg, np.ones((3, 3), np.uint8))
    ys, xs = np.nonzero(fg); a0, a1, b0, b1 = xs.min() - 2, xs.max() + 3, ys.min() - 2, ys.max() + 3
    out = np.dstack([c[b0:b1, a0:a1], fg[b0:b1, a0:a1].astype(np.float32)])
    Image.fromarray((out * 255 + 0.5).astype(np.uint8), 'RGBA').save(R + f'scene3/gen/layers/sp_{k}.png'); print(k, out.shape)
