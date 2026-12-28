"""Build the reels, measure every take, and write cues.md + measurements.json. No API calls. usage: build.py"""
import sys, os, json, math, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..') + '/'; sys.path.insert(0, HERE); sys.path.insert(0, os.path.normpath(LAB + '../tools'))
from measure import measure, load, pitch, SR
from episode import LINES, name
from ladder import RUNGS, SENT, lname
TK = LAB + 'takes/'; TMP = os.environ.get('REEL_TMP', '/private/tmp/claude-501/s/727487045136/scratchpad/v3reel/'); os.makedirs(TMP, exist_ok=True)
R = json.load(open(LAB + 'requests.json')); T = json.load(open(LAB + 'timestamps.json')); S = json.load(open(LAB + 'stt.json')); VERDICT = json.load(open(HERE + '/verdicts.json'))
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip())
def clip(n):   # trim leading/trailing silence only; levels are left alone because loud against quiet is what is being judged
    p = TMP + n + '.wav'
    run('-i', TK + n + '.mp3', '-af', 'silenceremove=start_periods=1:start_threshold=-55dB,areverse,silenceremove=start_periods=1:start_threshold=-55dB,areverse', '-ar', '44100', '-ac', '1', p); return p
def sil(d):
    p = TMP + f'sil{d}.wav'; run('-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(d), p); return p
def tone():   # soft low tone marking a new scene / group
    p = TMP + 'tone.wav'; run('-f', 'lavfi', '-i', 'sine=frequency=196:duration=0.5', '-af', 'volume=0.12,afade=t=in:d=0.08,afade=t=out:st=0.3:d=0.2', '-ar', '44100', '-ac', '1', p); return p
def cat(parts, out):
    lst = TMP + 'list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts)); run('-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'libmp3lame', '-b:a', '128k', LAB + out)
def reel(groups, out, gap=0.6, scene_gap=1.0):
    """groups: list of lists of take names. Returns {take: start seconds}."""
    parts = []; t = 0.0; starts = {}; TONE = tone(); G = sil(gap); SG = sil(scene_gap)
    for gi, g in enumerate(groups):
        parts += [TONE, SG]; t += dur(TONE) + scene_gap
        for n in g:
            c = clip(n); starts[n] = t; parts += [c, G]; t += dur(c) + gap
    cat(parts, out); return starts, dur(LAB + out)
