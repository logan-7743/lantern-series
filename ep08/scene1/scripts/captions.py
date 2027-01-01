# Burn bilingual captions (target words highlighted) onto the clean render, from the subs JSON.
# usage: captions.py subs.json clean.mp4 audio.wav out.mp4
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont
subs_p, clean, wav, out = sys.argv[1:5]
W, H = 1920, 1080
TMP = _TMP + '/e8s1/caps/'
os.makedirs(TMP, exist_ok=True)
HEI = '/System/Library/Fonts/STHeiti Medium.ttc'
SONG = '/System/Library/Fonts/Supplemental/Songti.ttc'
fz = ImageFont.truetype(HEI, 58); fp = ImageFont.truetype(SONG, 30, index=1); fe = ImageFont.truetype(SONG, 32, index=1); fs = ImageFont.truetype(HEI, 26)
WHITE, GOLD, SUB = (255, 252, 245, 255), (255, 206, 84, 255), (235, 228, 215, 235)
SPK = {'白师父': (170, 200, 235, 255), '乘务员': (235, 190, 190, 255), '缆车师傅': (255, 205, 130, 255), '婆婆': (215, 180, 240, 255), '陆野': (150, 230, 200, 255), '小孩': (255, 225, 120, 255), '妈妈': (190, 230, 190, 255), '包子阿姨': (255, 190, 150, 255), '安守仁': (150, 200, 255, 255), '刘丝雨': (255, 170, 190, 255), '雷总': (255, 200, 120, 255), '阿彪': (255, 130, 120, 255), '无人出租车': (130, 230, 255, 255), '观众': (210, 210, 210, 255), '面馆老板': (255, 215, 140, 255), '周子豪': (200, 205, 225, 255), '胖哥': (150, 190, 255, 255), '瘦哥': (170, 230, 210, 255), '神秘老板': (220, 180, 90, 255), 'Rex Calloway': (220, 180, 90, 255), '药店阿姨': (180, 235, 170, 255), '手机': (200, 205, 220, 255), '饲养员': (175, 215, 150, 255)}

def draw_runs(d, y, runs, font):
    total = sum(d.textlength(t, font=font) for t, _ in runs)
    x = (W - total) / 2
    for t, col in runs:
        d.text((x, y), t, font=font, fill=col, stroke_width=4, stroke_fill=(0, 0, 0, 200))
        x += d.textlength(t, font=font)

HV = '/System/Library/AssetsV2/com_apple_MobileAsset_Font8/f14049099a04e570b893c01d9a4cd71f87c9e8d8.asset/AssetData/Lantinghei.ttc'
fbig = ImageFont.truetype(HV, 198, index=2); fbp = ImageFont.truetype(SONG, 54, index=1); fbe = ImageFont.truetype(HV, 58, index=2)
def bang(d, x, y0, y1, w, col):
    """an exclamation mark as a shape: the font's full-width one is thin and floats."""
    for k, c in ((13, (14, 10, 10, 255)), (0, col)):
        d.polygon([(x - k, y0 - k), (x + w + k, y0 - k), (x + w * .74 + k, y1 - w * 1.75 + k), (x + w * .26 - k, y1 - w * 1.75 + k)], fill=c); r = w * .5 + k; d.ellipse([x + w / 2 - r, y1 - w / 2 - r, x + w / 2 + r, y1 - w / 2 + r], fill=c)
def big_line(d, x, y, c):
    q = x
    for tok in c['tokens']:
        col = GOLD if tok.get('target') else WHITE
        if set(tok['t']) == {'！'}:
            for i in range(len(tok['t'])): bang(d, q + 16 + i * 57, y + 31, y + 207, 37, col)
            q += 57 * len(tok['t']) + 10; continue
        d.text((q, y), tok['t'], font=fbig, fill=col, stroke_width=14, stroke_fill=(14, 10, 10, 255)); q += d.textlength(tok['t'], font=fbig)
    d.text((x + 8, y - 56), c['py'], font=fbp, fill=WHITE, stroke_width=5, stroke_fill=(14, 10, 10, 255)); d.text((x + 8, y + 234), c['en'], font=fbe, fill=WHITE, stroke_width=6, stroke_fill=(14, 10, 10, 255))
subs = json.load(open(subs_p))
inputs, filt, last = [], [], '0:v'
for c in subs['cues']:
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if c.get('big'):
        for n, (a_, y) in enumerate(zip(subs['cues'][:c['big']], (330, 640))): big_line(d, 36, y, a_)
        p = f"{TMP}cue{c['i']:02d}.png"; im.save(p); inputs += ['-i', p]; k = len(inputs) // 2; nxt = f'v{k}'
        filt.append(f"[{last}][{k}:v]overlay=0:0:enable='between(t,{c['start']:.3f},{c['end']:.3f})'[{nxt}]"); last = nxt; continue
    # soft band
    band = Image.new('RGBA', (W, 230), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    for i in range(230): bd.line([(0, i), (W, i)], fill=(10, 6, 4, int(150 * (i / 230) ** 1.2)))
    im.alpha_composite(band, (0, H - 230))
    runs = [(tok['t'], GOLD if tok.get('target') else WHITE) for tok in c['tokens']]
    draw_runs(d, H - 200, runs, fz)
    draw_runs(d, H - 128, [(c['py'], SUB)], fp)
    draw_runs(d, H - 84, [(c['en'], WHITE)], fe)
    # speaker tag
    col = SPK.get(c['s'], WHITE); tag = c['s'] + ('  ·  English audio' if c.get('en_audio') else '')
    tw = d.textlength(tag, font=fs)
    d.text(((W - tw) / 2, H - 238), tag, font=fs, fill=col, stroke_width=3, stroke_fill=(0, 0, 0, 200))
    p = f"{TMP}cue{c['i']:02d}.png"; im.save(p)
    inputs += ['-i', p]
    k = len(inputs) // 2
    nxt = f'v{k}'
    filt.append(f"[{last}][{k}:v]overlay=0:0:enable='between(t,{c['start']:.3f},{c['end']:.3f})'[{nxt}]")
    last = nxt
cmd = ['ffmpeg', '-y', '-v', 'error', '-i', clean] + inputs + ['-i', wav, '-filter_complex', ';'.join(filt), '-map', f'[{last}]', '-map', f'{len(inputs) // 2 + 1}:a',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
print('captioned', out)
