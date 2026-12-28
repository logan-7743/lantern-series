# Ep01 scene 2 (noodle shop) sound design: TTS dialogue + procedurally synthesised ambience / foley / anime SFX / stings (numpy + scipy only, no samples).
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

# ================================================================ scene 2 cue sheet (noodle shop)
def seg(x, a, b, f=0.015):
    y = x[int(a * SR):int(b * SR)].copy(); k = int(f * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); return y
def step(t0, g=1.0, pan=0.0):
    n = int(0.12 * SR); q = np.arange(n) / SR
    y = np.sin(2 * np.pi * 90 * q) * np.exp(-q * 45) * 0.5 + bp(noise(n), 1500, 6000) * np.exp(-q * 60) * 0.25
    add(y.astype(np.float32) * 0.07 * g, t0, 1, pan)
# ---- dialogue (tightened TTS from prep_audio.py)
EN_LINES = {'022'}
BOSS = {'017a', '017b2', '021a', '026a'}
for lid in J:
    x = load(AU + lid + '.wav')
    if lid in BOSS: x = x * 1.05
    vadd(x, L[lid], 1.0)
# open-air street: a faint short slap-back off the shop front
rv = np.zeros_like(voice)
for d, g in ((0.035, 0.05), (0.075, 0.03)):
    k = int(d * SR); rv[k:] += voice[:-k] * g
voice = voice + onepole(rv, 3000)

