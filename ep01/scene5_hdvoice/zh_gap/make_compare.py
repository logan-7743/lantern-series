"""zh_gap: build the variant files, the comparison mp3 and the numbers.  usage: make_compare.py <tmp dir>
Variants of the four Chinese lines (65, 71, 73, 85):  v1 = HD takes as in scene5_hdvoice.mp4;  A = v1 slowed 8% with pitch kept (ffmpeg atempo=0.92);
B = the published voice (en-US-BrianMultilingualNeural, existing settings);  C = new HD takes chosen in rank.py (prepared in v2/audio);
C2 (85 only) = HD, one marker per sentence, zh-CN tag;  D (85 only) = zh-CN-Yunxi:DragonHDFlashLatestNeural (a native Chinese HD voice with styles)."""
import sys, os, json, subprocess, wave, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; S = HERE + '../'; A = S + 'audio/'; VAR = HERE + 'variants/'; TMP = sys.argv[1]; os.makedirs(TMP, exist_ok=True); os.makedirs(VAR, exist_ok=True)
sys.path.insert(0, HERE); from gap_measure import row, gap
SR = 48000; SYL = {'065': 1, '071': 3, '073': 2, '085': 13, '063': 12, '076': 4, '079': 9, '089': 8}
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def save(p, y):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
def arms(x):
    h = int(.01 * SR); r = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(h) / h, 'same'))[::h]; return float(np.sqrt(np.mean(r[r > r.max() * 10 ** (-30 / 20)] ** 2)))
def matched(src, ref):      # trim silence at the ends, set to the published line's speech level
    x = load(src); h = int(.01 * SR); r = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(h) / h, 'same')); on = np.where(r > r.max() * 10 ** (-38 / 20))[0]
    x = x[max(on[0] - int(.04 * SR), 0):on[-1] + int(.12 * SR)]; g = arms(load(ref)) / arms(x); g = min(g, .97 / np.abs(x).max()); return (x * g).astype(np.float32)
F = {}
for lid in ('065', '071', '073', '085'):
    F[lid] = {'v1': A + lid + '.wav', 'B': A + 'azure/' + lid + '.wav', 'C': HERE + 'v2/audio/' + lid + '.wav'}
    p = VAR + 'A_' + lid + '.wav'; subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', F[lid]['v1'], '-af', 'atempo=0.92', '-ar', str(SR), p], check=True); F[lid]['A'] = p
for k, take in (('C2', 'c85_split_happy'), ('D', 'd85_yunxi_flash')):
    p = VAR + k + '_085.wav'; save(p, matched(HERE + 'takes/' + take + '.wav', A + 'azure/085.wav')); F['085'][k] = p
for lid in F:
    for k in ('B', 'C'): subprocess.run(['cp', F[lid][k], VAR + k + '_' + lid + '.wav'])
EN = {l: row(A + l + '.wav', SYL[l]) for l in ('063', '076', '079', '089')}; ENL = list(EN.values())
enf = float(np.exp(np.mean(np.log([t['f0'] for t in ENL])))); enr = float(np.mean([t['rate'] for t in ENL]))
R = {'english': {l: {q: (float(w) if q == 'rate' else w) for q, w in t.items() if q != 'mfcc'} for l, t in EN.items()}, 'english_pitch_hz': round(enf), 'english_rate': round(enr, 2), 'lines': {}, 'sets': {}}
M = {}
for lid in F:
    for k, p in F[lid].items():
        t = row(p, SYL[lid]); M[(lid, k)] = t
        R['lines'][lid + ' ' + k] = dict(dur=t['dur'], f0=t['f0'], st_from_english=round(float(12 * np.log2(t['f0'] / enf)), 1), range_st=t['range_st'], rate=float(t['rate']), tilt=t['tilt'], centroid=t['centroid'],
                                         timbre_to_english=round(float(np.mean([np.linalg.norm(t['mfcc'] - e['mfcc']) for e in ENL])), 2))
        print(lid, k, R['lines'][lid + ' ' + k])
for k in ('v1', 'A', 'B', 'C'):
    Z = [M[(l, k)] for l in F]; g = gap(ENL, Z); zf = float(np.exp(np.mean(np.log([t['f0'] for t in Z])))); z85 = M[('085', k)]
    g.update(zh_pitch_hz=round(zf), pitch_gap_st=round(float(12 * np.log2(zf / enf)), 1), rate_085=float(z85['rate']), tilt_gap_db=round(float(np.mean([t['tilt'] for t in Z]) - np.mean([t['tilt'] for t in ENL])), 1))
    R['sets'][k] = g; print('SET', k, g)
json.dump(R, open(HERE + 'zh_gap_numbers.json', 'w'), ensure_ascii=False, indent=1)
# comparison file: per Chinese line: low tone, the English HD line before it, then v1, A, B, C (and C2, D for 85)
def sil(d): return np.zeros(int(d * SR), np.float32)
t = np.arange(int(0.35 * SR)) / SR; tone = (np.sin(2 * np.pi * 196 * t) * 0.06 * np.minimum(t / 0.05, 1) * np.minimum((0.35 - t) / 0.15, 1)).astype(np.float32)
REF = {'065': '063', '071': '063', '073': '063', '085': '079'}; out = [sil(.3)]; pos = .3; cues = []
for lid in F:
    out += [tone, sil(.5)]; pos += .85
    for k, p in [('English ' + REF[lid], A + REF[lid] + '.wav')] + [(k, F[lid][k]) for k in ('v1', 'A', 'B', 'C', 'C2', 'D') if k in F[lid]]:
        x = load(p); cues.append([lid, k, round(pos, 1)]); out += [x, sil(.8)]; pos += len(x) / SR + .8
save(TMP + '/cmp.wav', np.concatenate(out))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', TMP + '/cmp.wav', '-c:a', 'libmp3lame', '-b:a', '160k', HERE + 'zh_gap_compare.mp3'], check=True)
json.dump(cues, open(HERE + 'zh_gap_cues.json', 'w')); print(round(pos, 1), cues)
