# loudness of the music-free stem and of the full mix round each hit, 0.1 s windows, against the voices.   usage: hitcheck.py
import wave, numpy as np
from times import *  # noqa
import times as T
def rd(p): w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).mean(1) / 32768.
a, m = rd(AU + 'scene4.sfx_dialogue.wav'), rd(AU + 'scene4.wav'); db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def peak(x, t0, t1): return max(db(x[int(t * 48000):int((t + .1) * 48000)]) for t in np.arange(t0, t1, .02))
print('voices  ', {k: round(peak(a, L[k], end(k)), 1) for k in L})
HIT = {'thud1': T.C1[2], 'thud2': T.C2[2], 'thud3': T.C3[2], 'grab': T.GRAB, 'fall': T.THUMP}
for n, x in (('effects+voices', a), ('full mix', m)): print(n, {k: round(peak(x, max(0, v - .02), v + .25), 1) for k, v in HIT.items()})
