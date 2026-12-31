# Everything readable that sits ON a drawn thing in Ep08 scene 2, mapped into corners measured on gridded enlargements (source px).  exec()d by shots.py: needs IM, UI, BILI, np, cv2.
def masked_print(src, art, quad, tol=0.16, sat=0.16, **k):
    """print, but only where the drawing really shows the paper: fingers in front of it stay in front. The mask is binary, 1 px edge."""
    h, w = src.shape[:2]; q = np.zeros((h, w), np.uint8); cv2.fillPoly(q, [np.float32(quad).round().astype(np.int32)], 1); base = np.median(src[q > 0], axis=0)
    s = cv2.GaussianBlur(src, (0, 0), 0.8); ok = ((np.abs((s.max(2) - s.min(2)) - (base.max() - base.min())) < sat) & (s.mean(2) > base.mean() * (1 - tol * 2.2))).astype(np.uint8) * q
    ok = cv2.morphologyEx(cv2.morphologyEx(ok, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(ok)
    if n > 1: ok = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    ok = ok * cv2.erode(q, np.ones((7, 7), np.uint8))      # inside the edge of the print, where on_paper leaves a grey hairline
    a = cv2.GaussianBlur(ok.astype(np.float32), (0, 0), 0.7)[..., None]; return src * (1 - a) + UI.on_paper(src, art, quad, **k) * a
def up2(im): return cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC).clip(0, 1)      # half-height panels get twice the pixels first, so small print stays sharp
def q2(quad): return [(x * 2, y * 2) for x, y in quad]
def iris(src, *eyes):
    """his irises come out brown: tint them grey-blue. eyes = (cx, cy, rx, ry) measured on the drawing."""
    out = src.copy(); yy, xx = np.mgrid[0:src.shape[0], 0:src.shape[1]]
    for cx, cy, rx, ry in eyes:
        m = (((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 < 1); l = src.mean(2); m = cv2.GaussianBlur((m & (l < 0.50) & (l > 0.10)).astype(np.float32), (0, 0), 0.8)[..., None]
        out = out * (1 - m) + np.clip(l[..., None] * np.float32([1.0, 1.16, 1.30]) + np.float32([0.0, 0.03, 0.06]), 0, 1) * m
    return out
LABEL = UI.tube_label(bili=BILI); POSTER = UI.poster_paper(); _c = UI.contract_paper('cream'); CONTRACT = np.pad(_c, ((0, 0), (135, 135), (0, 0)), 'edge')      # the drawn sheet is wider than the paper art: the plain margins grow
# the tube insert.  LAB(u, v) = a point of the label in the picture (for the reading ring)
TQ = [(402, 82), (610, 82), (584, 505), (432, 505)]      # the label stops above the captions
IM['tube'] = masked_print(up2(IM['tube']), LABEL, q2(TQ))
_TM = cv2.getPerspectiveTransform(np.float32([(0, 0), (1, 0), (1, 1), (0, 1)]), np.float32(q2(TQ)))
def LAB(u, v): p = _TM @ np.array([u, v, 1.0]); return p[0] / p[2], p[1] / p[2]
IM['paper'] = masked_print(up2(IM['paper']), CONTRACT, q2([(266, 93), (743, 93), (783, 665), (220, 667)]), sat=0.12, tol=0.12)
IM['mgr_door'] = UI.on_paper(IM['mgr_door'], POSTER, [(661, 253), (932, 235), (934, 676), (660, 664)])
IM['si_arms'] = UI.on_paper(IM['si_arms'], POSTER, [(1287, 398), (1386, 395), (1386, 615), (1288, 612)])
IM['logan_tube'] = masked_print(IM['logan_tube'], LABEL, [(994, 312), (1097, 304), (1084, 541), (1020, 541)])
IM['mgr_a'] = masked_print(IM['mgr_a'], LABEL, [(112, 460), (186, 465), (166, 605), (110, 603)])
def _office(src):
    """the call shows him in his office (rows 3 and 5), so the sky drawn behind his face on the phone becomes that office, blurred.  Only sky-blue pixels inside the screen change."""
    q = np.zeros(src.shape[:2], np.uint8); cv2.fillPoly(q, [np.int32([(502, 140), (520, 109), (880, 105), (899, 135), (925, 880), (505, 886)])], 1); s = cv2.GaussianBlur(src, (0, 0), 0.7); yy = np.arange(src.shape[0])[:, None]; xx = np.arange(src.shape[1])[None]; side = (xx < 560) | (xx > 855); m = (((s[..., 2] > s[..., 0] + 0.07) & (s[..., 2] > 0.55)) | ((s.max(2) - s.min(2) < 0.17) & (s.mean(2) > 0.5) & (yy > 300) & (yy < 480) & side)).astype(np.uint8) * q
    m = cv2.dilate(m, np.ones((5, 5), np.uint8)) * q; bg = cv2.GaussianBlur(cv2.resize(IM['lei_a'][0:420, 640:1010], (440, 820)), (0, 0), 7); o = src.copy(); o[90:910, 500:940] = np.clip(bg * 1.15, 0, 1)
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.8)[..., None]; return src * (1 - a) + o * a
IM['phone_lei'] = _office(IM['phone_lei'])
IM['logan_mirror'] = iris(IM['logan_mirror'], (766.5, 347, 9, 8.5), (869.5, 326, 7.5, 7))
IM['logan_tube'] = iris(IM['logan_tube'], (708.5, 335, 8, 7), (805, 315.5, 8, 6.5))
def marker(src, pic, quad):
    """on_paper(stroke=True) without the hairline it leaves round the quad: outside the writing the picture is white."""
    h, w = src.shape[:2]; ph, pw = pic.shape[:2]; pic = cv2.GaussianBlur(pic, (0, 0), max(.01, pw / math.dist(quad[0], quad[1]) * .35))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(quad)); return src * cv2.warpPerspective(pic, M, (w, h), flags=cv2.INTER_LINEAR, borderValue=(1, 1, 1))
IM['mgr_leave'] = marker(UI.on_paper(IM['mgr_leave'], POSTER, [(1040, 272), (1196, 262), (1196, 560), (1040, 554)]), UI.door_marker(0, 40), [(334, 839), (520, 785), (615, 827), (443, 887)])
IM['whisper'] = iris(IM['whisper'], (571, 397, 10, 8), (683.5, 377, 10.5, 8.5))
IM['logan_cream'] = iris(IM['logan_cream'], (734, 331, 9, 7), (835, 310, 8.5, 7))
IM['face_a'] = iris(IM['face_a'], (474, 305, 8.5, 8.5), (591.5, 274, 8, 8))
IM['face_b'] = iris(IM['face_b'], (448.5, 268, 9, 10), (569.5, 262.5, 9, 10))
IM['master_two'] = UI.on_paper(IM['master_two'], POSTER, [(1314, 350), (1415, 345), (1415, 555), (1314, 553)])
