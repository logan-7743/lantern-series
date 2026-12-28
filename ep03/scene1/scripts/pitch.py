# pitch contour of a word in a dry voice file (autocorrelation, 10 ms hop).  usage: pitch.py id:word[:nth] ...
import sys, json, wave, numpy as np
A = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/scene1/audio/'
J = json.load(open(A + 'lines2.json'))
def f0(x, sr, lo=60, hi=420):
    out = []
    hop = int(0.01 * sr); win = int(0.04 * sr)
    for i in range(0, len(x) - win, hop):
        s = x[i:i + win] * np.hanning(win)
        if np.sqrt((s ** 2).mean()) < 0.01: out.append(0); continue
        ac = np.correlate(s, s, 'full')[win - 1:]; a, b = int(sr / hi), int(sr / lo)
        k = a + int(np.argmax(ac[a:b])); out.append(sr / k if ac[k] > 0.3 * ac[0] else 0)
    return out
for a in sys.argv[1:]:
    f = a.split(':'); lid, word = f[0], f[1]; nth = int(f[2]) if len(f) > 2 else 0
    w = wave.open(A + lid + '.wav'); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32) / 32768
    ws = [q for q in J[lid]['words'] if q[2].lstrip('“').startswith(word)][nth]
    t0, t1 = ws[0], ws[0] + ws[1] + 0.05
    c = f0(x[int(t0 * sr):int(t1 * sr) + int(0.04 * sr)], sr)
    print(lid, word, f'{t0:.2f}-{t1:.2f}', ' '.join(str(int(v)) for v in c))
