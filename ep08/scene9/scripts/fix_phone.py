# The phone drawing came back with three WHOLE dummies in its soft background.  This breaks them as the reference says (left: one arm gone; middle: snapped; right: a stump), by cloning the
# drawing's own soft city, parapet and floor over the missing parts.   gen/raw/phone_hand.png -> gen/phone_hand.png
import os, numpy as np, cv2
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../gen/')
a = cv2.imread(G + 'raw/phone_hand.png')
def clone(img, polys, dx, dy, flip=None):
    """fill the polygons with the picture found dx, dy away (flip = mirror about this x first)."""
    s = a[:, ::-1] if flip is not None else a; M = np.float32([[1, 0, dx if flip is None else flip - (a.shape[1] - 1)], [0, 1, dy]]); src = cv2.warpAffine(s, M, (a.shape[1], a.shape[0]), borderMode=cv2.BORDER_REFLECT)
    m = np.zeros(a.shape[:2], np.uint8)
    for p in polys: cv2.fillPoly(m, [np.int32(p)], 255)
    x, y, w, h = cv2.boundingRect(m); return cv2.seamlessClone(src, img, m, (x + w // 2, y + h // 2), cv2.NORMAL_CLONE)
o = a.copy()
m = np.zeros(a.shape[:2], np.float32); cv2.fillPoly(m, [np.int32([(158, 508), (204, 508), (204, 540), (158, 540)])], 1.0); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]; o = np.uint8(o * (1 - m) + np.roll(np.roll(a, 118, 1), -3, 0) * m)      # left: the lower arm
o = clone(o, [[(232, 392), (282, 392), (284, 455), (326, 460), (326, 540), (284, 540), (284, 588), (316, 606), (328, 660), (324, 678), (300, 676), (284, 640), (232, 640)]], 232, -9)      # middle: all above the stump
o = clone(o, [[(344, 408), (388, 408), (390, 460), (428, 462), (428, 540), (392, 540), (394, 584), (420, 604), (424, 660), (400, 660), (392, 636), (344, 636)]], 0, -14, flip=436)              # right: all above the stump
for y in range(400, 566): k = y - 400; o[y, 357:372] = np.where(np.abs(np.arange(357, 372) - 364.5)[:, None] < 5.5, a[372 + (k % 30 if (k // 30) % 2 == 0 else 29 - k % 30), 357:372], o[y, 357:372])      # the washing pole goes on down behind the parapet
cv2.imwrite(G + 'phone_hand.png', o)
