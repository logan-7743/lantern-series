# Ep07 scene 1 shots.  Camera moves: (centre x, centre y, zoom) in source px at the start and the end of the shot.
C = {'wake': ((850, 486, 1.08), (850, 480, 1.13)), 'wide': ((768, 492, 1.0), (775, 488, 1.06)), 'film': ((760, 400, 1.08), (770, 390, 1.15)), 'eyes': ((768, 500, 1.0), (768, 490, 1.05)),
     'siyu6': ((740, 385, 1.24), (750, 375, 1.32)), 'end': ((800, 430, 1.03), (850, 420, 1.12)), 'hand': ((768, 432, 1.0), (655, 610, 1.80)), 'povb': ((860, 430, 1.10), (870, 425, 1.16)),
     'whack': ((740, 420, 1.10), (720, 410, 1.14)), 'expl': ((690, 420, 1.03), (670, 415, 1.12)), 'edit': ((730, 440, 1.06), (710, 440, 1.15)), 'fist': ((768, 400, 1.04), (768, 370, 1.12)),
     'fist2': ((768, 400, 1.12), (768, 395, 1.17)), 'heads': ((768, 440, 1.03), (768, 420, 1.14)), 'look': ((768, 470, 1.0), (775, 460, 1.05)), 'feet': ((768, 592, 1.0), (768, 592, 1.02)), 'feet2': ((768, 592, 1.02), (768, 592, 1.06)), 'hit': ((960, 330, 1.40), (965, 310, 1.52))}
for _k, _b in (('wake', 'wake'), ('siyu_film', 'film'), ('trolley', 'troll'), ('ontrolley', 'ontr'), ('baiend', 'baiend'), ('explain', 'explain'), ('siyu_edit', 'edit'), ('fist', 'fist'), ('look', 'look')): IM[_k + '_o'] = patch_on(IM[_k], _b + '_open')
def sway(t):
    """the carriage: the whole picture rolls a little, with a small tick at every rail joint (camera only)."""
    j = (t - 0.2) % 1.24; k = 3.0 * math.exp(-j * 9) * math.cos(j * 40)
    return 0.32 * math.sin(2 * math.pi * t / 3.1), (6.5 * math.sin(2 * math.pi * t / 3.1 + 0.5) + 2.0 * math.sin(5.3 * t), 3.0 * math.sin(2 * math.pi * t / 1.9) + k)
def cam(src, name, u, t, sh=(0, 0), still=False):
    a, b = C[name]; r, s = (0, (0, 0)) if still else sway(t)
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))

def lite(img): return np.clip(img * 1.10 + 0.012, 0, 1)                             # morning: the drawings came back a little dark
# ------------------------------------------------------------------ his eyes: the irises are flat discs on flat white, moved as rigid cut-outs inside the white of the eye
IRIS = [((975, 449), 16), ((1180, 449), 16)]
EYEW = [(972, 446, 38, 29), (1181, 447, 38, 29)]                                    # the white of each eye (ellipse, source px)
def eyes_at(im, dx):
    out = im.copy()
    for ((x, y), r), (ex, ey, ew, eh) in zip(IRIS, EYEW):
        yy, xx = np.mgrid[0:1024, 0:1536].astype(np.float32)
        disc = lambda cx: np.clip(r - np.hypot(xx - cx, yy - y) + 0.5, 0, 1)[..., None]
        white = np.median(im[y - 4:y + 5, x + r + 5:x + r + 10].reshape(-1, 3), 0); sl = im[y - 24:y + 25, x + r + 6:x + r + 9].mean(1)            # keep the shadow the lid throws on the white
        fill = out.copy(); fill[y - 24:y + 25, x - r - 2:x + r + 3] = np.where((sl.mean(1) > 0.5)[:, None, None], sl[:, None, :], white); a = disc(x); a = np.clip(r + 2 - np.hypot(xx - x, yy - y) + 0.5, 0, 1)[..., None]
        out = out * (1 - a) + fill * a; mv_ = np.roll(im, int(round(dx)), 1); a = disc(x + dx) * (np.hypot((xx - ex) / ew, (yy - ey) / eh) < 1.0)[..., None]; out = out * (1 - a) + mv_ * a
    return out
_EY = {}
def eyes_img(dx, op):
    k = (int(round(dx)), op)
    if k not in _EY: _EY[k] = eyes_at(IM['wake_o' if op else 'wake'], k[0])
    return _EY[k]