# ---- ambience: city night bed, distant traffic, kitchen sizzle, diner walla
city = onepole(noise(N), 120) * 0.035 + bp(noise(N), 300, 1200) * 0.003 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * tt))
sizzle = bp(noise(N), 2500, 8000) * 0.0025 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.31 * tt)) + hp(noise(N) * (rng.uniform(0, 1, N) < 0.002), 3000) * 0.03
walla = np.zeros(N, np.float32)
for i in range(4):
    c_ = bp(noise(N), 260 + 70 * i, 1100 + 100 * i)
    syl = np.clip(onepole((np.repeat(rng.uniform(0, 1, N // 2400 + 1), 2400)[:N] > 0.6).astype(np.float32), 3), 0, 1)
    walla += c_ * syl * 0.004
inside = 1 - ramp_(ROBOT0 - 0.3, ROBOT0 + 0.3, tt) * 0.5
amb = (city + walla * inside) * np.clip(tt / 0.4, 0, 1)
add(amb, 0, 1, 0); add(sizzle * inside, 0, 1, -0.5)
def scooter(t0, d=2.4, pan0=-0.8, pan1=0.8, g=0.02):
    n, t = tq(d); f = 260 + 40 * np.sin(np.pi * t / d)
    y = sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR) / k for k in (1, 2, 3)) * np.sin(np.pi * t / d) ** 2
    y = bp(y.astype(np.float32), 150, 2500) + bp(noise(n), 400, 2000) * 0.2 * np.sin(np.pi * t / d) ** 2
    for i, p in enumerate(np.linspace(pan0, pan1, 4)):
        a, b = int(i * n / 4), int((i + 1) * n / 4); add(y[a:b] * g, t0 + a / SR, 1, p)
scooter(0.4); scooter(SIYU2_0 + 0.5, 2.2, 0.8, -0.8, 0.015); scooter(PLAY0 + 1.2, 2.0, -0.7, 0.6, 0.012)
# soft street-food theme under the opening (plucks)
for i, (dt, f) in enumerate([(0.2, 392.0), (0.55, 440.0), (0.9, 523.3), (1.4, 587.3), (1.75, 523.3)]): add(pluck(f, 1.2, 0.045), dt, 1, 0.2 * (-1) ** i)
whoosh(0.1, 0.5, 0.04, 300, 3000)
# ---- foley / stings
# round 4: carry-on wheels rolling over pavement tiles, then he drops onto the tiny stool (creak)
n, t = tq(0.8); roll = bp(noise(n), 200, 2500) * (0.6 + 0.4 * (np.sin(2 * np.pi * 9 * t) > 0.7)) * np.sin(np.pi * t / 0.8) ** 0.5
add(roll.astype(np.float32) * 0.05, 0.0, 1, -0.3)
for c in (0.18, 0.4, 0.62): tok(c, 0.04, 900, -0.3)
tok(0.82, 0.12, 240, 0); n, t = tq(0.25); add((np.sin(2 * np.pi * np.cumsum(500 + 300 * t) / SR) * np.exp(-t * 14) * 0.04).astype(np.float32), 0.85, 1, 0)
# bowls slam down + steam
tok(SLAM, 0.2, 260, -0.15); tok(SLAM + 0.03, 0.18, 300, 0.15); hit(SLAM, 0.1, 98.0); puff(SLAM + 0.05, 0.07, 0)
for dt in (0.2, 0.9, 1.6, 2.3): pop(SIYU0 + dt, 0.05, -0.6)    # chat bubbles (render.CHATS)
ts = L['017b1'] + wt('017b1', '叉子') - 0.3
whoosh(ts, 0.14, 0.06, 1500, 7000, -0.3)   # punch-in cut
pop(CARD_KISS, 0.05, -0.5)                 # v4: 请问 / 请吻 card
hit(L['017b2'], 0.06, 130.8); pop(VEIN + 0.05, 0.06, 0.3)
n, t = tq(0.35); add((np.sin(2 * np.pi * np.cumsum(900 - 1400 * t) / SR) * np.exp(-t * 9) * 0.035).astype(np.float32), REACT0 + 0.15, 1, 0.2)   # v4: sweat-drop slide whistle (quiet, under the owner's line)
# background customer slurp: band-passed noise sweeping up with a wet tremolo
n, t = tq(0.85); f = 500 + 2200 * (t / 0.85) ** 0.7
sl = bp(noise(n), 400, 4000) * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * t)) * np.sin(np.pi * t / 0.85) ** 0.6
sl = sl + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 * np.sin(np.pi * t / 0.85)
add(sl.astype(np.float32) * 0.07, SLURP, 1, 0.45)
# struggle montage
for c in np.arange(FIST0 + 0.05, SCIS0 - 0.1, 0.17): tok(c, 0.04, 1500 + rng.uniform(-200, 200), -0.1)   # chopstick clacks
n, t = tq(0.3); add((np.sin(2 * np.pi * (300 * t - 600 * t * t)) * np.exp(-t * 18) * 0.5 + bp(noise(n), 300, 2000) * np.exp(-t * 20) * 0.4).astype(np.float32) * 0.1, FIST0 + 0.75, 1, 0)  # plop
for c in np.arange(SCIS0 + 0.05, FLICK - 0.05, 0.2): tok(c, 0.035, 1700, 0.1)
whoosh(FLICK - 0.06, 0.12, 0.08, 1200, 5000); n, t = tq(0.25)   # noodle slips
IMPACT = FLICK + 4 / 24
plip(IMPACT, 1500, 0.07, 0.0); plip(IMPACT + 0.05, 2300, 0.035, 0.1)   # plip
add((onepole(noise(n), 1800) * np.exp(-t * 22) * 0.6 + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 30) * 0.4).astype(np.float32) * 0.12, IMPACT, 1, 0)   # splash
boing(IMPACT + 0.08, 0.05, 0, 320)
buzz(SCORE0 + 0.2, 0.06, 0.4)   # 0:1
n, t = tq(0.7); add(bp(noise(n), 300, 1800) * np.sin(np.pi * t / 0.7) ** 2 * np.exp(-t * 1.5) * 0.05, SPOON0, 1, 0.2)       # owner's sigh
clink(DROP + 0.1, 0.03, 0.0)   # spoon tapped on the rim as he holds it out
# drowsy sink: falling whistle
n, t = tq(3.6); add((np.sin(2 * np.pi * np.cumsum(900 - 500 * t / 3.6) / SR) * np.sin(np.pi * t / 3.6) * 0.012).astype(np.float32), SINK0 + 0.3, 1, 0)
puff(SINK0 + 1.0, 0.04, 0.1); puff(SINK0 + 2.6, 0.04, -0.1)
# 17c: face drops into the bowl (v3)
whoosh(SPL17 - 0.22, 0.22, 0.05, 2000, 300)
n, t = tq(0.6); add((bp(noise(n), 300, 4000) * np.exp(-t * 7) * 0.6 + np.sin(2 * np.pi * (140 * t)) * np.exp(-t * 20) * 0.4).astype(np.float32) * 0.14, SPL17, 1, 0)
boing(SPL17 + 0.15, 0.035, 0, 220); puff(SPL17 + 0.05, 0.05, 0)
# 17d: forehead flick, then the jolt + lens-wiping squeaks
for i, tp in enumerate(POKES):   # v5: three pokes (醒 / 醒 / 三十天)
    n, t = tq(0.08); add((hp(noise(n), 2500) * np.exp(-t * 90) * 0.5 + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 60) * 0.5).astype(np.float32) * 0.14, tp, 1, 0.3); boing(tp + 0.05, 0.04, 0.2, 380 + 40 * i)
