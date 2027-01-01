# After the drawings arrive: split the two-panel drawings, make the masks that keep people and hands in front of the printed sheet, poster and papers, and paint the gold barrel where the model left it out.   usage: prep_keys.py
import os, json, numpy as np, cv2
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); G = _R + '/ep08/scene5/gen/'
os.makedirs(G + 'layers', exist_ok=True); F = G + 'layers/keys_done.json'; done = json.load(open(F)) if os.path.exists(F) else []
P = {'rider_pair': ('rider', 'rider_ph'), 'dama_pair': ('dama_roll', 'dama_two'), 'lg_pair': ('lg_face', 'lg_cheek'), 'lei_pair': ('lei_door', 'lei_fists')}
rd = lambda k: cv2.imread(G + k + '.png')
for k, ns in P.items():
    if k in done or not os.path.exists(G + k + '.png'): continue
    im = rd(k); r = im[670:860].astype(int).mean((1, 2)); y = 670 + int(r.argmin()); lo = [i for i in range(y - 6, y + 7) if 670 <= i < 860 and r[i - 670] < max(14, r.min() + 12)]; y0, y1 = (min(lo), max(lo)) if lo else (y, y); print(k, 'divider', y0, y1, r.min().round())
    cv2.imwrite(G + ns[0] + '.png', im[4:y0 - 3, 4:1020]); cv2.imwrite(G + ns[1] + '.png', im[y1 + 4:1532, 4:1020]); done.append(k)
