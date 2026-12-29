# The owner's bucket drawing was overwritten by a duplicate image job AFTER its open-mouth patch had been made for the first version.
# No budget was left for a new patch, so the open mouth drawn for version 1 (gen/crops/obucket_open.png) is mirrored (the two versions face opposite
# ways), scaled to this drawing's moustache width, colour-matched to the skin under the moustache and written as the layer render.py expects.
# usage: transplant_ob.py [cx cy width]      (source px on gen/obucket.png: centre of the opening, width of the pasted ellipse)
import sys, numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/scene3/gen/'
cx, cy, wd = [float(v) for v in sys.argv[1:4]] if len(sys.argv) > 3 else (906, 292, 86)
o = np.array(Image.open(G + 'crops/obucket_open.png').convert('RGB')).astype(np.float32) / 255
E = (522, 502, 150, 66)                                   # the opening + lips on the 1024 crop: centre x, y, rx, ry
x0, y0, x1, y1 = E[0] - E[2] - 12, E[1] - E[3] - 12, E[0] + E[2] + 12, E[1] + E[3] + 12
cut = o[y0:y1, x0:x1][:, ::-1]                             # mirrored
yy, xx = np.mgrid[0:cut.shape[0], 0:cut.shape[1]].astype(np.float32)
r = np.sqrt(((xx - cut.shape[1] / 2) / E[2]) ** 2 + ((yy - cut.shape[0] / 2) / E[3]) ** 2)
f = wd / (2 * E[2])
w, h = int(round(cut.shape[1] * f)), int(round(cut.shape[0] * f))
cut_s = cv2.resize(cut, (w, h), interpolation=cv2.INTER_AREA); r_s = cv2.resize(r, (w, h), interpolation=cv2.INTER_AREA)
a = np.clip((1.0 - r_s) / 0.16, 0, 1)                      # soft edge
X, Y = int(round(cx - w / 2)), int(round(cy - h / 2))
base = np.array(Image.open(G + 'obucket.png').convert('RGB')).astype(np.float32) / 255
reg = base[Y:Y + h, X:X + w]
ring = (r_s > 0.86) & (r_s < 1.0) & (yy[:h, :w] * 0 + np.arange(h)[:, None] > h * 0.55)      # skin just below the lips, both versions
gain = np.clip(reg[ring].mean(0) / np.maximum(cut_s[ring].mean(0), 1e-3), 0.8, 1.25); print('gain', gain.round(3))
rgba = np.dstack([np.clip(cut_s * gain, 0, 1), a])
Image.fromarray((rgba * 255 + 0.5).astype(np.uint8), 'RGBA').save(G + 'layers/obucket_open.png')
open(G + 'layers/obucket_open.txt', 'w').write(f'{X} {Y}')
out = base.copy(); out[Y:Y + h, X:X + w] = reg * (1 - a[..., None]) + rgba[..., :3] * a[..., None]
z = lambda im: Image.fromarray((im[int(cy) - 90:int(cy) + 70, int(cx) - 120:int(cx) + 120] * 255).astype(np.uint8)).resize((960, 640), Image.LANCZOS)
sh = Image.new('RGB', (1920, 640)); sh.paste(z(base), (0, 0)); sh.paste(z(out), (960, 0)); sh.save(G + '../qc/ob_transplant.jpg', quality=90)
