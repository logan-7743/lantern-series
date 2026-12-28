"""Build the v4 reels, measure every take, write ../cues.md and ../measurements.json. No API calls.
Reel layout is the same as ../../v3-episode/tools/build.py (same order, gaps, scene tone, no level changes).  usage: REEL_TMP=<scratch dir> build.py"""
import sys, os, json, math, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..') + '/'; SRC = os.path.normpath(LAB + '../v3-episode') + '/'
sys.path.insert(0, SRC + 'tools'); sys.path.insert(0, os.path.normpath(LAB + '../tools'))
from measure import measure, load, pitch, SR
from episode import LINES, name
TMP = os.environ.get('REEL_TMP', '/tmp/v4_reel/'); os.makedirs(TMP, exist_ok=True)
S = json.load(open(LAB + 'stt.json')); S0 = json.load(open(SRC + 'stt.json')); V = json.load(open(HERE + '/verdicts.json')); R = json.load(open(LAB + 'requests.json'))
T = json.load(open(LAB + 'timestamps.json')); T0 = json.load(open(SRC + 'timestamps.json'))
IDX = json.load(open(LAB + 'identity_extra.json')) if os.path.exists(LAB + 'identity_extra.json') else {'stitching': {}, 'repeat_takes': {}}
path = lambda n: (SRC + 'takes/' + n[3:] if n.startswith('v3:') else LAB + 'takes/' + n) + '.mp3'
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip())
M = {}
def meas(n):
    if n not in M: M[n] = {k: (float(v) if isinstance(v, np.floating) else v) for k, v in measure(path(n)).items()}
    return M[n]
def clip(n):   # trim leading/trailing silence only; levels are left alone
    p = TMP + n.replace(':', '_') + '.wav'
    run('-i', path(n), '-af', 'silenceremove=start_periods=1:start_threshold=-55dB,areverse,silenceremove=start_periods=1:start_threshold=-55dB,areverse', '-ar', '44100', '-ac', '1', p); return p
def sil(d):
    p = TMP + f'sil{d}.wav'; run('-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(d), p); return p
def tone():
    p = TMP + 'tone.wav'; run('-f', 'lavfi', '-i', 'sine=frequency=196:duration=0.5', '-af', 'volume=0.12,afade=t=in:d=0.08,afade=t=out:st=0.3:d=0.2', '-ar', '44100', '-ac', '1', p); return p
def cat(parts, out):
    lst = TMP + 'list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts)); run('-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'libmp3lame', '-b:a', '128k', LAB + out)
def reel(groups, out, gap=0.6, scene_gap=1.0):
    parts = []; t = 0.0; starts = []; TONE = tone(); G = sil(gap); SG = sil(scene_gap)
    for g in groups:
        parts += [TONE, SG]; t += dur(TONE) + scene_gap
        for n in g:
            c = clip(n); starts.append((n, t)); parts += [c, G]; t += dur(c) + gap
    cat(parts, out); return starts, dur(LAB + out)
mmss = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'
def heard(n, lang):
    if n.startswith('v3:'): return (S0.get(f'{n[3:]}:{lang}') or {}).get('text', '-')
    r = S.get(f'{n}:{lang}') or {}; return r.get('text') if r.get('text') is not None else '(not transcribed)'
st = lambda a, b: 12 * math.log2(b / a)
L = {name(s, r): spoken for s, r, _, spoken, *_ in LINES}; LANG = {name(s, r): lang for s, r, lang, *_ in LINES}
out = ['# Cue sheet: Episode 3, Logan, on `eleven_v4`', '',
       'Voice: ElevenLabs `eleven_v4`, stock voice Liam, stability 0.5, one request per line, the same text and tags as the v3 test. Every take in the episode stream is the first one generated; nothing was picked.',
       'Times are positions in each file. A soft low tone marks each new scene or group. "Heard as" is Azure speech-to-text of that take; Hz is the median pitch, dB the level (higher = louder). Levels are as the model returned them.', '']
