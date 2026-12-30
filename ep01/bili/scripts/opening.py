#!/usr/bin/env python3
"""Put a 2-second opening in front of the soft cut: ep01-bili.mp4 -> ep01-bili.v2.mp4, with shifted captions.

The opening is Logan's bleeped line from 6:40, cropped in on his face, with one large caption.
Usage: opening.py [--still out.png]   (run from the repository root)
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

B = Path('ep01/bili')
START, FRAMES, FPS = 401.25, 50, 24          # "我今天要……[bleep]！"
LEN = FRAMES / FPS
CROP = 'crop=1260:708:440:0,scale=1920:1080:flags=lanczos'   # face and arm; leaves the REC mark out
HEI = '/System/Library/Fonts/STHeiti Medium.ttc'
CUE = {'s': '安守仁', 'zh': '我今天要……[哔——]！', 'py': 'Wǒ jīntiān yào… [bì——]!',
       'en': "Today I'm going to… [BLEEP] you!", 'tokens': [], 'start': 0.0, 'end': round(LEN, 3),
       'en_audio': False, 'scene': 0}


def caption(path):
    im = Image.new('RGBA', (1920, 1080))
    d = ImageDraw.Draw(im)
    big, small = ImageFont.truetype(HEI, 150), ImageFont.truetype(HEI, 54)
    parts = [('我今天要……', 'white'), ('[哔——]', (255, 200, 60)), ('！', 'white')]
    x = (1920 - sum(d.textlength(t, font=big) for t, _ in parts)) / 2 + 30
    for t, c in parts:
        d.text((x, 790), t, font=big, fill=c, stroke_width=12, stroke_fill='black')
        x += d.textlength(t, font=big)
    d.text((960, 1010), CUE['en'], font=small, fill='white', stroke_width=5, stroke_fill='black', anchor='mm')
    im.save(path)


def stamp(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


tmp = Path(tempfile.mkdtemp())
caption(tmp / 'cap.png')
clean, v1, out = B / 'ep01-bili.clean.mp4', B / 'ep01-bili.mp4', B / 'ep01-bili.v2.mp4'
if '--still' in sys.argv:
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(START), '-i', clean, '-i', tmp / 'cap.png', '-filter_complex',
                    f'[0:v]{CROP}[a];[a][1:v]overlay,select=not(mod(n\\,8)),scale=640:-1,tile=3x2', '-frames:v', '1', sys.argv[-1]], check=True)
    sys.exit()
subprocess.run(['nice', 'ffmpeg', '-v', 'error', '-y', '-ss', str(START), '-t', '3', '-i', clean,
                '-ss', str(START), '-t', '3', '-i', v1, '-i', tmp / 'cap.png', '-i', v1, '-filter_complex',
                f'[0:v]{CROP}[a];[a][2:v]overlay,trim=end_frame={FRAMES},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[ov];'
                f'[1:a]atrim=0:{LEN:.6f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st=1.86:d=0.04[oa];'  # out before the next shot's sound starts
                '[3:v]setsar=1,format=yuv420p[mv];[ov][oa][mv][3:a]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)

d = json.loads((B / 'ep01-bili.subs.json').read_text())
cues = [CUE] + [{**c, 'start': round(c['start'] + LEN, 3), 'end': round(c['end'] + LEN, 3)} for c in d['cues']]
for i, c in enumerate(cues):
    c['i'] = i
d.update(id='ep01-bili.v2', video=out.name, duration=round(d['duration'] + LEN, 3), cues=cues,
         scenes=[{**s, 'start': round(s['start'] + LEN, 3)} for s in d['scenes']])
(B / 'ep01-bili.v2.subs.json').write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
for lang in ('zh', 'en'):
    # reuse the finished .srt text so wording stays identical; only the times move
    rows = [r.split('\n', 2) for r in (B / f'ep01-bili.{lang}.srt').read_text().strip().split('\n\n')]
    def sec(t):
        h, m, s = t.replace(',', '.').split(':'); return int(h) * 3600 + int(m) * 60 + float(s)
    txt = [f'1\n{stamp(0)} --> {stamp(LEN)}\n{CUE[lang]}\n']
    for n, (_, t, body) in enumerate(rows, 2):
        a, b = t.split(' --> ')
        txt.append(f'{n}\n{stamp(sec(a) + LEN)} --> {stamp(sec(b) + LEN)}\n{body}\n')
    (B / f'ep01-bili.v2.{lang}.srt').write_text('\n'.join(txt))
