# Red cap -> grey cap in the apartment keys: a per-pixel colour change only (no geometry), limited to a box around the cap.
# Reads gen/old_outfit/<key>.png, writes gen/<key>.png.   usage: recolor_cap.py
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/gen/'
BOX = {'wide_sleep': (0, 480, 220, 660), 'env_cu': (820, 60, 1536, 860), 'logan_cap': (600, 330, 1220, 740)}
for k, (x0, y0, x1, y1) in BOX.items():
    im = np.array(Image.open(G + 'old_outfit/' + k + '.png').convert('RGB')).astype(np.float32) / 255
    reg = im[y0:y1, x0:x1]
    hsv = cv2.cvtColor(reg, cv2.COLOR_RGB2HSV)          # H 0..360, S, V 0..1
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    dh = np.minimum(h, 360 - h)                          # distance from pure red
    m = np.clip((18 - dh) / 2, 0, 1) * np.clip((s - 0.36) / 0.08, 0, 1)
    near = cv2.dilate((m > 0.5).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0        # sun-lit rim of the cap: a little more orange, only right next to the cap
    m = np.maximum(m, ((dh < 23) & (s > 0.5) & near).astype(np.float32))
    m = cv2.GaussianBlur(m, (0, 0), 0.8)
    lum = reg @ np.array([0.30, 0.59, 0.11], np.float32)
    grey = np.clip(lum * 1.55 + 0.03, 0, 1)[..., None] * np.array([1.0, 0.98, 0.95], np.float32)   # red is dark in luminance: lift to a mid grey, slightly warm
    reg[:] = reg * (1 - m[..., None]) + grey * m[..., None]
    Image.fromarray((im * 255 + 0.5).astype(np.uint8)).save(G + k + '.png')
    print(k, round(float(m.mean()), 3))
