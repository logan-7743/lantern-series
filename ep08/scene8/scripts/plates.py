# The drawings prepared for the camera: code repairs, printed papers, masks, the hand cut-out.   exec'd by shots.py; run by itself through look.py
def quad_mask(shape, q): m = np.zeros(shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(q)], 1); return m
def printed(src, pic, quad, hands=None, ink=1.0):
    """print a paper on the drawn blank paper (ui8.on_paper) and put the hands back on top, hard edge."""
    out = ui8.on_paper(src, pic, quad, ink=ink)
    if hands is None: return out
    a = cv2.GaussianBlur(hands.astype(np.float32), (0, 0), 0.7)[..., None]; return out * (1 - a) + src * a
def skin(src, box, sat=0.20, dark=0.30, grow=1, minarea=60):
    """hands on a cream paper: more saturated or much darker than the paper, inside a box."""
    s = cv2.GaussianBlur(src, (0, 0), 0.8); m = ((s.max(2) - s.min(2) > sat) | (s.max(2) < dark)).astype(np.uint8); x0, y0, x1, y1 = box; k = np.zeros_like(m); k[y0:y1, x0:x1] = m[y0:y1, x0:x1]
    k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(k); k = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= minarea]).astype(np.uint8)
    return cv2.dilate(k, np.ones((2 * grow + 1, 2 * grow + 1), np.uint8))
# ------------------------------------------------------------------ his left hand on the contract: a rigid, opaque cut-out with its own small shadow
def _hand():
    s = rd(G + 'finger.png'); u = (s * 255).astype(np.uint8)[..., ::-1].copy(); gm = np.full(s.shape[:2], cv2.GC_BGD, np.uint8); gm[395:, 470:930] = cv2.GC_PR_BGD
    sk = (s.max(2) - s.min(2) > 0.24) | (s.max(2) < 0.35); sk[:395] = False; gm[sk] = cv2.GC_PR_FGD; gm[cv2.erode(sk.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0] = cv2.GC_FGD
    cv2.grabCut(u, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); m = ((gm == 1) | (gm == 3)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.7); return s[390:], a[390:]
HAND, HANDA = _hand(); HTIP = (764, 404 - 390)
def _handbig(k=1.15):
    w, h = int(HAND.shape[1] * k), int(HAND.shape[0] * k); c = cv2.resize(HAND, (w, h), interpolation=cv2.INTER_CUBIC); a = cv2.resize(HANDA, (w, h), interpolation=cv2.INTER_LINEAR)
    # the sleeve runs on below the drawing, so that the arm always leaves the picture at the bottom edge
    ex = 420; sl = np.repeat(c[-1:], ex, 0); sa = np.repeat(a[-1:], ex, 0); return np.vstack([c, sl]), np.vstack([a, sa]), (HTIP[0] * k, HTIP[1] * k)
HB, HBA, HBT = _handbig()
def put_hand(img, X, Y):
    M = np.float32([[1, 0, X - HBT[0]], [0, 1, Y - HBT[1]]]); c = cv2.warpAffine(HB, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); a = cv2.warpAffine(HBA, M, (W, H), flags=cv2.INTER_LINEAR)
    sd = cv2.GaussianBlur(np.roll(np.roll(a, 10, 0), 26, 1), (0, 0), 11)[..., None] * 0.30; return img * (1 - sd) * (1 - a[..., None]) + c * a[..., None]
def _lamp():
    s = rd(G + 'finger.png')[:390]; y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None]; return (1.02 - 0.10 * x - 0.06 * y)[..., None].astype(np.float32) * np.float32([1.0, 0.965, 0.89])
LAMP = _lamp()
if 'bag' in IM: IM['bag_b'] = cv2.GaussianBlur(view(IM['bag'], 620, 700, 1.7)[0], (0, 0), 14) * 0.55
def dark_open(img, poly, col=(0.030, 0.026, 0.030)):
    """paint out a drawn door leaf: there is no door on this roof, only the dark inside of the stairwell."""
    m = cv2.GaussianBlur(quad_mask(img.shape, poly).astype(np.float32), (0, 0), 0.8)[..., None]; return img * (1 - m) + np.float32(col) * m
