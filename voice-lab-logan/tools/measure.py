#!/usr/bin/env python
"""Acoustic measurements without Praat: numpy autocorrelation pitch tracker (rougher than the ep01 lab's parselmouth one).
usage: measure.py file [file...] -> JSON lines.  range_st = p10..p90 of voiced-frame pitch in semitones."""
import sys, json, subprocess, os
import numpy as np
SR = 16000
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)
def pitch(x, lo=65, hi=420, hop=0.01, win=0.04):
    n = int(win * SR); h = int(hop * SR); lmin = int(SR / hi); lmax = int(SR / lo); w = np.hanning(n)
    wac = np.correlate(w, w, 'full')[n - 1:]; wac /= wac[0]
    f0 = []; rms = []
    for i in range(0, len(x) - n, h):
        fr = x[i:i + n]; e = np.sqrt(np.mean(fr ** 2)); rms.append(e)
        fr = (fr - fr.mean()) * w
        sp = np.fft.rfft(fr, 2 * n); ac = np.fft.irfft(np.abs(sp) ** 2)[:n]
        if ac[0] <= 0: f0.append(0); continue
        ac = ac / ac[0] / np.maximum(wac, 1e-3)   # Boersma-style window correction
        seg = ac[lmin:lmax]; k = int(np.argmax(seg)); pk = seg[k]
        # prefer the shortest lag whose peak is within 0.9 of the best (octave-error guard)
        for j in range(1, len(seg) - 1):
            if seg[j] > 0.9 * pk and seg[j] >= seg[j - 1] and seg[j] >= seg[j + 1]: k = j; break
        f0.append(SR / (k + lmin) if seg[k] > 0.5 else 0)
    f0 = np.array(f0); rms = np.array(rms)
    return f0, rms
def measure(f):
    x = load(f); dur = len(x) / SR; f0, rms = pitch(x)
    db = 20 * np.log10(rms + 1e-9); peak = np.percentile(db, 95); speech = db > peak - 28
    idx = np.where(speech)[0]
    if len(idx) == 0: return dict(file=os.path.basename(f), dur=round(dur, 2), err='silent')
    a, b = idx[0], idx[-1]; pauses = []; i = a
    while i <= b:
        if not speech[i]:
            j = i
            while j <= b and not speech[j]: j += 1
            if (j - i) * 0.01 >= 0.15: pauses.append(round((j - i) * 0.01, 2))
            i = j
        else: i += 1
    v = (f0 > 0) & speech
    # drop isolated octave jumps: frames further than 9 st from the take's median
    out = dict(file=os.path.basename(f), dur=round(dur, 2), speech=round((b - a) * 0.01, 2), pauses=pauses)
    if v.sum() > 8:
        st = 12 * np.log2(f0[v]); med = np.median(st); st = st[np.abs(st - med) < 12]
        k = max(3, int(len(st) * 0.2))
        out.update(f0_med=int(round(2 ** (np.median(st) / 12))), range_st=round(float(np.percentile(st, 90) - np.percentile(st, 10)), 1),
                   sd_st=round(float(st.std()), 2), final_st=round(float(st[-k:].mean() - np.median(st)), 1))
    sp = db[a:b + 1][speech[a:b + 1]]
    out['loud_range_db'] = round(float(np.percentile(sp, 95) - np.percentile(sp, 10)), 1)
    out['rms_db'] = round(float(20 * np.log10(np.sqrt(np.mean(x[a * 160:(b + 4) * 160] ** 2)) + 1e-9)), 1)
    return out
if __name__ == '__main__':
    for f in sys.argv[1:]: print(json.dumps(measure(f), ensure_ascii=False))
