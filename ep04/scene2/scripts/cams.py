# camera table overrides and measured points for ep04 scene 2 (exec'd by render.py after its defaults).  source px of the 1536x1024 drawings.
C.update(
    street=((745, 450, 1.08), (735, 405, 1.2)),
    nap=((768, 512, 1.0), (768, 505, 1.05)),
    zw=((768, 432, 1.0), (772, 432, 1.02)),
    zcap=((740, 470, 1.0), (755, 455, 1.06)),
    lh=((785, 405, 1.15), (785, 390, 1.22)),
    zc6=((800, 420, 1.2), (810, 410, 1.26)),
    zt6=((768, 480, 1.0), (775, 460, 1.05)),
    lh7=((785, 385, 1.35), (785, 372, 1.45)),
    pk7=((757, 672, 1.9), (757, 668, 2.0)),
    zt8=((790, 425, 1.15), (800, 405, 1.22)), photo=(1185, 745, 2.2),
    lb9=((768, 496, 1.0), (775, 465, 1.08)),
    um=((800, 305, 1.7), (800, 300, 1.76)),
    lb9c=((800, 400, 1.3), (806, 380, 1.4)),
    stare=((650, 335, 1.45), (665, 322, 1.6)),
    lb10=((610, 335, 1.6), (615, 330, 1.65)),
    zt11=((700, 475, 1.02), (700, 458, 1.08)),
    slide=((757, 500, 1.45), (757, 508, 1.55)),
    po=((768, 346, 1.25), (768, 670, 1.25)),
)
REST_Q = [(1378, 300), (1516, 297), (1518, 516), (1388, 508)]          # the blank sheet taped to the wall in panel 3 of tript
PK_P0 = (757, 437); PK_P1 = (757, 541); PUCK_W = 150                   # under 郑教练's two fingertips / just above Logan's fingertips
UM_PT = (945, 135); DOTS_XY = (965, 150)
PO_TOP = [(470, 38), (1040, 38), (1040, 100), (470, 100)]              # the pale band above the red field
PO_SIDE = [(1040, 250), (1116, 250), (1116, 720), (1040, 720)]         # the tagline, set vertically down the right of the red field
PO_STK = [(668, 782), (903, 733), (916, 828), (683, 876)]              # the blank sticker slapped across the poster
C.update(
    se9=((768, 385, 1.2), (768, 365, 1.3)),
    pv=((768, 440, 1.0), (775, 432, 1.03)),
    g=((768, 432, 1.0), (768, 330, 1.3)),
    gl=((700, 420, 1.1), (690, 400, 1.18)),
    ra=((600, 560, 1.05), (520, 600, 1.2)),
    rb=((768, 512, 1.0), (740, 520, 1.06)),
    sh18=((768, 480, 1.0), (775, 460, 1.05)), sh19=((780, 420, 1.15), (785, 405, 1.22)),
    he=((768, 512, 1.0), (735, 500, 1.07)),
    lbow=((740, 440, 1.08), (735, 432, 1.12)), lbow2=((535, 405, 1.45), (530, 398, 1.52)),
    dusk=((768, 500, 1.06), (768, 470, 1.0)),
)
ST4 = (760, 330); ST7 = (330, 560); ST10 = (1200, 420)
SPARK = [(150, 330), (760, 360)]; KNEE = (470, 860)
RB_ARC = [((1 - v) ** 2 * 1420 + 2 * v * (1 - v) * 960 + v * v * 640, (1 - v) ** 2 * 900 + 2 * v * (1 - v) * 430 + v * v * 760) for v in np.linspace(0, 1, 24)]   # one smooth arc from the mat edge to where he lands
BOXQ = [(604, 642), (790, 642), (790, 700), (604, 700)]                # the inside of the carton's back flap (the front panel sits under the captions)
# ---- fixes painted on the drawings in code
IM['roll_a'] = patch_on(IM['roll_a'], 'ra_fix')                       # a stray third fist between chest and thigh, painted out by a masked edit
IM['dusk_backs'] = IM['dusk_backs'][:, ::-1].copy()                  # drawn with the laptop under his RIGHT arm: mirrored so it is under his LEFT
def _door_fix(im):
    """he_wide: the two small figures in the doorway were drawn off-model (no glasses, wrong top, laptop under the wrong arm).
    The doorway is mirrored (laptop -> his left arm) and the figures are dropped to back-lit silhouettes against the bright street."""
    x0, x1, y0, y1 = 1018, 1240, 228, 714
    reg = im[y0:y1, x0:x1][:, ::-1].copy()
    lum = reg.mean(2); m = (lum < 0.7).astype(np.float32); m[:40] = 0
    m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), (0, 0), 1.2)[..., None]
    reg = reg * (1 - m) + reg * np.array([0.36, 0.3, 0.3], np.float32) * m
    out = im.copy(); out[y0:y1, x0:x1] = reg; return out
IM['he_wide'] = _door_fix(IM['he_wide'])
NAPQ = [(490, 235), (1125, 235), (1125, 641), (490, 641)]            # clear of both thumbs
C.update(nap=((795, 440, 1.25), (795, 440, 1.36)), hc=((640, 420, 1.15), (650, 400, 1.22)), hcap=(1125, 700, 1.9))
CARD_D = {'day_tue': (640, 0)}
C.update(van0=((768, 730, 1.5), (768, 730, 1.5)), van=((755, 420, 1.15), (755, 400, 1.22)), pg18=((690, 385, 1.35), (690, 372, 1.42)))
C.update(gp=((768, 440, 1.0), (776, 444, 1.03)))
