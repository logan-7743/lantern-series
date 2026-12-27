#!/usr/bin/env python
"""Acoustic measurements for a voice line. usage: measure.py file [file...] -> JSON lines
pitch range (semitones, p10..p90), pitch sd, final-rise (st: mean of last 20% of voiced frames minus median),
speech rate (voiced+unvoiced speech time), pauses >=150ms, loudness range."""
import sys, json, subprocess, tempfile, os, math
import numpy as np, parselmouth
def load(f):
    if f.endswith('.wav'): return parselmouth.Sound(f)
    t = tempfile.mktemp(suffix='.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','24000',t],check=True)
    s = parselmouth.Sound(t); os.remove(t); return s
def measure(f, lo=60, hi=500):
    s = load(f); dur = s.get_total_duration()
    p = s.to_pitch_ac(time_step=0.01, pitch_floor=lo, pitch_ceiling=hi)
    f0 = p.selected_array['frequency']; t = p.xs(); v = f0 > 0
    it = s.to_intensity(minimum_pitch=100, time_step=0.01); db = it.values[0]; ti = it.xs()
    peak = np.percentile(db, 95); speech = db > peak - 25
    # pauses: runs of non-speech >=150ms that are not leading/trailing
    pauses = []; i = 0; n = len(speech)
    idx = np.where(speech)[0]
    if len(idx) == 0: return dict(file=f, dur=round(dur,2), err='silent')
    a, b = idx[0], idx[-1]; i = a
    while i <= b:
        if not speech[i]:
            j = i
            while j <= b and not speech[j]: j += 1
            if (j - i) * 0.01 >= 0.15: pauses.append(round((j - i) * 0.01, 2))
            i = j
        else: i += 1
    span = (b - a) * 0.01; talk = span - sum(pauses)
    out = dict(file=os.path.basename(f), dur=round(dur,2), talk=round(talk,2), pauses=pauses)
    if v.sum() > 5:
        st = 12 * np.log2(f0[v]); med = np.median(st)
        k = max(3, int(v.sum() * 0.2))
        out.update(f0_med=round(float(2 ** (med / 12)), 0), range_st=round(float(np.percentile(st,90) - np.percentile(st,10)), 1),
                   sd_st=round(float(st.std()), 2), final_st=round(float(st[-k:].mean() - med), 1),
                   endslope_st=round(float(st[-k:][-max(2,k//3):].mean() - st[-k:][:max(2,k//3)].mean()), 1))
    sp = db[a:b+1][speech[a:b+1]]
    out['loud_range_db'] = round(float(np.percentile(sp,95) - np.percentile(sp,10)), 1)
    out['rms_db'] = round(float(10*np.log10(np.mean(s.values**2)+1e-12)), 1)
    return out
def f0_window(f, t0, t1):
    s = load(f); p = s.to_pitch_ac(time_step=0.005, pitch_floor=60, pitch_ceiling=500)
    f0 = p.selected_array['frequency']; t = p.xs(); m = (t >= t0) & (t <= t1) & (f0 > 0)
    return [round(float(x)) for x in f0[m]]
if __name__ == '__main__':
    # measure.py [--f] files...   (--f = female range 100-500 Hz; default male 60-350 Hz)
    fem = '--f' in sys.argv
    for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
        print(json.dumps(measure(f, 100 if fem else 60, 500 if fem else 350), ensure_ascii=False))
