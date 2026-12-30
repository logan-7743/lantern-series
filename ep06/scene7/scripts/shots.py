# ------------------------------------------------------------------ ep06 scene 7 shots.  Cameras: (centre x, centre y, zoom) in source px, start -> end
C = {
 'wide': ((800, 432, 1.0), (780, 440, 1.07)), 'siask': ((800, 440, 1.05), (835, 425, 1.17)), 'beat1': ((790, 480, 1.05), (810, 500, 1.18)), 'lt': ((700, 440, 1.06), (715, 420, 1.20)),
 'pov2': ((860, 430, 1.22), (880, 425, 1.36)), 'teeth': ((500, 330, 1.03), (530, 355, 1.13)), 'tl3': ((790, 430, 1.10), (775, 400, 1.22)), 'tl3b': ((768, 330, 1.50), (768, 325, 1.64)),
 'bt4': ((860, 440, 1.10), (890, 420, 1.24)), 'title': ((820, 440, 1.02), (850, 432, 1.12)), 'pov5': ((880, 380, 1.32), (870, 375, 1.46)), 'worry': ((508, 392, 1.0), (508, 400, 1.09)),
 'rule': ((900, 430, 1.30), (905, 425, 1.36)), 'stk': ((790, 555, 1.00), (815, 550, 1.06)), 'lis6': ((800, 390, 1.24), (806, 380, 1.33)), 'stk2': ((815, 550, 1.06), (832, 540, 1.11)),
 'bet': ((508, 335, 1.0), (520, 345, 1.05)), 'faced': ((500, 330, 1.45), (490, 330, 1.58)), 'pov7': ((480, 330, 1.60), (490, 325, 1.74)), 'tl8': ((880, 370, 1.24), (885, 360, 1.35)),
 'gulp': ((800, 360, 1.36), (806, 350, 1.48)), 'bowl9': ((820, 430, 1.10), (850, 420, 1.24)), 'touch': ((740, 420, 1.12), (690, 370, 1.42)), 'nope': ((900, 360, 1.52), (900, 360, 1.60)),
 'lean': ((745, 440, 1.03), (745, 395, 1.28)), 'bowl11': ((885, 400, 1.28), (895, 385, 1.42)), 'cloud': ((508, 330, 1.0), (470, 320, 1.10)), 'fist': ((508, 330, 1.02), (525, 300, 1.20)),
 'bt13': ((880, 430, 1.26), (890, 410, 1.40)), 'back': ((740, 560, 1.03), (690, 590, 1.13)), 'gaze': ((508, 398, 1.0), (508, 398, 1.17)), 'shake': ((768, 420, 1.03), (800, 420, 1.12)),
 'gaze2': ((508, 428, 1.32), (508, 425, 1.45)), 'bt15': ((838, 430, 1.28), (842, 412, 1.38)), 'daddy': ((768, 505, 1.02), (745, 500, 1.16)), 'horizon': ((508, 335, 1.0), (495, 330, 1.05)),
 'shut': ((512, 330, 1.02), (512, 345, 1.16)), 'ins18': ((480, 340, 1.0), (440, 330, 1.12)), 'scream': ((750, 480, 1.04), (750, 500, 1.13)), 'armup': ((768, 440, 1.02), (720, 400, 1.10)),
 'hand': ((455, 285, 1.10), (450, 270, 1.17)), 'luye': ((760, 430, 1.03), (740, 395, 1.20)), 'lyp': ((508, 330, 1.0), (490, 320, 1.09)), 'brow': ((508, 330, 1.02), (540, 320, 1.10)),
 'stand': ((800, 440, 1.08), (800, 380, 1.28)), 'grin': ((430, 330, 1.18), (440, 325, 1.27)), 'tl21': ((768, 420, 1.12), (768, 390, 1.24)), 'tlc': ((768, 470, 1.02), (768, 455, 1.10)),
 'last': ((768, 450, 1.0), (795, 470, 1.07))}
OPEN = {'logan_table': 'logan_table_open', 'logan_worry': 'logan_worry_open', 'logan_lean': 'logan_lean_open', 'logan_daddy': 'logan_daddy_open', 'last': 'last_open', 'si_ask': 'si_ask_open', 'si_bet': 'si_bet_open',
        'si_shut': 'si_shut_open', 'tielan_talk': 'tielan_talk_open', 'tielan_close': 'tielan_close_open', 'tl_cloud': 'tl_cloud_open', 'luye_in': 'luye_in_open', 'bai_bowl': 'bai_bowl_open', 'bai_title': 'bai_title_open',
        'bai_talk': 'bai_talk_open', 'bai_gaze': 'bai_gaze_open', 'bai_horizon': 'bai_horizon_open', 'shake': 'shake_open', 'bai_stand': 'bai_stand_open', 'ly_point': 'ly_point_open'}
for _k, _p in OPEN.items(): IM[_k + '_o'] = patch_on(IM[_k], _p)
def _brow_up():
    """the same eyebrow, cut out and turned up about its inner end; the skin it leaves is the clean skin of the edited crop, the rest is inpainted."""
    src = IM['brow']; h, w = src.shape[:2]; g = src.mean(2); reg = np.zeros((h, w), np.uint8)
    cv2.fillPoly(reg, [np.int32([(560, 440), (560, 385), (700, 300), (800, 215), (900, 180), (965, 200), (965, 330), (900, 330), (800, 372), (700, 402), (640, 424)])], 1)
    m = ((cv2.GaussianBlur(g, (0, 0), 1.0) < 0.17) & (reg > 0)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = (lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    ed = patch_on(src, 'brow_up'); hs = np.clip(cv2.GaussianBlur(cv2.dilate(m, np.ones((17, 17), np.uint8)).astype(np.float32), (0, 0), 2.5), 0, 1)[..., None]; fill = src * (1 - hs) + ed * hs      # clean skin only where the brow was
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.9); M = cv2.getRotationMatrix2D((575, 418), 8.0, 1.0); M[1, 2] -= 12
    A = np.clip(cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_CUBIC), 0, 1)[..., None]; B = cv2.warpAffine(src, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return fill * (1 - A) + np.minimum(B.mean(2, keepdims=True), 0.075) * np.array([1.0, 0.98, 1.0], np.float32) * A
IM['brow_u'] = _brow_up()

def sway(t):
    """a hand-held camera: every shot drifts a little, always."""
    return 0.16 * math.sin(2 * math.pi * t / 5.1), (7.0 * math.sin(2 * math.pi * t / 3.7 + 0.6), 5.0 * math.sin(2 * math.pi * t / 2.9))
def cam(src, name, u, t, sh=(0, 0), k=1.0):
    a, b = C[name]; r, s = sway(t); return view(src, lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) * 1.012, rot=r * k, sh=(s[0] * k + sh[0], s[1] * k + sh[1]))
