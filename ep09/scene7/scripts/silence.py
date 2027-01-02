# lists every stretch of digital zero of 0.15 s or more.   usage: silence.py file
import sys, os, subprocess; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, times as T
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 's16le', '-ac', '2', '-ar', '48000', '-'], capture_output=True).stdout, np.int16).reshape(-1, 2)
e = np.abs(x[:len(x) // 480 * 480].astype(int)).max(1).reshape(-1, 480).max(1); z = e == 0; i = 0
while i < len(z):
    j = i
    while j < len(z) and z[j]: j += 1
    if j - i >= 15: print(f'zero {i/100:6.2f}-{j/100:6.2f} ({(j-i)/100:.2f} s)', ' '.join(k for n, (k, t) in enumerate(T.SHOTS) if t < j / 100 and (T.SHOTS[n + 1][1] if n + 1 < len(T.SHOTS) else T.T_END) > i / 100))
    i = max(j, i + 1)
print('length', len(x) / 48000, 'T_END', T.T_END)