# ------------------------------------------------------------------ status corner, POV frame, HUD
_ST = {}
def status(n, visa, frm=None, lit=0.0, at=(64, 742)):
    key = (n, visa, frm, round(lit, 1), at)
    if key in _ST: return _ST[key]
    segs = ['钱够', 'colon'] + ([('old', frm), '天', 'arrow'] if frm else []) + [('new', n), '天', 'dot', '签证', 'colon', ('new', visa), '天']
    x, y, hgt = at[0], at[1], 76; f = font('heavy', 46)
    def dr(im, d):
        wtot = 84
        for s_ in segs: wtot += {'colon': 30, 'dot': 48, 'arrow': 64}.get(s_) if isinstance(s_, str) and s_ in ('colon', 'dot', 'arrow') else d.textlength(s_ if isinstance(s_, str) else s_[1], font=f) + 2
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 225), outline=GOLD if lit < 0.5 else (255, 120, 90, 255), width=3 if lit < 0.5 else 6)
        draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84; cy = y + hgt / 2; first = True
        for s_ in segs:
            if s_ == 'colon': dot(d, cx + 12, cy - 11, 5, HTXT); dot(d, cx + 12, cy + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, cy + 1, 6, GOLD); cx += 48
            elif s_ == 'arrow':
                d.line([(cx + 10, cy), (cx + 48, cy)], fill=(255, 120, 90, 255), width=6); d.line([(cx + 34, cy - 13), (cx + 50, cy), (cx + 34, cy + 13)], fill=(255, 120, 90, 255), width=6, joint='curve'); cx += 64
            elif isinstance(s_, tuple):
                col = (165, 145, 110, 255) if s_[0] == 'old' else GOLD
                if s_[0] == 'new' and first and frm: col = (255, 120, 90, 255)
                if s_[0] == 'new': first = False
                d.text((cx, cy), s_[1], font=f, fill=col, anchor='lm'); cx += d.textlength(s_[1], font=f) + 2
            else: d.text((cx, cy), s_, font=f, fill=HTXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    _ST[key] = rgba_layer(dr); return _ST[key]
def pov(img, st): return glow_layer(comp(img * (1 - LENSV), POVLAY), st, 1.0, 0.5)

HUD_BAI = P(1150, 96, 700, [['老师父', ' ×1', ('dot',), ('c', '非卖品', RED)]], 'old master, 1. Not for sale.', sz=60, rh=84)
STAT1 = status('1', '42')
# ------------------------------------------------------------------ cards
def box(d, x, y, w, h):
    d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
def _day(im, d):
    x, y, w, h = 1240, 60, 620, 196; box(d, x, y, w, h); f, g = font('heavy', 74), font('heavy', 48); cx, cy = x + 40, y + 66
    d.text((cx, cy), '星期一', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('星期一', font=f) + 32; dot(d, cx, cy + 2, 8, GOLDT); d.text((cx + 32, cy), '早上', font=f, fill=GOLDT, anchor='lm'); d.text((x + 42, y + 146), '还在火车上', font=g, fill=DARK, anchor='lm')
CARD_DAY = rgba_layer(_day)
CARD_SHOU = word_card(50, 330, 760, '收不了', 'shōu bu liǎo', "can't pull them in", hsz=118, h=210)
def order_card(lit):
    """what his head does with 低头: first the wrong word, then the right one."""
    def dr(im, d):
        x, y, w, h = 1196, 150, 664, 330; box(d, x, y, w, h); d.line([(x + 30, y + 165), (x + w - 30, y + 165)], fill=(225, 215, 200, 255), width=3)
        for i, (n, z, p, e) in enumerate((('1', '地图', 'dìtú', 'map'), ('2', '低头', 'dī tóu', 'duck!'))):
            cy = y + 84 + i * 162; on = i < lit; c = GOLDT if on else (205, 198, 188, 255); dk = DARK if on else (190, 182, 174, 255)
            d.ellipse([x + 28, cy - 34, x + 96, cy + 34], fill=c); d.text((x + 62, cy - 1), n, font=font('heavy', 46), fill=(255, 255, 255, 255), anchor='mm'); d.text((x + 124, cy), z, font=font('heavy', 104), fill=c, anchor='lm')
            d.text((x + 372, cy - 28), p, font=font('song', 46), fill=dk, anchor='lm'); d.text((x + 372, cy + 32), e, font=font('song', 36), fill=dk, anchor='lm')
    return rgba_layer(dr)
ORD = [None, order_card(1), order_card(2)]
def ying_card(bad, bad_py, bad_en):
    def dr(im, d):
        x, y, w, h = 50, 170, 800, 400; box(d, x, y, w, h); d.line([(x + 30, y + 200), (x + w - 30, y + 200)], fill=(225, 215, 200, 255), width=3)
        for i, (z, p, e, c, dk) in enumerate((('赢', 'yíng', 'to win', GOLDT, DARK), (bad, bad_py, bad_en, GREY, MID))):
            cy = y + 100 + i * 200; d.text((x + 40, cy), z, font=font('heavy', 140), fill=c, anchor='lm'); d.text((x + 214, cy - 38), p, font=font('song', 62), fill=dk, anchor='lm'); d.text((x + 214, cy + 40), e, font=font('song', 48), fill=dk, anchor='lm')
            (_check if i == 0 else _cross)(d, x + w - 106, cy - 32, 62)
    return rgba_layer(dr)
CARD_YING = ying_card('鹰', 'yīng', 'eagle') if BILI else ying_card('硬', 'yìng', 'hard (yes, that)')
def _zhan(im, d):
    x, y, w, h = 768, 36, 596, 330; box(d, x, y, w, h); d.line([(x + w / 2, y + 30), (x + w / 2, y + 236)], fill=(225, 215, 200, 255), width=3)
    for i, (z, e) in enumerate((('站', 'to stand'), ('战', 'to fight'))):
        cx = x + w * (0.25 + 0.5 * i); d.text((cx, y + 84), z, font=font('heavy', 128), fill=GOLDT, anchor='mm'); d.text((cx, y + 178), 'zhàn', font=font('song', 48), fill=DARK, anchor='mm'); d.text((cx, y + 226), e, font=font('song', 34), fill=MID, anchor='mm')
    d.rounded_rectangle([x + 130, y + 260, x + w - 130, y + 312], 26, fill=(230, 180, 70, 255)); d.text((x + w / 2, y + 285), 'the same sound', font=font('song', 34), fill=(60, 36, 10, 255), anchor='mm')
CARD_ZHAN = rgba_layer(_zhan)
def _title(im, d):
    f = font('heavy', 206); k = dict(font=f, fill=(255, 205, 90, 255), anchor='lm', stroke_width=16, stroke_fill=(24, 12, 8, 255)); a, b = '第7集', '《踢馆》'; wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x = (W - (wa + 90 + wb - 162)) / 2
    d.text((x, 640), a, **k)
    for y in (596, 690): dot(d, x + wa + 44, y, 34, (24, 12, 8, 255)); dot(d, x + wa + 44, y, 19, (255, 205, 90, 255))
    d.text((x + wa + 90 - 62, 640), b, **k); d.text((W / 2, 806), 'Episode 7: "Kicking the Gym"', font=font('heavy', 56), fill=(255, 250, 240, 255), anchor='mm', stroke_width=8, stroke_fill=(24, 12, 8, 255))
TITLE = rgba_layer(_title)
def _rec(r):
    def dr(im, d):
        d.rounded_rectangle([54, 50, 254, 122], 36, fill=(10, 10, 12, 170)); d.ellipse([92 - r, 86 - r, 92 + r, 86 + r], fill=(235, 45, 40, 255)); d.text((124, 86), 'REC', font=font('heavy', 38), fill=(255, 255, 255, 255), anchor='lm')
    return rgba_layer(dr)
RECS = [_rec(r) for r in (14, 15.5, 17)]
def rec(img, t): return comp(img, RECS[1 + int(round(math.sin(twos(t) * 6)))])
# ------------------------------------------------------------------ shots
def cam(src, name, u, t, sh=(0, 0), still=False):
    a, b = C[name]; r, s = (0, (0, 0)) if still else sway(t)
    img, M = view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1])); return lite(img), M