def V(name, t): return 0.35 * U(name, t) + 0.65 * clamp01((t - shot_start(name)) / (shot_end(name) - shot_start(name)))      # mostly linear: the push never stops at the ends
def talk(key, name, t, lid, sh=(0, 0)): return cam(lids(key, t, lid) if lid else IM[key], name, V(name, t), t, sh)
def gold_spark(img, x, y, t, t0, s=70):
    u = (t - t0) / 0.6
    if u < 0 or u > 1: return img
    k = math.sin(math.pi * u) ** 0.7; m = np.zeros((H, W), np.float32); star(m, x, y, s * k, 0.0); star(m, x + s * 0.7, y - s * 0.45, s * 0.35 * k, 0.0)
    img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 10)[..., None] * GOLDC * 1.6, 0, 1); img = over(img, np.array([0.95, 0.66, 0.12], np.float32), cv2.dilate(m, np.ones((5, 5), np.uint8)))
    return over(img, np.array([1.0, 0.95, 0.70], np.float32), m)
def fl(img, t, a, seed, inner=(0.86, 0.8), cx=960, cy=480):
    if a <= 0: return img
    m_, c_ = focus_lines(t, alpha=a, seed=seed, inner=inner, cx=cx, cy=cy); return over(img, c_, m_)
def bgdrift(bg, t): return view(bg, W / 2 + 40 * math.sin(t * 1.3), H / 2, 1.06)[0]
# ------------------------------------------------------------------ status corner and lens
def _status():
    segs = ['钱够', 'colon', '3', '天', 'dot', '签证', 'colon', '43', '天']; x, y, hgt = 64, 742, 76; f = font('heavy', 46)
    def dr(im, d):
        wtot = 84
        for s_ in segs: wtot += 30 if s_ == 'colon' else (48 if s_ == 'dot' else d.textlength(s_, font=f) + 2)
        d.rounded_rectangle([x, y, x + wtot + 26, y + hgt], 12, fill=(20, 14, 8, 215), outline=GOLD, width=3); draw_lantern(d, x + 44, y + hgt / 2 - 3, 40, GOLD, 3); cx = x + 84
        for s_ in segs:
            if s_ == 'colon': dot(d, cx + 12, y + hgt / 2 - 11, 5, HTXT); dot(d, cx + 12, y + hgt / 2 + 13, 5, HTXT); cx += 30
            elif s_ == 'dot': dot(d, cx + 24, y + hgt / 2 + 1, 6, GOLD); cx += 48
            else: d.text((cx, y + hgt / 2), s_, font=f, fill=GOLD if s_.isdigit() else HTXT, anchor='lm'); cx += d.textlength(s_, font=f) + 2
    return rgba_layer(dr)
STATUS = _status()
def pov(img, a=1.0, status=True):
    img = comp(img * (1 - LENSV * a), POVLAY, a); return comp(img, STATUS, a) if status else img
# ------------------------------------------------------------------ cards
def base_card(d, x, y, w, h): d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
def rows_card(x, y, w, rows, hsz=84, rh=116, psz=46, esz=36):
    """one word per row: big characters, pinyin, English (one or two lines)."""
    h = int(rh * len(rows) + 18)
    def dr(im, d):
        base_card(d, x, y, w, h); f = font('heavy', hsz); hw = max(d.textlength(r[0], font=f) for r in rows)
        for i, (han, py, en) in enumerate(rows):
            cy = y + 9 + rh * (i + 0.5)
            if i: d.line([(x + 30, cy - rh / 2), (x + w - 30, cy - rh / 2)], fill=(225, 215, 200, 255), width=3)
            d.text((x + 32, cy - 2), han, font=f, fill=GOLDT, anchor='lm'); tx = x + 32 + hw + 26
            d.text((tx, cy - rh * 0.20), py, font=font('song', psz), fill=DARK, anchor='lm'); d.text((tx, cy + rh * 0.24), en, font=font('song', esz), fill=MID, anchor='lm')
    return rgba_layer(dr)
def stack_card(x, y, w, han, py, lines, hsz=120, psz=52, esz=36):
    h = int(40 + hsz + psz + 34 + len(lines) * (esz + 10) + 20)
    def dr(im, d):
        base_card(d, x, y, w, h); d.text((x + 34, y + 26 + hsz / 2), han, font=font('heavy', hsz), fill=GOLDT, anchor='lm'); cy = y + 40 + hsz + psz / 2 + 6; d.text((x + 38, cy), py, font=font('song', psz), fill=DARK, anchor='lm')
        for i, s in enumerate(lines): d.text((x + 38, cy + psz / 2 + 30 + i * (esz + 10)), s, font=font('song', esz), fill=MID, anchor='lm')
    return rgba_layer(dr)
