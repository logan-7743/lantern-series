# Shared code graphics for Episode 8, so that nine scenes built in parallel show the same corner, bedsheet screen, client list, papers and poster.   demo: ui8.py out.jpg
# Two kinds of function.  *_layer: RGBA float32 (1080, 1920, 4), put on with fx.comp(img, layer).   *_paper / *_screen / phone(): a flat RGB float32 picture of its own size,
# to be printed on a drawn sheet, door or page with on_paper() / on_cloth(), or shown full screen as an insert.   Punctuation (： · → ✓ ✗ −) is drawn as shapes: never trust a glyph.
import math, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui7 import F, _lay, _dot, clock_text, blood          # noqa  (blood: scene 6 row 11, switched off for Bilibili)
from paths import REF
W, H = 1920, 1080
GOLD, HTXT, WARN, OLD = (255, 205, 90, 255), (255, 240, 205, 255), (255, 120, 90, 255), (165, 145, 110, 255)
INK, GREY, RED, PAPER = (36, 32, 40), (112, 104, 98), (196, 34, 30), (246, 240, 226)
# quads on ref/set_roof_day.png and set_roof_night.png (1536x1024 source px): top left, top right, bottom right, bottom left
POSTER_QUAD = ((1135, 304), (1265, 301), (1265, 531), (1135, 528)); DOORWAY = (1322, 300, 1460, 640)
SHEET_QUAD = ((404, 303), (510, 316), (505, 487), (408, 480)); DOOR_QUAD = ((1190, 680), (1387, 690), (1260, 800), (996, 766))
KAI = '/System/Library/Fonts/Supplemental/Songti.ttc'

# ------------------------------------------------------------------ text helpers: a line is a list of strings and marks
def _w(d, it, f, s): return {':': .42, '.': .62, '>': 1.25, '-': .7, 'ok': .95, 'no': .95, ' ': .35, 'Y': .78}.get(it, None) * s if it in (':', '.', '>', '-', 'ok', 'no', ' ', 'Y') else d.textlength(it if isinstance(it, str) else it[0], font=f)
def line_w(d, items, s, k='heavy'): f = F(s, k); return sum(_w(d, it, f, s) for it in items)
def line(d, x, y, items, s, col=INK, k='heavy', anchor='l'):
    """items: strings, ('text', colour), or marks ':' full-width colon, '.' middle dot, '>' arrow, '-' minus, 'ok' tick, 'no' cross, ' ' gap, 'Y' the yuan sign (the heavy font has NO ¥: it prints nothing). y is the middle."""
    f = F(s, k); x -= line_w(d, items, s, k) * {'l': 0, 'm': .5, 'r': 1}[anchor]; lw = max(2, round(s * .085))
    for it in items:
        w = _w(d, it, f, s); cx = x + w / 2
        if it == ':': _dot(d, x + s * .17, y - s * .17, s * .065, col); _dot(d, x + s * .17, y + s * .23, s * .065, col)
        elif it == '.': _dot(d, cx, y + s * .03, s * .08, col)
        elif it == '>': d.line([(x + s * .15, y), (x + s * 1.08, y)], fill=col, width=lw); d.line([(x + s * .78, y - s * .28), (x + s * 1.1, y), (x + s * .78, y + s * .28)], fill=col, width=lw, joint='curve')
        elif it == '-': d.line([(x + s * .12, y + s * .03), (x + s * .56, y + s * .03)], fill=col, width=lw)
        elif it == 'Y': b = round(s * .17); d.line([(x + s * .08, y - s * .36), (cx, y), (x + s * .70, y - s * .36)], fill=col, width=b, joint='curve'); d.line([(cx, y - s * .02), (cx, y + s * .38)], fill=col, width=b); [d.line([(x + s * .12, y + s * q), (x + s * .66, y + s * q)], fill=col, width=round(s * .11)) for q in (.05, .22)]
        elif it == 'ok': d.line([(x + s * .18, y + s * .02), (x + s * .4, y + s * .27), (x + s * .84, y - s * .32)], fill=(60, 160, 80), width=round(s * .13), joint='curve')
        elif it == 'no': d.line([(x + s * .22, y - s * .27), (x + s * .76, y + s * .27)], fill=(205, 45, 40), width=round(s * .13)); d.line([(x + s * .76, y - s * .27), (x + s * .22, y + s * .27)], fill=(205, 45, 40), width=round(s * .13))
        elif it != ' ': t, c = (it, col) if isinstance(it, str) else it; d.text((x, y), t, font=f, fill=c, anchor='lm')
        x += w
    return x
def _new(w, h, bg): im = Image.new('RGB', (w, h), bg); return im, ImageDraw.Draw(im)
def _arr(im): return np.array(im.convert('RGB')).astype(np.float32) / 255
def _lantern(d, cx, cy, s, col, w):
    P = lambda x, y: (cx + x, cy + y); arc = lambda f: [P(s * .5 * f * math.sin(math.pi * (.1 + .8 * v)), -s * .45 + v * s * .9) for v in np.linspace(0, 1, 24)]
    d.line(arc(1) + arc(-1)[::-1] + [arc(1)[0]], fill=col, width=w, joint='curve')
    for f in (-.35, .35): d.line(arc(f), fill=col, width=max(2, w - 1))
    for y in (-.5, .5): d.line([P(-s * .18, s * y), P(s * .18, s * y)], fill=col, width=w * 2)
    d.line([P(0, s * .52), P(0, s * .72)], fill=col, width=w)