def talk(k, t, *ids): return IM[k + '_o'] if any(flap(i, t) for i in ids) else IM[k]
def S_wake(t, t0):
    op = t < 0.10 or flap('01', t); tr = 0 if t < L['01'] + 0.9 else 1.6; j = math.sin(fr(twos(t)) * 2.6) * tr                                            # the legs shake: a tiny whole-frame tremble
    img, M = cam(IM['wake_o' if op else 'wake'], 'wake', U('wake', t), t, sh=(0, j)); u = clamp01(t / 1.9); x, y = pt(M, 1262 - 3 * u, 398 + 74 * u ** 1.5)       # sweat: on the skin of his temple, source px
    return rec(sweat_drop(img, x, y, 17 * M[0, 0]), t)
def tremble(img, M, pts, t, s):
    m = np.zeros((H, W), np.float32); f = (fr(twos(t)) // 2) % 2
    for (x, y, sg) in pts:
        for k in (0, 1):
            q = [pt(M, x + sg * (k * 13 + 3 * math.sin(i * 1.5 + f * 3.1)), y - s + i * s / 5) for i in range(11)]; cv2.polylines(m, [np.int32(q)], False, 1.0, 5, cv2.LINE_AA)
    return over(over(img, np.array([0.08, 0.08, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)) * 0.7), np.ones(3, np.float32), m)
def S_wide(t, t0):
    img, M = cam(IM['wide'], 'wide', U('wide', t), t); return card_in(rec(tremble(img, M, [(496, 672, -1), (1048, 672, 1)], t, 34), t), CARD_DAY, t, CARD1, (1550, 158))
def S_film(t, t0): return rec(cam(talk('siyu_film', t, '02'), 'film', U('film', t), t)[0], t)
def S_trol(t, t0):
    k = ease_out((t - t0) / 0.34); r, s = sway(t); u = U('trol', t); j = shake(t, STOP, 12, 0.3, 4)
    return rec(lite(view(talk('trolley', t, '03'), lerp(660, 768, k), lerp(440, 455, u), lerp(1.16, 1.06, k) + 0.05 * u, rot=r, sh=(s[0] + j[0], s[1] + j[1]))[0]), t)
def S_eyes(t, t0):
    tl = twos(t); dx = -21 * ease_out((tl - LOOK_L) / 0.13)
    if tl > CARD4 + 1.15: dx = -21 + 21 * ease_out((tl - CARD4 - 1.15) / 0.13)                                                                                 # a look at the trolley, back to us
    if tl > CARD4 + 1.80: dx = -21 * ease_out((tl - CARD4 - 1.80) / 0.13)
    img, M = cam(eyes_img(dx, flap('04', t)), 'eyes', U('eyes', t), t); return card_in(rec(img, t), CARD_SHOU, t, CARD4, (430, 435))
def roll_(t): return 3.2 * math.sin(t * 21) + 2.2 * math.sin(t * 33)
def S_ontr(t, t0):
    u = U('ontr', t); r, s = sway(t); img, M = view(talk('ontrolley', t, '05'), lerp(724, 812, u), 432, lerp(1.055, 1.075, u), rot=r, sh=(s[0], s[1] + roll_(t))); return rec(lite(img), t)
def pov(img, st, dx=0.0): return comp(comp(img * (1 - LENSV * (1 - min(1, abs(dx) / 900))), POVLAY, 1.0, dx=dx), st, 1.0, dx=dx)
def S_pov5(t, t0):
    u = U('pov5', t); r, s = sway(t); img, M = view(IM['povtrolley'], lerp(724, 790, u), lerp(432, 425, u), lerp(1.045, 1.075, u), rot=r, sh=(s[0], s[1] + roll_(t) * 0.8)); img = pov(lite(img), STAT1)
    if t >= HUD5 - 0.2:
        g = 90 * (1 - ease_out((t - HUD5 + 0.2) / 0.18)); x0, y0 = pt(M, *BR[0]); x1, y1 = pt(M, *BR[1]); img = brackets(img, x0 - g, y0 - g, x1 + g, y1 + g, 1.0, 60, th=6)
    return card_in(img, HUD_BAI, t, HUD5, (1500, 160))
BR = ((475, 24), (850, 545))
def S_siyu6(t, t0): return rec(cam(talk('siyu_film', t, '06'), 'siyu6', U('siyu6', t), t)[0], t)
def S_end(t, t0): return rec(cam(talk('baiend', t, '07'), 'end', U('end', t), t)[0], t)
def S_hand(t, t0): return rec(cam(IM['handover'], 'hand', ease_io((t - t0 - 0.25) / 1.0), t)[0], t)
def blur28(img, k=1.0): return cv2.GaussianBlur(img, (0, 0), 28 * k) if k > 0.02 else img
def S_povb(t, t0):
    img, M = cam(IM['baiend'], 'povb', U('povb', t), t); k = ease_io((t - HUDOFF) / 0.40); img = blur28(img, smooth((t - HUDOFF - 0.05) / 0.40)); return pov(img, STAT1, -2100 * k * k) if k < 1 else img
def S_swing(t, t0):
    u = U('swing', t); r, s = sway(t); k = ease_out((t - L['09'] - 0.35) / 0.3); return blur28(lite(view(IM['baiswing'], lerp(860, 940, u), lerp(400, 330, u), lerp(1.20, 1.32, u) + 0.5 * k, rot=r, sh=s)[0]))
def burst(img, x, y, r0, r1, n, seed, col=(1, 1, 1)):
    g = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    for i in range(n):
        a = math.pi * (1.0 + (i + g.uniform(-0.25, 0.25)) / n); q = r1 * g.uniform(0.7, 1.1); c, s = math.cos(a), math.sin(a); w_ = g.uniform(5, 11); cv2.fillConvexPoly(m, np.int32([[x + c * r0 - s * w_, y + s * r0 + c * w_], [x + c * r0 + s * w_, y + s * r0 - c * w_], [x + c * q, y + s * q]]), 1.0, cv2.LINE_AA)
    return over(over(img, np.array([0.1, 0.05, 0.05], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8)) * 0.8), np.array(col, np.float32), m)