def day_card(x, y, w=600, h=146):
    def dr(im, d):
        base_card(d, x, y, w, h); f = font('heavy', 72); cx = x + 36; cy = y + 54; d.text((cx, cy), '星期天', font=f, fill=GOLDT, anchor='lm'); cx += d.textlength('星期天', font=f); dot(d, cx + 34, cy + 2, 8, GOLDT); d.text((cx + 68, cy), '傍晚', font=f, fill=GOLDT, anchor='lm')
        d.text((x + 38, y + 118), 'Sunday, just before dark', font=font('song', 32), fill=MID, anchor='lm')
    return rgba_layer(dr)
def shifu_card(x, y, w=700):
    """row 15: two words, one sound."""
    def dr(im, d):
        base_card(d, x, y, w, 420); f = font('heavy', 112); g = font('heavy', 88)
        d.text((x + 32, y + 84), '师父', font=f, fill=GOLDT, anchor='lm'); d.text((x + 284, y + 48), 'shīfu', font=font('song', 46), fill=DARK, anchor='lm'); d.text((x + 284, y + 96), 'master, teacher', font=font('song', 34), fill=MID, anchor='lm'); d.text((x + 284, y + 134), '父 = father', font=font('demi', 32), fill=GOLDT, anchor='lm'); _check(d, x + w - 88, y + 34, 56)
        d.line([(x + 30, y + 172), (x + w - 30, y + 172)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 38, y + 250), '师傅', font=g, fill=(120, 112, 106, 255), anchor='lm'); d.text((x + 284, y + 208), 'shīfu', font=font('song', 40), fill=GREY, anchor='lm'); q = (110, 102, 98, 255)
        d.text((x + 284, y + 252), '"boss": a driver, a plumber,', font=font('song', 30), fill=q, anchor='lm'); d.text((x + 284, y + 290), 'a cable-car man', font=font('song', 30), fill=q, anchor='lm'); _cross(d, x + w - 80, y + 192, 44)
        d.line([(x + 30, y + 338), (x + w - 30, y + 338)], fill=(225, 215, 200, 255), width=3); d.text((x + 38, y + 378), 'same sound, different character', font=font('song', 36), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_DAY = day_card(1290, 18)
def tg_card(x=44, y=548, w=790, h=262):
    def dr(im, d):
        base_card(d, x, y, w, h); d.text((x + 32, y + 86), '踢馆', font=font('heavy', 140), fill=GOLDT, anchor='lm'); d.text((x + 350, y + 86), 'tīguǎn', font=font('song', 72), fill=DARK, anchor='lm')
        d.text((x + 36, y + 184), 'to walk into another school and challenge it', font=font('song', 34), fill=MID, anchor='lm'); d.text((x + 36, y + 226), '(literally: "kick the gym")', font=font('song', 32), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_TG = tg_card()
CARD_RD = rows_card(1130, 30, 740, [('回合', 'huíhé', '= a round'), ('试用', 'shìyòng', '= to try out')])
CARD_BET = stack_card(1496, 60, 380, '打赌', 'dǎdǔ', ['= to bet'])
CARD_YD = rows_card(700, 30, 1160, [('愿赌服输', 'yuàn dǔ fú shū', '= you lose the bet, you pay up')], hsz=104, rh=150, psz=50, esz=40)
CARD_AD = rows_card(1150, 70, 700, [('挨打', 'ái dǎ', '= to take a beating')], hsz=112, rh=172, psz=52, esz=38)
CARD_TX = rows_card(44, 90, 600, [('退休', 'tuìxiū', '= to retire')], hsz=112, rh=172, psz=52, esz=38)
CARD_SH = stack_card(44, 90, 560, '摔', 'shuāi', ['= to fall, to take a fall'], hsz=130, esz=40)
CARD_SF = shifu_card(36, 80)
def day_father(x=44, y=60, w=740, h=330):
    def dr(im, d):
        base_card(d, x, y, w, h); f = font('heavy', 82); d.text((x + 34, y + 66), '一日为师，', font=f, fill=GOLDT, anchor='lm'); d.text((x + 34, y + 164), '终身为父', font=f, fill=GOLDT, anchor='lm'); p = font('song', 34)
        d.text((x + 400, y + 66), 'yí rì wéi shī', font=p, fill=DARK, anchor='lm'); d.text((x + 400, y + 164), 'zhōngshēn wéi fù', font=p, fill=DARK, anchor='lm')
        d.text((x + 36, y + 240), 'teach me for a day,', font=font('song', 36), fill=MID, anchor='lm'); d.text((x + 36, y + 288), 'be my father for life (a saying)', font=font('song', 36), fill=MID, anchor='lm')
    return rgba_layer(dr)
CARD_YR = day_father()
CARD_MF = rows_card(1230, 60, 640, [('免费', 'miǎnfèi', '= free of charge')], hsz=112, rh=172, psz=52, esz=38); CARD_MF2 = rows_card(1230, 600, 640, [('免费', 'miǎnfèi', '= free of charge')], hsz=112, rh=172, psz=52, esz=38)
CARD_OX = rows_card(1270, 60, 600, [('偶像', 'ǒuxiàng', '= idol')], hsz=112, rh=172, psz=52, esz=38)
CARD_QZ = stack_card(40, 200, 500, '亲自', 'qīnzì', ['= personally, myself'], hsz=130, esz=40)
HUD_OK = P(90, 200, 560, [['发音', ('colon',), '正确', ('check',)]], 'pronunciation: correct', sz=56, rh=78)
def hud5(n): return P(60, 190, 640, [[('c', '踢', (255, 205, 90)), ' = to kick'], [('c', '馆', (255, 205, 90)), ' = a building'], [('c', '踢馆', (255, 205, 90)), ' = ', ('c', '？？？', RED)]][:n], None, sz=56, rh=92)
HUD5 = [hud5(i) for i in (1, 2, 3)]
HUD_7A = P(1000, 300, 800, [['黑名单', ('colon',), '不准合作']], 'the blacklist: no working with him', sz=60, rh=86); HUD_7B = P(1000, 500, 800, [[('c', '踢馆 ≠ 合作', (255, 205, 90)), ('check',)]], 'a gym challenge is not "working with him"', sz=72, rh=100)
HUD_18 = P(56, 250, 470, [['右肩', ('colon',), '正常', ('check',)]], 'right shoulder: normal', sz=52, rh=78)
HUD_20 = P(50, 180, 610, [['陆野', ('dot',), '欠他', ('colon',), ('h', '¥13,600', RED)], ['下个星期', ('colon',), ('pct', '踢馆')]], 'you owe him ¥13,600; next week: tīguǎn', sz=50, rh=80)
HUD_21 = P(1330, 120, 540, [['铁兰', ('dot',), '预测'], [('c', '很疼', RED), ('dot',), ('pct', '100%')]], 'prediction: painful, 100%', sz=64, rh=92)
def counter(t, x=1290, y=60, w=570):
    h = 226; on = t >= TICK22
    def dr(im, d):
        d.rounded_rectangle([x, y, x + w, y + h], 18, fill=(14, 12, 16, 226), outline=(235, 230, 220, 255), width=3)
        def colon(cx, cy, r): dot(d, cx + 14, cy - 13, r, TXT); dot(d, cx + 14, cy + 15, r, TXT)
        f2 = font('heavy', 42); cy = y + 40; cx = x + 28; g_ = (200, 192, 180, 255); d.text((cx, cy), '假装听懂', font=f2, fill=g_, anchor='lm'); cx += d.textlength('假装听懂', font=f2); colon(cx, cy, 5); d.text((cx + 42, cy), '6', font=f2, fill=TXT, anchor='lm')
        d.text((x + 28, y + 80), 'pretended to understand', font=font('song', 26), fill=g_, anchor='lm'); d.line([(x + 24, y + 102), (x + w - 24, y + 102)], fill=(90, 86, 92, 255), width=2)
        f = font('heavy', 64); cy = y + 146; cx = x + 28; d.text((cx, cy), '真的听懂', font=f, fill=TXT, anchor='lm'); cx += d.textlength('真的听懂', font=f); colon(cx, cy, 7); cx += 48; d.text((cx, cy), '4', font=f, fill=(190, 180, 165, 255) if on else TXT, anchor='lm'); cx += 54
        if on:
            d.line([(cx, cy), (cx + 52, cy)], fill=TXT, width=7); d.line([(cx + 34, cy - 17), (cx + 54, cy), (cx + 34, cy + 17)], fill=TXT, width=7, joint='curve'); cx += 80; k = back_out(clamp01((t - TICK22) / 0.2)); d.text((cx + 22, cy), '5', font=font('heavy', int(64 + 26 * k)), fill=(120, 230, 150, 255), anchor='mm')
        d.text((x + 28, y + 200), 'really understood', font=font('song', 26), fill=g_, anchor='lm')
    return rgba_layer(dr)
# ------------------------------------------------------------------ phone screens
def ui_note(t):
    """铁兰's phone: the notice Rex's office sent to every fighter."""
    im = Image.new('RGB', (UW, UH), (238, 238, 242)); d = ImageDraw.Draw(im); ink = (30, 32, 40)
    d.rectangle([0, 0, UW, 170], fill=(24, 24, 28)); d.text((48, 88), 'GFC', font=font('hira', 80), fill=(222, 176, 70), anchor='lm'); d.text((250, 92), '通知全体签约选手', font=font('heavy', 62), fill=(245, 240, 230), anchor='lm')
    d.rounded_rectangle([40, 214, UW - 40, 1030], 36, fill=(255, 255, 255), outline=(212, 212, 220), width=3); f = font('heavy', 84); y = 300
    for s, e in (('安守仁', 'An Shouren'), ('刘丝雨', 'Liu Siyu'), ('灯笼AI', 'Lantern AI')):
        d.ellipse([84, y - 12, 108, y + 12], fill=(190, 60, 50)); d.text((140, y), s, font=f, fill=ink, anchor='lm'); d.text((UW - 90, y + 6), e, font=font('song', 48), fill=(120, 120, 130), anchor='rm'); y += 128
    d.line([(80, y - 40), (UW - 80, y - 40)], fill=(222, 222, 228), width=4); d.text((UW / 2, y + 90), '不准合作', font=font('heavy', 150), fill=(196, 40, 36), anchor='mm'); d.text((UW / 2, y + 208), 'no working with them', font=font('song', 48), fill=(120, 80, 80), anchor='mm')
    if t >= RING3:
        u = ease_out((twos(t) - RING3) / 0.30)
        for o in (0, 9): d.arc([84 - o, y - 24 - o, UW - 84 + o, y + 172 + o // 2], -70 + o, -70 + 372 * u, fill=(220, 30, 30), width=13)
    d.rectangle([0, 1080, UW, UH], fill=(34, 36, 42)); return im
def ui_contact(n):
    """a new contact on Logan's phone, the name typed a character at a time: 白 师 傅 (the wrong fu)."""
    im = Image.new('RGB', (UW, UH), (242, 242, 246)); d = ImageDraw.Draw(im); d.rectangle([0, 0, UW, 150], fill=(250, 250, 252)); d.line([(0, 150), (UW, 150)], fill=(214, 214, 220), width=3)
    d.text((UW / 2, 80), '新联系人', font=font('heavy', 62), fill=(40, 40, 46), anchor='mm'); d.text((UW - 40, 82), 'new contact', font=font('song', 38), fill=(130, 130, 140), anchor='rm'); d.ellipse([UW / 2 - 90, 200, UW / 2 + 90, 380], fill=(196, 200, 210)); d.ellipse([UW / 2 - 34, 232, UW / 2 + 34, 300], fill=(240, 240, 244)); d.pieslice([UW / 2 - 64, 306, UW / 2 + 64, 436], 180, 360, fill=(240, 240, 244))
    d.rounded_rectangle([50, 430, UW - 50, 720], 30, fill=(255, 255, 255), outline=(60, 120, 220), width=6); f = font('heavy', 210); x = 110
    for ch in '白师傅'[:n]: d.text((x, 576), ch, font=f, fill=(30, 32, 40), anchor='lm'); x += d.textlength(ch, font=f) + 4
    if n < 3: d.line([(x + 10, 480), (x + 10, 672)], fill=(60, 120, 220), width=8)
    d.rectangle([0, 772, UW, UH], fill=(34, 36, 42))                          # the keyboard, dark, so that the captions read over it
    for rw in range(4):
        n_ = (10, 9, 8, 5)[rw]; w_ = (UW - 40) / 10
        for c_ in range(n_): X = UW / 2 + (c_ - (n_ - 1) / 2) * w_; d.rounded_rectangle([X - w_ / 2 + 6, 800 + rw * 104, X + w_ / 2 - 6, 888 + rw * 104], 12, fill=(54, 57, 66))
    return im
UI_C = [ui_contact(i) for i in range(4)]
# ------------------------------------------------------------------ code props: pale chopsticks, a noodle
def chop(img, p0, p1, w0=17, w1=9, dy=0.0, a=1.0, sh=1.0):
    """one opaque pale bamboo chopstick from its thick square end p0 to its thin end p1 (screen px), with an ink outline, a lit edge, a grain line and a contact shadow."""
    p0, p1 = np.array(p0, float) + (0, dy), np.array(p1, float) + (0, dy); v = (p1 - p0) / np.linalg.norm(p1 - p0); n = np.array([-v[1], v[0]]); S = 4; k = 1 << S
    def poly(o, g=0.0): return np.int32(np.round(np.array([p0 + n * (w0 + g) - v * g, p1 + n * (w1 + g) + v * g, p1 - n * (w1 + g) + v * g, p0 - n * (w0 + g) - v * g]) * k + np.array(o) * k))
    s = np.zeros((H, W), np.float32); cv2.fillConvexPoly(s, poly((10 - dy * 0.2, 16 - dy * 0.8)), 1.0, cv2.LINE_AA, S); img = img * (1 - cv2.GaussianBlur(s, (0, 0), 7 + abs(dy) * 0.08)[..., None] * 0.62 * sh)
    m = np.zeros((H, W), np.float32); cv2.fillConvexPoly(m, poly((0, 0), 3.2), 1.0, cv2.LINE_AA, S); img = over(img, np.array([0.13, 0.07, 0.05], np.float32), m)
    m = np.zeros((H, W), np.float32); cv2.fillConvexPoly(m, poly((0, 0)), 1.0, cv2.LINE_AA, S); img = over(img, np.array([0.80, 0.56, 0.31], np.float32), m)
    hi = np.zeros((H, W), np.float32); s_ = 1 if n[1] < 0 else -1; q = np.array([p0 + n * s_ * w0 * 0.95, p1 + n * s_ * w1 * 0.95, p1 + n * s_ * w1 * 0.05, p0 + n * s_ * w0 * 0.05]); cv2.fillConvexPoly(hi, np.int32(q * k), 1.0, cv2.LINE_AA, S); img = over(img, np.array([1.0, 0.86, 0.60], np.float32), hi)
    g = np.zeros((H, W), np.float32); a0, a1 = p0 - n * s_ * w0 * 0.42 + v * 60, p1 - n * s_ * w1 * 0.42 - v * 90; cv2.line(g, tuple(np.int32(a0 * k)), tuple(np.int32(a1 * k)), 1.0, 2, cv2.LINE_AA, S); return over(img, np.array([0.55, 0.34, 0.18], np.float32), g * 0.7)
def noodle(img, pts, w=15):
    P_ = np.array(pts, float); out = []
    for i in range(len(P_) - 1):
        a, b, c_, d_ = P_[max(i - 1, 0)], P_[i], P_[i + 1], P_[min(i + 2, len(P_) - 1)]
        for u in np.linspace(0, 1, 14): out.append(0.5 * ((2 * b) + (c_ - a) * u + (2 * a - 5 * b + 4 * c_ - d_) * u * u + (3 * b - a - 3 * c_ + d_) * u ** 3))
    o = np.int32(np.array(out)); s = np.zeros((H, W), np.float32); cv2.polylines(s, [o + (6, 10)], False, 1.0, w + 4, cv2.LINE_AA); img = img * (1 - cv2.GaussianBlur(s, (0, 0), 5)[..., None] * 0.5)
    for ww, col in ((w + 6, (0.35, 0.20, 0.09)), (w, (0.95, 0.80, 0.52)), (max(3, w // 3), (1.0, 0.93, 0.74))):
        m = np.zeros((H, W), np.float32); cv2.polylines(m, [o], False, 1.0, ww, cv2.LINE_AA); img = over(img, np.array(col, np.float32), m)
    return img
def lay_tag(x, y, txt, en):
    f = font('heavy', 66)
    def dr(im, d):
        w = d.textlength(txt, font=f) + d.textlength(en, font=font('song', 32)) + 76; d.rounded_rectangle([x, y - 46, x + w, y + 46], 16, fill=(20, 14, 8, 220), outline=GOLD, width=3); d.text((x + 24, y - 2), txt, font=f, fill=HTXT, anchor='lm'); d.text((x + 48 + d.textlength(txt, font=f), y + 4), en, font=font('song', 32), fill=(225, 210, 180, 255), anchor='lm')
    return rgba_layer(dr)
RULES = [(S1, 408, '一个回合', 'one round'), (S2, 545, '还站着', 'still standing'), (S3_, 682, '试用一个月', 'one month, on trial')]
def table_sticks(t, name):
    img, M = cam(IM['tabletop'], name, V(name, t), t, sh=(0, 0)); 
    for i, (ts, y, zh, en) in enumerate(RULES):
        if t < ts - 0.10: continue
        u = clamp01((t - ts + 0.10) / 0.10); x0, y0 = pt(M, 335 + 8 * i, y + 26); x1, y1 = pt(M, 935 - 14 * i, y - 14 + 5 * i); j = shake(t, ts, 5, 0.18, i)[1]
        img = chop(img, (x0, y0), (x1, y1), 15, 8, dy=-70 * (1 - ease_io(u)) + j)
        if t >= ts + 0.04: X, Y = pt(M, 985, y - 6); k = back_out(clamp01((t - ts - 0.04) / 0.2)); img = comp(img, TAGS[i], min(1, k * 1.5), dx=X - 1200, dy=Y - 540)
    return card_in(img, CARD_RD, t, CARD6, (1500, 155))
TAGS = [lay_tag(1200, 540, r[2], r[3]) for r in RULES]
# ------------------------------------------------------------------ shots
def S_wide(t, t0):
    img, M = cam(IM['table_wide'], 'wide', V('wide', t), t); x, y = pt(M, 1005, 655); img = steam(img, t, x, y, 50, 150, 0.30); return card_in(img, CARD_DAY, t, CARD1, (1590, 90))
def S_siask(t, t0): return talk('si_ask', 'siask', t, '01')[0]
def S_beat1(t, t0): img, M = cam(IM['bai_bowl'], 'beat1', V('beat1', t), t, sh=(0, 3.5 * math.sin(2 * math.pi * 2.2 * twos(t)))); x, y = pt(M, 760, 690); return steam(img, t, x, y, 90, 260, 0.34)
def S_lt(t, t0): img, M = talk('logan_table', 'lt', t, '02'); x, y = pt(M, 868, 330); return gold_spark(img, x, y, t, GAN, 80)
def S_pov2(t, t0): img = pov(talk('bai_bowl', 'pov2', t, None)[0]); return card_in(img, HUD_OK, t, HUD2, (370, 270))
def S_teeth(t, t0): img = cam(IM['tl_teeth'], 'teeth', V('teeth', t), t, sh=shake(t, t0 + 0.28, 11, 0.22, 2))[0]; return img
def S_tl3(t, t0): return talk('tielan_talk', 'tl3', t, '03')[0]
def S_msg(t, t0):
    k = back_out(clamp01((t - t0) / 0.22), 1.2); bg = bgdrift(blurred('tielan_talk', (300, 640, 1.3), 18, 0.42), t); z = 1 + 0.035 * (t - t0); return phone_over(bg, ui_note(t), 960 + 10 * math.sin(t * 1.9), 26 + 6 * math.sin(t * 2.7) + (1 - k) * 500, 700 * z, 0.8 * math.sin(t * 1.5))
def S_tl3b(t, t0): return talk('tielan_talk', 'tl3b', t, '03')[0]
def S_bt4(t, t0): return talk('bai_talk', 'bt4', t, '04')[0]
def S_title(t, t0):
    img = talk('bai_title', 'title', t, '04', shake(t, CARD4, 16, 0.4, 3))[0]
    if t >= CARD4: img = fl(img, t, 0.55 * (1 - clamp01((t - CARD4) / 0.8)), 7, cx=1200, cy=420)
    img = card_in(img, CARD_TG, t, CARD4, (440, 680)); return flash(img, 0.55 * (1 - (t - CARD4) / 0.14)) if CARD4 <= t < CARD4 + 0.14 else img
def S_pov5(t, t0):
    img = pov(talk('bai_title', 'pov5', t, None)[0], status=True); n = (t >= H5A) + (t >= H5B) + (t >= H5C)
    if n == 0: return img
    return card_in(img, HUD5[n - 1], t, H5A, (380, 330))
def S_worry(t, t0): return talk('logan_worry', 'worry', t, '05')[0]
def S_rule(t, t0): return talk('bai_talk', 'rule', t, '06')[0]
def S_stk(t, t0): return table_sticks(t, 'stk')
def S_stk2(t, t0): return table_sticks(t, 'stk2')
def S_lis6(t, t0): return card_in(talk('logan_table', 'lis6', t, None)[0], CARD_RD, t, CARD6, (1500, 155))
def S_bet(t, t0): return card_in(talk('si_bet', 'bet', t, '07')[0], CARD_BET, t, CARD7, (1690, 200))
def S_faced(t, t0): return card_in(cam(IM['tabletop'], 'faced', V('faced', t), t)[0], CARD_YD, t, t0 + 0.05, (1280, 115))
def S_pov7(t, t0):
    img = pov(cam(IM['tabletop'], 'pov7', V('pov7', t), t)[0]); img = comp(img, CARD_YD); img = card_in(img, HUD_7A, t, H7A, (1400, 380)); return card_in(img, HUD_7B, t, H7B, (1400, 590))
def S_tl8(t, t0): return card_in(talk('tielan_talk', 'tl8', t, '08')[0], CARD_AD, t, CARD8, (1500, 165))
def S_gulp(t, t0):
    u = t - t0; g = 9 * math.sin(math.pi * clamp01((u - 0.55) / 0.3)); return card_in(cam(IM['logan_table'], 'gulp', V('gulp', t), t, sh=(0, g))[0], CARD_AD, t, CARD8, (1500, 165))
def S_bowl9(t, t0): img, M = talk('bai_bowl', 'bowl9', t, '09'); x, y = pt(M, 760, 690); return steam(img, t, x, y, 90, 240, 0.26)
def S_touch(t, t0):
    img, M = cam(IM['logan_touch'], 'touch', V('touch', t), t); x, y = pt(M, 556, 318); u = (t - TAP9) / 0.55
    if 0 <= u <= 1:
        m = np.zeros((H, W), np.float32)
        for q in (0.0, 0.25):
            v = clamp01(u - q); cv2.circle(m, (int(x), int(y)), int(16 + 120 * ease_out(v)), (1 - v) ** 1.2 * (v > 0 or q == 0), 7, cv2.LINE_AA)
        img = np.clip(img + cv2.GaussianBlur(m, (0, 0), 6)[..., None] * GOLDC * 0.8, 0, 1); img = over(img, GOLDC, m)
    return img
def S_nope(t, t0):
    u = t - t0; w = math.sin(2 * math.pi * 2.1 * u) if u < 0.95 else 0.0; img, M = cam(IM['bai_bowl'], 'nope', V('nope', t), t, sh=(16 * w, 0)); m = np.zeros((H, W), np.float32); j = (fr(twos(t)) // 2) % 2
    if u < 0.95:
        for sx, ex, a0 in ((-1, 742, 180), (1, 1098, 0)):
            x, y = pt(M, ex, 330)
            for k in (0, 1): cv2.ellipse(m, (int(x - sx * 60), int(y)), (62 + 34 * k + 5 * j, 120 + 24 * k), 0, a0 - 34, a0 + 34, 1.0, 7, cv2.LINE_AA)
    return over(over(img, np.array([0.2, 0.09, 0.05], np.float32), cv2.dilate(m, np.ones((7, 7), np.uint8)) * 0.8), np.ones(3, np.float32), m)
def S_lean(t, t0): return talk('logan_lean', 'lean', t, '10')[0]
def S_bowl11(t, t0): return card_in(talk('bai_bowl', 'bowl11', t, '11')[0], CARD_TX, t, CARD11, (344, 185))
def S_cloud(t, t0): return talk('tl_cloud', 'cloud', t, '12')[0]
def S_fist(t, t0):
    q = shake(t, CRACK, 14, 0.35, 5) if t >= CRACK else (1.2 * math.sin(40 * t), 0); img, M = cam(IM['ins_fist'], 'fist', V('fist', t), t, sh=q)
    if t >= CRACK:                                                             # a crack runs up the right-hand stick out of the fist
        u = ease_out((t - CRACK) / 0.22); r = np.random.default_rng(4); pts = [(543, 226)]; y = 226.0; i = 0
        while y > 44: y -= r.uniform(11, 30); i += 1; pts.append((543 + (1 if i % 2 else -1) * r.uniform(1.0, 6.0), y))
        n = max(2, int(len(pts) * u)); S_ = np.array([pt(M, *p) for p in pts[:n]]); k = M[0, 0]; m = np.zeros((H, W), np.float32); wd = np.linspace(5.2, 1.6, len(pts))
        for j in range(n - 1): cv2.line(m, tuple(np.int32(S_[j] * 16)), tuple(np.int32(S_[j + 1] * 16)), 1.0, max(2, int(round(wd[j] * k * 0.5))), cv2.LINE_AA, 4)
        for b in (3, 6, 8):
            if b < n: e = S_[b] + np.array([(1 if b % 2 else -1) * 5.5 * k, -13 * k]); cv2.line(m, tuple(np.int32(S_[b])), tuple(np.int32(e)), 1.0, 3, cv2.LINE_AA)
        img = over(img, np.array([1.0, 0.95, 0.78], np.float32), np.roll(m, 4, 1) * 0.8); img = over(img, np.array([0.12, 0.05, 0.03], np.float32), m); v = t - CRACK
        if v < 0.5:                                                           # three splinters
            for a_, sp in ((-50, 900), (-120, 780), (-20, 700)):
                x, y_ = pt(M, 545, 130); x += math.cos(math.radians(a_)) * sp * v; y_ += math.sin(math.radians(a_)) * sp * v + 1600 * v * v; mm = np.zeros((H, W), np.float32); a2 = 900 * v + a_; dx, dy = 17 * math.cos(a2 / 57), 17 * math.sin(a2 / 57)
                cv2.line(mm, (int(x - dx), int(y_ - dy)), (int(x + dx), int(y_ + dy)), 1.0, 9, cv2.LINE_AA); img = over(img, np.array([0.2, 0.1, 0.05], np.float32), cv2.dilate(mm, np.ones((5, 5), np.uint8))); img = over(img, np.array([0.98, 0.82, 0.52], np.float32), mm)
        if v < 0.4: img = fl(img, t, 0.45 * (1 - v / 0.4), 9, cx=1000, cy=300)
    return img
def S_bt13(t, t0): return card_in(talk('bai_talk', 'bt13', t, '13')[0], CARD_SH, t, CARD13, (324, 230))
def S_back(t, t0): return comp(cam(IM['back'], 'back', V('back', t), t)[0], CARD_SH)
def S_gaze(t, t0): return talk('bai_gaze', 'gaze', t, '13')[0]
def S_shake(t, t0):
    u = t - t0; b = 13 * abs(math.sin(math.pi * u / 0.32)) if u < 0.64 else 0; return talk('shake', 'shake', t, '14', (0, b))[0]
def S_gaze2(t, t0): return talk('bai_gaze', 'gaze2', t, '14')[0]
def S_phone(t, t0):
    k = back_out(clamp01((t - t0) / 0.2), 1.2); q = shake(t, STAB, 16, 0.3, 6) if t >= STAB else (0, 0); bg = bgdrift(blurred('tabletop', (800, 560, 1.2), 14, 0.25), t); n = sum(t >= x for x in TYPE); z = 1 + 0.03 * (t - t0); top = 14 + (1 - k) * 500
    cx, tp, wp = 960 + 5 * math.sin(t * 1.7) + q[0], top + 4 * math.sin(t * 2.3) + q[1], 940 * z; img = phone_over(bg, UI_C[n], cx, tp, wp, 0.0); f_ = wp / (UW + 44)
    P2 = lambda x, y: (cx + (x + 22 - (UW + 44) / 2) * f_, tp + (y + 22) * f_)
    img = noodle(img, [P2(610, 180), P2(660, 240), P2(740, 225), P2(800, 290), P2(770, 360), P2(850, 395)], int(16 * z))
    if t >= STAB - 0.12:                                                      # the thick end of his chopstick lands on 傅
        u = ease_io((t - STAB + 0.12) / 0.12); a = np.array(P2(640, 628)); b = np.array([a[0] + 700, a[1] - 820]); o = np.array([260, -300]) * (1 - u); img = chop(img, a + o, b + o, 20, 12, sh=0.8)
        if 0 <= t - STAB < 0.35: img = fl(img, t, 0.5 * (1 - (t - STAB) / 0.35), 12, cx=a[0], cy=a[1], inner=(0.3, 0.3))
    return img
def S_bt15(t, t0): return card_in(talk('bai_talk', 'bt15', t, '15')[0], CARD_SF, t, CARD15, (386, 290))
def S_daddy(t, t0): return talk('logan_daddy', 'daddy', t, '16')[0]
def S_horizon(t, t0): return card_in(talk('bai_horizon', 'horizon', t, '17')[0], CARD_YR, t, CARD17, (414, 225))
def S_shut(t, t0):
    m = MOU17 <= t < MOU17 + 0.34 or MOU17 + 0.46 <= t < MOU17 + 0.86; return cam(IM['si_shut_o' if m else 'si_shut'], 'shut', V('shut', t), t)[0]
def S_ins18(t, t0): u = t - t0; return card_in(cam(IM['ins_shoulder'], 'ins18', V('ins18', t), t, sh=shake(t, t0 + 0.05, 8, 0.25, 4))[0], CARD_MF2, t, CARD18, (1550, 695))
def S_white(t, t0):
    k = fr(t - t0)
    if k < 2: return invert_impact(cam(IM['ins_shoulder'], 'ins18', 1.0, t)[0])
    img = np.ones((H, W, 3), np.float32) * np.array([1.0, 0.99, 0.96], np.float32); m = np.zeros((H, W), np.float32); r = np.random.default_rng(12); cx, cy = 850, 330
    for i in range(11):
        a = 2 * math.pi * i / 11 + r.uniform(-0.2, 0.2); p = np.array([cx, cy], float); L_ = r.uniform(260, 900); w_ = 15
        for s in range(6): q = p + np.array([math.cos(a + r.uniform(-0.55, 0.55)), math.sin(a + r.uniform(-0.55, 0.55))]) * L_ / 6; cv2.line(m, tuple(np.int32(p)), tuple(np.int32(q)), 1.0, max(2, int(w_)), cv2.LINE_AA); p = q; w_ *= 0.68
    return over(img, np.array([0.08, 0.05, 0.07], np.float32), m)
def S_scream(t, t0):
    u = t - t0; q = shake(t, t0, 34, 0.55, 8); w_ = 2.5; img = cam(IM['logan_scream'], 'scream', V('scream', t), t, sh=(q[0] + w_ * math.sin(90 * twos(t)), q[1]))[0]; return fl(img, t, 0.7 * (1 - 0.5 * clamp01(u / 1.0)), 14, inner=(0.8, 0.9), cy=560)
def S_armup(t, t0): return card_in(cam(IM['armup'], 'armup', V('armup', t), t, sh=(0, 26 * (1 - ease_out((t - t0) / 0.2))))[0], CARD_MF, t, CARD18, (1550, 155))
def S_hand(t, t0): return card_in(pov(cam(IM['hand_pov'], 'hand', V('hand', t), t)[0]), HUD_18, t, HUD18, (290, 325))
def S_luye(t, t0):
    q = shake(t, L['19'], 14, 0.4, 3) if t >= L['19'] else (0, 0); img = talk('luye_in', 'luye', t, '19', q)[0]
    return fl(img, t, 0.4 * (1 - (t - L['19']) / 0.6), 5) if 0 <= t - L['19'] < 0.6 else img
def S_lyp(t, t0):                                                             # from the open hand up to the face
    k = 1 - ease_io((t - t0 - 0.12) / 0.75); return card_in(talk('ly_point', 'lyp', t, '19', (0, -150 * k * 1.89))[0] if k <= 0 else tilt_ly(t, k), CARD_OX, t, CARD19, (1570, 155))
def tilt_ly(t, k):
    a, b = C['lyp']; u = V('lyp', t); r_, s_ = sway(t); return view(lids('ly_point', t, '19'), lerp(a[0], b[0], u), lerp(a[1], b[1], u) + 185 * k, lerp(a[2], b[2], u) * 1.012, rot=r_, sh=s_)[0]
def S_brow(t, t0): return cam(IM['brow_u'] if any(0 <= t - w < 0.17 for w in TW) else IM['brow'], 'brow', V('brow', t), t)[0]
def S_stand(t, t0): return talk('bai_stand', 'stand', t, '20')[0]
def S_grin(t, t0): return card_in(pov(cam(IM['ly_grin'], 'grin', V('grin', t), t)[0]), HUD_20, t, HUD20, (355, 285))
def S_tl21(t, t0): return talk('tielan_talk', 'tl21', t, '21')[0]
def S_tlc(t, t0):
    img = talk('tielan_close', 'tlc', t, '21')[0]
    if t >= HUD21: img = pov(img, clamp01((t - HUD21) / 0.12))
    return card_in(card_in(img, CARD_QZ, t, CARD21, (290, 340)), HUD_21, t, HUD21, (1600, 230))
def S_last(t, t0):
    img, M = talk('last', 'last', t, '22', (0, 0)); x, y = pt(M, 1330, 455)
    img = fx_text(img, '第九趟', x, y, 60, 1.0, rot=0.0); img = fx_text(img, 'lap nine', x, y + 52, 34, fk='song'); return comp(img, counter(t))