# ------------------------------------------------------------------ printing onto a drawing
def on_paper(src, pic, quad, ink=1.0, soft=.6, stroke=False):
    """PRINT pic (RGB) on a flat drawn paper, door or panel: multiplied by the drawing's own light, so its shadows and stains stay. stroke=True: pic is black writing on white and only darkens what is drawn (planks and doorknob stay): for the marker on the door. src = source-size plate, before the camera."""
    h, w = src.shape[:2]; ph, pw = pic.shape[:2]; k = max(1, pw / max(1, math.dist(quad[0], quad[1]))); p = cv2.GaussianBlur(pic, (0, 0), max(.01, k * .35)) if k > 1.5 else pic
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(quad)); q = cv2.warpPerspective(p, M, (w, h), flags=cv2.INTER_LINEAR)
    a = cv2.GaussianBlur(cv2.warpPerspective(np.ones((ph, pw), np.float32), M, (w, h)), (0, 0), soft)[..., None]
    if stroke: return src * (1 - a * ink * (1 - q))
    lum = cv2.GaussianBlur(src, (0, 0), 1.2); ref = np.percentile(lum[a[..., 0] > .9], 88, axis=0) if (a > .9).any() else 1.0
    return src * (1 - a * ink) + np.clip(q * np.clip(lum / np.maximum(ref, .05), 0, 1.15) * np.clip(ref * 1.02, 0, 1), 0, 1) * a * ink
def on_cloth(src, pic, quad, person=None, glow=.9, fold=.55):
    """the bedsheet SCREEN: pic shines on the cloth, the painted folds stay as light and dark. person = boolean mask of anybody standing in front. Fill the whole sheet: draw it wide and flat."""
    h, w = src.shape[:2]; ph, pw = pic.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [pw, 0], [pw, ph], [0, ph]]), np.float32(quad)); k = max(1, pw / max(1, math.dist(quad[0], quad[1])))
    q = cv2.warpPerspective(cv2.GaussianBlur(pic, (0, 0), max(.01, k * .35)), M, (w, h)); a = cv2.warpPerspective(np.ones((ph, pw), np.float32), M, (w, h)); a = np.where(a > .99, 1, 0).astype(np.float32)
    if person is not None: a[person] = 0
    a = cv2.GaussianBlur(a, (0, 0), .8)[..., None]; lum = src.mean(2, keepdims=True); m = lum[a > .9].mean() if (a > .9).any() else 1.0
    return src * (1 - a) + np.clip(q * glow * (1 - fold + fold * np.clip(lum / max(m, .05), .5, 1.35)), 0, 1) * a

# ------------------------------------------------------------------ status corner (HUD): only on whoever WEARS the glasses
def status_layer(money, visa, money_from=None, visa_from=None, lit=0.0, at=(64, 742)):
    """钱够：0天 · 签证：40天. money_from=0, money=100 → 钱够：0天 → 100天 (5.11). visa_from=38, visa=10 (9.11). lit 1 → 0 = the red flash when it changes. Spin the number by calling it with changing values."""
    it = ['钱够', ':'] + ([(f'{money_from}天', OLD), '>'] if money_from is not None else []) + [(str(money), WARN if money_from is not None else GOLD), '天', '.', '签证', ':'] + ([(f'{visa_from}天', OLD), '>'] if visa_from is not None else []) + [(str(visa), WARN if visa_from is not None else GOLD), '天']
    def dr(d):
        x, y = at; w = 84 + line_w(d, it, 46) + 26
        d.rounded_rectangle([x, y, x + w, y + 76], 12, fill=(20, 14, 8, 225), outline=GOLD if lit < .5 else WARN, width=3 if lit < .5 else 6); _lantern(d, x + 44, y + 35, 40, GOLD, 3); line(d, x + 84, y + 38, it, 46, HTXT)
    return _lay(dr)
def counter_layer(label='真的听懂', new=8, old=7, at=(64, 660)):
    """small gold counter, a show graphic (scene 8 row 4: nobody wears the glasses, so NO status corner there)."""
    it = [label, ':', (str(old), OLD), '>', (str(new), GOLD)]
    def dr(d): x, y = at; d.rounded_rectangle([x, y, x + line_w(d, it, 44) + 56, y + 72], 12, fill=(20, 14, 8, 225), outline=GOLD, width=3); line(d, x + 28, y + 36, it, 44, HTXT)
    return _lay(dr)
def hud_layer(items, at=(110, 90), s=54, col=GOLD, sub=None):
    """one gold HUD box in Lantern's own style, e.g. ['木人', '.', '预测', ':', '不动', '.', '100%']. col=WARN for red."""
    def dr(d):
        x, y = at; w = max(line_w(d, items, s), line_w(d, sub, round(s * .6), 's') if sub else 0) + 60; h = round(s * (1.75 if not sub else 2.6)); d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(20, 14, 8, 205), outline=col, width=3)
        for sx, sy in ((x - 9, y - 9), (x + w + 9, y - 9), (x - 9, y + h + 9), (x + w + 9, y + h + 9)): dx, dy = (30 if sx < x else -30), (30 if sy < y else -30); d.line([(sx + dx, sy), (sx, sy), (sx, sy + dy)], fill=col, width=4)
        line(d, x + 30, y + s * .88, items, s, col if col != GOLD else HTXT)
        if sub: line(d, x + 30, y + s * 1.95, sub, round(s * .6), HTXT, 's')
    return _lay(dr)
