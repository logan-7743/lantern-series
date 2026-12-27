# Ep01 scene 5 (THE FIGHT) sound design: TTS dialogue + procedurally synthesised ambience / foley / anime SFX / stings (numpy + scipy only, no samples).
# Helper palette copied from ep-alpaca/anime-ep/scripts/audio.py.  usage: audio.py OUT.wav
import sys, os, subprocess, wave, math, json
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa


SR = 48000
N = int(T_END * SR) + SR
rng = np.random.default_rng(11)
tt = np.arange(N) / SR
FL = np.zeros(N, np.float32); FR = np.zeros(N, np.float32)       # FX stem (stereo)
voice = np.zeros(N, np.float32)                                  # dialogue stem (mono, centre)

def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def add(x, t0, g=1.0, pan=0.0):
    k = int(t0 * SR)
    if k < 0: x = x[-k:]; k = 0
    n = min(len(x), N - k)
    if n <= 0: return
    FL[k:k + n] += x[:n] * g * math.sqrt(0.5 * (1 - pan)) * 1.414
    FR[k:k + n] += x[:n] * g * math.sqrt(0.5 * (1 + pan)) * 1.414
def vadd(x, t0, g=1.0):
    k = int(t0 * SR); n = min(len(x), N - k); voice[k:k + n] += x[:n] * g
def onepole(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x).astype(np.float32)
def hp(x, fc): return (x - onepole(x, fc)).astype(np.float32)
def bp(x, lo, hi): return hp(onepole(x, hi), lo)
def env(n, a, d):
    t = np.arange(n) / SR
    return (np.minimum(t / max(a, 1e-4), 1) * np.exp(-np.maximum(t - a, 0) / d)).astype(np.float32)
def noise(n): return rng.normal(0, 1, n).astype(np.float32)
def ramp_(a, b, x): return np.clip((x - a) / (b - a), 0, 1)
def tq(d): n = int(d * SR); return n, np.arange(n) / SR
# ---------------------------------------------------------------- SFX palette (from the test + v2)
def whoosh(t0, d=0.35, g=0.12, lo=500, hi=6000, pan=0.0, up=True):
    n, t = tq(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** (2 if up else 1)
    add(bp(noise(n), lo, hi) * e * g, t0, 1, pan)
def chime(t0, g=0.05, notes=(1568.0, 1975.5, 2349.3, 2637.0, 3136.0), step=0.055, pan=0.0):
    for i, f in enumerate(notes):
        n, t = tq(1.6)
        y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * (3.5 + 1.5 * r)) for r, a in ((1, 1), (2.76, .3), (5.4, .12)))
        add((y * np.minimum(t / 0.002, 1)).astype(np.float32) * g, t0 + i * step, 1, pan + (i - 2) * 0.15)
def twinkle(t0, g=0.03, n_=6):
    for i in range(n_): chime(t0 + i * 0.13 + rng.uniform(0, .04), g * rng.uniform(.5, 1), notes=(rng.choice([2637.0, 3136.0, 3520.0, 3951.0]),), pan=rng.uniform(-.6, .6))
def blip(t0, f0=900, f1=1500, d=0.09, g=0.08, pan=0.0):
    n, t = tq(d); f = f0 + (f1 - f0) * t / d
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, d / 3)).astype(np.float32) * g, t0, 1, pan)
def boom(t0, g=0.6, f0=62):
    n, t = tq(1.4)
    y = np.sin(2 * np.pi * (f0 * t - 14 * t * t)) * np.exp(-t * 3.2) * 0.9 + onepole(noise(n), 900) * np.exp(-t * 9) * 0.5
    y += hp(noise(n) * (rng.uniform(0, 1, n) < 0.03), 2500) * np.exp(-t * 14) * 0.6
    add(np.tanh(y * 1.6).astype(np.float32) * g, t0, 1, 0)
def hit(t0, g=0.35, f0=110):
    n, t = tq(0.9)
    tone = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in (1, 2, 3, 4)) * np.exp(-t * 4.5)
    y = tone * 0.7 + bp(noise(n), 800, 5000) * np.exp(-t * 30) * 0.5
    add(np.tanh(y * 1.4).astype(np.float32) * g, t0, 1, 0)
def gloom(t0, g=0.32):
    n, t = tq(3.0); y = np.zeros(n, np.float32)
    for f in (55.0, 65.4, 82.4, 110.0):
        y += (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.004 * t + 1) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 0.9)
    add(onepole(y.astype(np.float32), 700) * np.minimum(t / 0.01, 1) * g / 4, t0, 1, 0)
