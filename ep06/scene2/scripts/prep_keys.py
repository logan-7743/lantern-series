# Small code corrections on the drawings: ONE gold barrel, on the wearer's RIGHT temple arm (the model put gold on both hinges, or on neither).  gen/<k>.png -> gen/layers/key_<k>.png
import numpy as np, cv2
from PIL import Image
G = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene2/gen/'
DE = {'slap': [[(795, 256), (811, 251), (814, 265), (798, 270)], [(818, 250), (840, 246), (840, 259), (819, 263)]], 'glare': [[(806, 334), (822, 328), (821, 350), (806, 357)]],
      'hand2': [[(1084, 350), (1099, 355), (1097, 375), (1083, 367)]], 'tower2': [[(875, 178), (888, 174), (886, 189), (877, 194)]], 'lao_slap': [[(955, 143), (978, 143), (978, 176), (955, 176)]]}
DE['tower1'] = [[(1014, 212), (1036, 210), (1036, 224), (1014, 225)], [(1008, 226), (1018, 226), (1017, 246), (1008, 247)]]
ADD = {'offer2': [(420, 219), (432, 223), (431, 230), (419, 226)], 'chase': [(1312, 169), (1321, 172), (1320, 176), (1311, 173)], 'smile': [(583, 283), (591, 280), (591, 293), (585, 297)]}
for k, ps in DE.items():
    a = np.array(Image.open(G + k + '.png').convert('RGB')); h = cv2.cvtColor(a, cv2.COLOR_RGB2HSV); m = np.zeros(a.shape[:2], np.uint8)
    for p in ps: cv2.fillPoly(m, [np.int32(p)], 1)
    hot = (((h[..., 0] >= (4 if k == 'tower1' else 14)) & (h[..., 0] <= 34) & (h[..., 1] > (95 if k not in ('tower2', 'tower1') else 40))).astype(np.uint8)) & m
    al = cv2.GaussianBlur(hot.astype(np.float32), (0, 0), 0.6)[..., None]; g = a.astype(np.float32).mean(2, keepdims=True) * 0.5 * np.array([0.94, 0.98, 1.06])
    Image.fromarray((a * (1 - al) + g * al).clip(0, 255).astype(np.uint8)).save(G + f'layers/key_{k}.png'); print(k, int(hot.sum()))
for k, p in ADD.items():
    a = np.array(Image.open(G + k + '.png').convert('RGB')).astype(np.float32); m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(p)], 1.0, cv2.LINE_AA)
    c = np.full(a.shape, (198, 152, 62), np.float32); p = np.float32(p)
    for u in (0.33, 0.66): cv2.line(c, tuple(int(v) for v in p[0] + (p[1] - p[0]) * u), tuple(int(v) for v in p[3] + (p[2] - p[3]) * u), (120, 86, 30), 1)
    a = a * (1 - m[..., None]) + c * m[..., None]; Image.fromarray(a.astype(np.uint8)).save(G + f'layers/key_{k}.png')
