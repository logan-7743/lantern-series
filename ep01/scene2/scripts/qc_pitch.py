# Pitch contour of a window of a voice file (numpy autocorrelation, no praat needed).  Used for tone-dependent jokes (v4: 请吻 vs 请问).
# usage: qc_pitch.py file t0 t1 [lo hi]   -> f0 every 10 ms + a summary (start / min / end in Hz and semitones re the start)
import sys, subprocess, math
import numpy as np
def load(p, sr=16000):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy(), sr
def f0_track(x, sr, t0, t1, lo=60, hi=350, hop=0.01, win=0.04):
    out = []; n = int(win * sr); gmax = np.abs(x).max() + 1e-9
    for t in np.arange(t0, t1, hop):
        k = int(t * sr); s = x[max(0, k - n // 2):k + n // 2]
        if len(s) < n: out.append((t, 0, 0)); continue
        s = s - s.mean(); e = float(np.sqrt((s ** 2).mean()))
        if e < 0.03 * gmax: out.append((t, 0, e)); continue
        w = s * np.hanning(len(s)); ac = np.correlate(w, w, 'full')[len(w) - 1:]; ac /= ac[0] + 1e-12
        a, b = int(sr / hi), int(sr / lo); j = a + int(np.argmax(ac[a:b]))
        if ac[j] < 0.45: out.append((t, 0, e)); continue
        # prefer the shortest lag that is nearly as good (avoid octave-down errors)
        for d in (2, 3):
            jj = int(round(j / d))
            if jj >= a and ac[jj] > 0.9 * ac[j]: j = jj; break
        if 1 <= j < len(ac) - 1:
            y0, y1, y2 = ac[j - 1], ac[j], ac[j + 1]; den = y0 - 2 * y1 + y2
            j = j + (0.5 * (y0 - y2) / den if abs(den) > 1e-9 else 0)
        out.append((t, sr / j, e))
    return out
if __name__ == '__main__':
    f, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); lo, hi = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (60, 350)
    x, sr = load(f); tr = f0_track(x, sr, t0, t1, lo, hi)
    print(' '.join(f'{int(round(p))}' if p else '.' for _, p, _ in tr))
    v = [(t, p) for t, p, _ in tr if p]
    if len(v) > 4:
        ps = np.array([p for _, p in v]); ps = np.convolve(np.pad(ps, 1, 'edge'), np.ones(3) / 3, 'valid'); i = int(ps.argmin()); st = lambda a, b: 12 * math.log2(a / b)
        print(f'voiced {v[0][0]:.2f}-{v[-1][0]:.2f}s  start {ps[0]:.0f} Hz  min {ps.min():.0f} Hz at {v[i][0]:.2f}s ({(v[i][0]-v[0][0])/(v[-1][0]-v[0][0]+1e-9)*100:.0f}% in)  end {ps[-1]:.0f} Hz  '
              f'| start->min {st(ps.min(), ps[0]):+.1f} st, min->end {st(ps[-1], ps.min()):+.1f} st, max {ps.max():.0f} Hz')