def pop(t0, g=0.12, pan=0.2):
    n, t = tq(0.12)
    add((np.sin(2 * np.pi * (700 * t - 1500 * t * t)) * np.exp(-t * 40) + hp(noise(n), 3000) * np.exp(-t * 80) * 0.4).astype(np.float32) * g, t0, 1, pan)
def sniff(t0, g=1.0, dur=0.14, pan=0.0):
    n = int(dur * SR); e = (np.linspace(0, 1, n) ** 2) * np.exp(-np.maximum(np.linspace(-1, 1, n), 0) * 4)
    add(bp(noise(n), 1500, 6000) * e * 0.12 * g, t0, 1, pan)
def boing(t0, g=0.07, pan=0.0, f0=260):
    n, t = tq(0.4); f = f0 + 300 * np.exp(-t * 9) * (1 + 0.3 * np.sin(2 * np.pi * 16 * t))
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)).astype(np.float32) * g, t0, 1, pan)
def plip(t0, f0=1800, g=0.06, pan=0.3):
    n, t = tq(0.09); add((np.sin(2 * np.pi * (f0 * t + 2500 * t * t)) * np.exp(-t * 55)).astype(np.float32) * g, t0, 1, pan)
def mallet(f, g=0.05):
    n, t = tq(1.2)
    return ((np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 9)) * np.exp(-t * 3.2) * np.minimum(t / 0.004, 1)).astype(np.float32) * g
def pluck(f, dur=0.9, g=0.2):
    n = int(dur * SR); p = int(SR / f)
    buf = rng.uniform(-1, 1, p).astype(np.float32); out = np.zeros(n, np.float32)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return onepole(out, 3000) * g
def bell(t0, f, g=0.05, pan=0.0, dcy=2.5):
    n, t = tq(2.5)
    y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dcy * r ** 0.5) for r, a in ((1, 1), (2.76, 0.4), (5.4, 0.2), (8.9, 0.1)))
    add(y.astype(np.float32) * g, t0, 1, pan)
def clink(t0, g=0.035, pan=None):
    n, t = tq(0.5); f = rng.uniform(2300, 3300)
    y = sum(a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t * dcy) for r, a, dcy in ((1, 1, 18), (2.71, .5, 26), (5.1, .25, 40)))
    add(y.astype(np.float32) * g, t0, 1, rng.uniform(-0.6, 0.6) if pan is None else pan)
def crunch(t0, g=1.0, pan=-0.2):
    n, t = tq(0.09); add(hp(noise(n) * (rng.uniform(0, 1, n) < 0.25), 1500) * np.exp(-t * 40) * 0.06 * g, t0, 1, pan)
def munch(t0, t1, g=1.0, rate=2.6, pan=-0.2):
    for c in np.arange(t0, t1, 1 / rate): crunch(c, g, pan); crunch(c + 0.11, g * 0.6, pan)
def buzz(t0, g=0.05, d=0.28):     # "wrong answer" buzzer-ish (square-ish low tone)
    n, t = tq(d); y = np.tanh(np.sin(2 * np.pi * 150 * t) * 4) * env(n, 0.005, d * 0.6)
    add(onepole(y.astype(np.float32), 2500) * g, t0, 1, 0)
def puff(t0, g=0.08, pan=0.0):    # steam puff "pshh"
    n, t = tq(0.35); add(bp(noise(n), 2000, 9000) * env(n, 0.01, 0.1) * g, t0, 1, pan)
def tok(t0, g=0.12, f0=420, pan=0.0):     # cup set down on wood
    n, t = tq(0.18)
    y = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 45) * 0.6 + bp(noise(n), 800, 4000) * np.exp(-t * 90) * 0.5
    add(y.astype(np.float32) * g, t0, 1, pan)
def motif(t0, notes, step=0.17, g=0.035, pan=0.0):
    for i, f in enumerate(notes): add(mallet(f, g), t0 + i * step, 1, pan + 0.15 * (i - len(notes) / 2))

# ================================================================ scene 3 cue sheet
def seg(x, a, b, f=0.015):
    y = x[int(a * SR):int(b * SR)].copy(); k = int(f * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); return y
