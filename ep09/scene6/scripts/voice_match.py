# Which English voice sits closest to 丝雨's Chinese voice?   usage: voice_match.py REFDIR:id,id,... NAME=DIR:id,id ...     (files are mp3 or wav)
# Measures voiced frames only: median pitch and its spread, spectral centroid, mean cepstrum (c1 to c13 = timbre, loudness left out).  The cepstral distance is in units of the spread between the
# reference lines themselves, so 1.0 = as far apart as two halves of the same Chinese voice.
import sys, subprocess, os
import numpy as np
from scipy.fft import dct
SR = 16000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
n = 640; h = 160; nf = 1024; fr = np.fft.rfftfreq(nf, 1 / SR)
mel = lambda f: 2595 * np.log10(1 + f / 700); imel = lambda m: 700 * (10 ** (m / 2595) - 1)
e_ = imel(np.linspace(mel(80), mel(7600), 42)); FB = np.array([np.clip(np.minimum((fr - a) / (b - a), (c - fr) / (c - b)), 0, None) for a, b, c in zip(e_, e_[1:], e_[2:])])
def feats(x):
    f0, C, cen = [], [], []; pk = np.sqrt(np.mean(x ** 2))
    for i in range(0, len(x) - n, h):
        s = x[i:i + n] * np.hanning(n)
        if np.sqrt(np.mean(s ** 2)) < pk * .15: continue
        ac = np.correlate(s, s, 'full')[n - 1:]; ac /= ac[0]; a, b = SR // 450, SR // 110; k = a + int(np.argmax(ac[a:b]))
        if ac[k] < .5: continue
        P = np.abs(np.fft.rfft(s, nf)) ** 2; f0.append(SR / k); cen.append((P * fr).sum() / P.sum()); C.append(dct(np.log(FB @ P + 1e-9), norm='ortho')[1:14])
    return np.array(f0), np.array(C), np.array(cen)
def files(a): d, i = a.rsplit(':', 1); return [next(p for p in (f'{d}/{k}.wav', f'{d}/{k}.mp3') if os.path.exists(p)) for k in i.split(',')]
R = [feats(load(p)) for a in sys.argv[1].split('+') for p in files(a)]; M = np.vstack([r[1] for r in R]); mu = M.mean(0); sd = M.std(0); rf = np.concatenate([r[0] for r in R]); rc = np.concatenate([r[2] for r in R])
dist = lambda C: float(np.sqrt(np.mean(((C.mean(0) - mu) / sd) ** 2)))
base = np.mean([float(np.sqrt(np.mean(((r[1].mean(0) - np.vstack([q[1] for q in R if q is not r]).mean(0)) / sd) ** 2))) for r in R])
print(f'Chinese reference, {len(R)} lines: pitch {np.median(rf):.0f} Hz (10-90% {np.percentile(rf,10):.0f}-{np.percentile(rf,90):.0f}), centroid {np.median(rc):.0f} Hz, line-to-line timbre distance {base:.2f} = 1.0')
for a in sys.argv[2:]:
    nm, s = a.split('='); F = [feats(load(p)) for p in files(s)]; f = np.concatenate([q[0] for q in F]); C = np.vstack([q[1] for q in F]); c = np.concatenate([q[2] for q in F])
    print(f'{nm:10s} pitch {np.median(f):.0f} Hz ({12*np.log2(np.median(f)/np.median(rf)):+.1f} semitones; {np.percentile(f,10):.0f}-{np.percentile(f,90):.0f})  centroid {np.median(c):.0f}  timbre distance x{dist(C)/base:.2f}')
