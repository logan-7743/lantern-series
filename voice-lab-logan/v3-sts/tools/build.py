"""Build the speech-to-speech reels, measure every take, write ../cues.md and ../measurements.json. No API calls.
Reel layout is the same as ../../v3-episode/tools/build.py (same order, gaps and scene tone).
Level: the voice changer evens out loudness, so by default each converted take is set back to the level of the v3 take it came from
(one gain per take, nothing else). The *_rawlevel reel leaves the converter's own levels alone.  usage: build.py"""
import sys, os, json, math, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..') + '/'; SRC = os.path.normpath(LAB + '../v3-episode') + '/'
sys.path.insert(0, SRC + 'tools'); sys.path.insert(0, os.path.normpath(LAB + '../tools'))
from measure import measure, load, pitch, SR
from episode import LINES, name
TMP = os.environ.get('REEL_TMP', '/tmp/v3sts_reel/'); os.makedirs(TMP, exist_ok=True)
S = json.load(open(LAB + 'stt.json')); S0 = json.load(open(SRC + 'stt.json')); V = json.load(open(HERE + '/verdicts.json')) if os.path.exists(HERE + '/verdicts.json') else {}
ID = json.load(open(LAB + 'identity.json')) if os.path.exists(LAB + 'identity.json') else None
path = lambda n: (SRC + 'takes/' + n[3:] if n.startswith('v3:') else LAB + 'takes/' + n) + '.mp3'
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip())
M = {}
def meas(n):
    if n not in M: M[n] = {k: (float(v) if isinstance(v, np.floating) else v) for k, v in measure(path(n)).items()}
    return M[n]
def gain(n):   # dB to bring a converted take back to its source take's level; capped so the peak stays under -1 dBFS
    if n.startswith('v3:'): return 0.0
    g = meas('v3:' + n.split('_')[-1])['rms_db'] - meas(n)['rms_db']; pk = 20 * math.log10(np.abs(load(path(n))).max() + 1e-9); return round(min(g, -1.0 - pk), 1)
def clip(n, match=True):
    g = gain(n) if match else 0.0; p = TMP + n.replace(':', '_') + ('_m' if match else '_r') + '.wav'
    run('-i', path(n), '-af', f'silenceremove=start_periods=1:start_threshold=-55dB,areverse,silenceremove=start_periods=1:start_threshold=-55dB,areverse,volume={g}dB', '-ar', '44100', '-ac', '1', p); return p
def sil(d):
    p = TMP + f'sil{d}.wav'; run('-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(d), p); return p
def tone():
    p = TMP + 'tone.wav'; run('-f', 'lavfi', '-i', 'sine=frequency=196:duration=0.5', '-af', 'volume=0.12,afade=t=in:d=0.08,afade=t=out:st=0.3:d=0.2', '-ar', '44100', '-ac', '1', p); return p
def cat(parts, out):
    lst = TMP + 'list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts)); run('-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'libmp3lame', '-b:a', '128k', LAB + out)
def reel(groups, out, gap=0.6, scene_gap=1.0, match=True):
    parts = []; t = 0.0; starts = {}; TONE = tone(); G = sil(gap); SG = sil(scene_gap)
    for g in groups:
        parts += [TONE, SG]; t += dur(TONE) + scene_gap
        for n in g:
            c = clip(n, match); starts[n] = t; parts += [c, G]; t += dur(c) + gap
    cat(parts, out); return starts, dur(LAB + out)
mmss = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'
def follow(n):
    """How closely the converted take follows its source: correlation of the pitch contour (frames voiced in both) and of the loudness contour."""
    a = load(path('v3:' + n.split('_')[-1])); b = load(path(n)); k = min(len(a), len(b)); fa, ra = pitch(a[:k]); fb, rb = pitch(b[:k]); v = (fa > 0) & (fb > 0); out = {}
    if v.sum() > 10:
        x = 12 * np.log2(fa[v]); y = 12 * np.log2(fb[v]); ok = np.abs((y - x) - np.median(y - x)) < 7   # drop octave slips of the tracker
        out = dict(pitch_corr=round(float(np.corrcoef(x[ok], y[ok])[0, 1]), 2), pitch_shift_st=round(float(np.median(y - x)), 1), frames=int(ok.sum()))
    da = 20 * np.log10(ra + 1e-6); db = 20 * np.log10(rb + 1e-6); sp = da > np.percentile(da, 95) - 35; out['level_corr'] = round(float(np.corrcoef(da[sp], db[sp])[0, 1]), 2); return out