def S_whack(t, t0):
    j = shake(t, t0, 34, 0.42, 9, 24); img, M = cam(IM['whack'], 'whack', U('whack', t), t, sh=j); x, y = pt(M, 345, 196)
    if t - t0 < 0.05: m, c = focus_lines(t, 120, (0.30, 0.30), (1, 1, 1), 0.9, 5, cx=x, cy=y); return rec(over(np.clip(img * 1.25, 0, 1), c, m), t)
    return rec(burst(img, x, y, 150, 240 + 40 * ((fr(twos(t)) // 2) % 2), 8, fr(twos(t)) // 4, (1, 0.93, 0.6)) if t - t0 < 0.5 else img, t)
def S_duck(t, t0):
    k = ease_out((t - t0) / 0.22); u = U('duck', t); r, s = sway(t); return rec(lite(view(IM['duck'], lerp(700, 768, u), lerp(440, 478, k), lerp(1.12, 1.0, k) + 0.03 * u, rot=r, sh=s)[0]), t)
def S_expl(t, t0):
    img = rec(cam(talk('explain', t, '11'), 'expl', U('expl', t), t)[0], t)
    if t < LOW: return card_in(img, ORD[1], t, MAP, (1528, 315))
    return comp(img, ORD[2], 1.0, scale=1 + 0.05 * math.exp(-(t - LOW) * 9), cx=1528, cy=315)
def S_edit(t, t0): return rec(cam(talk('siyu_edit', t, '12'), 'edit', U('edit', t), t)[0], t)
def S_fist(t, t0): return rec(cam(talk('fist', t, '13'), 'fist', U('fist', t), t)[0], t)
def S_fistp(t, t0):
    j = shake(t, t0, 16, 0.4, 3); u = U('fistp', t); img, M = view(talk('fist', t, '13'), 763, 270, 1.62 + 0.10 * u, sh=j); m, c = focus_lines(t, 90, (0.62, 0.62), (1, 1, 1), 0.85, 7); return rec(over(lite(img), c, m), t)
def S_heads(t, t0): return rec(cam(IM['heads'], 'heads', U('heads', t), t, sh=(0, 46 * math.exp(-(t - t0) * 14) * math.cos((t - t0) * 40)))[0], t)
def S_look(t, t0): return card_in(rec(cam(talk('look', t, '14'), 'look', U('look', t), t)[0], t), CARD_YING, t, CARD14, (450, 370))
def S_fist2(t, t0): return rec(cam(IM['fist'], 'fist2', U('fist2', t), t)[0], t)
def S_feet(t, t0): j = shake(t, TAP1, 7, 0.2, 2); return card_in(rec(cam(IM['feetl'], 'feet', U('feet', t), t, sh=j)[0], t), CARD_ZHAN, t, t0, (1066, 200))
def S_feet2(t, t0): j = shake(t, TAP2, 7, 0.2, 5); return comp(rec(cam(IM['feetr'], 'feet2', U('feet2', t), t, sh=j)[0], t), CARD_ZHAN)
def S_hit(t, t0): return rec(cam(talk('baiend', t, '15'), 'hit', U('hit', t), t)[0], t)
def stand(t):
    k = t - JOLT; e = math.exp(-max(0, k) * 3.6); sh = (44 * e * math.cos(k * 19), 22 * e * math.sin(k * 27)) if k >= 0 else (0, 0); u = clamp01((t - STAND0) / (T_END - STAND0)); r, s = sway(t)      # the whole picture lurches; he is as straight as before
    return lite(view(IM['stand'], 768, lerp(478, 474, u), lerp(1.045, 1.07, u), rot=1.6 * e * math.sin(k * 15) + r, sh=(sh[0] + s[0], sh[1] + s[1]))[0])
def S_stand(t, t0): return rec(stand(t), t)
def S_title(t, t0):
    k = ease_out((t - t0) / 0.16); j = shake(t, t0 + 0.12, 14, 0.35, 8); img = stand(t); g = np.clip((np.arange(H) - 330) / 260.0, 0, 1)[:, None, None].astype(np.float32); img = img * (1 - 0.55 * k * g); return comp(img, TITLE, min(1, k * 1.6), dx=j[0], dy=j[1], scale=1.7 - 0.7 * k + 0.012 * (t - t0), cx=W / 2, cy=680)
