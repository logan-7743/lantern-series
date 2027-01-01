# loudness of the music-free stem and of the full mix round each hit, 0.1 s windows, against the voices.   usage: hitcheck.py
import wave, numpy as np
from times import *  # noqa
import times as T
def rd(p): w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).mean(1) / 32768.
a, m = rd(AU + 'scene6.sfx_dialogue.wav'), rd(AU + 'scene6.wav'); db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def peak(x, t0, t1): return max(db(x[int(t * 48000):int((t + .1) * 48000)]) for t in np.arange(t0, t1, .02))
print('voices  ', {k: round(peak(a, L[k], end(k)), 1) for k in L})
print('hits    ', {k: round(peak(a, max(0, getattr(T, k) - .02), getattr(T, k) + .25), 1) for k in ('COAT', 'JAB', 'HOOKB', 'KICK', 'A2', 'CTR', 'HOOKR', 'RED', 'LOAD')})
print('mix hits', {k: round(peak(m, max(0, getattr(T, k) - .02), getattr(T, k) + .25), 1) for k in ('COAT', 'JAB', 'HOOKB', 'KICK', 'A2', 'CTR', 'HOOKR', 'RED', 'LOAD')})
b = a[int((T.HOOKR) * 48000):int((T.HOOKR + .3) * 48000)]; f = np.abs(np.fft.rfft(b)) ** 2; q = np.fft.rfftfreq(len(b), 1 / 48000); print('rib hook: share of energy under 200 Hz', round(f[q < 200].sum() / f.sum(), 3))