SPK_AT = [(905, 150, 62), (965, 232, 34), (872, 268, 26)]                         # row 13: a little gold beside his head, on the dark sky
# row 15 (the drawing is turned over by prep_keys.py): his open left hand, her open right hand, the top of the wall
THR = {'his': (296, 338), 'wall': 852, 'hers': [(1185, 398), (1290, 250), (1120, 170), (860, 215)]}
def _front():
    """both of them and everything from the wall down: always in front of the planes."""
    f = np.zeros((1024, 1536), np.float32); f[852:] = 1
    if os.path.exists(G + 'layers/throw_man.png'): f = np.maximum(f, cv2.imread(G + 'layers/throw_man.png', 0).astype(np.float32) / 255)
    s = (rd(G + 'throw.png') * 255).astype(np.uint8)[..., ::-1].copy(); gm = np.full(s.shape[:2], cv2.GC_BGD, np.uint8); gm[385:, 855:1230] = cv2.GC_PR_BGD; p = quad_mask(s.shape, [(1005, 390), (1060, 430), (1090, 495), (1150, 430), (1195, 405), (1165, 480), (1115, 590), (1130, 720), (1220, 1000), (910, 1000), (865, 860), (905, 570), (950, 440)]); gm[p > 0] = cv2.GC_PR_FGD; gm[cv2.erode(p, np.ones((25, 25), np.uint8)) > 0] = cv2.GC_FGD
    cv2.grabCut(s, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); return np.maximum(f, cv2.GaussianBlur(((gm == 1) | (gm == 3)).astype(np.float32), (0, 0), 0.7))
FRONT = _front()
# ------------------------------------------------------------------ the ticket of Episode 7, with a blank stub at the right where it is held, so that no finger lies on a word
def _tick():
    t = ui8.ticket_paper(); h, w = t.shape[:2]; st = np.repeat(np.median(t[60:-60, -40:], 1)[:, None][:1], h, 0).repeat(230, 1); st = np.broadcast_to(np.float32([.98, .957, .894]), (h, 230, 3)).copy(); st[:20] = st[-20:] = np.float32([176, 122, 20]) / 255
    for y in range(34, h - 34, 30): st[y:y + 15, 6:11] = np.float32([.62, .55, .48])
    return np.hstack([t, st])
TICK = _tick()
def laid(src, pic, quad, hands, tint):
    """a paper laid over the drawing by code (opaque, its own light), hands back on top."""
    h, w = src.shape[:2]; ph, pw = pic.shape[:2]; k = pw / math.dist(quad[0], quad[1]); p = cv2.GaussianBlur(pic, (0, 0), max(.01, k * .35)); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(quad))
    c = cv2.warpPerspective(p, M, (w, h), flags=cv2.INTER_LINEAR); a = cv2.GaussianBlur(quad_mask(src.shape, quad).astype(np.float32), (0, 0), 0.6)[..., None]; hm = cv2.GaussianBlur(hands.astype(np.float32), (0, 0), 0.7)[..., None]
    sh = cv2.GaussianBlur(np.roll(np.roll(a[..., 0], 5, 0), 4, 1), (0, 0), 4)[..., None] * 0.4; out = src * (1 - sh * (1 - a)); out = out * (1 - a) + c * np.float32(tint) * a; hs = cv2.GaussianBlur(np.roll(np.roll(hands.astype(np.float32), 4, 0), -4, 1), (0, 0), 3)[..., None] * a * 0.25
    out = out * (1 - hs); return out * (1 - hm) + src * hm
def _outline(poly, shape): return quad_mask(shape, poly)
def both(k, fn):
    """the same print on the drawing and on its open-mouth copy."""
    for kk in (k, k + '_o'):
        if kk in IM: IM[kk] = fn(IM[kk])
if os.path.exists(G + 'pocket.png'):
    h_ = quad_mask((1024, 1536), [(980, 367), (984, 356), (994, 351), (1026, 339), (1085, 328), (1100, 332), (1135, 352), (1155, 362), (1172, 410), (1160, 505), (1057, 507), (1050, 495), (1012, 481), (1005, 470), (1006, 463), (991, 460), (988, 450), (994, 441), (1022, 428), (975, 430), (965, 424), (962, 412), (967, 405), (1010, 389), (1026, 384), (1026, 379), (994, 384)])
    IM['pocket'] = laid(IM['pocket'], TICK, ((530, 312), (1026, 312), (1026, 492), (530, 492)), h_, (.95, .90, .82))
