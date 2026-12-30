#!/usr/bin/env python3
"""Put a 2-3 second opening in front of a finished episode: its most surprising line, cropped in on the face, one large caption.

    add_opening.py opening.json --still sheet.jpg     look at the frames first (fast)
    add_opening.py opening.json                       write NAME.v2.mp4, .v2.subs.json, .v2.zh.srt, .v2.en.srt

Paths in opening.json are relative to that file's folder.  NAME.mp4 has burned-in captions, NAME.clean.mp4 has none; the
picture is taken from the clean one so the small caption does not show behind the large one.  Example:

    {"name": "ep04-bili", "video_start": 31.33, "audio_start": 31.27, "frames": 62, "fps": 24, "speech_end": 2.5,
     "crop": "1020:574:450:0", "font": "/System/Library/Fonts/STHeiti Medium.ttc", "size": 150, "y": 800,
     "caption": [["他说", "white"], ["什么", "#FFC83C"]],
     "cue": {"s": "speaker", "zh": "...", "py": "...", "en": "..."}}

speech_end is where the sound fades out (seconds into the opening).  Set it before the next line or effect starts,
otherwise a stray blip of the next shot is heard.  Keep the opening inside one shot of the source.
"""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

cfg_path = Path(sys.argv[1])
C, B = json.loads(cfg_path.read_text()), cfg_path.parent
N, FPS, FRAMES = C['name'], C['fps'], C['frames']
LEN = FRAMES / FPS
clean, v1, out = B / f'{N}.clean.mp4', B / f'{N}.mp4', B / f'{N}.v2.mp4'
VIEW = f"crop={C['crop']},scale=1920:1080:flags=lanczos"


def caption(path):
    im = Image.new('RGBA', (1920, 1080))
    d = ImageDraw.Draw(im)
    big, small = ImageFont.truetype(C['font'], C['size']), ImageFont.truetype(C['font'], 54)
    width = sum(d.textlength(t, font=big) for t, _ in C['caption'])
    if width > 1840:
        sys.exit(f'caption is {width:.0f} px wide; make "size" smaller')
    x = (1920 - width) / 2 + C.get('nudge', 0)
    for t, colour in C['caption']:
        d.text((x, C['y']), t, font=big, fill=colour, stroke_width=12, stroke_fill='black')
        x += d.textlength(t, font=big)
    d.text((960, 1016), C['cue']['en'], font=small, fill='white', stroke_width=5, stroke_fill='black', anchor='mm')
    im.save(path)


def stamp(t):
    ms = round(t * 1000)
    return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'


def sec(t):
    h, m, s = t.replace(',', '.').split(':')
    return int(h) * 3600 + int(m) * 60 + float(s)


tmp = Path(tempfile.mkdtemp())
caption(tmp / 'cap.png')
if '--still' in sys.argv:
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(C['video_start']), '-i', clean, '-i', tmp / 'cap.png',
                    '-filter_complex', f'[0:v]trim=end_frame={FRAMES},{VIEW}[a];[a][1:v]overlay,select=not(mod(n\\,12)),scale=960:-1,tile=2x3',
                    '-frames:v', '1', sys.argv[-1]], check=True)
    sys.exit()

subprocess.run(['nice', 'ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', str(C['video_start']), '-t', str(LEN + 1), '-i', clean,
                '-ss', str(C['audio_start']), '-t', str(LEN + 1), '-i', v1, '-i', tmp / 'cap.png', '-i', v1, '-filter_complex',
                f'[0:v]{VIEW}[a];[a][2:v]overlay,trim=end_frame={FRAMES},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[ov];'
                f"[1:a]atrim=0:{LEN:.6f},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={C['speech_end']}:d=0.04[oa];"
                '[3:v]setsar=1,format=yuv420p[mv];[ov][oa][mv][3:a]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)

d = json.loads((B / f'{N}.subs.json').read_text())
first = {**C['cue'], 'tokens': [], 'start': 0.0, 'end': round(LEN, 3), 'en_audio': False, 'scene': 0}
cues = [first] + [{**c, 'start': round(c['start'] + LEN, 3), 'end': round(c['end'] + LEN, 3)} for c in d['cues']]
for i, c in enumerate(cues):
    c['i'] = i
d.update(id=f'{N}.v2', video=out.name, duration=round(d['duration'] + LEN, 3), cues=cues,
         scenes=[{**s, 'start': round(s['start'] + LEN, 3)} for s in d['scenes']])
(B / f'{N}.v2.subs.json').write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
for lang in ('zh', 'en'):
    # reuse the finished .srt text so the wording stays identical; only the times move
    rows = [r.split('\n', 2) for r in (B / f'{N}.{lang}.srt').read_text().strip().split('\n\n')]
    txt = [f'1\n{stamp(0)} --> {stamp(LEN)}\n{C["cue"][lang]}\n']
    for n, (_, t, body) in enumerate(rows, 2):
        a, b = t.split(' --> ')
        txt.append(f'{n}\n{stamp(sec(a) + LEN)} --> {stamp(sec(b) + LEN)}\n{body}\n')
    (B / f'{N}.v2.{lang}.srt').write_text('\n'.join(txt))
