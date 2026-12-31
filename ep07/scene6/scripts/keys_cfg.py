# measured on zoomed crops (source px BEFORE widening): nose tip x, y, half width, half height, strength, angle
NOSE = {'kob': (971, 121, 13, 13, .5)}
HOR.update(fall={0: [(-99, 430)], 1: [(-99, 570)]}, pov9={0: [(-99, 500)], 1: [(-99, 790)]}, pov9_gh={0: [(-99, 500)], 1: [(-99, 790)]}, ankle={0: [(-99, 800)], 1: [(-99, 300), (560, 800)]})
def lampout(im):
    """fall: a half lamp at the left edge beside Logan's shoulder is painted out, so the wall can be continued there."""
    s = im[400:575, 40:46].mean(1, keepdims=True); s = cv2.GaussianBlur(s, (0, 0), 8); q = np.clip((46 - np.arange(46)) / 12, 0, 1)[None, :, None]; im[400:575, :46] = im[400:575, :46] * (1 - q) + s * q; return im
PRE = {'fall': lampout}
def poly(im, pts, col, blur=.7, only=None):
    m = np.zeros(im.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.array(pts) * 8)], 1.0, cv2.LINE_AA, 3); m = cv2.GaussianBlur(m, (0, 0), blur)
    if only is not None: m = m * only
    m = m[..., None]; return im * (1 - m) + np.array(col, np.float32) * m
def f_press(im):
    im = poly(im, [(357, 327), (388, 321), (412, 327), (434, 341), (446, 353), (453, 372), (459, 402), (425, 399), (395, 403), (363, 414), (364, 380)], (25, 23, 23))        # a stray boot-like wrap behind the knee
    white = cv2.GaussianBlur((im.min(2) > 150).astype(np.float32), (0, 0), .8); e = [(1170 + 10 * np.cos(a), 459 + 11 * np.sin(a)) for a in np.linspace(0, 6.28, 40)]
    im = poly(im, e, (74, 56, 46), .8, white); return poly(im, [(1166 + 3.2 * np.cos(a), 455 + 3.2 * np.sin(a)) for a in np.linspace(0, 6.28, 20)], (235, 235, 240), .6)      # the iris was almost missing
def f_hard(im): return poly(im, [(842, 852), (858, 842), (872, 846), (906, 860), (893, 864), (842, 862)], (30, 32, 42), 1.2)              # a white patch under the glove
def f_wall(im):
    """no hoop in his RIGHT ear: it is in the left one."""
    m = np.zeros(im.shape[:2], np.uint8); cv2.ellipse(m, (421, 626), (21, 32), -8, 0, 360, 255, -1); o = cv2.inpaint(im.clip(0, 255).astype(np.uint8), m, 5, cv2.INPAINT_TELEA).astype(np.float32)
    up_, dn = im[590:598, 440:452].mean((0, 1)), im[668:676, 395:410].mean((0, 1)); yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]; line = np.interp(xx, [385, 405, 425, 445, 462], [622, 628, 629, 622, 607]); mf = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 1.5)[..., None]
    f = np.where((yy < line)[..., None], up_, dn); f = cv2.GaussianBlur(f.astype(np.float32), (0, 0), 1); ln = np.clip(1.8 - np.abs(yy - line), 0, 1)[..., None]; f = f * (1 - ln) + np.array([28, 16, 12]) * ln; return (im * (1 - mf) + f * mf).astype(np.float32)
def f_bai(im): return poly(im, [(669, 82), (676, 82), (724, 90.5), (724, 91.5), (671, 91)], im[72:79, 668:700].mean((0, 1)), .5)                                  # one chopstick, not two
PRE.update(press=f_press, hard=f_hard, ly_wall=f_wall, bai_paper=f_bai, logan_oh=lambda im: im[:, ::-1].copy(), legback=lambda im: im[48:912].copy(), wind=lambda im: im)
HOR.update(hips=880, up=1100, pair=1100, hard={0: [(-99, 1100)], 1: [(-99, 1100)]}, freeze={0: [(-99, 725)], 1: [(-99, 870)]}); HOR.pop('legback', None)
