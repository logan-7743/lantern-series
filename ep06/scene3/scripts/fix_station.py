# station.png: both gondolas from red to scene 4's white, in code. Mask = red paint inside two boxes; shading kept.
import cv2, numpy as np
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene3/gen/'
import sys
SRC, DST = sys.argv[1:3]                               # run on station.png and on layers/key_station.png (glasses and slap mark painted in)
im = cv2.imread(G + SRC).astype(np.float32) / 255
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); h, s, v = cv2.split(hsv)
b, g, r = cv2.split(im)
rel = (r - np.maximum(g, b)) / (r + 0.02)              # relative redness, so paint in shadow counts too
red = np.clip((rel - 0.10) / 0.12, 0, 1) * (((h < 20) | (h > 325))).astype(np.float32)
box = np.zeros(h.shape, np.float32)
cv2.fillPoly(box, [np.array([(1050, 300), (1085, 268), (1150, 243), (1215, 243), (1330, 252), (1372, 400), (1362, 500), (1290, 545), (1070, 535), (1045, 420)])], 1)
cv2.rectangle(box, (560, 435), (742, 622), 1, -1)
m = cv2.GaussianBlur(cv2.dilate(red, np.ones((3, 3))) * box, (0, 0), 0.8)[..., None]
near = np.zeros(h.shape, np.float32); near[:, 1000:] = 1
lum = r                                              # red channel carries the paint's light and shade
w = np.where(near > 0, np.clip(0.16 + 1.05 * lum ** 0.8, 0, 0.93), np.clip(0.06 + 0.95 * lum ** 0.85, 0, .8))
white = np.stack([w * 1.0, w * 0.985, w * 0.965], -1)  # a little cool, like the forest light
out = im * (1 - m) + white * m
# whatever faint red is left at the edges inside the boxes: pull it to neutral
g2 = out.mean(2, keepdims=True); hh = (((h < 24) | (h > 280)) * box); hh[435:623, 560:743] = np.maximum(hh[435:623, 560:743], ((h < 70) | (h > 280))[435:623, 560:743])
hh = cv2.GaussianBlur(hh.astype(np.float32), (0, 0), 0.8)[..., None]; out = out * (1 - hh) + g2 * hh
cv2.imwrite(G + DST, (np.clip(out, 0, 1) * 255).astype(np.uint8))
