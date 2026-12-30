#!/usr/bin/env python3
"""Is the background too loud?  check_background.py episode.mp4 episode.subs.json   (takes a few seconds)

Per scene, in dB: the voices, the sound between the lines, and the floor under the voices (the quietest moments inside
lines, which is where steady wind, rain or room noise shows).  Flags a scene when the gaps are typically less than 11 dB
under the voices, or the floor less than 18 dB under them, and names any stretch of 3 seconds or more without a line
that stays within 11 dB of the voices (long panting, wind or chase noise; music counts too).  A flag means listen, not that it is wrong."""
import json, subprocess, sys
import numpy as np

SR, W = 16000, 1600
x = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', sys.argv[1], '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True, check=True).stdout, np.float32)
d = json.load(open(sys.argv[2]))
k = len(x) // W
e = 10 * np.log10(np.mean(x[:k * W].reshape(k, W).astype(np.float64) ** 2, 1) + 1e-12)
t = (np.arange(k) + .5) * W / SR
speech, near = np.zeros(k, bool), np.zeros(k, bool)
for c in d['cues']:
    speech |= (t > c['start'] + .1) & (t < c['end'] - .1)
    near |= (t > c['start'] - .1) & (t < c['end'] + .1)
edge = [s['start'] for s in d['scenes']] + [len(x) / SR]
bad = 0
for n, (a, b) in enumerate(zip(edge, edge[1:]), 1):
    m = (t >= a) & (t < b)
    if not (m & speech).any() or not (m & ~near).any():
        continue
    v, g, f = np.percentile(e[m & speech], 75), np.median(e[m & ~near]), np.percentile(e[m & speech], 8)
    flag = ' '.join(w for w, hit in (('GAPS LOUD', v - g < 11), ('STEADY NOISE', v - f < 18)) if hit)
    sm = 10 * np.log10(np.convolve(10 ** (e / 10), np.ones(10) / 10, 'same'))          # one-second average
    loud, i = m & ~near & (sm > v - 11), 0
    while i < k:
        j = i
        while j < k and loud[j]:
            j += 1
        if j - i >= 30:
            flag += f' LOUD STRETCH {int(t[i] // 60)}:{t[i] % 60:04.1f}-{int(t[j - 1] // 60)}:{t[j - 1] % 60:04.1f}'
        i = max(j, i + 1)
    bad += bool(flag)
    print(f'scene {n} {int(a // 60)}:{a % 60:04.1f}  voices {v:.0f}  gaps {g:.0f}  floor {f:.0f}  {flag}')
sys.exit(1 if bad else 0)
