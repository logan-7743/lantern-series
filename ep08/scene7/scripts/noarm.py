# gen/layers/sheet_noarm.png: the covered man after his hand has dropped (it lies behind him, out of sight), for the picture on the phone.  The arm is covered with the wall and floor beside it.
import os, sys
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np, cv2
from PIL import Image
G = _R + '/ep08/scene7/gen/'; im = np.array(Image.open(G + 'sheet_arm.png').convert('RGB')).astype(np.float32)
P = [(462, 262), (560, 262), (592, 396), (616, 420), (616, 474), (596, 487), (536, 499), (526, 440), (520, 375), (466, 362)]
m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(P)], 1.0); m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
DX, DY = 165, 6; src = np.roll(np.roll(im, -DX, 1), -DY, 0)
floor = im[440:470, 640:800].mean((0, 1)); out = im * (1 - m) + src * m
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(G + 'layers/sheet_noarm.png'); Image.fromarray(out.clip(0, 255).astype(np.uint8)).crop((200, 200, 1000, 700)).save(sys.argv[1])
