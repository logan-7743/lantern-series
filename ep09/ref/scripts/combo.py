# The one shared combination sound of Episode 9: a tap, a soft swish, a heavy thud, one beat (0.43 s) apart. All synthesised, no samples.
#   venv/bin/python ep09/ref/scripts/combo.py            writes ep09/ref/sound/*.wav (48 kHz, mono) and prints their levels
# In a scene:  from combo import load, BEAT, level_to   ->   add(level_to(load('thud'), voice_ref_db - 3), t, 1)      (voice_ref_db = loudest 0.1 s of the voices in your mix, dBFS)
# Do not change the order, the spacing or the sounds: scene 7 only works if the ear has learned them in scene 2. Cutting the tail or changing the level is fine.
import os, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; BEAT = 60 / 140                                                     # 0.4286 s
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), 'sound') + os.sep
OFFSETS = {'tap': 0.0, 'swish': BEAT, 'thud': 2 * BEAT}                         # contact times inside combo.wav, after LEAD
LEAD = 0.10                                                                      # the swish starts before its beat; combo.wav has this much in front of the tap
def _t(d): return np.arange(int(d * SR)) / SR
def _bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def _lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def _glide(t, a, b, k): return np.sin(2 * np.pi * np.cumsum(b + (a - b) * np.exp(-t * k)) / SR)
def _fade(y, n=.012): k = int(n * SR); y[-k:] *= np.linspace(1, 0, k); return y
def tap():                                                                       # the jab: light leather on leather, dry, short
    t = _t(.16); r = np.random.default_rng(1)
    return _fade(.55 * _glide(t, 420, 210, 60) * np.exp(-t * 48) + .8 * _bp(r.standard_normal(t.size), 700, 2600) * np.exp(-t * 130) * .5)
def swish():                                                                     # the dip: cloth and air, low and soft. Peak on the beat, 0.14 s in
    t = _t(.34); r = np.random.default_rng(2); e = np.exp(-((t - .14) / .065) ** 2)
    return _fade(_bp(r.standard_normal(t.size), 260, 1100) * e * .30)
def thud():                                                                      # the overhand: sub weight, a body at 300 to 900 Hz so that a phone speaker has something to play, and a 4 ms leather edge that tells the ear "hard"
    t = _t(.55); r = np.random.default_rng(3)
    y = 1.0 * _glide(t, 118, 46, 26) * np.exp(-t * 8.5) + .55 * _glide(t, 240, 165, 40) * np.exp(-t * 24) + 4.2 * _bp(r.standard_normal(t.size), 280, 950) * np.exp(-t * 24) + 1.2 * _bp(r.standard_normal(t.size), 1100, 3200) * np.exp(-t * 200)
    return _fade(np.tanh(1.7 * y) / 1.7, .05)
def upper():                                                                     # 2.4 only: the uppercut into the sack. Shorter and higher than the thud
    t = _t(.35); r = np.random.default_rng(4)
    return _fade(np.tanh(1.5 * (.8 * _glide(t, 95, 150, 20) * np.exp(-t * 15) + 2.8 * _bp(r.standard_normal(t.size), 300, 1100) * np.exp(-t * 32) + .25 * _bp(r.standard_normal(t.size), 1100, 3000) * np.exp(-t * 220))) / 1.5, .03)
def stop():                                                                      # 7.16: the uppercut that stops under his chin. Air that rises and is cut off. No hit
    t = _t(.16); r = np.random.default_rng(5); n = r.standard_normal(t.size); m = np.clip(t / .15, 0, 1)
    return _fade((_bp(n, 260, 800) * (1 - m) + _bp(n, 700, 1700) * m) * m ** 1.6 * .34, .006)
SND = {'tap': tap, 'swish': swish, 'thud': thud, 'upper': upper, 'stop': stop}
DB = {'tap': -9.0, 'swish': -17.0, 'thud': 0.0, 'upper': -3.0, 'stop': -15.0}    # loudest 0.1 s, relative to the thud
REF = -18.0                                                                      # the thud's loudest 0.1 s in the files, dBFS
PEAK_AT = {'tap': 0.0, 'swish': .14, 'thud': 0.0, 'upper': 0.0, 'stop': .155}    # where the beat is inside each file
def db(x): return 20 * np.log10(max(1e-9, x))
def win(x, d=.1): k = int(d * SR); x = np.pad(np.asarray(x, np.float64), (0, k)); c = np.cumsum(np.r_[0, x ** 2]); return float(np.sqrt(((c[k:] - c[:-k]) / k).max()))
def level_to(x, target_db): return (np.asarray(x) * 10 ** ((target_db - db(win(x))) / 20)).astype(np.float32)
def load(name):
    with wave.open(OUT + ('combo' if name == 'combo' else 'combo_' + name) + '.wav') as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def _save(name, x):
    with wave.open(OUT + name + '.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    print(f'{name:12s} {len(x) / SR:.2f} s   loudest 0.1 s {db(win(x)):6.1f} dBFS   peak {db(np.abs(x).max()):6.1f}   under 250 Hz {100 * (np.abs(np.fft.rfft(x)) ** 2)[np.fft.rfftfreq(len(x), 1 / SR) < 250].sum() / (np.abs(np.fft.rfft(x)) ** 2).sum():3.0f}%')
def mix(last='thud'):
    y = np.zeros(int((LEAD + 2 * BEAT + .7) * SR), np.float32)
    for n, k in (('tap', 0), ('swish', 1), (last, 2)): x = level_to(SND[n](), REF + DB[n]); i = int((LEAD + k * BEAT - PEAK_AT[n]) * SR); y[i:i + len(x)] += x
    return y
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n in SND: _save('combo_' + n, level_to(SND[n](), REF + DB[n]))
    _save('combo', mix()); _save('combo_132', mix('stop'))