if os.path.exists(G + 'sgive.png'):
    h2_ = quad_mask((1024, 1536), [(418, 522), (419, 514), (424, 511), (447, 517), (470, 517), (470, 552), (452, 549), (427, 537), (419, 528)])
    both('sgive', lambda s: laid(s, TICK, ((166, 468), (441, 490), (460, 586), (177, 580)), h2_, (.92, .84, .74)))
if os.path.exists(G + 'foldh.png'):          # what is left of the contract below her first fold: 五年 · 每月 ¥50,000 · 只签一人 · 刘丝雨
    s_ = IM['foldh']; h_ = skin(s_, (400, 330, 500, 400), 0.235, 0.25) | skin(s_, (1060, 330, 1160, 400), 0.235, 0.25); IM['foldh'] = printed(s_, CONTR[322:1094], ((427, 368), (1122, 368), (1138, 902), (407, 902)), h_)

# ------------------------------------------------------------------ the prize poster on the wall of the hut, wherever that wall is seen
POST = ui8.on_wall(ui8.poster_paper()) if hasattr(ui8, 'on_wall') else ui8.poster_paper()
if 'sweep' in IM: IM['sweep'] = printed(IM['sweep'], POST, ((1182, 250), (1301, 246), (1301, 490), (1181, 487)))
both('read', lambda s: printed(s, POST, ((17, 232), (151, 234), (151, 494), (17, 494))))
both('lstay', lambda s: printed(s, cv2.GaussianBlur(POST, (0, 0), 4), ((1122, 330), (1256, 322), (1256, 588), (1122, 580))))
if 'lgive' in IM:
    t_ = quad_mask((1024, 1536), [(995, 520), (995, 549), (1017, 567), (1037, 580), (1057, 581), (1067, 573), (1067, 567), (1047, 542), (1046, 520)])
    both('lgive', lambda s: printed(printed(s, ui8.contract_paper('star'), ((877, 555), (1166, 532), (1305, 886), (962, 937)), t_), POST, ((1140, 215), (1262, 212), (1262, 425), (1140, 425))))
both('door', lambda s: printed(s, POST, ((585, 180), (765, 180), (765, 500), (585, 500))))
if 'hold' in IM:
    t_ = quad_mask((1024, 1536), [(637.5, 440.0), (659.0, 448.8), (675.0, 444.5), (682.5, 443.0), (686.5, 444.0), (688.0, 448.0), (686.0, 455.0), (678.0, 461.2), (665.5, 465.0), (654.5, 475.5), (647.5, 500.0), (637.5, 545.0), (625.0, 545.0)])
    IM['hold'] = printed(IM['hold'], CONTR, ((662, 346), (807, 333), (783, 553), (641, 557)), t_)
    t_ = quad_mask((1024, 1536), [(896.0, 532.5), (898.0, 529.5), (902.5, 528.5), (911.2, 531.5), (922.5, 533.0), (940.0, 532.5), (940.0, 567.5), (920.0, 546.2), (908.8, 544.0), (900.0, 538.0)])
    IM['hold'] = laid(IM['hold'], TICK, ((810, 506), (919, 512), (914, 555), (807, 547)), t_, (.86, .78, .68))
if 'lstay_o' in IM:          # the old corners of his closed mouth, just outside the open one
    u_ = (np.clip(IM['lstay_o'], 0, 1) * 255).astype(np.uint8).copy(); m_ = np.zeros(u_.shape[:2], np.uint8); cv2.circle(m_, (636, 566), 6, 255, -1); cv2.circle(m_, (770, 547), 7, 255, -1)
    IM['lstay_o'] = np.where(cv2.GaussianBlur(m_, (0, 0), 1)[..., None] > 20, cv2.inpaint(u_, m_, 4, cv2.INPAINT_TELEA).astype(np.float32) / 255, IM['lstay_o']).astype(np.float32)