mmss = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'
def syl(n, ch, which=-1):
    """Pitch at the start and end of one character, from the API's character timings (rough)."""
    al = T[n]; idx = [i for i, c in enumerate(al['characters']) if c == ch]
    if not idx: return None
    i = idx[which]; a = al['character_start_times_seconds'][i]; b = al['character_end_times_seconds'][i]
    x = load(TK + n + '.mp3'); f0, rms = pitch(x[int(max(0, a - 0.02) * SR):int((b + 0.04) * SR)], hop=0.005); v = f0[f0 > 0]
    if b - a < 0.12: return dict(start=round(a, 2), end=round(b, 2), note=f'the API timed this syllable at {int(round((b - a) * 1000))} ms, too short to measure')
    if len(v) < 6: return dict(start=round(a, 2), end=round(b, 2), note='too little voiced sound to measure')
    st = 12 * np.log2(v); st = st[np.abs(st - np.median(st)) < 9]; k = max(2, len(st) // 3)
    return dict(start=round(a, 2), end=round(b, 2), hz_first=int(round(2 ** (st[:k].mean() / 12))), hz_last=int(round(2 ** (st[-k:].mean() / 12))), move_st=round(float(st[-k:].mean() - st[:k].mean()), 1))
M = {}
def meas(n):
    m = measure(TK + n + '.mp3'); M[n] = {k: (float(v) if isinstance(v, np.floating) else v) for k, v in m.items()}; return M[n]
heard = lambda n, lang: (S.get(f'{n}:{lang}') or {}).get('text', '(not transcribed)')
out = ['# Cue sheet', '', 'Voice: ElevenLabs `eleven_v3`, stock voice Liam, stability 0.5, one request per line. Times are positions in each file.',
       'A soft low tone marks each new scene or group. "Heard as" is Azure speech-to-text of that take; Hz is the median pitch, dB the level (higher = louder).', '']
for pre, fn, title in (('', 'ep03_logan_v3.mp3', 'A. Episode stream: `ep03_logan_v3.mp3` (Liam)'), ('alt_', 'ep03_logan_v3_alt.mp3', 'D. Second voice: `ep03_logan_v3_alt.mp3` (Will), same lines and tags')):
    if not all(os.path.exists(TK + name(s, r, pre) + '.mp3') for s, r, *_ in LINES): continue
    groups = [[name(s, r, pre) for s, r, *_ in LINES if s == sc] for sc in range(1, 6)]
    starts, total = reel(groups, fn)
    out += [f'## {title}', '', f'Length {mmss(total)}.', '', '| Start | Scene.row | He says | Sent to the model (tags + text) | Heard as | Words kept? | Hz | dB |', '|---|---|---|---|---|---|---|---|']
    for s, r, lang, spoken, text, mood in LINES:
        n = name(s, r, pre); m = meas(n); h = heard(n, lang)
        if lang == 'en-US' and f'{n}:zh-CN' in S: h += ' / as Chinese: ' + S[f'{n}:zh-CN']['text']
        out.append(f"| {mmss(starts[n])} | {s}.{r} | {spoken} | `{text}` | {h} | {VERDICT.get(n, '')} | {m.get('f0_med', '-')} | {m['rms_db']} |")
    out.append('')
    print(fn, round(total, 1))
# B
groups = [[lname(l, i, mood) for i, (mood, tag) in enumerate(RUNGS)] for l in ('zh', 'en')]
starts, total = reel(groups, 'range_ladder.mp3'); print('range_ladder.mp3', round(total, 1))
out += ['## B. Range ladder: `range_ladder.mp3`', '', f'Length {mmss(total)}. The sentence never changes, only the tag in front of it. Chinese ten first, then a tone, then the English ten.', '',
        '| Start | Sentence | # | Way | Tag sent | Heard as | Hz | dB | Speech s |', '|---|---|---|---|---|---|---|---|---|']
for l in ('zh', 'en'):
    for i, (mood, tag) in enumerate(RUNGS):
        n = lname(l, i, mood); m = meas(n)
        out.append(f"| {mmss(starts[n])} | {SENT[l]} | {i + 1} | {mood} | `{tag}` | {heard(n, 'zh-CN' if l == 'zh' else 'en-US')} | {m.get('f0_med', '-')} | {m['rms_db']} | {m['speech']} |")
out += ['', 'The 421 Hz on the English whisper is not a real pitch: a true whisper has no voiced sound, and the tracker tops out at 420 Hz. Read it as "whispered".']
# C
CL = [('calm', '认输？这次我听懂了。'), ('shout', '下面？现在不是吃面的时候！'), ('quiet', '灯坏了。我们……完蛋了。')]
groups = [[f'con_{k}_base_{i}' for i in (1, 2, 3)] for k, _ in CL]
starts, total = reel(groups, 'consistency.mp3'); print('consistency.mp3', round(total, 1))
out += ['', '## C. Same-person check: `consistency.mp3`', '', f'Length {mmss(total)}. Three lines, three takes each, identical request every time (the settings used for A). A tone between lines.', '',
        '| Start | Line | Take | Sent to the model | Hz | dB | Speech s |', '|---|---|---|---|---|---|---|']
for k, txt in CL:
    for i in (1, 2, 3):
        n = f'con_{k}_base_{i}'; m = meas(n)
        out.append(f"| {mmss(starts[n])} | {k}: {txt} | {i} | `{R[n]['request']['text']}` | {m.get('f0_med', '-')} | {m['rms_db']} | {m['speech']} |")
C = json.load(open(LAB + 'consistency.json'))
out += ['', 'Median pitch of every take under each setting tried (Hz), and the gap between the lowest and highest take in semitones:', '', '| Setting | calm | shouted | quiet |', '|---|---|---|---|']
LAB_ = {'base': 'stability 0.5 (used for A)', 'robust': 'stability 1.0', 'seed': 'stability 0.5 + seed 7 (two takes)', 'joined': 'all three lines in one request'}
for s in ('base', 'robust', 'seed', 'joined'):
    row = []
    for k, _ in CL:
        f = [m['f0'] for m in C.values() if m['line'] == k and m['setting'] == s and m['f0']]; row.append(f"{', '.join(map(str, f))} → {12 * math.log2(max(f) / min(f)):.1f} st")
    out.append(f'| {LAB_[s]} | ' + ' | '.join(row) + ' |')
# tone check
out += ['', '## Tone check by pitch (rough: uses the API\'s character timings)', '', '| Take | Syllable | Pitch at start → end of the syllable | Movement |', '|---|---|---|---|']
TC = {}
for n in ('s5r03', 'alt_s5r03'):
    if n not in T: continue
    for ch, lab in (('睛', '眼睛 jing, should be light and neutral'), ('镜', '眼镜 jìng, should fall')):
        d = syl(n, ch); TC[f'{n}:{ch}'] = d
        out.append(f"| {n} | {lab} | {d.get('hz_first', '-')} → {d.get('hz_last', '-')} Hz | {str(d['move_st']) + ' st' if 'move_st' in d else d.get('note')} |" if d else f'| {n} | {lab} | not found | |')
for n, ch, lab in (('s3r08', '右', '右 yòu (first), should fall'), ('s5r13', '灯', '灯 dēng, should stay high and level'), ('s5r15', '灯', '灯 dēng, should stay high and level'), ('s2r12', '上', '上 shàng, should fall')):
    d = syl(n, ch, 0); TC[f'{n}:{ch}'] = d
    out.append(f"| {n} | {lab} | {d.get('hz_first', '-')} → {d.get('hz_last', '-')} Hz | {str(d['move_st']) + ' st' if 'move_st' in d else d.get('note')} |")
open(LAB + 'cues.md', 'w').write('\n'.join(out) + '\n')
json.dump({'takes': M, 'tone_check': TC}, open(LAB + 'measurements.json', 'w'), ensure_ascii=False, indent=1)
# range summary for A
for pre in ('', 'alt_'):
    ms = [M[name(s, r, pre)] for s, r, *_ in LINES if name(s, r, pre) in M]
    if ms:
        f = [m['f0_med'] for m in ms if 'f0_med' in m]; lv = [m['rms_db'] for m in ms]
        print(pre or 'liam', 'pitch', min(f), max(f), f'{12 * math.log2(max(f) / min(f)):.1f} st', 'level', min(lv), max(lv), round(max(lv) - min(lv), 1), 'dB')
for l in ('zh', 'en'):
    ms = [M[lname(l, i, m)] for i, (m, t) in enumerate(RUNGS)]; f = [m.get('f0_med') for m in ms]; lv = [m['rms_db'] for m in ms]; print('ladder', l, f, lv)
print(json.dumps(TC, ensure_ascii=False))
