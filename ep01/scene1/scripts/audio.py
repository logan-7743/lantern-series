# Ep01 scene 1 sound design: TTS dialogue + procedurally synthesised ambience / foley / anime SFX / stings (numpy + scipy only, no samples).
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

# ================================================================ scene 1 cue sheet
def seg(x, a, b, f=0.015):
    y = x[int(a * SR):int(b * SR)].copy(); k = int(f * SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); return y
# ---- dialogue
EN_LINES = {'005', '006', '006a', '006b', '006c', '009', 's12b'}
for lid in ['002', '003', '004', '005', '006', '006a', '006b', '006c', '009', '010', 's10', 's11', 's12', 's12a', 's12b', 's12c', 's13a', 's13b', 's14', 's15', 's16']:
    x = load(apath(lid))
    if lid == '009':      # inner voice: slightly darker + short echo
        x = onepole(x, 6000); e = np.zeros_like(x); k = int(0.11 * SR); e[k:] = x[:-k] * 0.22; x = x + e
    if lid in ('010', 's13b'):   # robo-taxi speaker: band-limited
        x = bp(x, 250, 7000) * 1.25
    vadd(x, L[lid], 0.95 if lid in ('005', '006a', '006b', '006c') else 1.0)
# crowd countdown: three voices, syllables realigned on the beat, panned, with room
for j, (lid, pan, g) in enumerate([('001a', -0.4, 0.8), ('001b', 0.35, 0.75), ('001c', 0.05, 0.7)]):
    x = load(AU + lid + '.mp3'); ws = [w[0] for w in J[lid]['words']]
    for i, (w0, w1) in enumerate(zip(ws, ws[1:] + [dur(lid)])):
        y = seg(x, max(0, w0 - 0.03), min(w0 + 0.55, w1 - 0.02))
        add(bp(y, 200, 6000) * g, CD[i] + 0.012 * j, 1, pan)
        rv = np.zeros(len(y) + int(0.3 * SR), np.float32)
        for d, gg in ((0.04, .3), (0.09, .2), (0.15, .12)): k = int(d * SR); rv[k:k + len(y)] += y * gg
        add(onepole(rv, 3000) * g, CD[i] + 0.012 * j, 1, -pan)
# room reflections on voices in the cage (not on the V.O.)
rv = np.zeros_like(voice)
for d, g in ((0.023, 0.08), (0.047, 0.06), (0.071, 0.04), (0.11, 0.025)):
    k = int(d * SR); rv[k:] += voice[:-k] * g
cage = ramp_(SPOT, SPOT + 0.01, tt) * (1 - ramp_(SCRATCH, SCRATCH + 0.01, tt))
hall = ramp_(AIR0, AIR0 + 0.01, tt) * (1 - ramp_(TAXI0 - 0.1, TAXI0, tt))
voice = voice + onepole(rv, 3500) * (cage * 1.0 + hall * 0.6)

