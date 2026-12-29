"""English-against-Chinese gap for one voice.  usage: gap_measure.py name=file:syllables[:en|zh] ...   (or import and call row()/gap())
Per take: median pitch, pitch range, speaking rate (syllables per second of actual speech, pauses left out), brightness (spectral centroid of the
voiced frames, Hz) and tilt (level of 2-5 kHz against 0-1 kHz in the voiced frames, dB; higher = brighter / more pressed).
gap(): timbre distance (see ../scripts/measure_hd.py) between the Chinese takes and the English takes, against the spread inside each group."""
import sys, os, itertools, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from measure_hd import take as _take, load, pitch, SR, N, H
def row(f, syl):
    t = _take(f); x = load(f); f0, rms = pitch(x); db = 20 * np.log10(rms + 1e-9); sp = db > np.percentile(db, 95) - 28; v = (f0 > 0) & sp
    t['speech_s'] = round(float(sp.sum() * 0.01), 2); t['rate'] = round(syl / max(sp.sum() * 0.01, 1e-3), 2)
    idx = np.where(v)[0]
    if len(idx):
        P = np.mean([np.abs(np.fft.rfft(x[i * H:i * H + N] * np.hanning(N), 1024)) ** 2 for i in idx], axis=0); fr = np.fft.rfftfreq(1024, 1 / SR)
        t['centroid'] = int(round(float((P * fr).sum() / P.sum())))
        t['tilt'] = round(float(10 * np.log10(P[(fr >= 2000) & (fr < 5000)].sum() / P[fr < 1000].sum())), 1)
    return t
def dist(A, B=None):
    if B is None: d = [np.linalg.norm(a['mfcc'] - b['mfcc']) for a, b in itertools.combinations(A, 2)]
    else: d = [np.linalg.norm(a['mfcc'] - b['mfcc']) for a in A for b in B]
    return round(float(np.mean(d)), 2) if d else None
def gap(EN, ZH):
    """seam = how far the Chinese takes sit from the English ones, and the same with each group reduced to its mean spectrum shape."""
    cen = float(np.linalg.norm(np.mean([t['mfcc'] for t in EN], 0) - np.mean([t['mfcc'] for t in ZH], 0)))
    return dict(en_within=dist(EN), zh_within=dist(ZH), en_x_zh=dist(EN, ZH), group_means=round(cen, 2))
if __name__ == '__main__':
    R = {}
    for a in sys.argv[1:]:
        k, s = a.split('=', 1); p = s.split(':'); R[k] = (row(p[0], float(p[1])), p[2] if len(p) > 2 else 'zh')
        t = R[k][0]; print(k, R[k][1], {q: t[q] for q in ('dur', 'speech_s', 'rate', 'f0', 'lo', 'hi', 'range_st', 'centroid', 'tilt') if q in t})
    EN = [t for t, l in R.values() if l == 'en' and 'mfcc' in t]; ZH = [t for t, l in R.values() if l == 'zh' and 'mfcc' in t]
    if EN and ZH: print('gap', gap(EN, ZH))