# A
groups = [[name(s, r) for s, r, *_ in LINES if s == sc] for sc in range(1, 6)]
starts, total = reel(groups, 'ep03_logan_v4.mp3'); stt_ = dict(starts); print('ep03_logan_v4.mp3', round(total, 1))
out += ['## A. Episode stream: `ep03_logan_v4.mp3`', '', f'Length {mmss(total)}.', '', '| Start | Scene.row | He says | Sent to the model (tags + text) | Heard as (v4) | Heard as (v3) | Words kept? | Hz v3 → v4 | dB v3 → v4 | Speech s v3 → v4 |', '|---|---|---|---|---|---|---|---|---|---|']
for s, r, lang, spoken, text, mood in LINES:
    n = name(s, r); m = meas(n); m0 = meas('v3:' + n); h = heard(n, lang)
    if lang == 'en-US' and f'{n}:zh-CN' in S: h += ' / as Chinese: ' + (S[f'{n}:zh-CN'].get('text') or '-')
    out.append(f"| {mmss(stt_[n])} | {s}.{r} | {spoken} | `{R[n]['request']['text']}` | {h} | {heard('v3:' + n, lang)} | {V.get(n, '')} | {m0.get('f0_med', '-')} → {m.get('f0_med', '-')} | {m0['rms_db']} → {m['rms_db']} | {m0['speech']} → {m['speech']} |")
SUM = {}
for k, pre in (('v3', 'v3:'), ('v4', '')):
    ms = [meas(pre + name(s, r)) for s, r, *_ in LINES]; f = [m['f0_med'] for m in ms]; lv = [m['rms_db'] for m in ms]
    SUM[k] = dict(f0_min=min(f), f0_max=max(f), pitch_range_st=round(st(min(f), max(f)), 1), f0_sd_st=round(float(np.std(12 * np.log2(f))), 1), level_min=min(lv), level_max=max(lv), level_range_db=round(max(lv) - min(lv), 1), level_sd_db=round(float(np.std(lv)), 1),
                  mean_within_line_range_st=round(float(np.mean([m['range_st'] for m in ms])), 1), total_speech_s=round(sum(m['speech'] for m in ms), 1),
                  loud_scene3_hz=[meas(pre + n)['f0_med'] for n in ('s3r04', 's3r08', 's3r12')], scenes45_hz=sorted(meas(pre + name(s, r))['f0_med'] for s, r, *_ in LINES if s >= 4))
f3 = [meas('v3:' + name(s, r))['f0_med'] for s, r, *_ in LINES]; f4 = [meas(name(s, r))['f0_med'] for s, r, *_ in LINES]; l3 = [meas('v3:' + name(s, r))['rms_db'] for s, r, *_ in LINES]; l4 = [meas(name(s, r))['rms_db'] for s, r, *_ in LINES]
SUM['v4']['corr_of_line_pitch_with_v3'] = round(float(np.corrcoef(np.log2(f3), np.log2(f4))[0, 1]), 2); SUM['v4']['corr_of_line_level_with_v3'] = round(float(np.corrcoef(l3, l4)[0, 1]), 2)
print(json.dumps(SUM, indent=1))
# B
AB = ['s5r15', 's4r08', 's5r03', 's2r10', 's3r04', 's3r12']
starts, total = reel([['v3:' + n, n] for n in AB], 'v3_vs_v4.mp3'); print('v3_vs_v4.mp3', round(total, 1))
out += ['', '## B. `v3_vs_v4.mp3`: the v3 take, then the v4 take, six lines from quiet to shouted', '', f'Length {mmss(total)}. The same six lines as `../v3-sts/ab_compare.mp3`. A tone between lines.', '', '| Start | Line | Which | Hz | dB |', '|---|---|---|---|---|']
for n, t in starts: out.append(f"| {mmss(t)} | {L[n.split(':')[-1]]} | {'v3' if n.startswith('v3:') else 'v4'} | {meas(n).get('f0_med', '-')} | {meas(n)['rms_db']} |")
# C
CH = [('Shouted line, three takes of the identical request', ['s3r12', 'con_shout_2', 'con_shout_3']), ('Quiet line, two takes of the identical request', ['s5r15', 'con_quiet_2']),
      ('右: plain, plain again, then IPA twice', ['s3r08', 's3r08_b', 'ipa_s3r08', 'ipa_s3r08_b']), ('灯: plain, plain again, then IPA', ['s5r13', 's5r13_b', 'ipa_s5r13']),
      ('Scene 3 as generated line by line: SLAPPED, 右, 下面', ['s3r04', 's3r08', 's3r12']), ('Scene 3 with request stitching: the same SLAPPED take, then 右 and 下面 generated as its continuation', ['s3r04', 'st_ids_s3r08', 'st_ids_s3r12']),
      ('右 with the neighbouring lines sent as text context', ['st_text_s3r08']),
      ('Scene 5 ending line by line: 灯……死了, 灯坏了, 下面？', ['s5r13', 's5r15', 's5r19']), ('Scene 5 ending with request stitching', ['s5r13', 'st_ids_s5r15', 'st_ids_s5r19'])]