def door_marker(money, visa, size=(1500, 620)):
    """the marker writing ON the door (1.13, 4.8, 9.6), black on white. Print it with on_paper(plate, door_marker(0, 40), quad, stroke=True). Handwritten: a little uneven. Not a HUD, so it may show without glasses."""
    im, d = _new(*size, (255, 255, 255)); lay = Image.new('L', size, 0); q = ImageDraw.Draw(lay); line(q, 90, 200, ['钱够', ':', f'{money}天'], 190, 255); line(q, 90, 430, ['签证', ':', f'{visa}天'], 190, 255); lay = lay.rotate(1.6, resample=Image.BICUBIC)
    n = np.random.default_rng(4).normal(0, 1, (size[1] // 4, size[0] // 4)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 2), size); a = np.array(lay).astype(np.float32) / 255 * np.clip(.93 + n * .25, .6, 1); return _arr(im) * (1 - a[..., None]) + np.float32([.07, .07, .09]) * a[..., None]

# ------------------------------------------------------------------ the bedsheet screen, live count, comments
def sheet_screen(rows, viewers=None, red=False, big=None, size=(1600, 1000)):
    """what Lantern shows on the sheet. rows = list of item lines, e.g. [['预测', ':', '右拳，然后看手机'], ['100%']]. red=True for 石脸 (5.14, 6.x). big = one giant string ('？？？'). viewers='300万' puts 直播中 · 在线 on top."""
    w, h = size; bg, fg, ac = ((58, 6, 8), (255, 226, 214), (255, 92, 70)) if red else ((26, 20, 12), (255, 242, 212), (255, 205, 90)); im, d = _new(w, h, bg)
    d.rectangle([14, 14, w - 15, h - 15], outline=ac, width=8); y = 60
    if viewers: d.rectangle([14, 14, w - 15, 134], fill=tuple(int(c * .55) for c in bg)); _dot(d, 78, 76, 19, (255, 70, 60)); line(d, 116, 76, ['直播中', '.', '在线 ' + viewers], 62, fg); y = 134
    _lantern(d, w - 90, y + 86 if not viewers else 66, 74, ac, 6)
    if big: line(d, w / 2, (y + h) / 2, [big], 330, ac, anchor='m')
    elif rows:
        s = min([150] + [int((w - 160) / max(1e-6, line_w(d, r, 100)) * 100) for r in rows]); g = (h - y) / len(rows)
        for i, r in enumerate(rows): sz = s if i < len(rows) else s; line(d, w / 2, y + g * (i + .5), r, sz, ac if r == ['100%'] or i == len(rows) - 1 and len(rows) > 1 else fg, anchor='m')
    a = _arr(im); a[::6] *= .93; return a
SHEET = {   # exact strings, one place
 '5.3': dict(rows=[['预测', ':', '右拳，'], ['然后看手机'], ['100%']]), '5.5': dict(rows=[['预测', ':', '扇左脸'], ['100%']]), '5.7': dict(rows=[], big='？？？'), '5.10': dict(rows=[['预测', ':', '闪腰'], ['100%']]),
 '5.14': dict(rows=[['姓名', ':', '？？？'], ['预测', ':', '左勾拳', '.', '100%'], ['建议', ':', '走']], red=True), '6.12': dict(rows=[['右边肋骨']], red=True), '6.16': dict(rows=[['左勾拳', '.', '100%'], ['预测', ':', '结束']], red=True)}
def live_layer(viewers, at=(1330, 48)):
    """直播中 · 在线 300万, top right, on neutral shots of the stream (scenes 5 to 7). 300万 5.2 · 410万 5.9 · 500万 6.16 · 520万 7.4."""
    it = ['直播中', '.', '在线 ' + viewers]
    def dr(d): w = line_w(d, it, 44) + 100; x = 1880 - w; y = at[1]; d.rounded_rectangle([x, y, 1880, y + 72], 16, fill=(16, 18, 24, 225)); _dot(d, x + 38, y + 36, 13, (255, 70, 60, 255)); line(d, x + 66, y + 36, it, 44, (255, 255, 255, 255))
    return _lay(dr)
def comments_layer(items, n=None, at=(70, 330), s=50, step=88, candle=False):
    """弹幕 stacked bottom-up as pills; n = how many are out so far. candle=True puts a small drawn candle after each (7.15)."""
    its = items if n is None else items[:n]
    def dr(d):
        for i, c in enumerate(its):
            y = at[1] + i * step; w = d.textlength(c, font=F(s)); d.rounded_rectangle([at[0], y - s * .75, at[0] + w + 60 + (56 if candle else 0), y + s * .75], 24, fill=(18, 20, 28, 205)); d.text((at[0] + 30, y), c, font=F(s), fill=(250, 250, 250, 255), anchor='lm')
            if candle: _candle(d, at[0] + 30 + w + 34, y, s)
    return _lay(dr)
def _candle(d, x, y, s): d.rounded_rectangle([x - s * .13, y - s * .1, x + s * .13, y + s * .5], 3, fill=(245, 238, 220, 255)); d.ellipse([x - s * .13, y - s * .52, x + s * .13, y - s * .06], fill=(255, 170, 50, 255)); d.ellipse([x - s * .06, y - s * .34, x + s * .06, y - s * .08], fill=(255, 240, 170, 255))
def farewell_screen(off=0.0, viewers='520万'):
    """7.15: the frozen comment wall, 白师父一路走好 again and again, each with a candle. off slides it."""
    im, d = _new(W, H, (12, 13, 18)); r = np.random.default_rng(8)
    for i in range(15):
        y = 60 + i * 76; x = -r.uniform(0, 500) - off * (1 + .3 * (i % 3)); s = 44; g = 150 + int(90 * r.random())
        while x < W: d.text((x, y), '白师父一路走好', font=F(s), fill=(g, g, g), anchor='lm'); x += d.textlength('白师父一路走好', font=F(s)) + 26; _candle(d, x, y, s); x += 70
    return _arr(im)

# ------------------------------------------------------------------ the client list: 签 ×12, 后天 ×12 (2.6), and the same thing backwards (4.8)
CLIENTS = ['铁拳健身', '虎虎搏击', '东门拳馆', '力美健身房', '大力少年宫', '城南武校', '小河散打', '飞人体育', '老王拳击', '新海柔术', '七楼瑜伽', '好好运动']      # row 1 is 雷总 (ten gyms, one client); the other names are invented
def clients_screen(signed=12, pop=1.0, undo=False, note=False):
    """signed 0..12 rows stamped, pop 0..1 = the last stamp landing (scale). undo=True: signed counts what is LEFT; 签 leaves from the bottom up, 铁拳健身 (雷总) last. note=True: his message over the empty list (4.8)."""
    im, d = _new(W, H, (232, 226, 212)); d.rectangle([0, 0, W, 128], fill=(44, 40, 52)); d.text((70, 66), '客户', font=F(76), fill=(255, 240, 205), anchor='lm'); d.text((W - 70, 66), f'{signed} / 12', font=F(76), fill=(255, 205, 90), anchor='rm')
    for c in (0, 1):
        x0 = 50 + c * 930; d.text((x0 + 30, 168), '拳馆', font=F(38), fill=GREY, anchor='lm'); d.text((x0 + 520, 168), '合同', font=F(38), fill=GREY, anchor='mm'); d.text((x0 + 740, 168), '付款', font=F(38), fill=GREY, anchor='mm')
        for r in range(6):
            i = c * 6 + r; y = 200 + r * 140; on = i < signed; d.rounded_rectangle([x0, y, x0 + 890, y + 126], 14, fill=(252, 249, 240) if on or not undo else (222, 214, 200), outline=(200, 190, 170), width=3)
            d.text((x0 + 30, y + 62), CLIENTS[i], font=F(62), fill=INK if on or not undo else (150, 142, 132), anchor='lm')
            if on:
                k = 1 + .9 * (1 - pop) if i == signed - 1 and not undo else 1; s = 54 * k; cx, cy = x0 + 520, y + 63; st = Image.new('RGBA', (int(s * 4), int(s * 4)), (0, 0, 0, 0)); q = ImageDraw.Draw(st); m = s * 2
                q.rounded_rectangle([m - s, m - s, m + s, m + s], s * .2, outline=RED + (255,), width=round(s * .13)); q.text((m, m), '签', font=F(round(s * 1.42)), fill=RED + (255,), anchor='mm'); st = st.rotate((-9, 6, -4, 11, -7, 3)[i % 6], resample=Image.BICUBIC); im.paste(st, (int(cx - m), int(cy - m)), st)
                d.text((x0 + 740, y + 62), '后天', font=F(66), fill=(176, 106, 20), anchor='mm')
            elif undo: d.line([(x0 + 24, y + 64), (x0 + 380, y + 64)], fill=(170, 60, 50), width=6)
    if note: d.rounded_rectangle([330, 400, 1590, 690], 50, fill=(255, 255, 255), outline=(170, 160, 150), width=4); d.ellipse([370, 440, 480, 550], fill=(178, 40, 34)); d.text((425, 494), '雷', font=F(62), fill=(255, 240, 205), anchor='mm'); d.text((520, 495), '先暂停。', font=F(100), fill=INK, anchor='lm'); d.text((520, 615), '对不起，兄弟。', font=F(100), fill=INK, anchor='lm')
    return _arr(im)

# ------------------------------------------------------------------ phones and messages.  A phone screen is 1000 wide; put it in a drawn phone with on_paper(..), or behind phone_over() of the ep07 scene 8 shots.py
FACE = {'星光传媒': ((66, 74, 150), '星'), '签证代办': ((40, 110, 120), '签'), '铁兰': ((150, 40, 60), '兰'), '雷总': ((178, 40, 34), '雷'), '瘦哥': ((90, 90, 96), '瘦'), '老板': ((120, 92, 36), 'R')}
def phone(name, bubbles, size=(1000, 1500), dark=False, s=92, when=None):
    """bubbles = [[line, line], ...]; each line is a string or an item list. The text is fitted to the bubble."""
    w, h = size; bg, bar, bub, fg = ((14, 15, 20), (24, 26, 34), (40, 43, 56), (242, 242, 246)) if dark else ((236, 236, 240), (248, 248, 250), (255, 255, 255), INK); im, d = _new(w, h, bg); y = 200
    if when: d.text((w / 2, y + 22), when, font=F(38), fill=(140, 140, 150), anchor='mm'); y += 76
    for b in bubbles:
        ls = [[l] if isinstance(l, str) else l for l in b]; z = min([s] + [int((w - 270) / max(1, line_w(d, l, 100)) * 100) for l in ls]); bw = max(line_w(d, l, z) for l in ls) + 76; bh = len(ls) * z * 1.42 + 50; c, t = FACE.get(name, ((90, 90, 100), name[0]))
        d.ellipse([34, y, 134, y + 100], fill=c); d.text((84, y + 49), t, font=F(56), fill=(255, 246, 225), anchor='mm'); d.rounded_rectangle([160, y, 160 + bw, y + bh], 36, fill=bub)
        for i, l in enumerate(ls): line(d, 198, y + 25 + z * 1.42 * (i + .5), l, z, fg)
        y += bh + 36
    d.rectangle([0, 0, w, 160], fill=bar); d.text((w / 2, 92), name, font=F(70), fill=fg, anchor='mm'); d.line([(74, 66), (46, 94), (74, 122)], fill=(90, 130, 220), width=9, joint='curve'); return _arr(im)
MSG = {'2.18': ('星光传媒', [['刘小姐，', '我们想签您。'], ['只签您一个人。']]), '9.11': ('签证代办', [['安先生', ], ['您公司登记的地址', '已退租。'], ['地址没了，', '签证也没了。'], ['还有10天。']]), '9.14': ('铁兰', [['缺一个陪练。'], ['包住。', '有地址。'], ['敢来吗？']]), '4.8': ('雷总', [['先暂停。', '对不起，兄弟。']])}
def message(row, **k): n, b = MSG[row]; return phone(n, b, **k)
def missed_layer(n=37):
    """1.13: 未接来电 37 on her phone's dark lock screen. Returns a 1000x1500 picture, not a layer."""
    im, d = _new(1000, 1500, (18, 20, 28)); d.text((500, 330), '7:04', font=F(230), fill=(245, 245, 250), anchor='mm'); d.rounded_rectangle([60, 620, 940, 900], 44, fill=(44, 48, 62)); d.ellipse([110, 690, 250, 830], fill=(214, 50, 44)); d.text((180, 758), str(n), font=F(78), fill=(255, 255, 255), anchor='mm'); d.text((300, 760), '未接来电', font=F(112), fill=(255, 255, 255), anchor='lm'); return _arr(im)

# ------------------------------------------------------------------ papers
def _paper(w, h, col=PAPER, seed=1):
    n = np.random.default_rng(seed).normal(0, 1, (h // 3, w // 3)).astype(np.float32); n = cv2.resize(cv2.GaussianBlur(n, (0, 0), 1.2), (w, h)); a = np.clip((np.float32(col) / 255)[None, None] * (1 + n[..., None] * .03), 0, 1); return Image.fromarray((a * 255).astype(np.uint8))
def contract_paper(kind):
    """'cream' (2.11) 代言费 ¥200,000 · 'star' (8.2) 星光传媒 · 'lei' (5.13) 地址：天台（没有门）.   1000 x 1400."""
    w, h = 1000, 1400; im = _paper(w, h, seed=3); d = ImageDraw.Draw(im); T = {'cream': ('铁枪牌', '代言合同'), 'star': ('星光传媒', '签约合同'), 'lei': ('铁拳健身', '服务合同')}[kind]; c = {'cream': (176, 122, 20), 'star': (66, 74, 150), 'lei': (178, 40, 34)}[kind]
    d.rectangle([0, 0, w, 150], fill=c); d.text((w / 2, 76), T[0], font=F(88), fill=(255, 248, 230), anchor='mm'); d.text((w / 2, 236), T[1], font=F(84), fill=INK, anchor='mm'); d.line([(70, 300), (w - 70, 300)], fill=(190, 180, 165), width=4)
    def small(y, n, x=80, wd=840):
        for i in range(n): d.rectangle([x, y + i * 34, x + wd * (1 if i < n - 1 else .55), y + 9 + i * 34], fill=(206, 198, 184))
    if kind == 'cream': small(350, 5); d.text((80, 610), '代言费', font=F(92), fill=INK, anchor='lm'); line(d, w / 2, 790, ['Y', '200,000'], 176, RED, anchor='m'); small(940, 6)
    elif kind == 'star':
        for y, its, s, col in ((390, ['五年'], 130, INK), (560, ['每月', ' ', 'Y', '50,000'], 118, INK)): line(d, 80, y, its, s, col)
        d.text((80, 720), '只签一人', font=F(130), fill=RED, anchor='lm'); x = 80 + d.textlength('只签一人', font=F(130)); _dot(d, x + 24, 698, 8, RED); _dot(d, x + 24, 752, 8, RED); d.text((80, 890), '刘丝雨', font=F(170), fill=INK, anchor='lm'); small(1040, 5)
    else:
        line(d, 80, 380, ['十家店', '.', ('已付款', RED)], 100); small(470, 4); line(d, 80, 690, ['地址', ':'], 100); d.text((80, 840), '天台（没有门）', font=F(118), fill=INK, anchor='lm'); d.line([(80, 920), (900, 912)], fill=RED, width=8); small(990, 4)
    for x, l in ((80, '甲方'), (540, '乙方')): d.text((x, 1290), l, font=F(48), fill=GREY, anchor='lm'); d.line([(x + 110, 1320), (x + 380, 1320)], fill=GREY, width=3)
    return _arr(im)
def ticket_paper():
    """8.5, 8.12, 8.16: the same ticket as Episode 7 scene 8 (新海 → 爱荷华 · 单程 · 头等舱 · 星期五 · 乘客：安守仁 · 已付款).   1500 x 620."""
    w, h = 1500, 620; im = _paper(w, h, (250, 244, 228), 5); d = ImageDraw.Draw(im); g = (176, 122, 20); d.rectangle([0, 0, w, 20], fill=g); d.rectangle([0, h - 20, w, h], fill=g)
    line(d, 60, 130, ['新海', ('', g), '>', '爱荷华'], 138); d.rounded_rectangle([1010, 60, 1440, 220], 18, fill=g); d.text((1225, 138), '头等舱', font=F(118), fill=(255, 248, 230), anchor='mm'); d.text((64, 236), 'Xinhai', font=F(40, 's'), fill=GREY, anchor='lm'); d.text((520, 236), 'Iowa', font=F(40, 's'), fill=GREY, anchor='lm'); d.text((1225, 252), 'FIRST CLASS', font=F(36, 's'), fill=GREY, anchor='mm')
    line(d, 60, 360, [('单程', RED), '.', '星期五'], 108); d.text((64, 440), 'ONE WAY', font=F(38, 's'), fill=RED, anchor='lm'); line(d, 60, 530, [('乘客', GREY), (' ', GREY), '安守仁'], 84); _dot(d, 246, 517, 6, GREY); _dot(d, 246, 547, 6, GREY)
    st = Image.new('RGBA', (480, 250), (0, 0, 0, 0)); q = ImageDraw.Draw(st); q.rounded_rectangle([14, 14, 466, 236], 20, outline=RED + (255,), width=12); q.text((240, 122), '已付款', font=F(128), fill=RED + (255,), anchor='mm'); st = st.rotate(7, resample=Image.BICUBIC, expand=True); im.paste(st, (960, 300), st); return _arr(im)
def street_poster():
    """5.1: the notice on the street door.   1000 x 1400."""
    im = _paper(1000, 1400, (250, 214, 74), 7); d = ImageDraw.Draw(im); d.rectangle([26, 26, 973, 1373], outline=INK, width=10); d.text((500, 210), '不信？', font=F(250), fill=RED, anchor='mm'); d.text((500, 480), '上来。', font=F(290), fill=INK, anchor='mm'); d.line([(80, 660), (920, 660)], fill=INK, width=8)
    for y, t, s, c in ((780, '天台，没有门。', 124, INK), (950, '来打硬哥。', 150, RED), (1130, '不要钱。', 150, INK)): d.text((500, y), t, font=F(s), fill=c, anchor='mm')
    return _arr(im)
def street_poster_bili(): return _swap(street_poster, '来打鹰哥。')
def _swap(fn, t):
    a = fn(); im = Image.fromarray((a * 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.rectangle([60, 865, 940, 1040], fill=(250, 214, 74)); d.text((500, 950), t, font=F(150), fill=RED, anchor='mm'); return _arr(im)
def number_paper(n='088'): im = _paper(800, 520, seed=9); d = ImageDraw.Draw(im); d.rectangle([16, 16, 783, 503], outline=INK, width=8); d.text((400, 262), n, font=F(330), fill=INK, anchor='mm'); return _arr(im)
def pencil_note():
    """9.7, 瘦哥's note on the broken dummy.   1000 x 620."""
    im = _paper(1000, 620, (240, 232, 206), 11); lay = Image.new('L', im.size, 0); q = ImageDraw.Draw(lay); f = lambda s: F(s, 's'); q.text((60, 120), '假的。', font=f(130), fill=230, anchor='lm'); q.text((60, 280), '我看出来了。', font=f(130), fill=230, anchor='lm'); q.text((60, 430), '没说。', font=f(130), fill=230, anchor='lm'); q.line([(520, 540), (690, 532)], fill=225, width=7); q.text((715, 532), '瘦哥', font=f(120), fill=230, anchor='lm')
    lay = lay.rotate(1.8, resample=Image.BICUBIC); a = np.array(lay).astype(np.float32) / 255; a *= .72 + .28 * np.random.default_rng(5).random(a.shape).astype(np.float32); return _arr(im) * (1 - a[..., None]) + np.float32([.28, .28, .32]) * a[..., None]
def tube_label(bili=False):
    """2.10: printed on the blank white tube (ref/manager.png). 【铁枪牌 · 壮阳霜】; Bilibili 【铁枪牌 · 生发霜】.   520 x 1200, reads top to bottom."""
    im, d = _new(520, 1200, (250, 248, 244)); d.rectangle([0, 0, 520, 210], fill=(178, 34, 30)); d.text((260, 106), '铁枪牌', font=F(130), fill=(255, 226, 130), anchor='mm')
    for i, c in enumerate('生发霜' if bili else '壮阳霜'): d.text((260, 400 + i * 270), c, font=F(260), fill=INK, anchor='mm')
    return _arr(im)
def poster_paper():
    """the 1986 film poster 《峨眉飞腿》 with 白师父 at twenty-eight: his own sheet's face, hair turned black, printed in five flat inks. The title covers the beard he did not have yet.   900 x 1580. Print: on_paper(plate, poster_paper(), POSTER_QUAD)."""
    global _PO
    if '_PO' in globals(): return _PO.copy()
    w, h = 900, 1580; s = cv2.imread(REF + 'baishifu.png')[0:700, 1010:1450].astype(np.float32) / 255; s = s[..., ::-1]; gm = np.full(s.shape[:2], cv2.GC_PR_FGD, np.uint8); u = (s * 255).astype(np.uint8)[..., ::-1].copy()
    gm[:, :14] = gm[:, -14:] = cv2.GC_BGD; gm[:14] = cv2.GC_BGD; gm[230:560, 70:380] = cv2.GC_FGD; cv2.grabCut(u, gm, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); fg = ((gm == 1) | (gm == 3)).astype(np.float32); fg[:22] = 0
    lum = s.mean(2); sat = s.max(2) - s.min(2); hair = ((sat < .13) & (lum > .2)).astype(np.float32); hair[560:] = 0; hair[330:475, 95:345] = 0; hair = cv2.GaussianBlur(hair, (0, 0), 1.2)[..., None]; s = s * (1 - hair) + (s * .28) * hair
    k = 1.92; s = cv2.resize(cv2.bilateralFilter(s, 9, .12, 7), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); fg = cv2.resize(fg, (s.shape[1], s.shape[0])); fg = (cv2.GaussianBlur(fg, (0, 0), 3) > .5).astype(np.float32); fg = cv2.GaussianBlur(fg, (0, 0), 1)[..., None]
    lum = cv2.GaussianBlur(s.mean(2), (0, 0), 1.5); inks = np.float32([[.10, .07, .09], [.45, .16, .10], [.80, .42, .22], [.95, .66, .38], [.99, .84, .58]]); e = [.17, .36, .50, .635]; p = inks[np.digitize(lum, e)]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); ang = np.arctan2(yy - 560, xx - 450); ray = (np.sin(ang * 14) > 0)[..., None]; bg = np.where(ray, np.float32([.93, .62, .16]), np.float32([.84, .22, .13])).astype(np.float32)
    y0, x0 = 130, (w - s.shape[1]) // 2; sh, sw = min(s.shape[0], h - y0), s.shape[1]; bg[y0:y0 + sh, x0:x0 + sw] = bg[y0:y0 + sh, x0:x0 + sw] * (1 - fg[:sh]) + p[:sh] * fg[:sh]; im = Image.fromarray((np.clip(bg, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.rectangle([0, 1068, w, 1470], fill=(250, 220, 90)); d.rectangle([0, 1068, w, 1084], fill=(30, 22, 26)); d.rectangle([0, 1454, w, 1470], fill=(30, 22, 26)); f = F(196)
    for dx, dy, c in ((9, 10, (30, 22, 26)), (0, 0, (190, 26, 22))): d.text((w / 2 + dx, 1262 + dy), '峨眉飞腿', font=f, fill=c, anchor='mm')
    d.rectangle([0, 1470, w, h], fill=(30, 22, 26)); d.text((w / 2, 1526), '一九八六年', font=F(64), fill=(250, 220, 90), anchor='mm'); d.text((w / 2, 74), '主演  白师父', font=F(76), fill=(255, 240, 200), anchor='mm', stroke_width=5, stroke_fill=(30, 22, 26))
    a = _arr(im); r = np.random.default_rng(6); n = cv2.resize(cv2.GaussianBlur(r.normal(0, 1, (160, 90)).astype(np.float32), (0, 0), 3), (w, h)); n /= n.std(); age = np.clip(.16 + .10 * n, .04, .5)[..., None]; a = a * (1 - age) + np.float32([.80, .73, .58]) * age
    for v in (.333, .667): a[int(h * v) - 1:int(h * v) + 2] = a[int(h * v) - 1:int(h * v) + 2] * .7 + .25
    a[:, w // 2 - 1:w // 2 + 2] = a[:, w // 2 - 1:w // 2 + 2] * .75 + .2; _PO = np.clip(a, 0, 1).astype(np.float32); return _PO.copy()

# ------------------------------------------------------------------ teaching cards (cream, gold edge: the look of Episodes 3 to 7)
def card_layer(rows, x=560, y=60, w=None, foot=None, hs=92):
    """rows = [(hanzi, pinyin, English, None | 'ok' | 'no'), ...]. ✓ and ✗ are shapes. foot = one small line under them. Keep it off faces and hair."""
    def dr(d):
        ws = [[d.textlength(z, font=F(hs)), max(d.textlength(p, font=F(52, 's')), d.textlength(e, font=F(44, 's')))] for z, p, e, m in rows]; c1 = max(a for a, _ in ws) + 40; ww = w or max(d.textlength(foot, font=F(44, 's')) + 70 if foot else 0, c1 + max(b for _, b in ws) + 80 + (90 if any(r[3] for r in rows) else 0)); hh = len(rows) * 146 + 28 + (64 if foot else 0)
        d.rounded_rectangle([x + 6, y + 8, x + ww + 6, y + hh + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + ww, y + hh], 24, fill=(255, 250, 242, 246), outline=(230, 180, 70, 255), width=5)
        for i, (z, p, e, m) in enumerate(rows):
            cy = y + 14 + 146 * i + 73; d.text((x + 36, cy), z, font=F(hs), fill=(150, 130, 112, 255) if m == 'no' else (220, 150, 20, 255), anchor='lm'); d.text((x + 36 + c1, cy - 32), p, font=F(52, 's'), fill=(45, 30, 25, 255), anchor='lm'); d.text((x + 36 + c1, cy + 34), e, font=F(44, 's'), fill=(110, 80, 65, 255), anchor='lm')
            if m: line(d, x + ww - 98, cy, [m], 74)
            if i: d.line([(x + 28, y + 14 + 146 * i), (x + ww - 28, y + 14 + 146 * i)], fill=(228, 218, 202, 255), width=3)
        if foot: d.text((x + ww / 2, y + hh - 42), foot, font=F(44, 's'), fill=(110, 80, 65, 255), anchor='mm')
    return _lay(dr)
CARDS = {   # every card in the script, one place: card_layer(**CARDS['4.3'], x=.., y=..)
 '1.5': dict(rows=[('火', 'huǒ', 'fire', None), ('火', 'huǒ', '(online) to blow up', None)]), '2.5': dict(rows=[('后天', 'hòutiān', 'the day after tomorrow', None)]), '2.8': dict(rows=[('红', 'hóng', 'red', None), ('红', 'hóng', 'famous', None)]), '2.9': dict(rows=[('代言', 'dàiyán', 'to endorse', None)]),
 '2.16': dict(rows=[('防晒', 'fángshài', 'sun protection', 'no'), ('壮阳', 'zhuàngyáng', 'for men, "down there"', 'ok')]), '2.16b': dict(rows=[('防晒', 'fángshài', 'sun protection', 'no'), ('生发', 'shēngfà', 'to grow hair', 'ok')]), '3.2': dict(rows=[('道具', 'dàojù', 'a prop', None)]),
 '3.6': dict(rows=[('打草惊蛇', 'dǎ cǎo jīng shé', 'a feint: make him show you', None)]), '3.9': dict(rows=[('株', 'zhū', 'a stump', 'ok'), ('猪', 'zhū', 'a pig', 'no')], foot='the same sound'), '3.10': dict(rows=[('守株待兔', 'shǒu zhū dài tù', 'the counter: wait, then hit', None)]), '3.15': dict(rows=[('假戏真做', 'jiǎ xì zhēn zuò', 'to act a part until it becomes real', None)]),
 '4.3': dict(rows=[('假', 'jià', 'holiday', 'no'), ('假', 'jiǎ', 'fake', 'ok')], foot='one character, two tones'), '4.11': dict(rows=[('证据', 'zhèngjù', 'evidence', None)]), '4.12': dict(rows=[('赔', 'péi', 'to pay back damages', None)]), '5.2': dict(rows=[('先……再……', 'xiān … zài …', 'first … then …', None)]), '5.6': dict(rows=[('地图', 'dìtú', 'a map', 'no'), ('低头', 'dītóu', 'duck!', 'ok')]),
 '5.10': dict(rows=[('闪腰', 'shǎn yāo', 'to throw your back out', None)]), '5.13': dict(rows=[('地址', 'dìzhǐ', 'address', None)]), '6.2': dict(rows=[('左勾拳', 'zuǒ gōuquán', 'a left hook', None)]), '7.12': dict(rows=[('差', 'chà', 'to be short by', None)]), '7.17': dict(rows=[('扶', 'fú', 'to help someone up', None)]), '8.7': dict(rows=[('怕', 'pà', 'to be afraid', None)]), '8.11': dict(rows=[('折', 'zhé', 'to fold', None)]),
 '9.1': dict(rows=[('走好', 'zǒu hǎo', '"walk well": said to the dead', None)]), '9.16': dict(rows=[('陪练', 'péiliàn', 'a sparring partner', None)]), '真假': dict(rows=[('真', 'zhēn', 'real', None), ('假', 'jiǎ', 'fake', None)])}

if __name__ == '__main__':
    out = sys.argv[1]; comp = lambda i, l: i * (1 - l[..., 3:]) + l[..., :3] * l[..., 3:]; rd = lambda f: _arr(Image.open(REF + f)); up = lambda s: cv2.resize(s[80:944], (W, H), interpolation=cv2.INTER_CUBIC)
    fit = lambda p, bg=(.2, .2, .23): (lambda c, q: (c.__setitem__((slice((H - q.shape[0]) // 2, (H - q.shape[0]) // 2 + q.shape[0]), slice((W - q.shape[1]) // 2, (W - q.shape[1]) // 2 + q.shape[1])), q), c)[1])(np.full((H, W, 3), bg, np.float32), cv2.resize(p, None, fx=min(W / p.shape[1], H / p.shape[0]) * .96, fy=min(W / p.shape[1], H / p.shape[0]) * .96, interpolation=cv2.INTER_AREA))
    side = lambda ps: fit(np.hstack([np.pad(cv2.resize(p, (round(p.shape[1] * 1000 / p.shape[0]), 1000), interpolation=cv2.INTER_AREA), ((0, 0), (14, 14), (0, 0))) for p in ps]))
    day, night = rd('set_roof_day.png'), rd('set_roof_night.png'); d1 = on_paper(on_paper(day, poster_paper(), POSTER_QUAD), door_marker(0, 40), DOOR_QUAD, stroke=True); n1 = on_cloth(on_paper(night, poster_paper(), POSTER_QUAD), sheet_screen(**SHEET['5.14'], size=(700, 1150)), SHEET_QUAD)
    fr = [comp(comp(up(d1), status_layer(0, 40)), card_layer(**CARDS['1.5'], x=560, y=40)), comp(comp(comp(up(n1), status_layer(100, 39, money_from=0, lit=1)), live_layer('520万')), comments_layer(['总不能都收钱了吧？！', '灯是真的', '大妈无敌'], at=(70, 420))), fit(poster_paper()),
          fit(sheet_screen(**SHEET['5.3'], viewers='300万')), fit(sheet_screen(**SHEET['5.14'], viewers='410万')), fit(sheet_screen(**SHEET['5.7'], viewers='300万')), clients_screen(9), clients_screen(1, undo=True), clients_screen(0, undo=True, note=True),
          side([message('2.18'), message('9.11'), message('9.14'), missed_layer()]), side([contract_paper('cream'), contract_paper('star'), contract_paper('lei')]), fit(ticket_paper()), side([street_poster(), street_poster_bili(), tube_label(), tube_label(True)]), side([number_paper(), pencil_note()]), farewell_screen(),
          comp(comp(comp(np.full((H, W, 3), .3, np.float32), card_layer(**CARDS['4.3'], x=60, y=40)), card_layer(**CARDS['2.16'], x=900, y=40)), card_layer(**CARDS['3.9'], x=60, y=500)), comp(comp(comp(np.full((H, W, 3), .3, np.float32), card_layer(**CARDS['9.1'], x=60, y=40)), card_layer(**CARDS['5.2'], x=60, y=300)), counter_layer()), comp(comp(np.full((H, W, 3), .25, np.float32), hud_layer(['木人', '.', '预测', ':', '不动', '.', '100%'])), hud_layer(['右边肋骨'], at=(110, 330), col=WARN)) + 0]
    fr = [cv2.resize(x, (960, 540), interpolation=cv2.INTER_AREA) for x in fr]; Image.fromarray((np.clip(np.vstack([np.hstack(fr[i:i + 3]) for i in range(0, len(fr), 3)]), 0, 1) * 255).astype(np.uint8)).save(out, quality=88)