def heard(n, lang):
    if n.startswith('v3:'): return (S0.get(f'{n[3:]}:{lang}') or {}).get('text', '-')
    r = S.get(f'{n}:{lang}') or {}; return r.get('text') if r.get('text') is not None else '(not transcribed)'
out = ['# Cue sheet: v3 takes passed through speech-to-speech', '',
       'Source: the 18 `eleven_v3` Liam takes in `../v3-episode/ep03_logan_v3.mp3`, unchanged. Each was sent to `eleven_multilingual_sts_v2` (voice changer) with one fixed target voice, default settings.',
       'Times are positions in each file. A soft low tone marks each new scene or group. "Heard as" is Azure speech-to-text of the converted take; Hz is the median pitch; dB is the level the converter gave back (higher = louder).',
       'In the reels each converted take is set back to the level of its v3 take ("gain" column), except in the `_rawlevel` reel.',
       '"Follows v3" is how closely the pitch movement tracks the original take, 1.00 = the same melody; the number after it is how far the whole line moved up or down in semitones.', '']
FOL = {}; SUM = {}
for v, fn, title in (('liam', 'ep03_logan_v3_sts_liam.mp3', 'A. `ep03_logan_v3_sts_liam.mp3` (v3 Liam → voice changer → Liam)'), ('harry', 'ep03_logan_v3_sts_harry.mp3', 'B. `ep03_logan_v3_sts_harry.mp3` (v3 Liam → voice changer → Harry)')):
    groups = [[f'{v}_{name(s, r)}' for s, r, *_ in LINES if s == sc] for sc in range(1, 6)]
    starts, total = reel(groups, fn); print(fn, round(total, 1))
    if v == 'liam': _, t2 = reel(groups, 'ep03_logan_v3_sts_liam_rawlevel.mp3', match=False); print('rawlevel', round(t2, 1))
    out += [f'## {title}', '', f'Length {mmss(total)}.', '', '| Start | Scene.row | He says | Heard as (converted) | Heard as (v3 original) | Words kept? | Hz v3 → now | dB v3 → now | gain | Follows v3 |', '|---|---|---|---|---|---|---|---|---|---|']
    for s, r, lang, spoken, text, mood in LINES:
        n = f'{v}_{name(s, r)}'; o = 'v3:' + name(s, r); m = meas(n); m0 = meas(o); f = FOL[n] = follow(n); h = heard(n, lang)
        if lang == 'en-US' and f'{n}:zh-CN' in S: h += ' / as Chinese: ' + (S[f'{n}:zh-CN'].get('text') or '-')
        out.append(f"| {mmss(starts[n])} | {s}.{r} | {spoken} | {h} | {heard(o, lang)} | {V.get(n, '')} | {m0.get('f0_med', '-')} → {m.get('f0_med', '-')} | {m0['rms_db']} → {m['rms_db']} | {gain(n):+.1f} | {f"{f['pitch_corr']}, {f['pitch_shift_st']:+.1f} st" if abs(f.get('pitch_shift_st', 99)) < 15 else 'not measurable (the pitch tracker slipped on this very low, creaky line)'} |")
    out.append('')
for k, pre in (('v3', 'v3:'), ('liam', 'liam_'), ('harry', 'harry_')):
    ms = [meas(pre + name(s, r)) for s, r, *_ in LINES]; f = [m['f0_med'] for m in ms]; lv = [m['rms_db'] for m in ms]
    SUM[k] = dict(f0_min=min(f), f0_max=max(f), pitch_range_st=round(12 * math.log2(max(f) / min(f)), 1), f0_sd_st=round(float(np.std(12 * np.log2(f))), 1), level_min=min(lv), level_max=max(lv), level_range_db=round(max(lv) - min(lv), 1),
                  mean_within_line_range_st=round(float(np.mean([m['range_st'] for m in ms])), 1))
    if k != 'v3':
        fl = [FOL[pre + name(s, r)] for s, r, *_ in LINES]; SUM[k]['median_pitch_corr'] = round(float(np.median([x['pitch_corr'] for x in fl if 'pitch_corr' in x])), 2); SUM[k]['median_level_corr'] = round(float(np.median([x['level_corr'] for x in fl])), 2)
        f0 = [meas('v3:' + name(s, r))['f0_med'] for s, r, *_ in LINES]; SUM[k]['corr_of_line_medians_with_v3'] = round(float(np.corrcoef(np.log2(f0), np.log2(f))[0, 1]), 2)
    print(k, SUM[k])
