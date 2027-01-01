# Shared code graphics for Episode 9, so that eight scenes built in parallel show the same tone marks, cards, corner, messages, contract, poster, two-lens view and end card.   demo: ui9.py out.jpg
# Everything in ui8.py is here too (from ui8 import *): status_layer, counter_layer, hud_layer, on_paper, comments_layer, live_layer, phone, pencil look, F, line ... CARDS and MSG are this episode's.
# Two kinds of function.  *_layer: RGBA float32 (1080, 1920, 4), put on with fx.comp(img, layer).   *_paper / *_screen: a flat RGB float32 picture of its own size, for on_paper(plate, pic, quad) or a full-screen insert.
import math, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ui8
from ui8 import *   # noqa
from ui8 import _lay, _dot, _new, _arr, _paper, _w, _lantern
from paths import REF
GREEN = (60, 160, 80)
# quads in source pixels (1536x1024): top left, top right, bottom right, bottom left
POSTER_QUAD = ((722, 340), (852, 340), (852, 534), (722, 534))      # bare plaster between kitchen door and window, set_yard_day.png and set_yard_night.png. From scene 3 row 15 on it is there in every picture of that wall
SIGN_QUAD = ((645, 122), (982, 122), (982, 196), (645, 196))        # the board over the inner door, set_shop.png
BELT_QUAD = ((1262, 412), (1380, 418), (1376, 522), (1258, 516))    # the round plate of the belt, set_shop.png. The close drawing has its own plate: measure it

