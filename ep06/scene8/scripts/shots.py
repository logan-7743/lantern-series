# ------------------------------------------------------------------ measured on the drawings (source px)
C = {   # camera moves: (centre x, centre y, zoom) at the start and the end of the shot
 'wide': ((768, 470, 1.03), (800, 450, 1.13)), 'siyu': ((740, 470, 1.06), (725, 460, 1.13)), 'spies': ((775, 440, 1.03), (800, 420, 1.17)),
 'gym': ((768, 440, 1.02), (850, 440, 1.12)), 'gymc': ((768, 596, 1.03), (768, 590, 1.07)), 'gymd': ((768, 590, 1.07), (768, 580, 1.14)),
 'sleep': ((640, 430, 1.16), (615, 415, 1.30)), 'old': ((768, 300, 1.85), (768, 285, 2.02)), 'refl': ((830, 440, 1.05), (832, 420, 1.17)), 'face': ((768, 450, 1.03), (758, 430, 1.13)),
 'away': ((768, 432, 1.02), (790, 425, 1.09)), 'smile': ((610, 440, 1.32), (590, 428, 1.52))}
IM['siyu_phone_o'] = patch_on(IM['siyu_phone'], 'siyu_open'); IM['spies_o'] = patch_on(IM['spies'], 'spies_open'); IM['logan_face_o'] = patch_on(IM['logan_face'], 'face_open')
IM['shut'] = patch_on(patch_on(IM['siyu_sleep'], 'eye_open'), 'smile_open'); IM['shut_o'] = patch_on(IM['shut'], 'talk_open')
GLASS = {'wide': [[(0, 60), (180, 130), (180, 300), (0, 330)], [(1000, 200), (1240, 130), (1536, 90), (1536, 300), (1000, 290)]],       # the dark window panes: town lights go by behind them
         'stance': [[(0, 20), (180, 60), (180, 250), (0, 270)], [(1290, 60), (1536, 50), (1536, 270), (1290, 250)]],
         'siyu': [[(0, 0), (275, 0), (262, 560), (200, 690), (0, 800)]], 'sleep': [[(0, 0), (300, 0), (285, 540), (220, 660), (0, 860)]], 'refl': [[(215, 0), (1400, 0), (1385, 890), (240, 830)]]}
HEAD = [(600, 60), (1050, 60), (1060, 480), (1380, 700), (1400, 900), (380, 900), (400, 740), (640, 560)]        # his reflection: the lights go by behind it
def sway(t):
    """the carriage: the whole picture rolls a little, with a small tick at every rail joint (camera only)."""
    j = (t - 0.2) % 1.24; k = 3.0 * math.exp(-j * 9) * math.cos(j * 40)
    return 0.32 * math.sin(2 * math.pi * t / 3.1), (6.5 * math.sin(2 * math.pi * t / 3.1 + 0.5) + 2.0 * math.sin(5.3 * t), 3.0 * math.sin(2 * math.pi * t / 1.9) + k)
def cam(src, name, u, t, sh=(0, 0), still=False):
    a, b = C[name]; r, s = (0, (0, 0)) if still else sway(t)
    return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u), rot=r, sh=(s[0] + sh[0], s[1] + sh[1]))
_XX = np.arange(W, dtype=np.float32)[None, :]; _YY = np.arange(H, dtype=np.float32)[:, None]
SWEEPS = [0.9, 3.7, 6.3, 9.3, 12.0, 14.6, 17.6, 20.9, 23.8, 26.9, 39.6, 41.7, 43.5, 45.3, 46.7, 48.3, 50.6, 53.0, 55.6, 58.2, 61.0, 63.6, 66.3, 68.4]
def sweep(img, t, a=0.30):
    """a lamp by the track goes past: one soft slanted bar of light crosses the carriage, right to left."""
    for t0 in SWEEPS:
        u = (t - t0) / 0.75
        if 0 <= u <= 1:
            x = lerp(W + 500, -500, u); d = (_XX - x + (_YY - H / 2) * 0.25) / 210.0
            g_ = np.exp(-d * d)[..., None] * a; b_ = np.clip(img, 0, 1); img = b_ + b_ * (1 - b_) ** 1.5 * g_ * 2.6 + g_ * 0.04 * np.array([1.0, 0.9, 0.7], np.float32) * (1 - b_)      # skin and paper never burn out
    return img
def town(img, M, t, key, a=1.0, speed=1100, thr=0.20):
    """far lights of the towns the train passes, sliding across the dark glass only."""
    m = np.zeros((H, W), np.float32)
    for q in GLASS[key]: cv2.fillPoly(m, [np.int32([pt(M, *p) for p in q])], 1.0)
    m *= np.clip((thr - img.max(2)) / 0.06, 0, 1) if key != 'refl' else 1.0; m = cv2.GaussianBlur(m, (0, 0), 1.5)
    if key == 'refl': cv2.fillPoly(m, [np.int32([pt(M, *p) for p in HEAD])], 0.0); m = cv2.GaussianBlur(m, (0, 0), 6)
    L_ = np.zeros((H, W, 3), np.float32); r = np.random.default_rng(12); y0 = pt(M, 0, 250 if key != 'refl' else 505)[1]
    for i in range(16):
        sp = speed * r.uniform(0.5, 1.3); per = (W + 700) / sp; x = W + 300 - ((t + r.uniform(0, per)) % per) * sp; y = y0 + r.normal(0, 26); s_ = r.uniform(2.5, 6.5); c = ((1.0, 0.75, 0.4), (1.0, 0.9, 0.7), (0.7, 0.85, 1.0))[i % 3]
        cv2.line(L_, (int(x), int(y)), (int(x + sp / FPS * 0.9), int(y)), c, int(s_), cv2.LINE_AA)
    return np.clip(img + cv2.GaussianBlur(L_, (0, 0), 2.2) * m[..., None] * a, 0, 1)