def seedcrack(t0, g=1.0, pan=-0.2):   # sunflower seed: sharp crack + tiny shell rattle
    n, t = tq(0.06); add((hp(noise(n), 2500) * np.exp(-t * 120) * 0.6 + np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 90) * 0.3).astype(np.float32) * 0.12 * g, t0, 1, pan)
    n, t = tq(0.05); add(hp(noise(n), 4000) * np.exp(-t * 80) * 0.03 * g, t0 + 0.05, 1, pan)
def thud(t0, g=1.0, pan=0.0):         # heavy bag
    n, t = tq(0.5)
    y = np.sin(2 * np.pi * (70 * t - 30 * t * t)) * np.exp(-t * 9) * 0.8 + onepole(noise(n), 500) * np.exp(-t * 25) * 0.5
    add(np.tanh(y * 1.5).astype(np.float32) * 0.22 * g, t0, 1, pan)
    n, t = tq(0.3); add((np.sin(2 * np.pi * 900 * t) * np.exp(-t * 18) * 0.02 + hp(noise(n), 3000) * np.exp(-t * 30) * 0.01).astype(np.float32) * g, t0 + 0.12, 1, pan + 0.2)   # chain jingle
def click(t0, g=0.08, pan=0.0):
    n, t = tq(0.04); add((hp(noise(n), 2000) * np.exp(-t * 200) * 0.5 + np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 150) * 0.4).astype(np.float32) * g, t0, 1, pan)
def cricket(t0, d=1.0, g=0.012):
    n, t = tq(d); y = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0.2) * (np.sin(2 * np.pi * 2.2 * t) > -0.2)
    add(y.astype(np.float32) * g, t0, 1, 0.4)
def gasp_room(t0, g=0.05):            # room gasp: a few breathy inhales layered
    for k in range(5):
        n, t = tq(0.45); f0 = rng.uniform(800, 1600)
        add(bp(noise(n), f0, f0 * 3) * np.sin(np.pi * t / 0.45) ** 2 * g * rng.uniform(0.6, 1.0), t0 + rng.uniform(0, 0.08), 1, rng.uniform(-0.6, 0.6))
def brass(t0, notes=(146.8, 185.0, 220.0, 293.7), d=1.4, g=0.05):   # low brass sting: detuned saws through a lowpass
    n, t = tq(d); y = np.zeros(n, np.float32)
    for f in notes:
        for det in (0.997, 1.003):
            y += (2 * ((f * det * t) % 1.0) - 1).astype(np.float32)
    e = np.minimum(t / 0.04, 1) * np.exp(-np.maximum(t - 0.5, 0) * 2.5)
    add(onepole(onepole(y, 1400), 1800) * e * g / len(notes), t0, 1, 0)
def crowd(n, lvl):   # a packed gym: many band-limited murmurs
    y = bp(noise(n), 250, 1800) * 0.5 + bp(noise(n), 600, 3000) * 0.25
    mod = onepole(np.abs(noise(n)), 3) * 3
    return (y * (0.6 + 0.4 * mod) * lvl).astype(np.float32)
def cheer(t0, d=1.4, g=0.08):
    n, t = tq(d); e = np.minimum(t / 0.15, 1) * np.exp(-np.maximum(t - 0.4, 0) * 2.2)
    add(bp(noise(n), 500, 4000) * e * g, t0, 1, 0)
def shutter(t0, g=0.1):
    click(t0, g, 0.1); n, t = tq(0.12); add(hp(noise(n), 2000) * np.exp(-t * 40) * 0.04, t0 + 0.06, 1, 0.1)
def gym_bell(t0, g=0.06):
    for k in range(2): bell(t0 + k * 0.32, 1318.5, g, 0, 2.0); bell(t0 + k * 0.32, 1760.0, g * 0.5, 0, 2.5)
# ---- scene 5 extra SFX
MUS = np.zeros((N, 2), np.float32)       # musical stings (waltz, brass) kept on their own stem so the episode music pass can drop them
def madd(x, t0, g=1.0):
    k = int(t0 * SR); n = min(len(x), N - k)
    if n > 0: MUS[k:k + n] += (x[:n] * g)[:, None]
def boxing_bell(t0, g=0.09, n_=2):
    for k in range(n_):
        for f, gg in ((1046.5, 1.0), (2793.0, 0.45), (3729.0, 0.25)): bell(t0 + k * 0.28, f, g * gg, 0, 1.6)