for c in np.arange(WIPE0 + 0.35, WIPE0 + 1.3, 0.24):
    n, t = tq(0.12); add((np.sin(2 * np.pi * np.cumsum(2600 + 900 * np.sin(np.pi * t / 0.12)) / SR) * np.sin(np.pi * t / 0.12) * 0.25 + bp(noise(n), 2000, 7000) * np.sin(np.pi * t / 0.12) * 0.5).astype(np.float32) * 0.03, c, 1, 0)
hit(JOLT, 0.12, 146.8); whoosh(JOLT - 0.1, 0.18, 0.1, 800, 7000); chime(JOLT + 0.05, 0.02, notes=(2093.0, 2637.0))
# chili-oil drawing: wet squeaky slide while the line is drawn, then the skull lands
ta = L['018'] + wt('018', '我们') - 0.1; tb = L['018'] + wt('018', '三十天') - 0.05
n, t = tq(tb - ta); f = 1200 + 300 * np.sin(2 * np.pi * 3 * t)
add((bp(noise(n), 1500, 5000) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.1).astype(np.float32) * np.sin(np.pi * t / (tb - ta)) ** 0.5 * 0.03, ta, 1, 0)
gloom(tb, 0.18); tok(tb, 0.06, 200, 0)
whoosh(PHONE0 - 0.05, 0.45, 0.05, 300, 2500, 0.3)                       # phone slides across the table
boom(MAG0, 0.3); hit(MAG0, 0.14, 82.4); whoosh(MAG0 - 0.2, 0.2, 0.1, 600, 8000)
n, t = tq(1.6); add(bp(noise(n), 300, 2500) * env(n, 0.05, 0.6) * 0.03, MAG0 + 0.05, 1, 0)   # crowd roar flavour
# Lantern: plug click, hologram rise + hum, scan sweep, ghost-arm whooshes
tok(DEV0, 0.08, 2400, 0.1); plip(DEV0 + 0.05, 2600, 0.04, 0.1)
n, t = tq(0.8); add((np.sin(2 * np.pi * np.cumsum(300 + 900 * (t / 0.8) ** 2) / SR) * np.minimum(t / 0.05, 1) * np.exp(-np.maximum(t - 0.6, 0) * 8) * 0.03).astype(np.float32), DEV0 + 0.2, 1, 0)
hum_on = ramp_(DEV0 + 0.3, DEV0 + 0.6, tt) * (1 - ramp_(NERD2_0 - 0.2, NERD2_0, tt)) + ramp_(FLARE0, FLARE0 + 0.05, tt) * (1 - ramp_(PLAY0, PLAY0 + 0.2, tt))
hum = (np.sin(2 * np.pi * 110 * tt) * 0.5 + np.sin(2 * np.pi * 220.7 * tt) * 0.3 + np.sin(2 * np.pi * 331 * tt) * 0.12) * (0.8 + 0.2 * np.sin(2 * np.pi * 4 * tt))
add((hum * hum_on * 0.012).astype(np.float32), 0, 1, 0)
n, t = tq(0.8); add((np.sin(2 * np.pi * np.cumsum(2500 - 1800 * t / 0.8) / SR) * np.sin(np.pi * t / 0.8) * 0.02).astype(np.float32), PULL0, 1, 0)
for c in np.arange(PULL0 + 0.6, NERD2_0 - 0.2, 1.1): whoosh(c, 0.5, 0.035, 500, 3000, 0.2)
pop(PULL0 + 0.55, 0.05, -0.5)
boing(L['021a'] - 0.05, 0.04, 0.2, 200)
twinkle(NERD2_0 + 0.3, 0.012, 4)
whoosh(PLUCK, 0.14, 0.12, 1500, 9000, 0.5); pop(PLUCK + 0.13, 0.07, 0.5)
pop(L['023'] + 0.05, 0.05, -0.5)
n, t = tq(1.3); add(onepole((np.sin(2 * np.pi * 55 * t) + np.sin(2 * np.pi * 82.4 * t)).astype(np.float32), 400) * np.sin(np.pi * t / 1.3) * 0.03, EMPTY0, 1, 0)
# "it can see the future": golden synth sting
for f in (261.6, 329.6, 392.0, 523.3, 659.3):
    n, t = tq(1.6); y = sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4, 5)) * np.minimum(t / 0.01, 1) * np.exp(-t * 2.0)
    add(onepole(y.astype(np.float32), 3500) * 0.01, FLARE0, 1, 0)
