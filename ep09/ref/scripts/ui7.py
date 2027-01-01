# Copied unchanged from ep07 (only the demo path now comes from this file's own place). ui8.py imports it. Shared code graphics for Episode 7: clock, wall screen, card, blood.
# Every layer function returns an RGBA float32 array (1080, 1920, 4), 0..1: put it on with fx.comp(img, layer).   demo: ui7.py out.jpg
import math, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H = 1920, 1080
_L = '/System/Library/AssetsV2/com_apple_MobileAsset_Font8/f14049099a04e570b893c01d9a4cd71f87c9e8d8.asset/AssetData/Lantinghei.ttc'
def F(s, k='heavy'): return ImageFont.truetype(_L, s, index=2) if k == 'heavy' else ImageFont.truetype('/System/Library/Fonts/Supplemental/Songti.ttc', s, index=1)
MINT, INK, GOLD, RED = (150, 230, 200, 255), (16, 20, 24, 255), (255, 205, 90, 255), (255, 90, 75, 255)
RING_QUAD = ((342, 139), (1214, 139), (1214, 694), (342, 694))     # the dark screen on ref/set_ring.png, source pixels (1536x1024)
GYM_QUAD = ((557, 217), (980, 217), (980, 455), (557, 455))        # the same screen on ref/set_gym.png
def _lay(fn, size=(W, H)):
    im = Image.new('RGBA', size, (0, 0, 0, 0)); fn(ImageDraw.Draw(im)); return np.array(im).astype(np.float32) / 255
def _dot(d, x, y, r, c): d.ellipse([x - r, y - r, x + r, y + r], fill=c)

def clock_text(sec): s = max(0, int(math.ceil(sec - 1e-6))); return f'{s // 60}:{s % 60:02d}'
def clock_chip(text, red=False):
    """round clock, top right corner of the picture, every fight shot (scene 3 row 18 to scene 6 row 14). It is an overlay: it stays sharp in Logan's blur."""
    def dr(d):
        d.rounded_rectangle([1668, 48, 1864, 132], 16, fill=(16, 20, 24, 225), outline=RED if red else MINT, width=4)
        m, s = text.split(':'); c = RED if red else (255, 255, 255, 255); f = F(58)
        d.text((1736, 90), m, font=f, fill=c, anchor='rm'); _dot(d, 1751, 78, 5, c); _dot(d, 1751, 102, 5, c); d.text((1766, 90), s, font=f, fill=c, anchor='lm')
    return _lay(dr)

def _tag(d, x, y, items, sz, col=(255, 255, 255, 255)):
    for it in items:                                     # '·' and '●' are shapes, never glyphs
        if it == '·': _dot(d, x + sz * .45, y, sz * .11, MINT); x += sz * .9
        elif it == '●': _dot(d, x + sz * .4, y, sz * .28, RED); x += sz
        else: d.text((x, y), it, font=F(sz), fill=col, anchor='lm'); x += d.textlength(it, font=F(sz))
    return x
def wall_content(viewers, comments=(), clock=None, numeral=None, gift=None, blank=False):
    """what is on the giant screen, 1600x1018, opaque. comments: up to 6 strings, oldest first; rows are placed so that no painted rope on set_ring.png crosses the text. numeral: the count, giant. gift: ('老板', '送出 火箭 ×1', '第9条') above the top rope; do not give comments with it."""
    im = Image.new('RGBA', (1600, 1018), (22, 30, 36, 255)); d = ImageDraw.Draw(im)
    if blank: return np.array(im).astype(np.float32) / 255
    d.rectangle([0, 0, 1600, 122], fill=(12, 16, 20, 255)); _tag(d, 40, 62, ['●', '直播中', '·', '在线 ' + viewers], 62)
    if clock: d.text((1560, 62), clock, font=F(78), fill=MINT, anchor='rm')
    if numeral: d.text((800, 560), str(numeral), font=F(680), fill=(255, 255, 255, 255), anchor='mm')
    for i, c in enumerate(comments):
        y = (180, 285, 390, 528, 688, 848)[i]; w = d.textlength(c, font=F(60)); d.rounded_rectangle([44, y - 47, 44 + w + 60, y + 47], 26, fill=(44, 58, 66, 255)); d.text((74, y), c, font=F(60), fill=(240, 246, 244, 255), anchor='lm')
    if gift:
        d.rounded_rectangle([60, 136, 1540, 436], 36, fill=(120, 84, 16, 255), outline=GOLD, width=10); d.text((110, 215), gift[0], font=F(84), fill=(255, 240, 200, 255), anchor='lm')
        d.text((330, 215), gift[1], font=F(84), fill=GOLD, anchor='lm'); d.text((110, 355), '留言', font=F(64), fill=(255, 240, 200, 255), anchor='lm'); _dot(d, 262, 337, 7, GOLD); _dot(d, 262, 373, 7, GOLD); d.text((292, 355), gift[2], font=F(96), fill=(255, 255, 255, 255), anchor='lm')
    return np.array(im).astype(np.float32) / 255