# ------------------------------------------------------------------ the two planes keep the print of the papers they were folded from: his the ticket, hers the contract
TK = ui8.ticket_paper(); PAP = np.float32([.98, .957, .894]); STAMP = TK[312:596, 968:1460]; CLASS = TK[56:226, 1002:1450]; GOLD_ = np.float32([176, 122, 20]) / 255; BLUE_ = np.float32([66, 74, 150]) / 255
def dye(src, poly, col, k=1.0):
    """a flat printed colour on a drawn facet: multiplied, so its light, creases and ink lines stay."""
    m = np.zeros(src.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.round(np.float32(poly) * 16))], 255, cv2.LINE_AA, 4); a = m.astype(np.float32)[..., None] / 255 * k; return src * (1 - a + a * np.float32(col) / PAP)
def dye_pic(src, pic, quad):
    h, w = src.shape[:2]; ph, pw = pic.shape[:2]; k = max(1, pw / math.dist(quad[0], quad[1])); p = cv2.GaussianBlur(np.clip(pic / PAP, 0, 1), (0, 0), max(.01, k * .3)); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(quad))
    return src * cv2.warpPerspective(p, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(1, 1, 1))
def wing(nose, A, B):
    """a place on a wing: f from the nose (0) to the back edge (1), s across it from edge A (0) to edge B (1)."""
    n, A, B = (np.float32(v) for v in (nose, A, B)); return lambda f, s: n + f * ((1 - s) * A + s * B - n)
def on_wing(P, f0, f1, s0, s1): return [P(f0, s0), P(f1, s0), P(f1, s1), P(f0, s1)]
if 'van' in IM:                              # twice the size, for the push-in
    v_ = np.clip(cv2.resize(IM['van'], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), 0, 1); q2 = lambda *p: [(2 * x, 2 * y) for x, y in p]
    R = wing(*q2((468, 541), (528, 437.5), (553, 441))); L_ = wing(*q2((468.5, 540), (470.5, 447.5), (493.5, 440)))
    v_ = dye_pic(v_, STAMP, on_wing(R, .55, .965, .05, .77)); v_ = dye_pic(v_, CLASS, on_wing(L_, .44, .95, .24, .94))
    v_ = dye(v_, [R(.04, .81), R(1, .81), R(1, 1), R(.04, 1)], GOLD_); v_ = dye(v_, [L_(.04, 0), L_(1, 0), L_(1, .18), L_(.04, .18)], GOLD_); IM['van'] = v_
def _his(s):
    P = wing((1440, 316), (1031, 267), (955, 310)); s = dye_pic(s, STAMP, on_wing(P, .985, .70, .10, .84)); s = dye_pic(s, CLASS, on_wing(P, .66, .42, .10, .84))
    return dye(s, [(900, 310.5), (1440, 317), (1440, 315.5), (962, 303), (907, 303)], GOLD_)
both('engin', _his)
def _hers(s):
    s = dye_pic(s, CONTR[8:142, 318:682], [(520, 408), (549, 407.5), (543, 433), (509, 436)][1:] + [(520, 408)]); return dye(s, [(558, 434.5), (613, 467.3), (590, 467), (545, 436)], BLUE_)
both('sstay', _hers)
def _eyes(s):
    """his eyes are grey-blue, as in every other shot; the pupil, the lid and the highlight stay."""
    m = np.zeros(s.shape[:2], np.uint8)
    for p in ([(473.5, 352), (474.5, 357), (477, 359), (483, 358.6), (486, 356.8), (486.3, 352)], [(560, 341), (560.5, 345), (562.5, 347.2), (568, 347.8), (573, 346.6), (574.5, 343), (574.3, 340.5)]): cv2.fillPoly(m, [np.int32(np.round(np.float32(p) * 16))], 255, cv2.LINE_AA, 4)
    a = m.astype(np.float32)[..., None] / 255; l = s.mean(2, keepdims=True); e = np.clip((l - .10) / .22, 0, 1); new = l * (1 - e) + np.float32([.285, .35, .40]) * e; hi = np.clip((l - .42) / .12, 0, 1); new = new * (1 - hi) + s * hi; return s * (1 - a) + new * a
both('edge', _eyes)