def grow(k, quad, tol, pad=0, close=5):
    """the plain cloth / paper inside the quad by colour distance from its own local median -> mask of everything that is NOT it"""
    im = rd(k); q = np.int32(quad); h, w = im.shape[:2]; inq = np.zeros((h, w), np.uint8); cv2.fillPoly(inq, [q], 1); inq = cv2.dilate(inq, np.ones((2 * pad + 1,) * 2, np.uint8)) if pad else inq
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); med = np.median(lab[inq > 0], 0); d = np.abs(lab - med) * np.float32([0.6, 1, 1]); m = ((d.max(2) < tol) & (inq > 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    n, l, s, _ = cv2.connectedComponentsWithStats(m); return (l == 1 + np.argmax(s[1:, 4])).astype(np.uint8)
QUEUE_SHEET = [(173, 236), (188, 238), (230, 245), (280, 251), (340, 257), (420, 262), (500, 266), (580, 267.5), (648, 266), (645.5, 443), (500, 451.5), (340, 461), (177, 471), (175, 330)]      # traced: the top edge hangs in a curve
def cut(k, polyfg, rect):
    """people in front of a panel: GrabCut inside rect, seeded with polygons"""
    im = rd(k); x0, y0, x1, y1 = rect; s = im[y0:y1, x0:x1]; m = np.full(s.shape[:2], cv2.GC_PR_BGD, np.uint8)
    for lab, p in polyfg: cv2.fillPoly(m, [np.int32(p) - (x0, y0)], cv2.GC_FGD if lab else cv2.GC_BGD)
    cv2.grabCut(s, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK); o = np.zeros(im.shape[:2], np.uint8); o[y0:y1, x0:x1] = ((m == 1) | (m == 3)); return cv2.morphologyEx(cv2.morphologyEx(o, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
def barrel(k, a, b, w, dim=1.0):
    """the small gold cylinder on his RIGHT temple arm where the model left it out: outline, gold, a light line on top, a shadow below, two rings (drawn at 8x)"""
    im = rd(k); a, b = np.float32(a), np.float32(b); x0, y0 = np.int32(np.minimum(a, b)) - 14; x1, y1 = np.int32(np.maximum(a, b)) + 14; Z = 8; s = cv2.resize(im[y0:y1, x0:x1], None, fx=Z, fy=Z, interpolation=cv2.INTER_CUBIC); d = (b - a) / np.linalg.norm(b - a); n = np.float32([-d[1], d[0]])
    if n[1] < 0: n = -n
    P = lambda t, o: (a + d * t + n * o - (x0, y0)) * Z; Ln = float(np.linalg.norm(b - a)); C = lambda *c: tuple(float(v) * dim for v in c)
    def box(t0, t1, o0, o1, c): cv2.fillPoly(s, [np.int32([P(t0, o0), P(t1, o0), P(t1, o1), P(t0, o1)])], c, cv2.LINE_AA)
    h = w / 2; box(-.9, Ln + .9, -h - .9, h + .9, C(18, 26, 40)); box(0, Ln, -h, h, C(52, 160, 226)); box(0, Ln, h * .35, h, C(30, 104, 168)); box(0, Ln, -h * .72, -h * .3, C(160, 232, 255))
    for t in (Ln * .22, Ln * .78): box(t - .35, t + .35, -h, h, C(22, 60, 100))
    im[y0:y1, x0:x1] = cv2.resize(s, (x1 - x0, y1 - y0), interpolation=cv2.INTER_AREA); cv2.imwrite(G + k + '.png', im)
BARREL = {'punch': ((1202, 277.5), (1213, 283.5), 6.5), 'duck': ((622, 475), (640, 476), 8), 'si_env': ((357.5, 218.8), (378, 224), 8.5), 'env_up': ((545, 172.6), (555.5, 170), 6)}
if __name__ == '__main__':
    for k, (a, b, w) in BARREL.items():
        if 'b_' + k not in done and os.path.exists(G + k + '.png'): barrel(k, a, b, w); done.append('b_' + k)
    if os.path.exists(G + 'queue.png'):
        im = rd('queue'); a = np.zeros(im.shape[:2], np.uint8); S_ = 8; big = np.zeros((im.shape[0], im.shape[1]), np.uint8); cv2.fillPoly(big, [np.int32(np.array(QUEUE_SHEET) * 16)], 255, cv2.LINE_AA, 4); sheet = big > 127
        lg = cut('queue', [(1, [(566, 404), (586, 404), (586, 430), (574, 440), (598, 455), (592, 470), (545, 470), (545, 448), (566, 436)]), (0, [(500, 385), (555, 385), (555, 428), (530, 440), (500, 445)]), (0, [(596, 385), (640, 385), (640, 440), (606, 440), (592, 425)])], (500, 380, 645, 470)); m = (~sheet) | (lg > 0)
        ps = cut('queue', [(1, [(1116, 418), (1136, 418), (1136, 424), (1116, 424)]), (1, [(1160, 396), (1180, 396), (1180, 424), (1162, 424)]), (1, [(1200, 396), (1209, 396), (1209, 424), (1200, 424)]), (0, [(1100, 275), (1190, 270), (1190, 385), (1100, 400)])], (1085, 255, 1212, 426))
        cv2.imwrite(G + 'layers/queue_mask.png', m.astype(np.uint8) * 255); cv2.imwrite(G + 'layers/queue_poster.png', ps * 255); v = im.copy(); v[~m] = (80, 200, 80); v[ps > 0] = (200, 60, 200); cv2.imwrite(_R + '/ep08/scene5/qc/m_queue.jpg', np.hstack([cv2.resize(v[220:480, 150:680], None, fx=1.8, fy=1.8), cv2.resize(v[250:430, 1080:1215], (351, 468))]))
    if os.path.exists(G + 'crowd_oh.png'):
        ps = cut('crowd_oh', [(1, [(872, 336), (912, 330), (928, 365), (922, 385), (916, 412), (930, 440), (945, 405), (962, 388), (985, 388), (1008, 415), (1015, 450), (1015, 560), (840, 560), (855, 440), (880, 415), (865, 370)]), (0, [(850, 288), (995, 282), (995, 370), (960, 372), (942, 384), (936, 394), (931, 396), (934, 372), (940, 335), (900, 312), (858, 330), (850, 400)])], (835, 270, 1035, 560)); cv2.imwrite(G + 'layers/crowd_poster.png', ps * 255); v = rd('crowd_oh'); v[ps > 0] = v[ps > 0] // 3 + np.uint8([120, 40, 120]); cv2.imwrite(_R + '/ep08/scene5/qc/m_crowd.jpg', cv2.resize(v[260:600, 800:1060], None, fx=2.4, fy=2.4))
    if 'band' not in done and os.path.exists(G + 'queue.png'):          # her hair band is red in this scene; the wide drawing left it pale
        im = rd('queue').astype(np.float32); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array([(363.4, 471.8), (365.2, 472), (365.6, 476), (364, 479.5), (360.2, 483), (359.6, 482), (359.8, 477), (362.6, 474.5)]) * 32)], 255, cv2.LINE_AA, 5)
        a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .45)[..., None]; l = im.mean(2, keepdims=True) / 130; cv2.imwrite(G + 'queue.png', np.clip(im * (1 - a) + np.clip(l, .55, 1.2) * np.float32([34, 32, 178]) * a, 0, 255).astype(np.uint8)); done.append('band')
    if 'leaf' not in done and os.path.exists(G + 'stone.png'):          # the open door leaf behind him goes: this doorway has no door since scene 3 (the empty hinges stay)
        im = rd('stone').astype(np.float32); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(np.array([(964, 222), (992, 176), (995, 176), (992, 246), (992, 306), (997, 308), (997, 476), (995, 480), (995, 522), (998, 524), (998, 662), (996, 664), (996, 726), (999, 728), (999, 822), (970, 787), (970, 630), (976, 612), (976, 582), (988, 576), (987, 520), (986, 480), (984, 440), (980, 415), (968, 370), (964, 345)]) * 16)], 255, cv2.LINE_AA, 4)
        a = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .7)[..., None]; cv2.imwrite(G + 'stone.png', np.clip(im * (1 - a) + (im * .10 + np.float32([17, 9, 6])) * a, 0, 255).astype(np.uint8)); done.append('leaf')
    if os.path.exists(G + 'hand.png'):
        h = cut('hand', [(1, [(590, 330), (790, 340), (795, 440), (768, 530), (745, 552), (725, 552), (712, 480), (694, 480), (694, 548), (670, 548), (640, 400), (612, 480), (594, 490), (580, 400)]), (0, [(420, 575), (1000, 575), (1000, 640), (420, 640)]), (0, [(500, 515), (570, 520), (640, 545), (640, 575), (500, 575)]), (0, [(795, 520), (1000, 520), (1000, 580), (780, 575)])], (440, 300, 1010, 660)); cv2.imwrite(G + 'layers/hand_hand.png', h * 255); v = rd('hand'); v[h > 0] = v[h > 0] // 3 + np.uint8([120, 40, 120]); cv2.imwrite(_R + '/ep08/scene5/qc/m_hand.jpg', cv2.resize(v[300:660, 440:1010], None, fx=2.0, fy=2.0))
    if os.path.exists(G + 'poster.png'):
        h = cut('poster', [(1, [(1050, 188), (1066, 188), (1076, 205), (1100, 225), (1080, 230), (1056, 210)]), (0, [(980, 165), (1036, 165), (1036, 215), (1056, 245), (1066, 300), (980, 300)])], (975, 140, 1110, 320)); cv2.imwrite(G + 'layers/poster_hand.png', h * 255)
    if os.path.exists(G + 'ins_paper.png'):
        a = cut('ins_paper', [(1, [(1100, 612), (1140, 660), (1220, 690), (1262, 720), (1295, 880), (1160, 930), (1080, 860), (1025, 800), (1010, 730)]), (1, [(972, 696), (1000, 704), (1240, 838), (1225, 850), (1080, 762), (990, 712)]), (0, [(400, 100), (1200, 100), (1200, 560), (1100, 590), (1010, 670), (940, 680), (860, 940), (400, 940)]), (0, [(985, 760), (1060, 880), (1090, 935), (880, 940), (950, 760)])], (840, 540, 1320, 980))
        b = cut('ins_paper', [(1, [(330, 348), (342, 352), (330, 385), (300, 420), (285, 400)]), (1, [(375, 416), (388, 424), (372, 455), (330, 490), (300, 490), (340, 440)]), (1, [(345, 578), (364, 588), (335, 625), (300, 650), (295, 610)]), (0, [(352, 340), (440, 340), (440, 700), (330, 700), (345, 650), (380, 600), (376, 575), (345, 562), (345, 505), (400, 450), (400, 412), (352, 400)])], (270, 320, 450, 710))
        h = a | b; cv2.imwrite(G + 'layers/ins_paper_hand.png', h * 255); v = rd('ins_paper'); v[h > 0] = v[h > 0] // 3 + np.uint8([120, 40, 120]); cv2.imwrite(_R + '/ep08/scene5/qc/m_paper.jpg', np.hstack([v[540:980, 840:1320], cv2.resize(v[320:710, 270:450], (203, 440))]))
    json.dump(done, open(F, 'w'))