def wall_on(src, content, quad=RING_QUAD, person=None):
    """map content into the screen on a SOURCE-size plate (before the camera move). Only the plate's dark pixels are replaced, so the painted ropes stay in front.
    On a drawing with people pass person = boolean mask of the figures (black rashguard and hair are dark too)."""
    h, w = src.shape[:2]; ch, cw = content.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [cw, 0], [cw, ch], [0, ch]]), np.float32(quad))
    c = cv2.warpPerspective(content[..., :3], M, (w, h), flags=cv2.INTER_AREA); inside = cv2.warpPerspective(np.ones((ch, cw), np.float32), M, (w, h)) > .99
    m = inside & (src.max(2) < .42)
    if person is not None: m &= ~person
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), .6)[..., None]
    return src * (1 - a) + c * a

def daduan_card(x=560, y=90, second=1.0, tick=False):
    """the 打断 card. Scene 5 row 14: second runs 0 to 1 as line 2 writes itself. Scene 7 row 4: second=1, tick=True (gold tick on line 1). Same card, same place."""
    w, h = 800, 330
    def dr(d):
        d.rounded_rectangle([x + 6, y + 8, x + w + 6, y + h + 8], 24, fill=(10, 5, 5, 110)); d.rounded_rectangle([x, y, x + w, y + h], 24, fill=(255, 250, 242, 244), outline=(230, 180, 70, 255), width=5)
        d.text((x + 36, y + 78), '打断', font=F(104), fill=(220, 160, 30, 255), anchor='lm'); d.text((x + 278, y + 82), 'dǎduàn', font=F(56, 's'), fill=(45, 30, 25, 255), anchor='lm')
        d.line([(x + 30, y + 156), (x + w - 30, y + 156)], fill=(225, 215, 200, 255), width=3)
        d.text((x + 40, y + 205), '1.  to interrupt', font=F(48, 's'), fill=(110, 80, 65, 255), anchor='lm')
        t = '2.  to BREAK (a bone)'; d.text((x + 40, y + 275), t[:round(len(t) * second)], font=F(48, 's'), fill=(200, 45, 35, 255), anchor='lm')
        if tick: d.line([(x + 660, y + 206), (x + 684, y + 232), (x + 734, y + 176)], fill=(235, 170, 30, 255), width=14, joint='curve')
    return _lay(dr)

def blood(img, nostril, length, lean=0.0, width=5.0, smear=False, on=True):
    """the ONLY blood in the episode. img = source-size drawing, nostril = measured point of HIS LEFT nostril in source px, length to the upper lip, lean = px sideways at the end.
    Call it on the drawing before the camera. on=False (the Bilibili version) returns the clean drawing."""
    if not on: return img
    h, w = img.shape[:2]; S = 4; m = Image.new('L', (w * S, h * S), 0) if w * h < 3e6 else None
    d = ImageDraw.Draw(m); x, y = nostril; n = 80
    for i in range(n + 1):
        u = i / n; r = width * (.55 + .25 * math.sin(u * 5)) * (1.25 if i == n else 1) * (.8 if smear else 1); cx = x + lean * u * u; cy = y + length * u
        if smear: d.ellipse([(cx - r * (1 + 2.2 * u)) * S, (cy - r * .8) * S, (cx + r * (1 + 5 * u)) * S, (cy + r * .8) * S], fill=int(150 * (1 - .55 * u)))
        else: d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=235)
    a = np.array(m.resize((w, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    lum = img.mean(2, keepdims=True); col = np.array([.62, .07, .07], np.float32) * (.72 + .45 * lum)
    return img * (1 - a) + col * a

if __name__ == '__main__':
    import os; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../ep07/ref/')
    rd = lambda f: np.array(Image.open(R + f).convert('RGB')).astype(np.float32) / 255
    comp = lambda i, l: i * (1 - l[..., 3:]) + l[..., :3] * l[..., 3:]
    up = lambda s: cv2.resize(s[80:944], (W, H), interpolation=cv2.INTER_CUBIC)
    a = comp(up(wall_on(rd('set_ring.png'), wall_content('260万', ['耳光哥顶住！', '教练是对面派来的吧', '铁兰花：右手太低。'], clock='2:12'))), clock_chip('2:12'))
    b = up(wall_on(rd('set_ring.png'), wall_content('360万', gift=('老板', '送出 金腰带 ×1', '第9条。现在。'), clock='0:09'))); b = comp(b, clock_chip('0:09', True))
    c = comp(up(wall_on(rd('set_ring.png'), wall_content('260万', numeral=3, clock='1:41'))), daduan_card(tick=True))
    f = rd('logan_fight.png'); f = blood(f, (1212, 445), 50, 3, 4); g = blood(rd('logan_fight.png'), (1212, 445), 34, 6, 4, smear=True)
    e = np.hstack([cv2.resize(x[300:640, 1040:1380], (960, 960)) for x in (f, g)])[:, :1920]; e = np.vstack([e, np.zeros((120, 1920, 3), np.float32)])
    Image.fromarray((np.clip(np.vstack([np.hstack([a, b]), np.hstack([c, e])]), 0, 1) * 255).astype(np.uint8)).resize((1920, 1080)).save(sys.argv[1], quality=90)
