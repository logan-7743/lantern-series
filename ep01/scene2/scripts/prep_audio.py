# Scene 2: tighten long silences inside the TTS lines (pauses only, no words cut) and remap word / viseme timings.
# Writes scene2/audio/<id>.wav (48k mono f32) + scene2/audio/lines2.json.   usage: prep_audio.py
import json, subprocess, wave
import numpy as np
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
AU = E + 'audio/'; OUT = E + 'scene2/audio/'
SR = 48000
IDS = ['016x', '016y1', '016y2', '016z', '017a', '017b', '017b1', '017b2', '017b3', '017c', '017d1', '017d2', '018', '019', '020', '021', '021a', '022', '023', '024', '024a', '025', '026', '026a', '026b']
MAXGAP = {'017c': 0.55, '026': 0.62, '017b3': 0.55, '016y2': 0.5, '017b1': 0.4, '017d2': 0.34}      # sleepy line + the dramatic beat keep longer pauses
DEF_GAP = 0.24; TEMPO = 1.04; LEAD = 0.04; TAIL = 0.12
J = json.load(open(AU + 'lines.json'))
# v4 script pass (Dec 27): 17b1 / 17b2 re-recorded.  Their source takes live in scene2/audio/src_v4/ (made by tts_v4.mjs), not in ep01/audio/.
SRC_V4 = {'017b1': '017b1_sep2', '017b2': '017b2_a'}
SRCF = {lid: AU + lid + '.mp3' for lid in IDS}
for _lid, _n in SRC_V4.items():
    J[_lid] = json.load(open(OUT + 'src_v4/' + _n + '.json')); SRCF[_lid] = OUT + 'src_v4/' + _n + '.mp3'
# pauses that carry a beat: the silence just before this word keeps the given length (seconds, after tempo)
GAP_BEFORE = {'017b1': {'你': 0.5}}      # "请… 吻…" (beat) "你有叉子吗？"
PAD_BEFORE = {'017b2': ('你', 0.95)}     # "叉子也没有！" (the customer slurps, 0.85 s) "你怎么不要个奶瓶？"

LEAD_CUT = {'018': '我们'}   # 18 now starts at 我们的钱 ("我算过了" moved to the end of 17d2)
SNIP = {'022': ('It', 'plus', 0.06, 0.32)}   # script beat 22 is just: "Technically it's a motion foundation model... plus a little bit of-"

