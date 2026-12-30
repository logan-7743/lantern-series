# Everything measured on the drawings (source px, 1536x1024).  exec'd by render.py after the drawings are loaded.
C = {   # camera moves: (centre x, centre y, zoom) at the start and the end of the shot
 'est': ((768, 512, 1.0), (768, 470, 1.12)), 'bus': ((800, 440, 1.0), (830, 402, 1.08)), 'si2': ((880, 400, 1.3), (890, 370, 1.4)), 'sign': ((800, 440, 1.05), (880, 390, 1.16)),
 'board': ((868, 550, 1.15), (880, 556, 1.18)), 'tick': ((860, 390, 1.28), (860, 385, 1.32)), 'popo': ((905, 560, 1.22), (921, 540, 1.25)), 'crouch': ((780, 430, 1.1), (800, 400, 1.2)),
 'shoe': ((768, 432, 1.0), (775, 426, 1.02)), 'corn': ((768, 440, 1.12), (768, 440, 1.22)), 'si9': ((980, 340, 1.55), (980, 325, 1.68)), 'host': ((768, 432, 1.0), (768, 414, 1.06)),
 'wall': ((760, 440, 1.0), (750, 415, 1.08), (700, 300, 2.2), (700, 300, 2.32)), 'eyes': ((768, 430, 1.05), (768, 402, 1.12)), 'frame': ((768, 440, 1.0), (768, 430, 1.08)),
 'eyes2': ((768, 345, 1.4), (768, 325, 1.7)), 'turn': ((768, 440, 1.0), (768, 440, 1.05)), 'scan': ((768, 432, 1.0), (768, 428, 1.015)), 'liu': ((748, 430, 1.1), (748, 300, 2.0)),
 'spies': ((880, 480, 1.08), (880, 470, 1.14)), 'ears': ((890, 410, 1.7), (890, 400, 1.8)), 'pang': ((1040, 500, 1.55), (1040, 490, 1.65)), 'ask': ((768, 440, 1.14), (768, 446, 1.22)),
 'look': ((768, 432, 1.0), (768, 428, 1.015))}
TROOP = [(1199, 637), (1346, 637), (1350, 797), (1202, 797)]
BOARDS = {'board': [(558, 203), (1040, 203), (1040, 788), (558, 788)], 'troop_a': TROOP, 'troop_b': TROOP, 'popo_call': [(1126, 343), (1247, 343), (1250, 512), (1126, 512)],
          'logan_sign': [(1281, 325), (1333, 288), (1333, 826), (1281, 795)], 'set': [(1106, 545), (1232, 545), (1232, 680), (1106, 678)]}
NUBS = {'logan_sign': (461, 178, 9, 10), 'hostage': (664, 182, 13, 10)}
PAINT = {'spies': [(606, 786, 636, 798)]}
UL = [(615, 684), (983, 684)]
XY = {'houzi': (668, 494), 'dan': (728, 640), 'yan': (1110, 110), 'tag11': (1150, 64), 'zhai': (60, 640)}
LED = (731, 297); SHOE_FX = (890, 170); STARE = [(584, 243), (820, 317)]; GLINT = [(703, 269), (793, 270)]
FAR = [(1401, 447, 17), (729, 573, 13), (849, 589, 13)]
EYES = {'a': [(736, 57.5, 24), (315, 193, 22), (1225, 209, 22), (1211, 501, 21), (154.5, 540.5, 22), (847, 727, 24)],
        'b': [(762, 60, 24), (343, 194, 22), (1198, 212, 22), (1235, 502.6, 21), (126.5, 540, 22), (805.6, 726, 24)], 'a_far': FAR[:1], 'b_far': FAR[:1]}
# --- plate repairs, all in code
IM['corn'] = IM['corn'][:, ::-1].copy()                                      # mirrored: the man's hand on the cob is his LEFT
_h = IM['hostage']; _g = _h[160:175, 822:846]; _m = ((_g[..., 0] - _g[..., 2] > 0.20) & (_g.max(2) < 0.62)).astype(np.uint8)      # a gold nub drawn on the wrong arm: made frame-grey
def _grey(img, box):
    x0, y0, x1, y1 = box; r = img[y0:y1, x0:x1]; g = r.mean(2, keepdims=True); img[y0:y1, x0:x1] = np.clip(g * np.array([0.42, 0.44, 0.50], np.float32), 0, 1)
_grey(_h, (828, 165, 842, 170))
def _soft(img, pts, w, col, a=0.85):
    m = np.zeros(img.shape[:2], np.float32); cv2.polylines(m, [np.int32(np.array(pts) * 8)], False, 1.0, w, cv2.LINE_AA, 3); m = cv2.GaussianBlur(m, (0, 0), 0.5)[..., None] * a; img[:] = img * (1 - m) + np.array(col, np.float32) * m
def _patch(img, x, y, rx, ry):
    m = np.zeros(img.shape[:2], np.float32); cv2.ellipse(m, (int(x), int(y)), (rx, ry), 0, 0, 360, 1.0, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None] * 0.6; img[:] = img * (1 - m) + np.array([0.80, 0.52, 0.48], np.float32) * m
for _x, _y, _w in ((344, 200, 9), (1198, 217, 9), (1234, 508, 9), (127, 546.6, 9), (804, 734, 11)):      # plate B: only the boss is scarred
    _b = IM['troop_b']; _yy, _xx = np.mgrid[0:1024, 0:1536]; _l = _b.mean(2); _s = _l - cv2.GaussianBlur(_l, (0, 0), 4)
    _mk = ((np.abs(_xx - _x) < _w) & (np.abs(_yy - _y) < 7) & (_s > 0.045)).astype(np.uint8); _mk = cv2.dilate(_mk, np.ones((3, 3), np.uint8))
    IM['troop_b'] = cv2.inpaint((_b * 255).astype(np.uint8), _mk, 3, cv2.INPAINT_TELEA).astype(np.float32) / 255
_patch(IM['troop_a'], 757, 38, 9, 4); _soft(IM['troop_a'], [(731, 64), (738, 59)], 2, (0.93, 0.80, 0.76))
_patch(IM['troop_b'], 766, 30, 9, 6); _soft(IM['troop_b'], [(757, 70), (768, 62)], 2, (0.93, 0.80, 0.76))
