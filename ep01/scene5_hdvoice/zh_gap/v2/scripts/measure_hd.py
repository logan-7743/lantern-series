"""Measurements for the voice comparison (no listening involved).
usage: measure_hd.py label=dir_or_file[,file...] ...   each label is one "version": a set of takes that should be one person.
Per take: length, median pitch, p10-p90 pitch range (semitones), level of the speech (dBFS, RMS over speech frames).
Per version: spread of the median pitch across takes, and a timbre distance between takes.

Timbre distance (a rough stand-in for a speaker-similarity score; no speaker-embedding model is installed here):
  each take -> mean of 12 mel-cepstral coefficients (c1..c12, 26 mel bands, 80-7600 Hz) over its voiced frames; distance = Euclidean distance between
  two takes' means.  It moves with WHAT is said and HOW (a shout tilts the spectrum) as well as WHO says it, so it is only meaningful between sets of
  the same sentences: compare a version's spread with the spread of the current Azure voice on the same eight lines, and with the distance to other men."""
import sys, os, json, itertools
import numpy as np
sys.path.insert(0, '/Users/loganbishop/Documents/Personal/lantern-series/voice-lab-logan/tools')
from measure import load, pitch, SR
from scipy.fftpack import dct

def melfb(nfft, nb=26, lo=80, hi=7600):
    m = lambda f: 2595 * np.log10(1 + f / 700); im = lambda q: 700 * (10 ** (q / 2595) - 1)
    pts = im(np.linspace(m(lo), m(hi), nb + 2)); bins = np.floor((nfft + 1) * pts / SR).astype(int); fb = np.zeros((nb, nfft // 2 + 1))
    for i in range(nb):
        a, b, c = bins[i], bins[i + 1], bins[i + 2]
        fb[i, a:b] = (np.arange(a, b) - a) / max(b - a, 1); fb[i, b:c] = (c - np.arange(b, c)) / max(c - b, 1)
    return fb
N = int(0.04 * SR); H = int(0.01 * SR); FB = melfb(1024)
def take(f):
    x = load(f); f0, rms = pitch(x); db = 20 * np.log10(rms + 1e-9); sp = db > np.percentile(db, 95) - 28; v = (f0 > 0) & sp
    out = dict(file=os.path.basename(f), dur=round(len(x) / SR, 2), level=round(float(20 * np.log10(np.sqrt(np.mean(rms[sp] ** 2)) + 1e-9)), 1), voiced=int(v.sum()))
    if v.sum() >= 8:
        st = 12 * np.log2(f0[v]); med = np.median(st); st = st[np.abs(st - med) < 12]
        out.update(f0=int(round(2 ** (np.median(st) / 12))), lo=int(round(2 ** (np.percentile(st, 10) / 12))), hi=int(round(2 ** (np.percentile(st, 90) / 12))),
                   range_st=round(float(np.percentile(st, 90) - np.percentile(st, 10)), 1))
        pre = np.append(x[0], x[1:] - 0.97 * x[:-1]); idx = np.where(v)[0]
        fr = np.stack([pre[i * H:i * H + N] * np.hamming(N) for i in idx]); P = np.abs(np.fft.rfft(fr, 1024)) ** 2
        c = dct(np.log(P @ FB.T + 1e-10), type=2, axis=1, norm='ortho')[:, 1:13]; out['mfcc'] = c.mean(0)
    return out
def files(spec):
    out = []
    for p in spec.split(','):
        out += sorted(os.path.join(p, q) for q in os.listdir(p) if q.endswith(('.wav', '.mp3'))) if os.path.isdir(p) else [p]
    return out
def spread(ts):
    f = [t['f0'] for t in ts if 'f0' in t]; d = [float(np.linalg.norm(a['mfcc'] - b['mfcc'])) for a, b in itertools.combinations([t for t in ts if 'mfcc' in t], 2)]
    return dict(f0_min=min(f), f0_max=max(f), f0_spread_st=round(float(12 * np.log2(max(f) / min(f))), 1), timbre_mean=round(float(np.mean(d)), 2) if d else None, timbre_max=round(float(np.max(d)), 2) if d else None)
def cross(A, B, same_name=False):
    d = [float(np.linalg.norm(a['mfcc'] - b['mfcc'])) for a in A for b in B if 'mfcc' in a and 'mfcc' in b and (not same_name or a['file'] == b['file'])]
    return round(float(np.mean(d)), 2) if d else None
if __name__ == '__main__':
    V = {}
    for a in sys.argv[1:]:
        if '=' not in a: continue
        k, s = a.split('=', 1); V[k] = [take(f) for f in files(s)]
    for k, ts in V.items():
        print('==', k)
        for t in ts: print('  ', json.dumps({q: w for q, w in t.items() if q != 'mfcc'}))
        print('   SPREAD', json.dumps(spread(ts)))
    ks = list(V)
    for a, b in itertools.combinations(ks, 2): print(f'timbre {a} x {b}: all pairs {cross(V[a], V[b])}  same file name {cross(V[a], V[b], True)}')
    if '--json' in sys.argv: json.dump({k: [{q: (w.tolist() if q == 'mfcc' else w) for q, w in t.items()} for t in ts] for k, ts in V.items()}, open(sys.argv[sys.argv.index('--json') + 1], 'w'), indent=1)
