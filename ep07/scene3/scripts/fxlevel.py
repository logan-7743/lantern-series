# QC: loudest 50 ms windows outside speech against the voices (max per line), on the music-free stem; and the noise content (>3 kHz) of the quiet parts.   usage: fxlevel.py
import sys, wave, numpy as np
from times import *
w = wave.open(AU + 'scene3.sfx_dialogue.wav'); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).mean(1) / 32768; n = int(.05 * sr); h = n // 2
r = np.array([20 * np.log10(np.sqrt((x[i:i + n] ** 2).mean()) + 1e-9) for i in range(0, len(x) - n, h)]); t = np.arange(len(r)) * h / sr
sp = np.zeros(len(r), bool)
for l in L: sp |= (t > L[l] - .1) & (t < end(l) + .05)
vm = [r[(t > L[l]) & (t < end(l))].max() for l in L]; print('loudest window per line: min %.1f  median %.1f' % (min(vm), np.median(vm)))
o = np.where(~sp)[0]; o = o[np.argsort(-r[o])]; seen = []
for i in o:
    if all(abs(t[i] - s) > .4 for s in seen): seen.append(t[i]); print('  %6.2f %-7s %.1f' % (t[i], shot_at(t[i])[0], r[i]))
    if len(seen) >= 14: break