chime(FLARE0 + 0.05, 0.03, notes=(2093.0, 2637.0, 3136.0, 4186.0)); boom(FLARE0, 0.15, 70)
chime(PLAY0 + 0.05, 0.03, notes=(1568.0, 2093.0)); bell(PLAY0 + 0.25, 2637.0, 0.02, 0.3, 4)   # ka-ching
twinkle(L['024a'] + wt('024a', '热搜') - 0.1, 0.012, 4); pop(L['024a'] + wt('024a', '热搜') - 0.05, 0.05, -0.5)   # 24a: 上热搜 card
ts = L['025'] + wt('025', '用') - 0.2
for i in range(11): plip(ts + 0.11 * i, 2200 + rng.uniform(-200, 200), 0.025, 0.6)      # typing
twinkle(GRIN0 + 0.1, 0.015, 5)
gloom(DRAIN0, 0.22); pop(DRAIN0 + 0.35, 0.06, 0.5); bell(DRAIN0 + 0.4, 1568.0, 0.02, 0.5, 5)
whoosh(PANIC0, 0.2, 0.06, 800, 6000); blip(PANIC0 + 0.15, 600, 1400, 0.12, 0.03)
# face-plant splash
n, t = tq(0.6); add((bp(noise(n), 300, 4000) * np.exp(-t * 7) * 0.6 + np.sin(2 * np.pi * (140 * t)) * np.exp(-t * 20) * 0.4).astype(np.float32) * 0.16, SPLASH, 1, 0)
boing(SPLASH + 0.15, 0.04, 0, 240)
chime(SPLASH + 0.3, 0.025, notes=(1568.0, 2093.0)); buzz(SPLASH + 0.6, 0.03)
# snoring: two cycles of a raspy inhale + soft whistle exhale
for c0 in (ASLEEP0 + 0.1, ASLEEP0 + 1.15):
    n, t = tq(0.6); ins = bp(noise(n), 150, 900) * (0.55 + 0.45 * np.sin(2 * np.pi * 32 * t)) * np.sin(np.pi * t / 0.6) ** 1.5
    add(ins.astype(np.float32) * 0.09, c0, 1, -0.1)
    n, t = tq(0.4); ex = np.sin(2 * np.pi * np.cumsum(900 - 300 * t / 0.4) / SR) * np.sin(np.pi * t / 0.4) * 0.3 + bp(noise(n), 800, 3000) * np.sin(np.pi * t / 0.4) * 0.5
    add(ex.astype(np.float32) * 0.03, c0 + 0.62, 1, -0.1)
# delivery robot: servo whir on the swivel, ominous low drone, red-eye beeps
n, t = tq(0.6); add((np.sin(2 * np.pi * np.cumsum(700 + 500 * np.sin(np.pi * t / 0.6)) / SR) * np.sin(np.pi * t / 0.6) * 0.02).astype(np.float32), ROBOT0 + 0.3, 1, 0.3)
n, t = tq(T_END - ROBOT0); add(onepole((np.sin(2 * np.pi * 49 * t) + 0.6 * np.sin(2 * np.pi * 73.4 * t)).astype(np.float32), 300) * np.minimum(t / 0.8, 1) * 0.035, ROBOT0, 1, 0)
for b in (BEEP, BEEP + 0.8, BEEP + 1.6): blip(b, 1568.0, 1568.0, 0.12, 0.05, 0.3)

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
mix = fx + voice[:, None]
mix *= np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.8), 0, 1)[:, None]
mix = mix[:int(T_END * SR)]
mix = mix / np.abs(mix).max() * 0.5
tmp = S2 + 'audio/premix.wav'
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', af, '-ar', str(SR), sys.argv[1]], check=True)
os.remove(tmp)
print('audio', sys.argv[1], round(T_END, 2), 's; FX/speech 400ms-RMS ratio dB:', round(20 * math.log10(rms_win(fx.mean(1)).max() / v_rms), 1))