# ------------------------------------------------------------------ cards
def day_card(x, y, w, h=196):
    def dr(im, d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        f, g = font('heavy', 74), font('heavy', 48); cx = x + 36; cy = y + 66
        d.text((cx, cy), '星期天', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('星期天', font=f) + 34; dot(d, cx, cy + 2, 8, GOLDT); d.text((cx + 34, cy), '夜里', font=f, fill=GOLDT, anchor='lm')
        cx = x + 38; cy = y + 146; d.text((cx, cy), '成都', font=g, fill=DARK, anchor='lm'); cx += d.textlength('成都', font=g) + 18
        d.line([(cx, cy), (cx + 52, cy)], fill=DARK, width=6); d.line([(cx + 34, cy - 14), (cx + 54, cy), (cx + 34, cy + 14)], fill=DARK, width=6, joint='curve'); cx += 74
        d.text((cx, cy), '新海', font=g, fill=DARK, anchor='lm'); cx += d.textlength('新海', font=g) + 30; dot(d, cx, cy + 2, 6, DARK); d.text((cx + 28, cy - 1), '23:54', font=font('hira', 48), fill=DARK, anchor='lm')
    return rgba_layer(dr)
CARD_DAY = day_card(1262, 64, 600)
CARD_MABU = word_card(56, 60, 640, '马步', 'mǎbù', 'horse stance', hsz=112)
CARD_TIP = word_card(1176, 330, 690, '打赏', 'dǎshǎng', 'a tip from a viewer', hsz=112)
# ------------------------------------------------------------------ status corner: 钱够：N天 · 签证：43天  (x=64, y=742, h=76), copied from ep06/scene1
_ST = {}
def status(n, frm=None, lit=0.0, at=(64, 742)):
    key = (n, frm, round(lit, 1), at)
    if key in _ST: return _ST[key]
    segs = ['钱够', 'colon'] + ([('old', frm), '天', 'arrow'] if frm else []) + [('new', n), '天', 'dot', '签证', 'colon', ('new', '43'), '天']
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
HUD_E1 = P(1290, 96, 560, [['吃饭的人', ('colon',), '2']], 'people eating: 2', sz=56, rh=80)
HUD_E2 = P(1290, 96, 560, [['吃饭的人', ('colon',), '2', ('arr',), ('c', '3', RED)]], 'people eating: 2, now 3', sz=56, rh=80)
HUD_Q = P(92, 520, 440, [['预测', ('colon',), ('c', '？？？', RED)]], 'prediction: ???', sz=56, rh=80)
HUD_T = P(1130, 420, 700, [['机票', ('colon',), ('pct', '$1,480')], [('c', '你没有', RED)]], 'flight: $1,480. You do not have it.', sz=62, rh=88, icon=False)
# ------------------------------------------------------------------ phone screens
UT = 1908                                                                    # the tall screen in his hand (gen/hand.png: 384 x 814 px)
TW = lambda d, s, f: d.textlength(s, font=f)
def wrap(d, s, f, w):
    out, cur = [], ''
    for wd in s.split(' '):
        if d.textlength((cur + ' ' + wd).strip(), font=f) > w: out.append(cur); cur = wd
        else: cur = (cur + ' ' + wd).strip()
    return out + [cur]
def hms(n): return f'00:{n // 60:02d}:{n % 60:02d}'
def ui_live(k=0.0, spend=0.0):
    """丝雨's phone when the live stream is over.  k = how far the follower count has run."""
    im = Image.new('RGB', (UW, UH), (18, 20, 28)); d = ImageDraw.Draw(im, 'RGBA'); w = (244, 244, 248); g = (150, 154, 168); gold = (255, 205, 90)
    d.text((UW / 2, 104), '直播结束', font=font('heavy', 84), fill=w, anchor='mm'); d.text((UW / 2, 176), 'live stream ended', font=font('song', 38), fill=g, anchor='mm')
    def row(y, zh, en, val, col=w, sz=92):
        d.rounded_rectangle([44, y, UW - 44, y + 210], 30, fill=(34, 37, 50)); d.text((84, y + 78), zh, font=font('heavy', 56), fill=w, anchor='lm'); d.text((84, y + 150), en, font=font('song', 36), fill=g, anchor='lm')
        if val: d.text((UW - 84, y + 105), val, font=font('heavy', sz), fill=col, anchor='rm')
    row(228, '最高在线', 'peak viewers', '11.8万'); row(462, '打赏', 'tips', '￥1,035', gold, 112)
    d.rounded_rectangle([44, 696, UW - 44, 906], 30, fill=(34, 37, 50)); d.text((84, 752), '粉丝', font=font('heavy', 56), fill=w, anchor='lm'); dot(d, 84 + TW(d, '粉丝', font('heavy', 56)) + 28, 754, 6, w); d.text((84 + TW(d, '粉丝', font('heavy', 56)) + 56, 752), '本周', font=font('heavy', 56), fill=w, anchor='lm')
    d.text((UW - 84, 752), 'followers, this week', font=font('song', 34), fill=g, anchor='rm'); f = font('heavy', 76); d.text((84, 846), '+3,100', font=f, fill=g, anchor='lm'); x = 84 + TW(d, '+3,100', f) + 26
    d.line([(x, 848), (x + 74, 848)], fill=gold, width=9); d.line([(x + 50, 826), (x + 76, 848), (x + 50, 870)], fill=gold, width=9, joint='curve'); d.text((x + 104, 846), f'+{int(3100 + 9500 * k):,}', font=f, fill=gold, anchor='lm')
    if spend > 0:
        dy = int(26 * (1 - spend)); d.rounded_rectangle([44, 946 + dy, UW - 44, 1150 + dy], 30, fill=(74, 28, 28, int(255 * spend)), outline=(255, 120, 90, int(255 * spend)), width=5); f = font('heavy', 62); y = 1022 + dy; c = (255, 226, 214, int(255 * spend)); x = 84
        d.text((x, y), '支出', font=f, fill=c, anchor='lm'); x += TW(d, '支出', f); dot(d, x + 16, y - 14, 6, c); dot(d, x + 16, y + 16, 6, c); x += 36; d.text((x, y), '火车票 ×3', font=f, fill=c, anchor='lm'); d.text((UW - 84, y), '￥1,035', font=f, fill=(255, 140, 110, int(255 * spend)), anchor='rm')
        d.text((84, 1102 + dy), 'spent: three train tickets, standing', font=font('song', 36), fill=(220, 180, 170, int(255 * spend)), anchor='lm')
    return im
def ui_call(t, ended=False):
    """瘦哥's phone (same screen as ep05 scene 5): 通话中 · 老板, then 通话结束."""
    im = Image.new('RGB', (UW, UH), (16, 18, 24)); d = ImageDraw.Draw(im); cx = UW / 2
    d.ellipse([cx - 120, 190, cx + 120, 430], fill=(52, 56, 68)); d.ellipse([cx - 44, 236, cx + 44, 324], fill=(110, 116, 132)); d.pieslice([cx - 86, 330, cx + 86, 500], 180, 360, fill=(110, 116, 132))
    d.text((cx, 520), '老板', font=font('heavy', 96), fill=(245, 245, 250), anchor='mm')
    if ended: d.text((cx, 640), '通话结束', font=font('heavy', 62), fill=(235, 90, 80), anchor='mm')
    else:
        f = font('heavy', 56); tw = d.textlength('通话中', font=f); d.text((cx - 86, 640), '通话中', font=f, fill=(120, 220, 140), anchor='mm'); sec = 12 + int(max(0, t - CALL0)); d.text((cx + tw / 2 - 30, 640), f'01:{sec:02d}', font=font('hira', 50), fill=(190, 196, 210), anchor='lm')
        talk = flap('04', t) or flap('04', t - 0.09); r = np.random.default_rng(int(twos(t) * 24))
        for i in range(21): hh = (10 + 70 * r.uniform() * math.sin(math.pi * (i + 0.5) / 21)) if talk else 6; d.rounded_rectangle([cx - 250 + i * 24, 790 - hh, cx - 250 + i * 24 + 12, 790 + hh], 6, fill=(255, 205, 90))
    d.ellipse([cx - 70, 930, cx + 70, 1070], fill=(90, 92, 100) if ended else (228, 60, 56)); d.rounded_rectangle([cx - 40, 990, cx + 40, 1012], 10, fill=(255, 255, 255)); return im
def ui_rex(stage):
    im = Image.new('RGB', (UW, UH), (14, 15, 20)); d = ImageDraw.Draw(im); d.rectangle([0, 0, UW, 190], fill=(24, 26, 34)); d.text((UW / 2, 112), 'Rex', font=font('heavy', 76), fill=(255, 205, 90), anchor='mm'); d.line([(74, 84), (46, 112), (74, 140)], fill=(150, 156, 170), width=9, joint='curve')
    d.ellipse([40, 260, 140, 360], fill=(120, 92, 36)); d.text((90, 309), 'R', font=font('heavy', 62), fill=(255, 240, 200), anchor='mm'); f = font('heavy', 82); w = (240, 240, 245)
    d.rounded_rectangle([170, 260, 830, 680], 40, fill=(40, 43, 56))
    for i, s in enumerate(('下周不是切磋。', '打断点什么。', '直播。')): d.text((214, 340 + i * 128), s, font=f, fill=w if i != 1 else (255, 130, 100), anchor='lm')
    if stage > 0: d.rounded_rectangle([170, 730, 760, 900], 40, fill=(40, 43, 56)); d.text((214, 814), '合同第9条。', font=f, fill=w, anchor='lm')
    return im
def ui_page(n, banner=0.0, pulse=0.0, roll=-1.0, spin=-1.0):
    """the fare page, tall.  n = seconds left; roll 0..1 = the price turning over; banner 0..1 = Mum's message sliding in over the top."""
    im = Image.new('RGB', (UW, UT), (238, 242, 248)); d = ImageDraw.Draw(im, 'RGBA'); blue = (38, 96, 190); red = (200, 48, 40); dead = n <= 0
    d.rectangle([0, 0, UW, 170], fill=blue); d.line([(80, 74), (52, 104), (80, 134)], fill=(255, 255, 255), width=10, joint='curve')
    d.rounded_rectangle([40, 290, UW - 40, 1100], 36, fill=(255, 255, 255), outline=(212, 218, 228), width=3); f = font('heavy', 104); y = 376
    d.text((84, y), '新海', font=f, fill=(34, 38, 48), anchor='lm'); d.text((UW - 84, y), '爱荷华', font=f, fill=(34, 38, 48), anchor='rm'); a, b = 84 + TW(d, '新海', f) + 34, UW - 84 - TW(d, '爱荷华', f) - 34; d.line([(a, y + 4), (b, y + 4)], fill=blue, width=11); d.line([(b - 32, y - 26), (b, y + 4), (b - 32, y + 34)], fill=blue, width=11, joint='curve')
    d.rounded_rectangle([84, 462, 264, 542], 40, fill=(226, 236, 252)); d.text((174, 501), '单程', font=font('heavy', 54), fill=blue, anchor='mm'); d.text((290, 503), 'one way, Xinhai to Iowa', font=font('song', 40), fill=(120, 124, 134), anchor='lm')
    pr = Image.new('RGB', (UW - 120, 250), (255, 255, 255)); p = ImageDraw.Draw(pr); q = ease_io(roll) if roll >= 0 else 0; cx = (UW - 120) / 2                              # the price: a counter that turns over inside its own window
    if q < 1: p.text((cx, 125 - 260 * q), '$900', font=font('hira', 190), fill=(214, 84, 32), anchor='mm')
    if roll >= 0: p.text((cx, 125 + 260 * (1 - q)), '$1,480', font=font('hira', 190), fill=red, anchor='mm')
    im.paste(pr, (60, 580)); d.line([(84, 850), (UW - 84, 850)], fill=(222, 226, 234), width=3)
    if roll >= 1:
        g = font('hira', 72); w0 = TW(d, '$900', g); x = UW / 2 - w0 / 2; d.text((x, 960), '$900', font=g, fill=(150, 154, 164), anchor='lm'); d.line([(x - 12, 962), (x + w0 + 12, 962)], fill=red, width=8); d.text((UW / 2, 1046), 'offer ended', font=font('song', 42), fill=(150, 90, 84), anchor='mm')
    else:
        g, h_ = font('heavy', 76), font('hira', 112); w1, w2 = TW(d, '剩余', g), TW(d, '00:00:00', h_); x = UW / 2 - (w1 + 34 + w2) / 2; col = red if n < 60 else (34, 38, 48); d.text((x, 942), '剩余', font=g, fill=col, anchor='lm')
        dw = max(TW(d, str(i), h_) for i in range(10)); cw = TW(d, ':', h_); x += w1 + 34
        for ch in hms(n): ww = cw if ch == ':' else dw; d.text((x + ww / 2, 940), ch, font=h_, fill=col, anchor='mm'); x += ww
        d.text((UW / 2, 1046), 'time left at this price', font=font('song', 42), fill=(120, 124, 134), anchor='mm')
    bc = (255, 196, 60) if not dead else (196, 200, 208); d.rounded_rectangle([70, 1150, UW - 70, 1330], 90, fill=bc, outline=(222, 150, 20) if not dead else (170, 174, 184), width=int(6 + 8 * pulse)); d.text((300, 1240), '预订', font=font('heavy', 104), fill=(84, 48, 8) if not dead else (240, 240, 244), anchor='mm'); d.text((300, 1378), 'book', font=font('song', 44), fill=(120, 124, 134), anchor='mm')
    for i in range(3): d.rounded_rectangle([84, 1470 + i * 84, UW - (120, 260, 400)[i], 1500 + i * 84], 15, fill=(216, 222, 232))
    if spin >= 0:
        d.rectangle([0, 170, UW, UT], fill=(238, 242, 248, 170)); a = (spin * 900) % 360; d.arc([UW / 2 - 80, 600, UW / 2 + 80, 760], a, a + 270, fill=blue, width=18)
    if banner > 0:
        y = int(-280 + 306 * back_out(banner, 1.1)); d.rounded_rectangle([24, y + 8, UW - 24, y + 268], 44, fill=(0, 0, 0, 70)); d.rounded_rectangle([20, y, UW - 20, y + 260], 44, fill=(252, 252, 254), outline=(206, 208, 216), width=3)
        d.rounded_rectangle([52, y + 40, 122, y + 110], 18, fill=(70, 200, 110)); d.rounded_rectangle([66, y + 58, 108, y + 88], 9, fill=(255, 255, 255)); d.polygon([(74, y + 84), (74, y + 100), (90, y + 86)], fill=(255, 255, 255))
        d.text((146, y + 74), '妈妈', font=font('heavy', 58), fill=(34, 34, 40), anchor='lm'); f = font('hira', 50); d.text((52, y + 150), "Dad's still up. Just say", font=f, fill=(40, 40, 48), anchor='lm'); d.text((52, y + 212), 'the word, honey.', font=f, fill=(40, 40, 48), anchor='lm')
    return im
MSG_ME = 'Not tonight, Mom. I found a coach. He sleeps standing up.'; REP = ["OK honey. Dad'll keep watching fares.", '...Is the coach a horse?']
def ui_chat(typed=None, sent=0.0, reply=0, caret=False):
    """his chat with 妈妈.  typed = text in the box; sent 0..1 = his bubble rising; reply 0 none, 1 typing dots, 2 the answer."""
    im = Image.new('RGB', (UW, UH), (238, 238, 242)); d = ImageDraw.Draw(im); f = font('hiral', 56)
    y = 230
    def bub(lines, y, me=False, col=(255, 255, 255), f=f):
        w = max(TW(d, s, f) for s in lines) + 76; h = 76 * len(lines) + 44; x = UW - 40 - w if me else 170
        d.rounded_rectangle([x, y, x + w, y + h], 38, fill=(150, 226, 130) if me else col, outline=(130, 206, 112) if me else (216, 216, 222), width=3)
        for i, s in enumerate(lines): ell_text(d, x + 38, y + 60 + i * 76, s, f, (30, 34, 34))
        return y + h
    def face(y): d.ellipse([40, y, 140, y + 100], fill=(232, 150, 140)); d.text((90, y + 49), '妈', font=font('heavy', 56), fill=(255, 255, 255), anchor='mm')
    face(y); y = bub(["Dad's still up. Just say", 'the word, honey.'], y) + 34
    if sent > 0:
        y1 = bub(wrap(d, MSG_ME, f, 610), int(y + 420 * (1 - ease_out(sent))), True) + 34
        if reply == 1:
            face(y1); d.rounded_rectangle([170, y1, 400, y1 + 100], 40, fill=(255, 255, 255), outline=(216, 216, 222), width=3)
            for i in range(3): dot(d, 235 + i * 50, y1 + 50 - (12 if i == REPTICK[0] else 0), 12, (150, 150, 158))
        if reply == 2: face(y1); y2 = bub(wrap(d, REP[0], f, 590), y1) + 22; bub([REP[1]], y2, f=font('hiral', 50))
    if typed is not None:
        d.rectangle([0, 860, UW, UH], fill=(248, 248, 250)); d.line([(0, 860), (UW, 860)], fill=(208, 208, 214), width=3); d.rounded_rectangle([34, 886, UW - 160, 1150], 36, fill=(255, 255, 255), outline=(206, 208, 216), width=3); ls = wrap(d, typed, f, 620) if typed else ['']
        for i, s in enumerate(ls): d.text((68, 940 + i * 76), s, font=f, fill=(30, 30, 36), anchor='lm')
        if caret: x = 72 + TW(d, ls[-1], f); y_ = 940 + (len(ls) - 1) * 76; d.line([(x, y_ - 32), (x, y_ + 32)], fill=(50, 120, 230), width=6)
        d.ellipse([UW - 136, 1040, UW - 36, 1140], fill=(70, 190, 100)); d.line([(UW - 86, 1118), (UW - 86, 1064)], fill=(255, 255, 255), width=10); d.line([(UW - 110, 1088), (UW - 86, 1062), (UW - 62, 1088)], fill=(255, 255, 255), width=10, joint='curve')
        for r_ in range(3):
            for c_ in range(10 - r_): d.rounded_rectangle([20 + r_ * 44 + c_ * 88, 1180 + r_ * 104, 96 + r_ * 44 + c_ * 88, 1270 + r_ * 104], 12, fill=(255, 255, 255), outline=(214, 214, 220), width=2)
    d.rectangle([0, 0, UW, 190], fill=(250, 250, 252)); d.line([(0, 190), (UW, 190)], fill=(214, 214, 220), width=3); d.text((UW / 2, 112), '妈妈', font=font('heavy', 70), fill=(40, 40, 46), anchor='mm'); d.line([(74, 84), (46, 112), (74, 140)], fill=(60, 120, 220), width=9, joint='curve')
    return im
REPTICK = [0]
def ell_text(d, x, y, s, f, col):
    if s.startswith('...'):
        for i in range(3): dot(d, x + 8 + i * 20, y + 16, 5, col)
        x += 62; s = s[3:]
    d.text((x, y), s, font=f, fill=col, anchor='lm')
# ------------------------------------------------------------------ his RIGHT hand: the screen is keyed out of the drawing and the page is mapped in at screen resolution, the thumb stays on top
HAND = {}
for _k in ('hand', 'hand_off'):
    im_ = rd(G + _k + '.png'); g_ = im_[..., 1] - np.maximum(im_[..., 0], im_[..., 2]); a_ = np.clip((g_ - 0.10) / 0.35, 0, 1); ys_, xs_ = np.where(a_ > 0.9)
    rb = np.maximum(im_[..., 0], im_[..., 2]); im_[..., 1] = np.where(cv2.dilate((a_ > 0.02).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0, np.minimum(im_[..., 1], rb * 0.92 + 0.01), im_[..., 1])
    HAND[_k] = (im_, a_, (xs_.min(), ys_.min(), xs_.max() + 1, ys_.max() + 1))
def hand_view(k, ui, cx, cy, z, t):
    im_, a_, (x0, y0, x1, y1) = HAND[k]; r, s = sway(t); img, M = view(im_, cx, cy, z, rot=r, sh=s)
    img = sweep(img, t, 0.10); al = cv2.warpAffine(a_, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; S_ = np.array([[(x1 - x0) / UW, 0, x0], [0, (y1 - y0) / UT, y0], [0, 0, 1]], np.float32); Mu = (np.vstack([M, [0, 0, 1]]) @ S_)[:2]
    u = np.array(ui).astype(np.float32) / 255; k_ = Mu[0, 0]
    if k_ < 0.8: u = cv2.GaussianBlur(u, (0, 0), 0.42 / k_)
    scr = cv2.warpAffine(u, Mu.astype(np.float32), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); UPT = lambda x, y: (Mu[0, 0] * x + Mu[0, 1] * y + Mu[0, 2], Mu[1, 0] * x + Mu[1, 1] * y + Mu[1, 2])
    return img * (1 - al) + scr * al, M, UPT
# ------------------------------------------------------------------ shots
def bgdrift(bg, t): r, s = sway(t); return view(bg, W / 2 + 26 * math.sin(t * 1.1), H / 2, 1.07, rot=r, sh=s)[0]
_yb = np.clip((np.arange(H) - 768) / 70.0, 0, 1); BANDK = (_yb * _yb * (3 - 2 * _yb))[:, None, None].astype(np.float32)
def capband(img):
    """row 6: below the button the picture falls into the dark, brightest parts most, so all four caption lines (from y 842) sit on near-black, never on white glass."""
    return img * (1 - BANDK) + BANDK * img * 0.5 / (1 + 5 * np.clip(img, 0, 1))
def short(ui, wpx, bottom=822, top=20):
    """a chat phone that ends above the captions: same screen, less empty glass under it."""
    return ui.crop((0, 0, UW, int((bottom - top) * (UW + 44) / wpx) - 44))
def phone_shot(t, t0, ui, bgk, bgcam, w=556, cx=960, top=30, rot=-1.5, rise=True, z=0.012, still=False):
    r, s = (0.25 * math.sin(t * 1.3), (3 * math.sin(t * 1.1), 3 * math.sin(t * 1.7))) if still else sway(t); bg = blurred(bgk, bgcam, 18, 0.45); k = back_out(clamp01((t - t0) / 0.22), 1.2) if rise else 1.0
    return phone_over(bgdrift(bg, t) if still else sweep(bgdrift(bg, t), t), ui, cx + s[0] * 1.4, top + s[1] * 1.6 + (1 - k) * 500, w * (1 + z * (t - t0)), rot + r * 1.4)
def S_wide(t, t0):
    img, M = cam(IM['wide'], 'wide', U('wide', t), t); return card_in(town(sweep(img, t), M, t, 'wide'), CARD_DAY, t, CARD1, (1562, 162))
def S_trolley(t, t0):
    k = ease_out((t - t0) / 0.5); r, s = sway(t); u = U('trolley', t); j = shake(t, t0 + 0.18, 9, 0.3, 4)                       # she has just stopped: the last of the roll, a nudge, then a tilt down to the shins
    return sweep(view(IM['trolley'], lerp(720, 768, k), lerp(425, 478, u), lerp(1.13, 1.02, u), rot=r, sh=(s[0] + j[0], s[1] + j[1]))[0], t)
def zzz(img, M, t, x, y, s):
    lay = np.zeros((H, W, 4), np.float32)
    def dr(im, d):
        for i in range(3):
            u = ((t * 0.42) + i / 3) % 1.0; X, Y = pt(M, x + 46 * u + 7 * math.sin(u * 7), y - 88 * u); a = int(255 * math.sin(math.pi * u) ** 0.6); sz = int((s * (0.45 + 0.75 * u)) * M[0, 0])
            d.text((X, Y), 'Z', font=font('hira', max(8, sz)), fill=(236, 240, 255, a), anchor='mm', stroke_width=max(2, sz // 14), stroke_fill=(30, 36, 60, a))
    return comp(img, rgba_layer(dr))
def S_stance(t, t0):
    k = ease_io((t - t0 - 0.10) / 0.85); r, s = sway(t); u = clamp01((t - t0 - 0.9) / (SIYU0 - t0 - 0.9))                                        # from the sleeping face out to the whole stance
    img, M = view(IM['stance'], 768, lerp(265, 524, k), lerp(1.75, 1.003, k) + 0.012 * u, rot=r * 0.8, sh=(s[0], s[1])); img = sweep(img, t); return card_in(zzz(town(img, M, t, 'stance'), M, t, 890, 250, 34), CARD_MABU, t, CARD_MB, (376, 155))
def S_siyu(t, t0): img, M = cam(lids('siyu_phone', t, '02'), 'siyu', U('siyu', t), t); return town(sweep(img, t), M, t, 'siyu')
_LV = {}
def S_ins(t, t0):
    k = round(ease_out((t - t0 - 0.35) / 0.8), 2); sp = round(ease_out((t - SPEND) / 0.18), 2) if t > SPEND else 0.0
    if (k, sp) not in _LV: _LV.clear(); _LV[(k, sp)] = ui_live(k, sp)
    return card_in(phone_shot(t, t0, _LV[(k, sp)], 'siyu_phone', (700, 700, 1.3), 610, 740, 26), CARD_TIP, t, CARD_DS, (1520, 425))
def S_pov(t, t0):
    r, s = sway(t); u = U('pov', t); img, M = view(IM['stance'], 768 + 10 * math.sin(t * 1.4), lerp(500, 470, u), 1.06 + 0.07 * u, rot=r * 1.5, sh=s); img = zzz(town(sweep(img, t), M, t, 'stance'), M, t, 890, 250, 34); lit = 1.0 if TICK <= t < TICK + 0.7 and int((t - TICK) * 8) % 2 == 0 else 0.0
    img = pov(img, status('3') if t < TICK else status('2', '3', lit))
    if t >= EAT1 - 0.2:
        g = 90 * (1 - ease_out((t - EAT1 + 0.2) / 0.18)); x0, y0 = pt(M, 575, 96); x1, y1 = pt(M, 985, 590); img = brackets(img, x0 - g, y0 - g, x1 + g, y1 + g, 1.0, 60, th=6)
    return card_in(img, HUD_E1, t, EAT1, (1570, 170)) if t < EAT2 else comp(img, HUD_E2, 1.0, scale=1 + 0.06 * math.exp(-(t - EAT2) * 9), cx=1570, cy=170)
def S_spies(t, t0): return sweep(cam(lids('spies', t, '03'), 'spies', U('spies', t), t)[0], t, 0.14)
def S_call(t, t0): return phone_shot(t, t0, ui_call(t), 'spies', (900, 420, 1.3), 556, 960, 30, -2.0, z=0.02)
def arcs(img, x, y, s, t):
    if not flap('04', t): return img
    m = np.zeros((H, W), np.float32); j = 1 + 0.06 * ((fr(twos(t)) // 2) % 2)
    for k in (1.0, 1.45, 1.9): cv2.ellipse(m, (int(x), int(y)), (int(s * k * j), int(s * k * j)), -20, -34, 34, 1.0, 5, cv2.LINE_AA)
    return over(img, np.array([1, 0.93, 0.75], np.float32), m * 0.85)
NEXT = L['04'] + wt('04', 'Next') - 0.1
def S_write(t, t0):
    k = ease_io((t - NEXT) / 0.55); u = U('write', t); r, s = sway(t); p = [lerp(a, b, k) for a, b in zip((768, 455, 1.03 + 0.04 * u), (965, 478, 1.20 + 0.05 * u))]
    n = np.random.default_rng(fr(twos(t))); img, M = view(IM['spies_write'], *p, rot=r, sh=s); img = arcs(sweep(img, t, 0.14), *pt(M, 1250, 330), 44, t)
    if fr(twos(t)) // 2 % 2 == 0: img = emph_marks(img, *pt(M, 930, 752), 20 * M[0, 0], t, 0.9, col=(1, 1, 1))
    return img
def S_call2(t, t0): return phone_shot(t, t0, ui_call(t), 'spies_write', (900, 420, 1.3), 580, 960, 30, 1.5, rise=False, z=0.03)
def S_hang(t, t0): return phone_shot(t, t0, ui_call(t, True), 'spies_write', (900, 420, 1.3), 580 * (1 + 0.03 * (HANG0 - CALL2)), 960, 30, 1.5, rise=False, z=0.012)
_R1 = ui_rex(0); _R2 = ui_rex(1)
def S_gym(t, t0):
    """the gym, the row of dead ring lights, one man; his phone wakes up and lights him."""
    img, M = cam(IM['luye_wide'], 'gym', U('gym', t), t, still=True); x, y = pt(M, 1075, 400); on = clamp01((t - BUZZ) / 0.08) * (1 - 0.35 * (BUZZ + 0.16 < t < BUZZ + 0.24)); d = np.sqrt((_XX - x) ** 2 + ((_YY - y) * 0.8) ** 2); near = np.clip(1.25 - d / 420, 0, 1)[..., None]
    img = img * (1 - near * (1 - on) * 0.78) * (0.92 + 0.08 * on); fl = 0.05 * on * (1 + 0.25 * math.sin(t * 7)); return np.clip(img + fl * np.exp(-(d / 260) ** 2)[..., None] * np.array([0.6, 0.8, 1.0], np.float32), 0, 1)
def S_gymc(t, t0): return cam(IM['luye_close'], 'gymc', U('gymc', t), t, still=True)[0] * (1 + 0.03 * math.sin(t * 9))
def S_msgl(t, t0): return phone_shot(t, t0, _R1 if t < MSGL2 else _R2, 'luye_close', (768, 400, 1.2), 640, 960, 30, -1.0, still=True, z=0.018)
def S_gymd(t, t0):
    """nothing moves; then the screen times out and the light goes off his face."""
    img = cam(IM['luye_close'], 'gymd', U('gymd', t), t, still=True)[0]; k = 0.45 * clamp01((t - DIM + 0.5) / 0.1) + 0.55 * smooth((t - DIM) / 0.12); dk = img * np.array([0.13, 0.17, 0.26], np.float32); return img * (1 - k) + dk * k
def S_fare(t, t0):
    u = U('fare', t); ui = ui_page(left(t), clamp01((t - BAN6) / 0.3), 0.5 + 0.5 * math.sin(t * 6)); img, M, Q = hand_view('hand', ui, 768, lerp(462, 458, u), 1.0 + 0.02 * u, t); img = pov(capband(img), status('2'))
    if t >= TAG6 - 0.2:
        x0, y0 = Q(100, 1160); x1, y1 = Q(505, 1320); g = 60 * (1 - ease_out((t - TAG6 + 0.2) / 0.18)); img = brackets(img, x0 - g - 8, y0 - g - 8, x1 + g + 8, y1 + g + 8, 1.0, 34, th=5)
    if t >= TAG6: img = leader(img, Q(50, 1240), (532, 600)); img = card_in(img, HUD_Q, t, TAG6, (312, 595))
    return img
def S_sleep(t, t0): img, M = cam(IM['siyu_sleep'], 'sleep', U('sleep', t), t); return town(sweep(img, t), M, t, 'sleep')
def S_old(t, t0): img, M = cam(IM['stance'], 'old', U('old', t), t); return zzz(sweep(img, t), M, t, 836, 190, 26)
def S_refl(t, t0): img, M = cam(IM['reflection'], 'refl', U('refl', t), t); return town(img, M, t, 'refl', 0.9, 900)
def S_thumb(t, t0):
    u = U('thumb', t); return hand_view('hand', ui_page(left(t), 0, 0.5 + 0.5 * math.sin(t * 7)), 760, 512, 1.62 + 0.10 * u, t)[0]
def S_off(t, t0):
    u = U('off', t); return hand_view('hand_off', ui_page(left(t), 0, 0.0), 760, 512, 1.72 - 0.07 * u, t)[0]
def S_face(t, t0): return sweep(cam(lids('logan_face', t, '08'), 'face', U('face', t), t)[0], t)
def typed(t):
    """what is in the box: the first sentence is there already, the rest arrives with his voice."""
    ws = J['08']['words']; s = 'Not tonight, Mom.'; tl = twos(t) - L['08']; parts = ['', '', '', ' I', ' found', ' a', ' coach.', ' He', ' sleeps', ' standing', ' up.']
    for i in range(3, len(ws)):
        k = clamp01((tl - ws[i][0]) / max(0.08, ws[i][1])); s += parts[i][:int(math.ceil(len(parts[i]) * k))] if k > 0 else ''
    return s
def S_type(t, t0):
    ui = ui_chat(typed(t), caret=int(t * 2.4) % 2 == 0) if t < SEND else ui_chat('', sent=clamp01((t - SEND) / 0.28)); return phone_shot(t, t0, short(ui, 590 * 1.05), 'logan_face', (768, 700, 1.3), 590, 960, 20, 1.0)
def S_page(t, t0):
    roll = clamp01((t - FLIP) / 0.42) if t >= FLIP else -1.0; spin = t - ZERO - 0.18 if ZERO + 0.18 <= t < FLIP - 0.02 else -1.0; z = 0.012; k = math.exp(-((t - PAGE0) % 1.0) * 10) * (t < ZERO + 0.1)
    img = phone_shot(t, t0, ui_page(left(t), 0, 0, roll, spin), 'logan_face', (768, 700, 1.3), 700 * (1 + 0.008 * k), 640, 24, -0.8, z=z); return card_in(img, HUD_T, t, TAG8, (1480, 520))
def S_msg9(t, t0):
    REPTICK[0] = int(twos(t) * 6) % 3; return phone_shot(t, t0, short(ui_chat(None, 1.0, 2 if t >= REPLY else 1), 590 * 1.05), 'logan_face', (768, 700, 1.3), 590, 960, 20, 1.0, rise=False, z=0.012)
def S_away(t, t0): return sweep(cam(IM['away'], 'away', U('away', t), t)[0], t)
def S_smile(t, t0): img, M = cam(lids('shut', t, '10'), 'smile', U('smile', t), t); return town(sweep(img, t, 0.2), M, t, 'sleep')
# ------------------------------------------------------------------ end card: ep05's layout, two pages of four columns because this episode has 60 gold words
BLACK = np.zeros((H, W, 3), np.float32)
TITLE = shadowed([('未完待续……', 'kai', 110, (W / 2, H * 0.4), CREAM), ('第7集：《踢馆》', 'heavy', 84, (W / 2, H * 0.58), (255, 205, 90, 255)), ('To be continued…  Episode 7: "Kicking the Gym"', 'song', 40, (W / 2, H * 0.69), (225, 225, 230, 255))])
WORDS = [[('猴子', 'hóuzi', 'monkey'), ('孩子', 'háizi', 'child'), ('眼睛', 'yǎnjing', 'eyes'), ('眼镜', 'yǎnjìng', 'glasses'), ('一根', 'yì gēn', 'one (long thin thing)'), ('后悔', 'hòuhuǐ', 'to regret'), ('胆子', 'dǎnzi', 'nerve, guts'), ('摘', 'zhāi', 'to take off'),
          ('抢', 'qiǎng', 'to snatch, to rob'), ('枪', 'qiāng', 'gun'), ('墙', 'qiáng', 'wall'), ('看不清', 'kàn bu qīng', "can't see clearly"), ('救命', 'jiùmìng', 'help!'), ('连……都', 'lián… dōu', 'even…'), ('换', 'huàn', 'to swap, to trade'), ('追', 'zhuī', 'to chase'),
          ('低头', 'dī tóu', 'duck! (lower your head)'), ('地图', 'dìtú', 'map'), ('没关系', 'méi guānxi', "it's okay"), ('帮忙', 'bāngmáng', 'to help out'), ('让', 'ràng', 'to make way, to let'), ('公斤', 'gōngjīn', 'kilogram'), ('躲', 'duǒ', 'to dodge, to hide'), ('灯', 'dēng', 'lamp, light'),
          ('缆车', 'lǎnchē', 'cable car'), ('烂车', 'làn chē', 'piece-of-junk car'), ('师傅', 'shīfu', 'driver, skilled worker'), ('游客', 'yóukè', 'tourist'), ('被', 'bèi', 'by (done to you)'), ('熊猫', 'xióngmāo', 'panda'), ('摄像头', 'shèxiàngtóu', 'security camera'), ('快', 'kuài', 'fast; hurry')],
         [('高原反应', 'gāoyuán fǎnyìng', 'altitude sickness'), ('台阶', 'táijiē', 'step, stairs'), ('级', 'jí', 'one step (counting)'), ('趟', 'tàng', 'one trip (counting)'), ('冠军', 'guànjūn', 'champion'), ('训练', 'xùnliàn', 'to train'), ('牙套', 'yátào', 'mouthguard'), ('按', 'àn', 'to press'),
          ('筷子', 'kuàizi', 'chopsticks'), ('坐', 'zuò', 'to sit'), ('腰', 'yāo', 'lower back'), ('姿势', 'zīshì', 'posture, pose'), ('替', 'tì', 'for, in place of'), ('活着', 'huózhe', 'alive'), ('没听懂', 'méi tīng dǒng', "didn't understand"), None,
          ('踢馆', 'tīguǎn', 'to challenge a gym'), ('打赌', 'dǎdǔ', 'to bet'), ('挨打', 'áidǎ', 'to get hit'), ('师父', 'shīfu', 'master, teacher'), ('回合', 'huíhé', 'round'), ('试用', 'shìyòng', 'to try out'), ('免费', 'miǎnfèi', 'free of charge'), None,
          ('无座', 'wúzuò', 'no seat (standing)'), ('打赏', 'dǎshǎng', 'a tip from a viewer'), ('马步', 'mǎbù', 'horse stance'), ('机票', 'jīpiào', 'plane ticket'), ('教练', 'jiàoliàn', 'coach'), ('起床', 'qǐchuáng', 'to get out of bed')]]      # one column per scene, 1-4 then 5-8; 师傅 is shown once (scene 4)
assert [sum(w is not None for w in p) for p in WORDS] == [NW1, NW2], [sum(w is not None for w in p) for p in WORDS]
def mk_endcard(pg, k):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(H): d.line([(0, y), (W, y)], fill=(int(16 + 10 * y / H), int(18 + 12 * y / H), int(34 + 26 * y / H), 255))
    d.text((W / 2 - 40, 70), '第6集', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='rm'); d.ellipse([W / 2 - 8, 62, W / 2 + 8, 78], fill=(255, 205, 90, 255)); d.text((W / 2 + 40, 70), '金色词汇', font=font('heavy', 58), fill=(255, 205, 90, 255), anchor='lm')
    d.text((W / 2, 124), f'Episode 6 · gold words · {pg + 1} / 2', font=font('song', 32), fill=(210, 210, 225, 255), anchor='mm'); n = 0
    for i, w_ in enumerate(WORDS[pg]):
        if w_ is None: continue
        n += 1
        if n > k: break
        zh, py, en = w_; x = 42 + (i // 8) * 462; y = 166 + (i % 8) * 112; f = font('heavy', 52 if len(zh) < 4 else 44)
        d.rounded_rectangle([x, y, x + 446, y + 100], 16, fill=(255, 250, 242, 30), outline=(230, 180, 70, 160), width=2)
        if '…' in zh:                                                         # the dots are drawn, not typed
            a, b = zh.split('……'); d.text((x + 16, y + 50), a, font=f, fill=(255, 205, 90, 255), anchor='lm'); q = x + 16 + d.textlength(a, font=f)
            for j in range(3): dot(d, q + 12 + j * 14, y + 52, 4, (255, 205, 90, 255))
            d.text((q + 52, y + 50), b, font=f, fill=(255, 205, 90, 255), anchor='lm'); tw = d.textlength(a + b, font=f) + 52
        else: d.text((x + 16, y + 50), zh, font=f, fill=(255, 205, 90, 255), anchor='lm'); tw = d.textlength(zh, font=f)
        tx = x + 16 + max(110, tw) + 14; ps = 34
        while d.textlength(py, font=font('song', ps)) > x + 438 - tx: ps -= 1
        es = 25
        while d.textlength(en, font=font('song', es)) > x + 438 - tx: es -= 1
        d.text((tx, y + 31), py, font=font('song', ps), fill=(245, 245, 250, 255), anchor='lm'); d.text((tx, y + 71), en, font=font('song', es), fill=(200, 205, 225, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
_EC = {}
def _endc(pg, t, t0, n):
    k = min(n, int((t - t0 - 0.2) / 0.05) + 1) if t - t0 > 0.2 else 0
    if (pg, k) not in _EC: _EC.clear(); _EC[(pg, k)] = mk_endcard(pg, k)
    img = _EC[(pg, k)]; return sparkles(img.copy(), t, 10, 41 + pg, (60, 200, 1860, 1040), 6, 16, (1, 0.85, 0.45)) if k == n else img
S_black = lambda t, t0: BLACK
def S_endc(t, t0): return _endc(0, t, t0, NW1)
def S_endc2(t, t0): return _endc(1, t, t0, NW2) * (1 - smooth((t - (TITLE0 - 0.3)) / 0.3))
def S_title(t, t0): return comp(BLACK.copy(), TITLE, smooth((t - t0 - 0.15) / 0.5))