# ---- ambience
crowd_bed = np.zeros(N, np.float32)
for i in range(6):
    c_ = bp(noise(N), 220 + 50 * i, 1000 + 80 * i)
    syl = np.clip(onepole((np.repeat(rng.uniform(0, 1, N // 2400 + 1), 2400)[:N] > 0.5).astype(np.float32), 3), 0, 1)
    crowd_bed += c_ * syl * 0.012
gym = onepole(noise(N), 140) * 0.05
cold = ramp_(SPOT - 0.1, SPOT + 0.2, tt) * (1 - ramp_(SCRATCH - 0.02, SCRATCH, tt))
pre = ramp_(0, 0.3, tt) * (1 - ramp_(SPOT - 0.05, SPOT, tt)) * 0.5
add((crowd_bed * (cold * 0.8 + pre) + gym * cold) * 1.0, 0, 1.0)
# crowd roar after the spotlight
n, t = tq(2.6); add(bp(noise(n), 300, 3000) * env(n, 0.05, 1.0) * 0.08, SPOT + 0.05, 1, 0)
# farm: wind, crickets-ish shimmer, birds
farm = ramp_(FARM0, FARM0 + 0.1, tt) * (1 - ramp_(APT0 - 0.05, APT0, tt))
add((bp(noise(N), 300, 2000) * 0.01 + bp(noise(N), 4000, 7000) * 0.002 * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * tt))) * farm, 0, 1)
def bird(t0, pan=0.3):
    for i in range(int(rng.integers(2, 5))):
        n, t = tq(0.09); f = 3200 + 900 * np.sin(np.pi * t / 0.09) + rng.uniform(-200, 200)
        add((np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.03)).astype(np.float32) * 0.03, t0 + i * 0.12, 1, pan)
for b0 in (FARM0 + 0.3, FARM0 + 1.6): bird(b0, rng.uniform(-.6, .6))
# v3 backstory: night apartment (room tone, keyboard), video-call blip, jet over the ocean, touchdown
night = ramp_(APT0, APT0 + 0.1, tt) * (1 - ramp_(CALL0 - 0.05, CALL0, tt))
add(onepole(noise(N), 200) * 0.02 * night, 0, 1)
for c in np.arange(APT0 + 0.15, CALL0 - 0.3, 0.13):
    if rng.uniform() < 0.8: tok(c, 0.022, 1800 + rng.uniform(-300, 300), rng.uniform(-0.3, 0.3))
for i, (dt, f) in enumerate([(0.2, 220.0), (1.4, 261.6), (2.6, 329.6), (3.8, 293.7), (5.2, 261.6), (6.6, 329.6), (8.0, 392.0), (9.4, 349.2), (10.8, 329.6), (12.2, 392.0), (13.6, 440.0), (15.0, 523.3)]):
    add(pluck(f, 1.6, 0.04), APT0 + dt, 1, 0.2 * (-1) ** i)
twinkle(APT2 + 0.1, 0.012, 4)
blip(CALL0 + 0.05, 1318.5, 1318.5, 0.08, 0.04); blip(CALL0 + 0.16, 1760.0, 1760.0, 0.1, 0.04)
n, t = tq(LAND0 - PAC0 + 0.6); add((bp(noise(n), 150, 1500) * np.sin(np.pi * t / t[-1]) * 0.035).astype(np.float32), PAC0 - 0.2, 1, 0)   # jet roar
whoosh(PAC0 - 0.1, 0.8, 0.05, 300, 2500, -0.5, True)
n, t = tq(0.5); add((bp(noise(n), 200, 3000) * np.exp(-t * 6) * 0.08).astype(np.float32), LAND0 + 0.6, 1, 0); hit(LAND0 + 0.6, 0.08, 98.0)   # tyre chirp + thump
# airport hall + curb
air = ramp_(AIR0, AIR0 + 0.3, tt) * (1 - ramp_(T_END - 0.8, T_END, tt))
inhall = ramp_(AIR0, AIR0 + 0.3, tt) * (1 - ramp_(TAXI0 - 0.2, TAXI0, tt))
hallnoise = onepole(noise(N), 250) * 0.04 + bp(noise(N), 300, 1500) * 0.004
walla = np.zeros(N, np.float32)
for i in range(4):
    c_ = bp(noise(N), 280 + 70 * i, 1200 + 100 * i)
    syl = np.clip(onepole((np.repeat(rng.uniform(0, 1, N // 2400 + 1), 2400)[:N] > 0.55).astype(np.float32), 3), 0, 1)
    walla += c_ * syl * 0.006
curbn = onepole(noise(N), 160) * 0.035 + bp(noise(N), 500, 3000) * 0.003
add(hallnoise * inhall + walla * air * 0.8 + curbn * (air - inhall).clip(0, 1), 0, 1)
# drone hum (two detuned buzzes drifting across) in the hall
for d0, pan0 in ((AIR0, -0.8), (AIR0 + 0.8, 0.6)):
    n, t = tq(3.2); f = 180 + 6 * np.sin(2 * np.pi * 0.7 * t)
    y = sum(np.sin(2 * np.pi * np.cumsum(f * k) / SR) / k for k in (1, 2, 3, 5)) * np.sin(np.pi * t / 3.2) ** 2
    add(bp(y.astype(np.float32), 150, 3000) * 0.025, d0, 1, pan0)
def step(t0, g=1.0, pan=0.0):
    n = int(0.12 * SR); q = np.arange(n) / SR
    y = np.sin(2 * np.pi * 90 * q) * np.exp(-q * 45) * 0.5 + bp(noise(n), 1500, 6000) * np.exp(-q * 60) * 0.25
    add(y.astype(np.float32) * 0.07 * g, t0, 1, pan)
# ---- stings / foley
for i, c0 in enumerate(CD): hit(c0, 0.05, 82.4)                                  # floor stomp under each count
boom(SPOT, 0.42); n, t = tq(0.25); add(hp(noise(n), 1500) * env(n, 0.001, 0.03) * 0.3, SPOT, 1, 0)   # spotlight clunk
for b in np.arange(shot_start('biao') + 0.1, shot_start('logan'), 0.42): tok(b, 0.05, 160, -0.1)   # bouncing on the mat
for b in np.arange(shot_start('logan') + 0.1, SCRATCH - 0.2, 0.55): tok(b, 0.035, 150, 0.1)
blip(L['004'] + wt('004', '强壮') - 0.1, 700, 1300, 0.1, 0.05)                     # sweat drop
# record scratch: a wobbling band-passed noise sweep up then down
n, t = tq(0.42); f = np.where(t < 0.18, 900 + 4000 * t / 0.18, 4900 - 4200 * (t - 0.18) / 0.24)
ph = 2 * np.pi * np.cumsum(f) / SR
sc = (np.sin(ph) * 0.5 + bp(noise(n), 800, 5000) * 1.2) * np.sin(np.pi * t / 0.42) ** 0.5
add(np.tanh(sc * 2).astype(np.float32) * 0.16, SCRATCH, 1, 0)
# V.O. bed: soft plucks
for i, (dt, f) in enumerate([(0.6, 261.6), (2.4, 329.6), (4.6, 392.0), (6.6, 349.2), (8.8, 293.7), (10.6, 261.6), (12.6, 246.9)]): add(pluck(f, 1.6, 0.05), SCRATCH + dt, 1, 0.2 * (-1) ** i)
# rewind: the V.O. itself reversed and sped up x3, band-limited, plus tape whine
vo = load(apath('005')); r = vo[::-1][::3][:int((FARM0 - BACKUP) * SR)]
add(bp(r, 600, 6000) * np.linspace(0.2, 0.6, len(r)), BACKUP, 1, 0)
n, t = tq(FARM0 - BACKUP); add((np.sin(2 * np.pi * np.cumsum(1500 + 2500 * t / t[-1]) / SR) * 0.02).astype(np.float32), BACKUP, 1, 0)
# farm: country pluck + comedic woodblock + cow "moo" (saw with formant filter)
add(pluck(196.0, 1.6, 0.08), FARM0 + 0.1, 1, -0.2); add(pluck(246.9, 1.4, 0.06), FARM0 + 0.5, 1, 0.2)
n, t = tq(1.1); f0 = 118 - 22 * t / 1.1 + 4 * np.sin(2 * np.pi * 5 * t)
saw = sum(np.sin(2 * np.pi * np.cumsum(f0 * k) / SR) / k for k in range(1, 18))
moo = (bp(saw.astype(np.float32), 200, 900) * 1.0 + bp(saw.astype(np.float32), 900, 1600) * 0.4) * env(n, 0.12, 0.45)
add(moo * 0.10, COW + 0.25, 1, 0.1)
tok(COW, 0.12, 700, 0); tok(COW + 0.12, 0.08, 520, 0)
# title slam
boom(TITLE0, 0.48); hit(TITLE0, 0.25, 73.4); whoosh(TITLE0 - 0.25, 0.25, 0.12, 600, 8000)
motif(TITLE0 + 0.4, [392.0, 523.3, 587.3, 784.0], 0.12, 0.035)
twinkle(TITLE0 + 0.6, 0.02, 6)
whoosh(DAYS0 - 0.1, 0.5, 0.05, 300, 3000)
# airport: 4-note announcement chime, footsteps, suitcase roll
for i, f in enumerate([659.3, 523.3, 587.3, 392.0]): bell(AIR0 + 0.3 + i * 0.32, f, 0.035, 0.2)
for i, s0 in enumerate(np.arange(AIR0 + 0.2, HERO0 + 3.5, 0.5)): step(s0, 0.6, -0.5 + 0.1 * (i % 5))
n, t = tq(2.2); add(bp(noise(n), 100, 900) * (0.5 + 0.5 * (np.sin(2 * np.pi * 14 * t) > 0)) * np.sin(np.pi * t / 2.2) * 0.02, AIR0 + 0.3, 1, -0.6)
# hero: wind gust + glint + a rising chord
whoosh(HERO0, 1.6, 0.05, 300, 3000)
chime(HERO0 + 0.6, 0.03, notes=(2093.0, 2637.0, 3136.0))
for f in (261.6, 329.6, 392.0, 523.3):
    n, t = tq(3.0); y = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * np.minimum(t / 1.2, 1) * np.exp(-np.maximum(t - 2.2, 0) * 3)
    add(onepole(y.astype(np.float32), 2000) * 0.012, HERO0 + 0.2, 1, 0)
# robo-taxi: friendly two-tone before speaking, loading ticks, error buzz, success beep, heart bloop, door, drive-off whir
blip(L['010'] - 0.22, 1046.5, 1046.5, 0.07, 0.05); blip(L['010'] - 0.12, 1568.0, 1568.0, 0.09, 0.05)
for s0 in np.arange(LOAD0 + 0.05, FAIL0, 0.125): plip(s0, 2400, 0.04, 0)
chime(CASH0 + 0.3, 0.03, notes=(2637.0, 3136.0, 3951.0)); hit(CASH0 + 0.32, 0.07, 196.0)
for t0_ in (SIYU0, SIYU2):
    for _, dt in CHATS[:6]: pop(t0_ + dt, 0.06, -0.6)   # chat bubbles (render.CHATS)
twinkle(SIYU0 + 0.5, 0.012, 3)
blip(UMM0 + 0.55, 700, 1300, 0.1, 0.04)                                              # sweat drop
blip(CASHR + 0.95, 700, 1300, 0.1, 0.04)                                             # v4: sweat drop on the frozen smile
blip(PLEAD0 + 0.25, 700, 1300, 0.1, 0.04); blip(PLEAD0 + 0.75, 700, 1300, 0.1, 0.035)
tok(RING0 + 0.4, 0.05, 1200, 0.2); tok(RING0 + 1.6, 0.05, 1100, 0.2)                 # ring-light clicks
buzz(FAIL0 + 0.05, 0.06, 0.25); buzz(FAIL0 + 0.38, 0.06, 0.35)
blip(SCAN + 0.05, 1568.0, 1568.0, 0.08, 0.06); blip(SCAN + 0.16, 2093.0, 2093.0, 0.14, 0.06); chime(SCAN + 0.3, 0.025, notes=(2093.0, 2637.0))
twinkle(HUG0 + 0.1, 0.02, 6); whoosh(HUG2 - 0.08, 0.14, 0.06, 1500, 7000, -0.2)
whoosh(HUGT0 - 0.15, 0.2, 0.12, 800, 7000); hit(HUGT0, 0.22, 110.0); boing(HUGT0 + 0.1, 0.06, 0.0, 300)
# (v2: taxi hug removed; no taxi chirps)
chime(L['s12'] + 0.05, 0.03, notes=(1568.0, 2093.0)); buzz(L['s12'] + wt('s12', '你'), 0.035)
boing(DOOR - 0.6, 0.05, 0, 520); chime(DOOR - 0.55, 0.03, notes=(1568.0, 2093.0, 2637.0))
n, t = tq(0.35); add((np.sin(2 * np.pi * (90 * t)) * np.exp(-t * 18) + onepole(noise(n), 800) * np.exp(-t * 25) * 0.6).astype(np.float32) * 0.18, DOOR, 1, 0.1)  # door thunk
n, t = tq(1.6); add((np.sin(2 * np.pi * np.cumsum(300 + 500 * t / 1.6) / SR) * np.minimum(t / 0.3, 1) * 0.012).astype(np.float32), DOOR + 0.3, 1, 0)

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
tmp = S1 + 'audio/premix.wav'
with wave.open(tmp, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', af, '-ar', str(SR), sys.argv[1]], check=True)
os.remove(tmp)
print('audio', sys.argv[1], round(T_END, 2), 's; FX/speech 400ms-RMS ratio dB:', round(20 * math.log10(rms_win(fx.mean(1)).max() / v_rms), 1))