def punch(t0, g=1.0, pan=0.0, heavy=False):          # glove on skin: low thump + slap crack
    n, t = tq(0.35)
    y = np.sin(2 * np.pi * (95 * t - 40 * t * t)) * np.exp(-t * (14 if heavy else 22)) * 0.9 + bp(noise(n), 900, 5000) * np.exp(-t * 60) * 0.7
    add(np.tanh(y * 2).astype(np.float32) * (0.3 if heavy else 0.22) * g, t0, 1, pan)
def kick_thwack(t0, g=1.0, pan=0.0):                  # shin on calf: dull thud + sharp crack
    n, t = tq(0.4)
    y = np.sin(2 * np.pi * (75 * t)) * np.exp(-t * 16) + bp(noise(n), 1500, 7000) * np.exp(-t * 80) * 1.2 + bp(noise(n), 200, 900) * np.exp(-t * 30) * 0.6
    add(np.tanh(y * 2.2).astype(np.float32) * 0.3 * g, t0, 1, pan)
def tap(t0, g=0.12, pan=-0.1):                        # palm slapping a thigh
    n, t = tq(0.08); add((bp(noise(n), 800, 4000) * np.exp(-t * 90) + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 60) * 0.5).astype(np.float32) * g, t0, 1, pan)
def glitch_noise(t0, d=1.2, g=0.05):
    n, t = tq(d); sq = np.sign(np.sin(2 * np.pi * (300 + 900 * (np.floor(t * 18) % 5)) * t)) * (rng.random(int(d * 18) + 1)[(t * 18).astype(int)] > 0.45)
    add((sq * 0.5 + hp(noise(n), 3000) * 0.3).astype(np.float32) * np.minimum(t / 0.02, 1) * g, t0, 1, 0.2)
def slowmo_wind(t0, d=1.4, g=0.08):
    n, t = tq(d); y = onepole(noise(n), 300) * (0.5 + 0.5 * np.sin(np.pi * t / d)) + bp(noise(n), 80, 400) * 0.5
    add(y.astype(np.float32) * g, t0, 1, 0)
def popcorn_sfx(t0, d=0.9, g=0.05):
    for k in range(int(d * 26)):
        tt0 = t0 + rng.uniform(0, d); n, t = tq(0.03); add(bp(noise(n), 1500, 6000) * np.exp(-t * 200) * g * rng.uniform(0.4, 1), tt0, 1, rng.uniform(-0.5, 0.5))
def scan_hum(t0, d, g=0.025):
    n, t = tq(d); y = np.sin(2 * np.pi * 220 * t) * 0.5 + np.sin(2 * np.pi * 330 * t + np.sin(2 * np.pi * 6 * t)) * 0.4
    add((y * np.minimum(t / 0.08, 1) * np.minimum((d - t) / 0.1, 1)).astype(np.float32) * g, t0, 1, 0.2)
def gasp(t0, n_=3, g=0.06):
    for k in range(n_):
        n, t = tq(0.4); add(bp(noise(n), 500, 2500) * np.sin(np.pi * t / 0.4) ** 1.5 * g, t0 + k * 0.5, 1, -0.3)
