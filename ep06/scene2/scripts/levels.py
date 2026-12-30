# per-shot levels of the mix, speech and FX (dBFS RMS / peak): a check that nothing drowns a line and that the blur is really quiet.   usage: levels.py mix.wav
import sys, wave, numpy as np
from times import *  # noqa
def rd(p): w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768, w.getframerate()
x, sr = rd(sys.argv[1]); db = lambda v: 20 * np.log10(max(1e-6, v))
for n, t0 in SHOTS:
    y = x[int(t0 * sr):int(shot_end(n) * sr)]; print(f'{n:9s} {t0:6.2f} rms {db(np.sqrt((y ** 2).mean())):6.1f} peak {db(np.abs(y).max()):6.1f}')
print('lines:'); print('  '.join(f"{k}:{db(np.sqrt((x[int(L[k] * sr):int(end(k) * sr)] ** 2).mean())):.1f}" for k in L))