# ------------------------------------------------------------------ the four tones as four punches
def _smooth(pts, n=90):
    """Catmull-Rom through the points, evenly spaced."""
    p = np.float32([pts[0]] + list(pts) + [pts[-1]]); out = []
    for i in range(1, len(p) - 2):
        t = np.linspace(0, 1, 40, endpoint=False)[:, None]; a, b, c, d = p[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    q = np.vstack(out + [p[-2:-1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, s[-1], n); return np.stack([np.interp(u, s, q[:, k]) for k in (0, 1)], 1)
def tone_path_layer(pts, t=1.0, w=30, fade=1.0, glow=True):
    """the tone mark drawn in gold along the path of the fist (or of her head, tone 3). pts = 2 to 6 SCREEN points from the start of the move to its end: map them through the shot's camera so the mark follows it.
    t 0..1 = how much is drawn: run it over 4 to 6 frames, ending on the contact frame. Thick where the punch lands, as in a brush stroke. fade 1..0 = take it away."""
    q = _smooth(pts); n = max(2, int(len(q) * min(1, max(0, t)))); im = Image.new('L', (W * 2, H * 2), 0); d = ImageDraw.Draw(im)
    for i in range(n): r = w * (.42 + .58 * (i / (len(q) - 1)) ** .8) ; x, y = q[i] * 2; d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    a = cv2.resize(np.array(im).astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA); out = np.zeros((H, W, 4), np.float32); edge = np.clip(cv2.GaussianBlur(cv2.dilate(a, np.ones((9, 9))), (0, 0), 1), 0, 1)
    g = cv2.GaussianBlur(a, (0, 0), 22) * .75 if glow else a * 0; al = np.clip(np.maximum(edge, g), 0, 1); col = np.float32([1, .80, .30]) * a[..., None] + (1 - a[..., None]) * np.where(edge[..., None] > .5, np.float32([.35, .16, .02]), np.float32([1, .62, .12])); out[..., :3] = col; out[..., 3] = al * fade; return out
def tone_points(tone, cx, cy, s=300):
    """the plain mark: 1 flat, 2 rising, 3 down and up, 4 falling. s = width in px."""
    h = s / 2; return {1: [(cx - h, cy), (cx + h, cy)], 2: [(cx - h * .7, cy + h * .62), (cx + h * .7, cy - h * .62)], 3: [(cx - h * .85, cy - h * .5), (cx, cy + h * .55), (cx + h * .85, cy - h * .5)], 4: [(cx - h * .7, cy - h * .62), (cx + h * .7, cy + h * .62)]}[tone]
def tone_mark_layer(tone, cx=960, cy=540, s=420, **k): return tone_path_layer(tone_points(tone, cx, cy, s), **k)
def tone_row_layer(n=3, tones=(1, 3, 4), hanzi=None, y=540, t=1.0):
    """7.3: three marks in the black, one on each beat (n = how many are out, t = the newest one being drawn). hanzi='真可爱' puts the characters under them (7.5)."""
    out = np.zeros((H, W, 4), np.float32)
    for i in range(n):
        l = tone_mark_layer(tones[i], 480 + 480 * i, y - (120 if hanzi else 0), 300, t=t if i == n - 1 else 1, w=26); a, b = l[..., 3:], out[..., 3:]; c = a + b * (1 - a); out = np.concatenate([(l[..., :3] * a + out[..., :3] * b * (1 - a)) / np.maximum(c, 1e-4), c], 2)
    if hanzi: z = _lay(lambda d: [d.text((480 + 480 * i, y + 150), hanzi[i], font=F(260), fill=GOLD, anchor='mm', stroke_width=10, stroke_fill=(24, 12, 8, 255)) for i in range(n)]); a = z[..., 3:]; out = np.concatenate([z[..., :3] * a + out[..., :3] * (1 - a), np.maximum(a, out[..., 3:])], 2)
    return out

# ------------------------------------------------------------------ teaching cards (cream, gold edge: the look of Episodes 3 to 8)
def _tone(d, x, y, s, k, col, lw): P = tone_points(k, x, y, s); d.line(P, fill=col, width=lw, joint='curve'); [_dot(d, a, b, lw / 2, col) for a, b in P]
def card_layer(rows, x=560, y=60, foot=None, hs=92):
    """rows = [(hanzi, pinyin, English, None | 'ok' | 'no' [, tone 1-4]), ...]. hanzi may be [('吃铁兰', None), ('家', 'gold'), ...]: only the named part is gold. tone draws that mark at the right end. foot = a string, or a list mixing strings and tone numbers. Keep it off faces and hair."""
    def zw(d, z): return sum(d.textlength(p if isinstance(p, str) else p[0], font=F(hs)) for p in ([z] if isinstance(z, str) else z))
    def dr(d):
        rw = [r + (None,) * (5 - len(r)) for r in rows]; c1 = max(zw(d, r[0]) for r in rw) + 40; fs = F(44, 's'); ft = [foot] if isinstance(foot, str) else foot; fw = sum(d.textlength(p, font=fs) if isinstance(p, str) else 50 for p in ft or [])
        extra = (90 if any(r[3] for r in rw) else 0) + (110 if any(r[4] for r in rw) else 0); ww = max(fw + 70, c1 + max(max(d.textlength(r[1], font=F(52, 's')), d.textlength(r[2], font=fs)) for r in rw) + 80 + extra); hh = len(rw) * 146 + 28 + (64 if foot else 0)
        d.rounded_rectangle([x + 6, y + 8, x + ww + 6, y + hh + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + ww, y + hh], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        for i, (z, p, e, m, tn) in enumerate(rw):
            cy = y + 14 + 146 * i + 73; cx = x + 36; G = (220, 150, 20, 255); N = (150, 130, 112, 255)
            for part in ([(z, None if m == 'no' else 'gold')] if isinstance(z, str) else z): d.text((cx, cy), part[0], font=F(hs), fill=G if part[1] == 'gold' else N, anchor='lm'); cx += d.textlength(part[0], font=F(hs))
            d.text((x + 36 + c1, cy - 32), p, font=F(52, 's'), fill=(45, 30, 25, 255), anchor='lm'); d.text((x + 36 + c1, cy + 34), e, font=fs, fill=(110, 80, 65, 255), anchor='lm')
            if m: line(d, x + ww - 98, cy, [m], 74)
            if tn: _tone(d, x + ww - 74 - (90 if any(r[3] for r in rw) else 0), cy, 72, tn, (220, 150, 20, 255), 13)
            if i: d.line([(x + 28, y + 14 + 146 * i), (x + ww - 28, y + 14 + 146 * i)], fill=(228, 218, 202, 255), width=3)
        if foot:
            cx = x + (ww - fw) / 2
            for p in ft:
                if isinstance(p, str): d.text((cx, y + hh - 42), p, font=fs, fill=(110, 80, 65, 255), anchor='lm'); cx += d.textlength(p, font=fs)
                else: _tone(d, cx + 25, y + hh - 40, 34, p, (220, 150, 20, 255), 7); cx += 50
    return _lay(dr)
def _1(z, p, e): return dict(rows=[(z, p, e, None)])
CARDS = {   # every card in the script, one place: card_layer(**CARDS['2.9'], x=.., y=..)
 '1.5': _1('豆腐', 'dòufu', 'tofu'),
 '1.8': dict(rows=[('吃铁兰的豆腐', 'chī Tiě Lán de dòufu', 'to grope Tie Lan', 'no'), ([('吃铁兰', None), ('家', 'gold'), ('的豆腐', None)], 'chī Tiě Lán jiā de dòufu', "to eat her family's tofu", 'ok')], hs=76),
 '1.8b': dict(rows=[('吃铁兰的豆腐', 'chī Tiě Lán de dòufu', 'to take advantage of Tie Lan', 'no'), ([('吃铁兰', None), ('家', 'gold'), ('的豆腐', None)], 'chī Tiě Lán jiā de dòufu', "to eat her family's tofu", 'ok')], hs=76),
 '1.10': _1('亏', 'kuī', 'to lose out'), '1.13': _1('声调', 'shēngdiào', 'a tone'), '2.2': _1('拳', 'quán', 'a punch'),
 '2.9': dict(rows=[('水饺', 'shuǐjiǎo', 'dumplings', 'ok'), ('睡觉', 'shuìjiào', 'to sleep', 'no')], foot=[3, 3, ' , not ', 4, 4]),
 '2.10': dict(rows=[('杯子', 'bēizi', 'a cup', 'ok', 1), ('被子', 'bèizi', 'a quilt', 'no', 4)]), '2.11': _1('直接', 'zhíjiē', 'direct'),
 '2.13': dict(rows=[('上场', 'shàngchǎng', 'to step into the ring', 'ok'), ('上床', 'shàngchuáng', 'to go to bed with', 'no')]), '2.13b': dict(rows=[('上场', 'shàngchǎng', 'to step into the ring', 'ok'), ('上船', 'shàngchuán', 'to board a boat', 'no')]),
 '3.2': _1('感冒', 'gǎnmào', 'to have a cold'), '3.4': _1('左撇子', 'zuǒpiězi', 'a left-hander'), '3.7': _1('对手', 'duìshǒu', 'an opponent'), '3.12': dict(rows=[('合同', 'hétong', 'a contract', None), ('腰带', 'yāodài', 'a belt', None)]), '3.13': _1('替身', 'tìshēn', 'a stunt double'),
 '4.2': _1('刚好', 'gānghǎo', 'just right'), '4.7': _1('抱住', 'bàozhù', 'to get hold of'), '4.11': dict(rows=[('疼', 'téng', 'it hurts', None), ('停', 'tíng', 'stop', None)], foot='one letter'),
 '5.1': _1('废纸', 'fèizhǐ', 'scrap paper'), '5.3': _1('罚', 'fá', 'to fine, to punish'), '5.10': _1('审核', 'shěnhé', 'to check and approve'),
 '6.3': dict(rows=[('陪', 'péi', 'to keep someone company', None), ('赔', 'péi', 'to pay damages', None)], foot='the same sound'), '6.15': _1('成交', 'chéngjiāo', "it's a deal"), '7.2': _1('耳朵', 'ěrduo', 'ears'),
 '7.5': dict(rows=[('真', 'zhēn', 'so, really', None, 1), ('可', 'kě', '(first half of "cute")', None, 3), ('爱', 'ài', 'love', None, 4)]),
 '7.16': dict(rows=[('可爱', "kě'ài", 'cute', None, 4), ('可怜', 'kělián', 'pitiful', None, 2)], foot='one tone, one punch'), '8.6': _1('陪', 'péi', 'to keep someone company, to be there with them')}
DATES = {'2.1': ['星期六', '.', '凌晨3', ':', '00'], '7.1': ['星期三', '.', '第38下']}
def date_layer(items, at=(70, 64), s=64):
    """the time card, top left: date_layer(DATES['2.1'])."""
    def dr(d): w = line_w(d, items, s) + 64; d.rounded_rectangle([at[0], at[1], at[0] + w, at[1] + s * 1.75], 14, fill=(20, 14, 8, 225), outline=GOLD, width=4); line(d, at[0] + 32, at[1] + s * .88, items, s, HTXT)
    return _lay(dr)

# ------------------------------------------------------------------ HUD: hud_layer(**HUD['4.4'], at=(..)).  Only on the view of whoever WEARS the glasses
HUD = {'1.3': dict(items=['世界冠军', '.', '训练基地', '.', '到了', ' ', 'ok']), '3.9': dict(items=['爱荷华', '.', '安守仁的老家'], sub=['对他', ':', '1胜0负']), '4.4': dict(items=['组合', ':', '一、三、四', '.', '第7次'], s=38), '7.6': dict(items=['组合', ':', '一、三、四', '.', '第100次'])}
# status corner: status_layer(365, 6, money_from=95, lit=..) scene 5 row 7;  status_layer(365, 6) row 9.   counter_layer(new=9, old=8) scene 8 row 5.

# ------------------------------------------------------------------ phones
ui8.FACE.update({'妈妈': ((196, 110, 84), '妈'), 'GFC': ((24, 24, 28), 'G')})
MSG = {'5.9': ('签证代办', [[['地址已收到', ' ', 'ok']], [['审核需要', ':'], ['15天']]]), '5.11': ('签证代办', [[['地址已收到', ' ', 'ok']], [['审核需要', ':'], ['15天']], ['大公司合同', ['可以加急', ':', ('1天', RED)]]])}
def message(row, **k): n, b = MSG[row]; return phone(n, b, **k)
def colds_screen(n=12, size=(1000, 1760)):
    """3.2: twelve sparring partners, twelve colds, 09:00 to 09:03. n = how many have come in."""
    im, d = _new(*size, (236, 236, 240)); w, h = size; C = [(90, 120, 170), (170, 90, 70), (80, 140, 110), (150, 120, 60), (120, 90, 150), (70, 130, 150)]; T = [0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 3, 3]
    for i in range(n):
        y = 190 + i * 128; d.ellipse([40, y, 140, y + 100], fill=C[i % 6]); d.text((90, y + 49), str(i + 1), font=F(50), fill=(255, 250, 235), anchor='mm'); d.rounded_rectangle([166, y, 720, y + 108], 30, fill=(255, 255, 255)); d.text((200, y + 53), '感冒了', font=F(84), fill=INK, anchor='lm'); line(d, 950, y + 54, ['09', ':', f'0{T[i]}'], 50, GREY, anchor='r')
    d.rectangle([0, 0, w, 160], fill=(248, 248, 250)); d.text((w / 2, 88), '陪练（12）', font=F(74), fill=INK, anchor='mm'); return _arr(im)
def notice_screen(kind='fine', size=(1000, 1500)):
    """'fine' (6.1): GFC · 通知 · 铁兰：合作违约 · 赔 ¥3,000,000.   'ban' (5.3, half a second): 不准合作, the notice of Episode 6 scene 7."""
    im, d = _new(*size, (238, 238, 242)); w, h = size; d.rectangle([0, 0, w, 190], fill=(24, 24, 28)); line(d, 50, 98, [('GFC', (222, 176, 70)), '.', '通知' if kind == 'fine' else '通知全体签约选手'], 84 if kind == 'fine' else 66, (245, 240, 230)); d.rounded_rectangle([40, 240, w - 40, 1180], 36, fill=(255, 255, 255), outline=(212, 212, 220), width=3)
    if kind == 'fine': line(d, 90, 390, ['铁兰', ':'], 130); d.text((90, 570), '合作违约', font=F(150), fill=INK, anchor='lm'); d.line([(90, 700), (w - 90, 700)], fill=(222, 222, 228), width=4); d.text((90, 820), '赔', font=F(190), fill=RED, anchor='lm'); line(d, w / 2, 1040, ['Y', '3,000,000'], 132, RED, anchor='m')
    else:
        for i, s in enumerate(('安守仁', '刘丝雨', '灯笼AI')): _dot(d, 110, 350 + i * 130, 13, (190, 60, 50)); d.text((150, 350 + i * 130), s, font=F(88), fill=INK, anchor='lm')
        d.line([(80, 740), (w - 80, 740)], fill=(222, 222, 228), width=4); d.text((w / 2, 950), '不准合作', font=F(210), fill=RED, anchor='mm')
    return _arr(im)
def call_screen(state='ring', sec=1, size=(1000, 1500), talk=None):
    """Rex's call, scene 6 (the contact is 老板, as since Episode 5). state ring | talk | over. talk = a seed while he speaks: the bars move."""
    im, d = _new(*size, (16, 18, 24)); cx = size[0] / 2; g = (190, 196, 210); d.ellipse([cx - 130, 170, cx + 130, 430], fill=(52, 56, 68)); d.ellipse([cx - 48, 220, cx + 48, 316], fill=(110, 116, 132)); d.pieslice([cx - 94, 322, cx + 94, 506], 180, 360, fill=(110, 116, 132)); d.text((cx, 560), '老板', font=F(150), fill=(245, 245, 250), anchor='mm')
    if state == 'talk': line(d, cx, 720, [('通话中', (120, 220, 140)), ' ', f'{sec // 60:02d}', ':', f'{sec % 60:02d}'], 72, g, anchor='m')
    else: d.text((cx, 720), {'ring': '来电', 'over': '通话结束'}[state], font=F(86), fill=(120, 220, 140) if state == 'ring' else (235, 90, 80), anchor='mm')
    if state == 'talk':
        r = np.random.default_rng(talk or 0)
        for i in range(21): hh = 10 + 80 * r.random() * math.sin(math.pi * (i + .5) / 21) if talk else 7; d.rounded_rectangle([cx - 300 + i * 29, 900 - hh, cx - 284 + i * 29, 900 + hh], 7, fill=(255, 205, 90))
    for x, c in (((cx - 230, (228, 60, 56)), (cx + 230, (62, 190, 96))) if state == 'ring' else ((cx, (228, 60, 56) if state == 'talk' else (90, 92, 100)),)): d.ellipse([x - 96, 1090, x + 96, 1282], fill=c); up = x > cx; d.arc([x - 54, 1186 - (70 if up else 26), x + 54, 1186 + (40 if up else 84)], 20 if up else 200, 160 if up else 340, fill=(255, 255, 255), width=25)
    return _arr(im)
def voice_message_screen(p=0.0, size=(1000, 1500)):
    """8.8 to 8.11: 妈妈 · 语音消息 · 0:14. p 0..1 = played."""
    im, d = _new(*size, (18, 20, 28)); w, h = size; d.ellipse([w / 2 - 130, 190, w / 2 + 130, 450], fill=(196, 110, 84)); d.text((w / 2, 316), '妈', font=F(150), fill=(255, 246, 225), anchor='mm'); d.text((w / 2, 560), '妈妈', font=F(150), fill=(245, 245, 250), anchor='mm'); line(d, w / 2, 730, ['语音消息', '.', '0', ':', '14'], 84, (190, 196, 210), anchor='m')
    d.rounded_rectangle([70, 850, w - 70, 1080], 60, fill=(44, 48, 62)); d.ellipse([110, 890, 260, 1040], fill=(255, 205, 90)); (d.polygon([(165, 925), (165, 1005), (228, 965)], fill=(24, 20, 20)) if p <= 0 or p >= 1 else [d.rounded_rectangle([x, 928, x + 20, 1002], 5, fill=(24, 20, 20)) for x in (158, 192)]); r = np.random.default_rng(14)
    for i in range(26): hh = 12 + 62 * r.random() * (.4 + .6 * math.sin(math.pi * (i + .5) / 26)); x = 300 + i * 23; d.rounded_rectangle([x, 965 - hh, x + 12, 965 + hh], 6, fill=(255, 205, 90) if (i + .5) / 26 <= p else (120, 126, 146))
    return _arr(im)
COMMENTS = ['差一个字就进去了', '豆腐硬不硬？', '下单！']; COMMENTS_BILI = ['差一个字就完了', '好吃吗？', '下单！']      # 5.6: comments_layer(COMMENTS, n=..)

# ------------------------------------------------------------------ papers and signs
def eticket_paper():
    """8.10: 新海 → 爱荷华 · 单程 · 经济舱 · 星期天 23:55 · 付款人：妈妈.  Shown on his phone.   1000 x 1500."""
    im = _paper(1000, 1500, (250, 246, 236), 5); d = ImageDraw.Draw(im); b = (52, 92, 140); d.rectangle([0, 0, 1000, 210], fill=b); d.text((70, 108), '电子机票', font=F(96), fill=(255, 250, 238), anchor='lm'); line(d, 500, 380, ['新海', '>', '爱荷华'], 148, anchor='m'); d.line([(70, 510), (930, 510)], fill=(200, 192, 178), width=4)
    line(d, 70, 640, [('单程', RED), '.', '经济舱'], 130); line(d, 70, 830, ['星期天'], 130); line(d, 70, 1000, ['23', ':', '55'], 190, b); d.line([(70, 1140), (930, 1140)], fill=(200, 192, 178), width=4); line(d, 70, 1300, [('付款人', GREY), (' ', GREY), '妈妈'], 128); _dot(d, 484, 1280, 9, GREY); _dot(d, 484, 1326, 9, GREY); return _arr(im)
def poster_paper():
    """Casey's fight poster (3.7, 3.8, 3.15, 7.14): 收割机 · CASEY BOONE · 左撇子 · 摔跤 · 23胜0负 · 爱荷华, and 下个星期天 20:00.   900 x 1340. Print: on_paper(plate, poster_paper(), POSTER_QUAD)."""
    s = Image.open(REF + 'casey.png').convert('RGB').crop((62, 90, 962, 1000)); im = Image.new('RGB', (900, 1340), (250, 196, 12)); im.paste(s, (0, 0)); d = ImageDraw.Draw(im); DK = (28, 42, 34)
    d.polygon([(0, 800), (900, 740), (900, 1340), (0, 1340)], fill=DK); d.polygon([(0, 790), (900, 730), (900, 748), (0, 808)], fill=(250, 196, 12)); d.text((450, 886), '收割机', font=F(210), fill=(250, 200, 30), anchor='mm'); d.text((450, 1024), 'CASEY BOONE', font=F(88), fill=(255, 250, 235), anchor='mm')
    line(d, 450, 1112, ['左撇子', '.', '摔跤', '.', '爱荷华'], 66, (255, 250, 235), anchor='m'); line(d, 450, 1196, ['23胜0负'], 78, (250, 200, 30), anchor='m'); d.rectangle([0, 1246, 900, 1340], fill=(190, 34, 30)); line(d, 450, 1294, ['下个星期天', ' ', '20', ':', '00'], 66, (255, 250, 235), anchor='m'); d.rectangle([6, 6, 893, 1333], outline=(255, 246, 220), width=10); return _arr(im)
def _ink(im, lay, col, a=.85, seed=5): m = np.array(lay).astype(np.float32) / 255; m *= a * (.72 + .28 * np.random.default_rng(seed).random(m.shape).astype(np.float32)); return _arr(im) * (1 - m[..., None]) + np.float32(col) * m[..., None]
def spy_note():
    """3.3, pencil: 十二个人。每人五千。还送帽子。——瘦哥   1000 x 620."""
    im = _paper(1000, 620, (240, 232, 206), 11); lay = Image.new('L', im.size, 0); q = ImageDraw.Draw(lay)
    for y, t in ((110, '十二个人。'), (260, '每人五千。'), (410, '还送帽子。')): q.text((60, y), t, font=F(124, 's'), fill=235, anchor='lm')
    q.line([(540, 540), (700, 532)], fill=230, width=7); q.text((722, 532), '瘦哥', font=F(112, 's'), fill=235, anchor='lm'); return _ink(im, lay.rotate(1.8, resample=Image.BICUBIC), [.28, .28, .32])
def address_paper(stamp=1.0, signed=True):
    """5.2 to 5.5: the form. 公司地址：铁家豆腐. stamp 0 = not yet, 0..1 = the stamp landing (scale), 1 = there, with a smear of soy milk.   1000 x 1300."""
    im = _paper(1000, 1300, seed=3); d = ImageDraw.Draw(im); d.text((500, 120), '灯笼AI', font=F(96), fill=INK, anchor='mm'); d.line([(70, 200), (930, 200)], fill=(190, 180, 165), width=4); line(d, 80, 320, [('公司地址', GREY), (' ', GREY)], 100, GREY); _dot(d, 500, 304, 8, GREY); _dot(d, 500, 342, 8, GREY); d.line([(80, 560), (920, 560)], fill=GREY, width=4)
    for i in range(5): d.rectangle([80, 640 + i * 40, 80 + 840 * (1 if i < 4 else .5), 650 + i * 40], fill=(206, 198, 184))
    a = _arr(im)
    if signed: lay = Image.new('L', im.size, 0); ImageDraw.Draw(lay).text((90, 468), '铁家豆腐', font=F(190, 's'), fill=255, anchor='lm'); a = _ink(Image.fromarray((a * 255).astype(np.uint8)), lay.rotate(1.2, resample=Image.BICUBIC), [.10, .14, .36], .95)
    if stamp > 0:
        k = 1 + .8 * (1 - stamp); st = Image.new('RGBA', (460, 460), (0, 0, 0, 0)); q = ImageDraw.Draw(st); q.rounded_rectangle([20, 20, 440, 440], 26, outline=RED + (255,), width=20); [q.text((128 + 204 * (i % 2), 130 + 200 * (i // 2)), c, font=F(178), fill=RED + (255,), anchor='mm') for i, c in enumerate('铁家豆腐')]
        st = st.rotate(-8, resample=Image.BICUBIC, expand=True); st = st.resize((int(st.width * k), int(st.height * k))); p = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); p.paste(st, (660 - st.width // 2, 1000 - st.height // 2), st); a = _arr(p)
        if stamp >= 1:      # soy milk: a pale wet smear across one corner of the stamp
            m = np.zeros(a.shape[:2], np.uint8); cv2.ellipse(m, (800, 1120), (150, 44), -24, 0, 360, 255, -1); cv2.ellipse(m, (905, 1060), (30, 18), -24, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 2.5)[..., None] / 255.; rim = np.clip(cv2.GaussianBlur(m[..., 0], (0, 0), 7) - m[..., 0] * .6, 0, 1)[..., None]; a = a * (1 - m * .62) + np.float32([1, .99, .94]) * m * .62 - rim * .10
    return np.clip(a, 0, 1)
def deal_paper(n=3):
    """6.9 to 6.13, tofu-shop pencil on the back of a contract. n = lines written: 1 她赢, 2 她输, 3 一个字.   1000 x 1300."""
    im = _paper(1000, 1300, (242, 236, 218), 13); lay = Image.new('L', im.size, 0); q = ImageDraw.Draw(lay); f = lambda s: F(s, 's')
    B = [(130, ['她赢：', '三百万不要了。', 'GFC签灯。直播。']), (620, ['她输：', '灯，给他。']), (980, ['说错一个字：', '没了。'])]
    for y, ls in B[:n]: [q.text((70 if i == 0 else 130, y + i * 140), t, font=f(104 if i else 124), fill=240, anchor='lm') for i, t in enumerate(ls)]
    return _ink(im, lay.rotate(.9, resample=Image.BICUBIC), [.25, .25, .30], .92)
def letters_on(src, text, quad, col=(224, 176, 84), px=300, shadow=True):
    """carved and painted letters on a drawn wooden board: keeps the board's own light and grain."""
    h, w = src.shape[:2]; ph = 400; pw = round(ph * math.dist(quad[0], quad[1]) / math.dist(quad[0], quad[3])); im = Image.new('L', (pw, ph), 0); q = ImageDraw.Draw(im); s = min(px, int(pw / len(text) * .92)); [q.text(((i + .5) * pw / len(text), ph / 2), c, font=F(s), fill=255, anchor='mm') for i, c in enumerate(text)]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(quad)); k = max(1, pw / math.dist(quad[0], quad[1])); m = cv2.warpPerspective(cv2.GaussianBlur(np.array(im).astype(np.float32) / 255, (0, 0), k * .35), M, (w, h)); lum = cv2.GaussianBlur(src.mean(2), (0, 0), 3); box = cv2.warpPerspective(np.ones((ph, pw), np.float32), M, (w, h)) > .5; rel = np.clip(lum / max(.02, np.percentile(lum[box], 70)), .4, 1.5)[..., None]; lvl = min(1, .45 + 1.2 * float(np.percentile(lum[box], 90)))
    if shadow: src = src * (1 - .6 * np.roll(m, (2, 2), (0, 1))[..., None] * (1 - m[..., None]))
    return np.clip(src * (1 - m[..., None]) + np.float32(col) / 255 * rel * lvl * m[..., None], 0, 1)
def belt_on(src, quad):
    """GFC engraved on the blank gold plate of the belt (1.5, 3.12, 5.12): dark cut, light lower edge."""
    h, w = src.shape[:2]; im = Image.new('L', (600, 600), 0); q = ImageDraw.Draw(im); q.text((300, 300), 'GFC', font=F(236), fill=255, anchor='mm'); q.ellipse([24, 24, 576, 576], outline=255, width=12); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [600, 0], [600, 600], [0, 600]]), np.float32(quad)); k = 600 / math.dist(quad[0], quad[1])
    m = cv2.warpPerspective(cv2.GaussianBlur(np.array(im).astype(np.float32) / 255, (0, 0), max(.01, k * .35)), M, (w, h))[..., None]; o = max(1, round(1.6 / k * 3)); return np.clip(src * (1 - .72 * m) + .35 * np.clip(np.roll(m, o, 0) - m, 0, 1), 0, 1)
def wet_writing(n=3, wiped=0.0, size=(1200, 460)):
    """7.15: 真可爱 written on the mat with a wet finger, black on white for on_paper(.., stroke=True, ink=.55). n = characters written, wiped 0..1 = 爱 being wiped out from left to right (a wet smear stays)."""
    lay = Image.new('L', size, 0); q = ImageDraw.Draw(lay); [q.text((200 + 400 * i, 230), c, font=F(360, 's'), fill=255, anchor='mm', stroke_width=7, stroke_fill=255) for i, c in enumerate('真可爱'[:n])]; a = cv2.GaussianBlur(np.array(lay).astype(np.float32) / 255, (0, 0), 3)
    if wiped > 0: x = int(790 + 400 * wiped); sm = np.zeros(a.shape, np.uint8); cv2.ellipse(sm, (int((790 + x) / 2), 240), (max(1, (x - 790) // 2), 130), -6, 0, 360, 255, -1); sm = cv2.GaussianBlur(sm, (0, 0), 9).astype(np.float32) / 255; a = np.where(np.arange(size[0])[None] < x, a * (1 - sm), a); a = np.maximum(a, sm * .32)
    return np.repeat(1 - a[..., None], 3, 2)

# ------------------------------------------------------------------ 8.14 the glasses on the table, lit by themselves, lenses toward us
def lens_screen(side, size=(900, 560)):
    """'L' = 星期天 20:00 · 决赛, 'R' = 星期天 23:55 · 航班: what shines on each lens (viewer's left and right)."""
    im, d = _new(*size, (22, 16, 9)); w, h = size; a, b = (('20', '00'), '决赛') if side == 'L' else (('23', '55'), '航班'); d.text((w / 2, h * .2), '星期天', font=F(104), fill=(255, 240, 205), anchor='mm'); line(d, w / 2, h * .5, [a[0], ':', a[1]], 190, (255, 205, 90), anchor='m'); d.text((w / 2, h * .82), b, font=F(118), fill=(255, 240, 205), anchor='mm'); return _arr(im)
def lenses_on(src, qL, qR, on=1.0):
    """print both on a drawing of the glasses: light is added to the glass, and a soft gold glow round it. qL, qR = four corners of the glass of the VIEWER'S left and right lens."""
    h, w = src.shape[:2]; out = src.copy()
    for s, q in (('L', qL), ('R', qR)):
        p = lens_screen(s); ph, pw = p.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(q)); k = max(1, pw / math.dist(q[0], q[1])); g = cv2.warpPerspective(cv2.GaussianBlur(p, (0, 0), max(.01, k * .35)), M, (w, h)); out = out + (g * .95 + cv2.GaussianBlur(g, (0, 0), w / 90) * .35) * on
    return np.clip(out, 0, 1)
def two_lens_layer(on=1.0, name=1.0):
    """the full-screen version: two big lenses drawn in code, each with its appointment, and across both 安守仁 · 预测：？？？ (name 0..1 = it comes on)."""
    def dr(d):
        for x0, s in ((110, 'L'), (1010, 'R')):
            d.rounded_rectangle([x0, 190, x0 + 800, 730], 110, fill=(22, 16, 9, 215), outline=(74, 74, 80, 255), width=22); a, b = (('20', '00'), '决赛') if s == 'L' else (('23', '55'), '航班'); cx = x0 + 400
            d.text((cx, 296), '星期天', font=F(84), fill=HTXT, anchor='mm'); line(d, cx, 440, [a[0], ':', a[1]], 190, GOLD, anchor='m'); d.text((cx, 612), b, font=F(108), fill=HTXT, anchor='mm')
        d.arc([880, 300, 1040, 460], 200, 340, fill=(74, 74, 80, 255), width=22)
    l = _lay(dr)
    if name > 0: z = _lay(lambda d: (lambda wd: (d.rounded_rectangle([960 - wd / 2 - 40, 770, 960 + wd / 2 + 40, 890], 18, fill=(20, 14, 8, 235), outline=GOLD, width=4), line(d, 960, 830, ['安守仁', '.', '预测', ':', ('？？？', GOLD)], 76, HTXT, anchor='m')))(line_w(d, ['安守仁', '.', '预测', ':', '？？？'], 76))); a = z[..., 3:] * name; l = np.concatenate([z[..., :3] * a + l[..., :3] * (1 - a), np.maximum(a, l[..., 3:])], 2)
    l[..., 3] *= on; return l

# ------------------------------------------------------------------ titles and the end card
def title_layer(y=800, a='第9集', b='《陪练》', en='Episode 9: "The Sparring Partner"'):
    """1.14, the look of Episode 8."""
    def dr(d):
        f = F(190); DK = (24, 12, 8, 255); k = dict(font=f, fill=GOLD, anchor='lm', stroke_width=16, stroke_fill=DK); wa, wb = d.textlength(a, font=f), d.textlength(b, font=f); x = (W - (wa + 104 + wb - 150)) / 2; d.text((x, y), a, **k)
        for v in (y - 42, y + 46): _dot(d, x + wa + 42, v, 32, DK); _dot(d, x + wa + 42, v, 17, GOLD)
        d.text((x + wa + 46, y), b, **k); d.text((W / 2, y + 152), en, font=F(54), fill=(255, 250, 240, 255), anchor='mm', stroke_width=8, stroke_fill=DK)
    return _lay(dr)
# the gold words of all eight scenes, in order; a word that comes back is shown once, where it first appears
WORDS = [tuple(x.replace('_', ' ') for x in w.split(' ', 2)) for w in """挨打 ái_dǎ to get hit|豆腐 dòufu tofu|冠军 guànjūn a champion|磨 mò to grind|便宜 piányi cheap; an advantage|亏 kuī to lose out|规矩 guīju a rule|声调 shēngdiào a tone
拳 quán a punch|平 píng flat|往 wǎng toward|水饺 shuǐjiǎo dumplings|杯子 bēizi a cup|直接 zhíjiē direct|准备 zhǔnbèi to get ready|上场 shàngchǎng to enter the ring
陪练 péiliàn a sparring partner|感冒 gǎnmào to have a cold|左撇子 zuǒpiězi a left-hander|摔跤 shuāijiāo to wrestle|对手 duìshǒu an opponent|合同 hétong a contract|腰带 yāodài a belt|替身 tìshēn a stunt double
公斤 gōngjīn a kilo|受伤 shòushāng to be injured|刚好 gānghǎo just right|抱 bào to hold, to hug|疼 téng it hurts|停 tíng to stop|松手 sōng_shǒu to let go|摔倒 shuāidǎo to fall down
地址 dìzhǐ an address|废纸 fèizhǐ scrap paper|罚 fá to fine|收 shōu to collect|朋友 péngyou a friend|付钱 fù_qián to pay|审核 shěnhé to check and approve|加急 jiājí express, rushed
通知 tōngzhī a notice|陪 péi to keep company|赔 péi to pay damages|输 shū to lose|赢 yíng to win|签 qiān to sign|成交 chéngjiāo it's a deal|错 cuò wrong
耳朵 ěrduo ears|拳头 quántou a fist|真 zhēn really|可爱 kě'ài cute|可怜 kělián pitiful|换 huàn to change|看得见 kàn_de_jiàn can see|谢谢 xièxie thank you
以前 yǐqián before|更 gèng even more|后面 hòumian behind|视频 shìpín a video|票 piào a ticket|回家 huí_jiā to go home|折 zhé to fold""".replace('\n', '|').split('|')]
PAGES = [WORDS[:32], WORDS[32:]]
def words_screen(page, k=99):
    """gold words, 1920x1080, page 0 or 1, the first k shown."""
    im, d = _new(W, H, (18, 20, 40)); line(d, W / 2, 70, ['第9集', '.', '金色词汇'], 58, (255, 205, 90), anchor='m'); d.text((W / 2, 124), f'Episode 9, gold words, {page + 1} / 2', font=F(32, 's'), fill=(210, 210, 225), anchor='mm')
    for i, (z, p, e) in enumerate(PAGES[page][:k]): x = 42 + (i // 8) * 462; y = 166 + (i % 8) * 113; d.rounded_rectangle([x, y, x + 446, y + 102], 16, fill=(38, 39, 56), outline=(160, 126, 58), width=2); d.text((x + 16, y + 51), z, font=F(54), fill=(255, 205, 90), anchor='lm'); q = x + 32 + d.textlength(z, font=F(54)); d.text((q, y + 32), p, font=F(36, 's'), fill=(255, 250, 240), anchor='lm'); s = 30; [s := s - 1 for _ in range(12) if d.textlength(e, font=F(s, 's')) > x + 436 - q]; d.text((q, y + 72), e, font=F(s, 's'), fill=(205, 205, 220), anchor='lm')
    return _arr(im)
def end_screen():
    """the last card, on black: 未完待续…… 第10集：《巅峰》."""
    im, d = _new(W, H, (0, 0, 0)); d.text((W / 2 - 110, H * .4), '未完待续', font=F(110, 's'), fill=(255, 244, 222), anchor='mm'); [_dot(d, W / 2 + 130 + i * 34, H * .4 + 8, 6, (255, 244, 222)) for i in range(6)]; line(d, W / 2, H * .58, ['第10集', ':', '《巅峰》'], 84, (255, 205, 90), anchor='m'); d.text((W / 2, H * .69), 'To be continued...  Episode 10: "The Summit"', font=F(40, 's'), fill=(225, 225, 230), anchor='mm'); return _arr(im)

if __name__ == '__main__':
    out = sys.argv[1]; comp = lambda i, l: i * (1 - l[..., 3:]) + l[..., :3] * l[..., 3:]; rd = lambda f: _arr(Image.open(REF + f)); up = lambda s: cv2.resize(s[80:944], (W, H), interpolation=cv2.INTER_CUBIC); grey = lambda v=.3: np.full((H, W, 3), v, np.float32)
    def side(ps, h=1000): r = np.hstack([np.pad(cv2.resize(p, (round(p.shape[1] * h / p.shape[0]), h), interpolation=cv2.INTER_AREA), ((0, 0), (14, 14), (0, 0))) for p in ps]); k = min(W / r.shape[1], 1); r = cv2.resize(r, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = grey(.22); y, x = (H - r.shape[0]) // 2, (W - r.shape[1]) // 2; c[y:y + r.shape[0], x:x + r.shape[1]] = r[:, :W]; return c
    def cards(*a):
        c = grey()
        for k, x, y in a: c = comp(c, card_layer(**CARDS[k], x=x, y=y))
        return c
    day, night, shop = (rd(f'set_{s}.png') for s in ('yard_day', 'yard_night', 'shop')); mat = ((610, 760), (930, 760), (950, 850), (590, 850)); pd = on_paper(day, poster_paper(), POSTER_QUAD); pn = on_paper(on_paper(night, poster_paper(), POSTER_QUAD), wet_writing(3, .6), mat, ink=.6, stroke=True)
    gl = rd('lantern_glasses.png'); fr = [comp(comp(up(belt_on(letters_on(shop, '铁家豆腐', SIGN_QUAD), BELT_QUAD)), hud_layer(**HUD['1.3'], at=(110, 820))), card_layer(**CARDS['1.5'], x=60, y=40)), comp(comp(up(pd), hud_layer(**HUD['3.9'], at=(90, 90))), status_layer(98, 9)), comp(comp(up(pn), date_layer(DATES['7.1'])), hud_layer(**HUD['7.6'], at=(1040, 80))),
          comp(comp(comp(comp(grey(.12), tone_mark_layer(1, 300, 300, 380)), tone_mark_layer(2, 760, 300, 380)), tone_mark_layer(3, 1200, 300, 380)), tone_path_layer([(1420, 120), (1600, 150), (1700, 300), (1720, 520)], t=1)), comp(grey(0), tone_row_layer(3)), comp(grey(.05), tone_row_layer(3, hanzi='真可爱')),
          cards(('1.8', 60, 40), ('2.9', 60, 420), ('2.10', 1000, 420), ('1.10', 60, 830)), cards(('2.13', 60, 40), ('2.13b', 60, 380), ('4.11', 60, 720), ('7.5', 1060, 560)), cards(('6.3', 60, 40), ('7.16', 60, 440), ('8.6', 60, 850), ('3.12', 1140, 440)),
          side([colds_screen(), notice_screen('ban'), notice_screen('fine'), message('5.9'), message('5.11')]), side([call_screen('ring'), call_screen('talk', 12, talk=4), call_screen('over'), voice_message_screen(.4), eticket_paper()]), side([poster_paper(), address_paper(0), address_paper(1), deal_paper(3)]),
          side([spy_note()], 620), comp(comp(comp(comp(grey(), status_layer(365, 6, money_from=95, lit=1)), counter_layer(new=9, old=8)), comments_layer(COMMENTS, at=(70, 120))), comments_layer(COMMENTS_BILI, at=(900, 120))), comp(up(pn) * .35, two_lens_layer()), words_screen(0), words_screen(1), comp(end_screen() * .5 + .5 * 0, title_layer(y=180))]
    fr = [cv2.resize(x, (960, 540), interpolation=cv2.INTER_AREA) for x in fr]; Image.fromarray((np.clip(np.vstack([np.hstack(fr[i:i + 3]) for i in range(0, len(fr), 3)]), 0, 1) * 255).astype(np.uint8)).save(out, quality=88)