# A/B
AB = ['s5r15', 's4r08', 's5r03', 's2r10', 's3r04', 's3r12']; L = {name(s, r): spoken for s, r, _, spoken, *_ in LINES}
starts, total = reel([['v3:' + n, 'liam_' + n] for n in AB], 'ab_compare.mp3'); print('ab', round(total, 1))
out += ['## C. `ab_compare.mp3`: original, then converted, six lines from quiet to shouted', '', f'Length {mmss(total)}. For each line: the v3 take as it is in the episode stream, then the same take after conversion to Liam (level set back to match). A tone between lines.', '',
        '| Start | Line | Which | Hz | dB as delivered |', '|---|---|---|---|---|']
for n in AB:
    for w, k in (('v3 original', 'v3:' + n), ('converted to Liam', 'liam_' + n)): out.append(f"| {mmss(starts[k])} | {L[n]} | {w} | {meas(k).get('f0_med', '-')} | {meas(k)['rms_db']} |")
# settings
T3 = ['s3r12', 's3r04', 's5r15']; VAR = [('v3:', 'v3 original'), ('liam_', 'default settings'), ('liam_stab90sim95_', 'stability 0.9, similarity 0.95'), ('liam_stab50sim100_', 'stability 0.5, similarity 1.0'), ('liam_stab20sim75_', 'stability 0.2, similarity 0.75'), ('liam_vc2_', 'newer model `eleven_voice_changer_v2`, default settings')]
starts, total = reel([[p + n for p, _ in VAR] for n in T3], 'settings_test.mp3'); print('settings', round(total, 1))
out += ['', '## D. `settings_test.mp3`: three lines, six versions each', '', f'Length {mmss(total)}. Target voice Liam every time. A tone between lines.', '', '| Start | Line | Version | Heard as | Hz | dB as delivered | Voice-print match to the 18 converted lines |', '|---|---|---|---|---|---|---|']
SV = (ID or {}).get('settings', {})
for n in T3:
    lang = 'en-US' if n == 's3r04' else 'zh-CN'
    for p, lab in VAR: k = p + n; out.append(f"| {mmss(starts[k])} | {L[n]} | {lab} | {heard(k, lang)} | {meas(k).get('f0_med', '-')} | {meas(k)['rms_db']} | {SV.get(k, '-')} |")
# tone check: the converted take has the same timing as its source, so the v3 character timings still apply
T = json.load(open(SRC + 'timestamps.json'))
def syl(n, ch, which=-1):
    src = n.split(':')[-1].split('_')[-1]; al = T[src]; i = [j for j, c in enumerate(al['characters']) if c == ch][which]; a = al['character_start_times_seconds'][i]; b = al['character_end_times_seconds'][i]
    x = load(path(n)); f0, _ = pitch(x[int(max(0, a - 0.02) * SR):int((b + 0.04) * SR)], hop=0.005); v = f0[f0 > 0]
    if b - a < 0.12 or len(v) < 6: return None
    st = 12 * np.log2(v); st = st[np.abs(st - np.median(st)) < 9]; k = max(2, len(st) // 3)
    return dict(hz_first=int(round(2 ** (st[:k].mean() / 12))), hz_last=int(round(2 ** (st[-k:].mean() / 12))), move_st=round(float(st[-k:].mean() - st[:k].mean()), 1))
out += ['', '## Tone check by pitch (rough: uses the character timings of the v3 take, which the converted take shares)', '', '| Syllable | v3 original | → Liam | → Harry |', '|---|---|---|---|']
TC = {}
for take, ch, w, lab in (('s5r03', '睛', -1, '眼睛 jing, light and neutral'), ('s5r03', '镜', -1, '眼镜 jìng, should fall'), ('s5r15', '灯', 0, '灯 dēng, should stay high and level'), ('s2r12', '上', 0, '上 shàng, should fall'), ('s3r12', '下', 0, '下 xià, should fall'), ('s4r08', '输', 0, '输 shū, should stay high and level')):
    row = []
    for p in ('v3:', 'liam_', 'harry_'):
        d = syl(p + take, ch, w); TC[f'{p}{take}:{ch}'] = d; row.append(f"{d['hz_first']} → {d['hz_last']} Hz ({d['move_st']:+.1f} st)" if d else 'too short to measure')
    out.append(f'| {lab} | ' + ' | '.join(row) + ' |')
open(LAB + 'cues.md', 'w').write('\n'.join(out) + '\n')
json.dump({'summary': SUM, 'takes': M, 'follows_v3': FOL, 'tone_check': TC, 'gain_db': {n: gain(n) for n in M if not n.startswith('v3:')}}, open(LAB + 'measurements.json', 'w'), ensure_ascii=False, indent=1)