starts, total = reel([g for _, g in CH], 'checks.mp3'); print('checks.mp3', round(total, 1))
out += ['', '## C. `checks.mp3`: repeat takes, pronunciation aid, request stitching', '', f'Length {mmss(total)}. A tone before each group.', '', '| Start | Group | Take | Sent to the model | Extra request fields | Heard as | Hz | dB | Voice-print match to the other 17 episode lines |', '|---|---|---|---|---|---|---|---|---|']
i = 0
for lab, g in CH:
    for n in g:
        t = starts[i][1]; i += 1; rq = R[n]['request']; ex = ', '.join(k for k in rq if k not in ('text', 'model_id', 'voice_settings')) or '-'; base = n.split('_')[-1] if n.split('_')[-1] in LANG else {'con_shout_2': 's3r12', 'con_shout_3': 's3r12', 'con_quiet_2': 's5r15', 's3r08_b': 's3r08', 's5r13_b': 's5r13', 'ipa_s3r08_b': 's3r08'}.get(n, n)
        out.append(f"| {mmss(t)} | {lab} | `{n}` | `{rq['text']}` | {ex} | {heard(n, LANG[base])} | {meas(n).get('f0_med', '-')} | {meas(n)['rms_db']} | {IDX['stitching'].get(n, {}).get('to_other_17', '-')} |")
REP = {}
for k, g in (('v4 shout', ['s3r12', 'con_shout_2', 'con_shout_3']), ('v3 shout', ['v3:con_shout_base_1', 'v3:con_shout_base_2', 'v3:con_shout_base_3']), ('v4 quiet', ['s5r15', 'con_quiet_2']), ('v3 quiet', ['v3:con_quiet_base_1', 'v3:con_quiet_base_2', 'v3:con_quiet_base_3']),
             ('v4 右 line, all 7 takes', ['s3r08', 's3r08_b', 'ipa_s3r08', 'ipa_s3r08_b', 'st_text_s3r08', 'st_ids_s3r08']), ('v4 shout incl. stitched', ['s3r12', 'con_shout_2', 'con_shout_3', 'st_ids_s3r12'])):
    f = [meas(n)['f0_med'] for n in g]; lv = [meas(n)['rms_db'] for n in g]; REP[k] = dict(hz=f, spread_st=round(st(min(f), max(f)), 1), db=lv, spread_db=round(max(lv) - min(lv), 1), speech_s=[meas(n)['speech'] for n in g])
print(json.dumps(REP, ensure_ascii=False))
out += ['', 'Repeat-take spread (gap between the lowest and highest take of one identical request, median pitch):', '', '| | v3 | v4 |', '|---|---|---|',
        f"| Shouted 下面？现在不是吃面的时候！ (3 takes each) | {', '.join(map(str, REP['v3 shout']['hz']))} Hz → {REP['v3 shout']['spread_st']} st | {', '.join(map(str, REP['v4 shout']['hz']))} Hz → {REP['v4 shout']['spread_st']} st |",
        f"| Quiet 灯坏了。我们……完蛋了。 (v3: 3 takes, v4: 2) | {', '.join(map(str, REP['v3 quiet']['hz']))} Hz → {REP['v3 quiet']['spread_st']} st | {', '.join(map(str, REP['v4 quiet']['hz']))} Hz → {REP['v4 quiet']['spread_st']} st |"]