def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'atempo={TEMPO}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True).stdout, np.float32).copy()
out = {}; rep = []
for lid in IDS:
    x = load(SRCF[lid]); hop = int(0.01 * SR)
    src = {'words': [[w[0] / TEMPO, w[1] / TEMPO, w[2]] for w in J[lid]['words']], 'visemes': [[v[0] / TEMPO, v[1]] for v in J[lid]['visemes']]}
    if lid in LEAD_CUT:
        tb = [w[0] for w in src['words'] if w[2].startswith(LEAD_CUT[lid])][0] - 0.05
        f = int(0.01 * SR); k1 = int(tb * SR); x = x[k1:].copy(); x[:f] *= np.linspace(0, 1, f)
        src['words'] = [[w[0] - tb, w[1], w[2]] for w in src['words'] if w[0] >= tb]
        vv = [v for v in src['visemes'] if v[0] >= tb]
        src['visemes'] = [[0.0, 0]] + [[v[0] - tb, v[1]] for v in vv]
    if lid in SNIP:   # script-matching cut inside the line: drop [start of word a - pre, start of word b - post]
        a, b, pre, post = SNIP[lid]
        ws = [w[0] for w in src['words']]; ta = [w[0] for w in src['words'] if w[2].startswith(a)][0] - pre
        tb = [w[0] for w in src['words'] if w[2].startswith(b)][0] - post
        f = int(0.01 * SR); k0, k1 = int(ta * SR), int(tb * SR)
        x = np.concatenate([x[:k0] * np.r_[np.ones(k0 - f), np.linspace(1, 0, f)], x[k1:] * np.r_[np.linspace(0, 1, f), np.ones(len(x) - k1 - f)]]).astype(np.float32)
        sh = tb - ta
        src['words'] = [w for w in src['words'] if w[0] < ta] + [[w[0] - sh, w[1], w[2]] for w in src['words'] if w[0] >= tb]
        src['visemes'] = [v for v in src['visemes'] if v[0] < ta] + [[0 if i == 0 else v[0] - sh, v[1]] for i, v in enumerate(vv for vv in src['visemes'] if vv[0] >= tb)]
        src['visemes'] = [v for v in src['visemes'] if v[0] >= 0]
    r = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, 'same'))[::hop]
    thr = max(r.max() * 10 ** (-38 / 20), 1e-4)
    sil = r < thr
    # runs of silence (in frames)
    runs = []; i = 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    mg = MAXGAP.get(lid, DEF_GAP)
    cuts = []   # (t0, t1) source spans removed
    for a, b in runs:
        t0, t1 = a * 0.01, b * 0.01
        if a == 0: keep = LEAD
        elif b >= len(sil): keep = TAIL
        else:
            keep = mg
            for _w, _g in GAP_BEFORE.get(lid, {}).items():   # word timings run ~0.08 s ahead of the audio
                _tw = [w[0] for w in src['words'] if w[2].startswith(_w)][0]
                if abs(t1 - _tw) < 0.22: keep = _g
        if t1 - t0 > keep + 0.03:
            m = (t0 + t1) / 2 if 0 < a and b < len(sil) else (t1 - keep if a == 0 else t0 + keep)
            if 0 < a and b < len(sil): c0, c1 = m - (t1 - t0 - keep) / 2, m + (t1 - t0 - keep) / 2
            elif a == 0: c0, c1 = 0.0, t1 - keep
            else: c0, c1 = t0 + keep, len(x) / SR
            cuts.append((c0, c1))
    def remap(t):
        s = 0.0
        for c0, c1 in cuts:
            if t >= c1: s += c1 - c0
            elif t > c0: s += t - c0
        return t - s
    # build output with 8 ms crossfades at each cut
    segs = []; prev = 0.0
    for c0, c1 in cuts: segs.append((prev, c0)); prev = c1
    segs.append((prev, len(x) / SR))
    fx = int(0.008 * SR); y = np.zeros(0, np.float32)
    for s0, s1 in segs:
        p = x[int(s0 * SR):int(s1 * SR)].copy()
        if len(p) < 2 * fx: continue
        p[:fx] *= np.linspace(0, 1, fx); p[-fx:] *= np.linspace(1, 0, fx)
        y = np.concatenate([y, p])
    pad_at = pad_d = 0.0
    if lid in PAD_BEFORE:    # v4: lengthen (not shorten) the pause before a word, by inserting silence at the middle of the existing pause
        _w, _g = PAD_BEFORE[lid]
        tw = remap([w[0] for w in src['words'] if w[2].startswith(_w)][0]) + 0.08
        ry = np.sqrt(np.convolve(y ** 2, np.ones(hop) / hop, 'same'))[::hop] < thr
        k1 = int(tw / 0.01)
        while k1 > 0 and not ry[k1]: k1 -= 1
        while k1 + 1 < len(ry) and ry[k1 + 1] and (k1 + 1) * 0.01 < tw + 0.1: k1 += 1
        k0 = k1
        while k0 > 0 and ry[k0 - 1]: k0 -= 1
        g0 = (k1 + 1 - k0) * 0.01; pad_d = max(0.0, _g - g0); pad_at = (k0 + k1 + 1) / 2 * 0.01
        ki = int(pad_at * SR); y = np.concatenate([y[:ki], np.zeros(int(pad_d * SR), np.float32), y[ki:]])
        print(f'  pad {lid}: pause before {_w} {g0:.2f} -> {g0 + pad_d:.2f} s (inserted at {pad_at:.2f})')
    _remap0 = remap
    def remap(t, _r=_remap0, _a=pad_at, _d=pad_d):
        u = _r(t); return u + _d if (_d and u >= _a) else u
    with wave.open(OUT + lid + '.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
    d = dict(J[lid]); d['file'] = lid + '.wav'; d['dur'] = round(len(y) / SR, 3)
    d['words'] = [[round(remap(w[0]), 3), w[1], w[2]] for w in src['words']]
    d['visemes'] = sorted([[round(remap(v[0]), 3), v[1]] for v in src['visemes']])
    out[lid] = d
    rep.append((lid, float(J[lid]['dur']), d['dur'], [(round(a, 2), round(b - a, 2)) for a, b in cuts]))
json.dump(out, open(OUT + 'lines2.json', 'w'), ensure_ascii=False)
tot0 = tot1 = 0
for lid, a, b, c in rep:
    tot0 += a; tot1 += b
    print(f'{lid:5s} {a:6.2f} -> {b:6.2f}   cuts {c}')
print(f'TOTAL {tot0:.2f} -> {tot1:.2f}')