def waltz(t0, d=2.4, g=0.05):                         # tiny music-box waltz sting (oom-pah-pah)
    bars = [(392.0, (587.3, 784.0)), (293.7, (523.3, 698.5)), (392.0, (587.3, 784.0)), (293.7, (493.9, 659.3))]
    beat = d / 12
    for i in range(12):
        root, ch = bars[(i // 3) % 4]; tb = t0 + i * beat
        n, t = tq(0.4)
        if i % 3 == 0: y = np.sin(2 * np.pi * root / 2 * t) * np.exp(-t * 6)
        else: y = sum(np.sin(2 * np.pi * f * t) for f in ch) * 0.4 * np.exp(-t * 9)
        madd((y * g).astype(np.float32), tb)
    for i, f in enumerate((784.0, 880.0, 987.8, 1174.7, 987.8, 880.0)):
        n, t = tq(0.5); madd((np.sin(2 * np.pi * f * t) * np.exp(-t * 5) * g * 0.8).astype(np.float32), t0 + i * beat * 2)
def mbrass(t0, notes, d=1.4, g=0.05):
    n, t = tq(d); y = np.zeros(n, np.float32)
    for f in notes:
        for det in (0.997, 1.003): y += (2 * ((f * det * t) % 1.0) - 1).astype(np.float32)
    e = np.minimum(t / 0.04, 1) * np.exp(-np.maximum(t - 0.5, 0) * 2.5)
    madd(onepole(onepole(y, 1400), 1800) * e * g / len(notes), t0)
# ---- dialogue (tightened TTS from prep_audio.py)
for lid in L:
    x = load(AU + lid + '.wav')
    if lid == '071':                                   # 不重要— : cut off mid-word by the jab
        k = int((wt('071', '重要') + 0.3) * SR); f = int(0.012 * SR); x = x[:k].copy(); x[-f:] *= np.linspace(1, 0, f)
    if lid == '063':                                   # inner voice: softer, darker, with a short echo (thought)
        x = onepole(x, 3200) * 0.9; e = np.zeros_like(x); k = int(0.11 * SR); e[k:] = x[:-k] * 0.28; x = x + e
    vadd(x, L[lid], 1.0)
rv = np.zeros_like(voice)
for d, g in ((0.05, 0.07), (0.1, 0.04)):              # the gym: light early reflections
    k = int(d * SR); r = np.zeros_like(voice); r[k:] = voice[:-k] * g; rv += r
voice = voice + onepole(rv, 3500)
# ---- ambience: the packed gym, louder on the big moments
lvl = 0.05 + 0.035 * ramp_(HK, HK + 0.2, tt) * (1 - ramp_(HK + 2.0, HK + 3.0, tt)) + 0.05 * ramp_(SL, SL + 0.3, tt) * (1 - ramp_(SL + 2, SL + 3.5, tt)) \
      + 0.05 * ramp_(FZ, FZ + 0.3, tt)
add((crowd(N, 1.0) * lvl).astype(np.float32) * np.clip(tt / 0.3, 0, 1), 0, 1, 0)
# ---- the bell + kicks
boxing_bell(0.15, 0.09, 2); cheer(0.3, 1.4, 0.07)
whoosh(shot_start('kch') + 0.2, 0.3, 0.08, 300, 3000, 0.3)
for k0, big in ((K1, 1.0), (K2, 0.8), (K3, 0.85)):
    kick_thwack(k0, big); whoosh(k0 - 0.18, 0.2, 0.06, 400, 4000, 0.3)
hit(shot_start('xray') + 0.05, 0.12, 80); boing(shot_start('kbuck') + 0.1, 0.03, -0.2, 180)
pluck(196.0, 0.6, 0.03)
# ---- Lantern + Philly shell + check hook
blip(shot_start('siyu1') + 0.1, 700, 1400, 0.1, 0.05); scan_hum(shot_start('scan'), shot_end('scan') - shot_start('scan'))
blip(shot_start('scan') + 0.2, 1200, 1800, 0.08, 0.05)
whoosh(shot_start('shell'), 0.25, 0.08, 500, 5000); mbrass(shot_start('shell') + 0.2, (220.0, 277.2, 329.6), 0.9, 0.045); pop(shot_start('shell') + 0.25, 0.06)
whoosh(R0 - 0.05, 0.3, 0.11, 400, 6000, 0.3); n, t = tq(0.2); add(bp(noise(n), 400, 2000) * np.exp(-t * 20) * 0.06, R0 + 0.1, 1, -0.2)   # glancing off the shoulder
whoosh(shot_start('pivot'), 0.22, 0.09, 500, 6000, -0.2); punch(HK, 1.2, 0.2, heavy=True); boom(HK, 0.18, 60); cheer(HK + 0.1, 1.8, 0.1)
popcorn_sfx(shot_start('leiyes'), 0.9, 0.05)
punch(JB, 1.0, 0.1); hit(JB, 0.1, 140); boing(JB + 0.25, 0.04, 0, 400); gasp_room(JB + 0.1, 0.03)
# ---- the slow dance
blip(shot_start('scan2') + 0.05, 900, 1500, 0.08, 0.05); scan_hum(shot_start('scan2'), shot_end('scan2') - shot_start('scan2'))
waltz(DN + 0.1, 2.2, 0.05); waltz(shot_start('danceb'), 0.75 * 12 / 12 * 1.0, 0.035)
pop(L['073'] + wt('073', '退') + 0.25, 0.05, 0.3)
n, t = tq(0.25); add(bp(noise(n), 400, 3000) * np.exp(-t * 18) * 0.06, shot_start('yell') + 0.05, 1, 0.3)   # phone dropped on the table
tok(shot_start('yell') + 0.12, 0.08, 520, 0.3)
pop(L['077'] + 0.3, 0.05)
# ---- the double leg
whoosh(shot_start('shoot') - 0.05, 0.3, 0.12, 300, 5000)
n, t = tq(0.25); add(bp(noise(n), 200, 1200) * np.exp(-t * 15) * 0.12, shot_start('shoot') + 0.08, 1, 0)   # contact
mbrass(LF, (146.8, 220.0, 293.7), 0.8, 0.05); twinkle(FM, 0.03, 5)
boom(SLM, 0.5, 52); thud(SLM, 1.6, 0); cheer(SL + 0.05, 2.0, 0.11)
# ---- the knee -> flying triangle
slowmo_wind(shot_start('knee') - 0.1, 1.6, 0.09); whoosh(shot_start('step'), 0.5, 0.1, 200, 3000)
mbrass(FZ, (196.0, 246.9, 293.7, 392.0), 1.8, 0.06); boom(FZ, 0.2, 58); twinkle(FZ + 0.1, 0.03, 7); cheer(FZ + 0.2, 2.2, 0.12)
glitch_noise(shot_start('glitch'), shot_end('glitch') - shot_start('glitch'), 0.05)
popcorn_sfx(shot_start('leifly') + 0.15, 1.2, 0.07)
# ---- locked: crash, the Lantern hologram, the taps
boom(CR, 0.55, 50); thud(CR, 1.8, 0)
mbrass(TH + 0.05, (146.8, 174.6, 220.0, 293.7), 1.6, 0.045); gasp_room(TH + 0.2, 0.05); cheer(TH + 0.5, 1.3, 0.07)   # the triangle hero hold
blip(shot_start('holo') + 0.05, 900, 1500, 0.08, 0.05); scan_hum(shot_start('holo'), shot_end('holo') - shot_start('holo'))
for k, d in ((0.15, 1200), (0.45, 1500), (0.8, 1800)): blip(shot_start('holo') + k, d, d * 1.3, 0.06, 0.04)
gasp(shot_start('holo') + 0.2, 2, 0.05)
for k in range(6): tap(shot_start('holo') + 0.3 + k * 0.26, 0.06)          # the tapping heard under the hologram
for nm, gap, g in (('tapc', 4 / FPS, 0.15), ('tapc2', 4 / FPS, 0.14), ('tapc3', 2 / FPS, 0.15)):   # one tap per drawn slap frame
    for k in range(int((shot_end(nm) - shot_start(nm)) / gap + 0.5)): tap(shot_start(nm) + k * gap, g)
for k in range(8): tap(shot_start('shake') + 0.3 + k * 0.45, 0.05)
for k in range(5): tap(shot_start('becu2') + 0.1 + k * 0.18, 0.08)
gasp(shot_start('release') + 0.15, 3, 0.07); cheer(shot_start('release') + 0.2, 2.2, 0.1)
pop(shot_start('release') + 0.45, 0.05)
cheer(shot_start('hug') + 0.2, 2.5, 0.07)
# ---------------------------------------------------------------- mix: limit FX vs speech, normalise to ~-16 LUFS
def rms_win(x, w=0.4):
    k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
v_peak = np.abs(voice).max(); vr = rms_win(voice); v_rms = np.percentile(vr[vr > 1e-3], 95)
fx = np.stack([FL, FR], 1)
f_rms = rms_win(fx.mean(1)).max()
lim = v_rms * 10 ** (6 / 20)
if f_rms > lim: fx *= lim / f_rms
ceil = v_peak * 10 ** (6 / 20)
fx = np.tanh(fx / ceil) * ceil
STEM = fx + voice[:, None]          # SFX + dialogue, no musical stings
mix = STEM + MUS
mix *= np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.8), 0, 1)[:, None]
mix = mix[:int(T_END * SR)]; STEM = STEM[:int(T_END * SR)] * np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.8), 0, 1)[:int(T_END * SR), None]
pk = np.abs(mix).max(); mix = mix / pk * 0.5; STEM = STEM / pk * 0.5
tmp = S5 + 'audio/premix.wav'
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', af, '-ar', str(SR), sys.argv[1]], check=True)
os.remove(tmp)
# the same loudness offset applied to the SFX + dialogue stem (no music), so the music pass can lay a score under it
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((STEM * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', af, '-ar', str(SR), sys.argv[1].replace('.wav', '.sfx_dialogue.wav')], check=True)
os.remove(tmp)
print('audio', sys.argv[1], round(T_END, 2), 's; FX/speech 400ms-RMS ratio dB:', round(20 * math.log10(rms_win(fx.mean(1)).max() / v_rms), 1))