# tone check
def syl(n, ch, which=0):
    """Pitch at the start and end of one character (or one /IPA/ span), from the API's character timings (rough)."""
    al = (T0 if n.startswith('v3:') else T)[n.split(':')[-1]]; C = al['characters']; A = al['character_start_times_seconds']; B = al['character_end_times_seconds']
    if ch == '/':
        sl = [j for j, c in enumerate(C) if c == '/']; i = sl[2 * which]; a = A[i]; b = B[sl[2 * which + 1]]
    else:
        idx = [j for j, c in enumerate(C) if c == ch]
        if not idx: return None
        i = idx[which]; a = A[i]; b = B[i]
    if b - a < 0.12: return dict(note=f'timed at {int(round((b - a) * 1000))} ms, too short to measure')
    x = load(path(n)); f0, _ = pitch(x[int(max(0, a - 0.02) * SR):int((b + 0.04) * SR)], hop=0.005); v = f0[f0 > 0]
    if len(v) < 6: return dict(note='too little voiced sound to measure')
    s_ = 12 * np.log2(v); s_ = s_[np.abs(s_ - np.median(s_)) < 9]; k = max(2, len(s_) // 3)
    return dict(ms=int(round((b - a) * 1000)), hz_first=int(round(2 ** (s_[:k].mean() / 12))), hz_last=int(round(2 ** (s_[-k:].mean() / 12))), move_st=round(float(s_[-k:].mean() - s_[:k].mean()), 1))
fmt = lambda d: '-' if d is None else (d['note'] if 'note' in d else 'not measurable (breathy or creaky: the tracker sat at its 420 Hz ceiling)' if d['hz_first'] > 400 else f"{d['hz_first']} → {d['hz_last']} Hz ({d['move_st']:+.1f} st)")
out += ['', '## Tone check by pitch (rough: uses the API\'s character timings, which are approximate)', '', '| Syllable | v3 take | v4 take |', '|---|---|---|']
TC = {}
for take, ch, w, lab in (('s5r03', '睛', -1, '眼睛 jing, light and neutral'), ('s5r03', '镜', -1, '眼镜 jìng, should fall'), ('s2r12', '上', 0, '上 shàng, should fall'), ('s3r12', '下', 0, '下 xià (shouted), should fall'), ('s4r08', '输', 0, '输 shū, should stay high and level'),
                         ('s3r08', '右', 0, '右 yòu (first), should fall'), ('s3r08', '右', 1, '右 yòu (second), should fall'), ('s5r13', '灯', 0, '灯 dēng in 灯……死了, should stay level'), ('s5r15', '灯', 0, '灯 dēng in 灯坏了, should stay level')):
    a = syl('v3:' + take, ch, w); b = syl(take, ch, w); TC[f'v3:{take}:{ch}:{w}'] = a; TC[f'{take}:{ch}:{w}'] = b; out.append(f'| {lab} | {fmt(a)} | {fmt(b)} |')
for n, w, lab in (('ipa_s3r08', 0, 'IPA 右 (first), `ipa_s3r08`'), ('ipa_s3r08', 1, 'IPA 右 (second), `ipa_s3r08`'), ('ipa_s3r08_b', 0, 'IPA 右 (first), `ipa_s3r08_b`'), ('ipa_s3r08_b', 1, 'IPA 右 (second), `ipa_s3r08_b`'), ('ipa_s5r13', 0, 'IPA 灯, `ipa_s5r13`')):
    b = syl(n, '/', w); TC[f'{n}:/:{w}'] = b; out.append(f'| {lab} | | {fmt(b)} |')
open(LAB + 'cues.md', 'w').write('\n'.join(out) + '\n')
json.dump({'summary': SUM, 'repeat_takes': REP, 'takes': M, 'tone_check': TC}, open(LAB + 'measurements.json', 'w'), ensure_ascii=False, indent=1)
