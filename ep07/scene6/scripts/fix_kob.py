# Knee on belly D: hides 陆野's right glove, which showed behind Logan's knee without an arm.  Seen from mat level the far arm lies behind his own body and Logan's leg.
# Only the flat dark background is painted; knee, feet, shorts and faces are untouched.   gen/kob.png -> gen/layers/key_kob_fix.png
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene6/gen/'
im = np.array(Image.open(G + 'kob.png').convert('RGB')).astype(np.float32); ox, oy = 540, 560
P = [(480, 120), (513, 150), (521, 200), (533, 240), (549, 300), (569, 400), (590, 470), (606, 522), (574, 549), (508, 594), (478, 638), (460, 700), (436, 775), (408, 846), (404, 862), (372, 846), (308, 819), (285, 815), (270, 700), (190, 500), (215, 290), (320, 160)]
S = 8; h, w = im.shape[:2]; x0, y0, x1, y1 = 560, 570, 660, 710; m = np.zeros(((y1 - y0) * S, (x1 - x0) * S), np.uint8)
cv2.fillPoly(m, [np.int32([((ox + x / 6 - x0) * S, (oy + y / 6 - y0) * S) for x, y in P])], 255)
m = cv2.resize(m, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; m = cv2.GaussianBlur(m, (0, 0), .5)[..., None]
r = np.random.default_rng(1)
col = im[y0:y1, 562:572].mean(1); k = 692 - y0; col[k:] = col[k - 6:k].mean(0); col = cv2.GaussianBlur(col[:, None], (0, 0), 3)      # the clean background just left of the glove, row by row
hi = im[y0:y0 + 90, 440:540] - cv2.GaussianBlur(im[y0:y0 + 90, 440:540], (0, 0), 3); hi = np.vstack([hi, hi])[:y1 - y0]
plate = np.repeat(col, x1 - x0, 1) + hi
im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - m) + plate * m
Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(G + 'layers/key_kob_fix.png')
a = Image.open(G + 'layers/key_kob_fix.png'); a.crop((540, 560, 760, 740)).resize((1320, 1080), 3).save(G + '../qc/kob_fix.jpg')
