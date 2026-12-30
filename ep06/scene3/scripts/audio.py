# Ep06 scene 3 (低头, the chase up the steps) sound design (copied from ep06/scene2/scripts/audio.py; run it three times: the music gain settles against the loudness gain): TTS dialogue + procedurally synthesised ambience / foley / anime SFX (numpy + scipy, no samples),
# plus a light score built with ep01/music/synth.py + score.py (numpy only), ducked >= 12 dB under dialogue.
# Writes OUT.wav (full mix, -16 LUFS) and, next to it, <name>.sfx_dialogue.wav (music-free stem, same gain) and <name>.music.wav (ducked music stem).
# SFX palette copied from ep02/scene1/scripts/audio.py (itself from ep01/scene6).   usage: audio.py OUT.wav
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
    g *= 0.60                                  # hiss reads as wind: Logan's second note, Dec 30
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

def phone_eq(x):
    y = bp(x, 320, 3400); return (np.tanh(y * 2.2) / 2.2 * 1.25).astype(np.float32)
def crowd(t0, d, g=0.06, swell=0.4):          # arena crowd roar: many band-limited noise voices, slow swell + decay
    n, t = tq(d)
    e = np.minimum(t / swell, 1) * np.exp(-np.maximum(t - d * 0.5, 0) * 1.5)
    y = bp(noise(n), 300, 2500) * 0.7 + bp(noise(n), 120, 600) * 0.5
    y *= (1 + 0.25 * np.sin(2 * np.pi * 0.9 * t + rng.uniform(0, 6)))
    add((y * e * g).astype(np.float32), t0, 1, 0)
def slap(t0, g=0.3):                          # big open-palm back slap
    n, t = tq(0.25)
    y = bp(noise(n), 600, 7000) * np.exp(-t * 55) * 0.9 + np.sin(2 * np.pi * (140 * t - 90 * t * t)) * np.exp(-t * 18) * 0.6
    add(np.tanh(y * 2).astype(np.float32) * g, t0, 1, 0)
def step(t0, g=0.05, pan=0.0, f0=180):
    n, t = tq(0.12); add((onepole(noise(n), 900) * np.exp(-t * 40) + np.sin(2 * np.pi * f0 * t) * np.exp(-t * 35) * 0.4).astype(np.float32) * g, t0, 1, pan)
def ding_dong(t0, g=0.06):
    bell(t0, 659.3, g, 0.3, 1.8); bell(t0 + 0.42, 523.3, g, 0.3, 1.8)
def ice_rattle(t0, g=0.05, d=0.5, pan=0.0):
    for k in range(int(d * 22)): clink(t0 + k / 22 + rng.uniform(0, 0.02), g * rng.uniform(0.3, 1.0), pan)
def door_chime(t0, g=0.03): motif(t0, (1318.5, 1046.5), 0.22, g, 0.3)
def heartbeat(t0, n_=3, g=0.12):
    for i in range(n_):
        for dt, gg in ((0, 1.0), (0.22, 0.7)):
            n, t = tq(0.3); add((np.sin(2 * np.pi * (52 * t)) * np.exp(-t * 16)).astype(np.float32) * g * gg, t0 + i * 0.95 + dt, 1, 0)


# ================================================================ ep02 scene 1: new SFX
def bird(t0, g=0.02, pan=0.0, kind=0):
    """a small songbird phrase: 2-5 short downward/upward sine chirps with fast vibrato."""
    k = int(rng.integers(2, 6)); t_ = t0
    for i in range(k):
        d = rng.uniform(0.05, 0.11); n, t = tq(d)
        f0 = rng.uniform(3200, 5200) if kind == 0 else rng.uniform(2300, 3300)
        f = f0 * (1 + rng.uniform(-0.25, 0.3) * t / d) * (1 + 0.03 * np.sin(2 * np.pi * rng.uniform(28, 45) * t))
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 1.5
        add(y.astype(np.float32) * g * rng.uniform(0.6, 1.0), t_, 1, pan)
        t_ += d + rng.uniform(0.02, 0.07)
def knock(t0, g=0.3, pan=0.5):
    """knuckles on a hollow wooden door."""
    n, t = tq(0.22)
    y = (np.sin(2 * np.pi * 210 * t) * np.exp(-t * 38) + 0.6 * np.sin(2 * np.pi * 420 * t + 0.4) * np.exp(-t * 55) + 0.35 * np.sin(2 * np.pi * 96 * t) * np.exp(-t * 22))
    y = y + bp(noise(n), 900, 4000) * np.exp(-t * 160) * 0.7
    add(np.tanh(y * 1.5).astype(np.float32) * g, t0, 1, pan)
def keytick(t0, g=0.02, pan=-0.1):
    n, t = tq(0.03); add((hp(noise(n), 2500) * np.exp(-t * 260) * 0.7 + np.sin(2 * np.pi * 1400 * t) * np.exp(-t * 220) * 0.3).astype(np.float32) * g, t0, 1, pan)
def rustle(t0, d=0.35, g=0.04, pan=0.3):
    n, t = tq(d); e = (rng.uniform(0, 1, n) < 0.08).astype(np.float32)
    add(hp(onepole(noise(n) * e * 6, 9000), 3000) * np.sin(np.pi * t / d) * g, t0, 1, pan)
def latch(t0, g=0.1, pan=0.5):
    click(t0, g, pan); click(t0 + 0.07, g * 0.6, pan)
    n, t = tq(0.45); f = 300 + 500 * t / 0.45
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t)) * np.sin(np.pi * t / 0.45) * 0.012).astype(np.float32), t0 + 0.1, 1, pan)   # hinge creak
def paper_rip(t0, d=0.42, g=0.3):
    """one decisive paper tear: a bright zipper of noise grains rising in pitch, then a snap."""
    n, t = tq(d); u = t / d
    grains = (rng.uniform(0, 1, n) < (0.25 + 0.5 * u)).astype(np.float32) * rng.uniform(0.3, 1, n).astype(np.float32)
    y = hp(noise(n) * grains, 1800) * (0.4 + 0.6 * u) * np.minimum(t / 0.01, 1) * np.clip((d - t) / 0.03, 0, 1)
    y = y + bp(noise(n), 500, 2500) * 0.25 * np.sin(np.pi * u)
    add(np.tanh(y * 1.3).astype(np.float32) * g, t0, 1, 0.1)
    n, t = tq(0.08); add(hp(noise(n), 2500) * np.exp(-t * 70) * g * 0.9, t0 + d - 0.02, 1, 0.2)
def ding(t0, g=0.09):
    bell(t0, 2093.0, g, 0.0, 3.0); bell(t0, 3136.0, g * 0.5, 0.1, 4.0); bell(t0 + 0.015, 4186.0, g * 0.25, -0.1, 5.0)
def coin(t0, g=0.03, pan=0.3):
    bell(t0, 2637.0, g, pan, 9.0); bell(t0 + 0.06, 3520.0, g * 0.9, pan, 9.0)
def rec_beep(t0, g=0.035):
    blip(t0, 1320, 1320, 0.07, g, 0.2); blip(t0 + 0.11, 1760, 1760, 0.09, g, 0.2)

def alarm_beep(t0, g=0.05, pan=-0.3):
    """cheap digital alarm clock: four quick 2 kHz square-ish beeps."""
    for i in range(4):
        n, t = tq(0.06); y = np.tanh(np.sin(2 * np.pi * 2050 * t) * 3) * np.minimum(t / 0.003, 1) * np.clip((0.06 - t) / 0.006, 0, 1)
        add(onepole(y.astype(np.float32), 5000) * g, t0 + i * 0.105, 1, pan)
def ringtone(t0, g=0.05):
    """a generic made-up marimba ringtone phrase (not a real one) + the phone's buzz."""
    for i, f in enumerate((1318.5, 1568.0, 1318.5, 1046.5, 1174.7)):
        n, t = tq(0.3); y = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 14)
        add(y.astype(np.float32) * g, t0 + i * 0.11, 1, 0.1)
    n, t = tq(0.5); add((np.tanh(np.sin(2 * np.pi * 155 * t) * 4) * 0.5 * np.minimum(t / 0.01, 1) * np.clip((0.5 - t) / 0.02, 0, 1)).astype(np.float32) * onepole(np.ones(n, np.float32), 400) * g * 0.5, t0, 1, 0.1)
def scan_beep(t0, g=0.06): blip(t0, 1900, 1900, 0.09, g, 0.1)
def bike_bell(t0, g=0.02, pan=0.5):
    bell(t0, 2794.0, g, pan, 7.0); bell(t0 + 0.13, 2794.0, g * 0.8, pan, 7.0)
def scooter(t0, d=2.4, g=0.012, pan0=-0.7, pan1=0.7):
    n, t = tq(d); f = 92 * (1 + 0.12 * np.sin(np.pi * t / d)); y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 2.5) * np.sin(np.pi * t / d) ** 2
    y = onepole(y.astype(np.float32), 700) * g; p = np.linspace(pan0, pan1, n)
    k0 = int(t0 * SR); m = min(n, N - k0); FL[k0:k0 + m] += (y * np.sqrt((1 - p) / 2))[:m]; FR[k0:k0 + m] += (y * np.sqrt((1 + p) / 2))[:m]
def plop(t0, g=0.2, pan=0.0):
    n, t = tq(0.18); add((np.sin(2 * np.pi * (140 - 200 * t) * t) * np.exp(-t * 30) + bp(noise(n), 300, 1800) * np.exp(-t * 60) * 0.5).astype(np.float32) * g, t0, 1, pan)

# ================================================================ ep02 scene 3: new SFX
def load_deep(p, k=0.94):     # Rex: same treatment as ep01 scene 6 (pitched down 6%, tempo kept)
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-af', f'asetrate={int(SR * k)},aresample={SR},atempo={1 / k:.5f}',
                                         '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def speaker_eq(x):            # 丝雨 on the phone's loudspeaker: band-limited 350-3300 Hz, a small-speaker resonance, light saturation; kept intelligible
    y = bp(bp(x, 350, 3300), 300, 3600)
    y = y + 0.35 * bp(y, 1500, 2300)
    y = np.tanh(y * 2.4) / 2.4
    return (y / max(1e-6, np.abs(y).max()) * np.abs(x).max() * 0.92).astype(np.float32)
def squeak(t0, g=0.05, pan=-0.2, up=True):
    """a small metal folding chair complaining: two short swept squeals + a creak."""
    for i, (d, f0, f1) in enumerate(((0.16, 900, 1350), (0.22, 1250, 820)) if up else ((0.2, 1300, 850), (0.14, 800, 1150))):
        n, t = tq(d); f = f0 + (f1 - f0) * (t / d) ** 0.7
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.4 * np.sin(2 * np.pi * 37 * t)) + 0.3 * np.sin(2 * np.pi * np.cumsum(f * 2.02) / SR)
        add((y * np.sin(np.pi * t / d) ** 1.5).astype(np.float32) * g, t0 + i * 0.2, 1, pan)
    n, t = tq(0.3); add(bp(noise(n) * (rng.uniform(0, 1, n) < 0.02) * 8, 200, 1200) * np.sin(np.pi * t / 0.3) * g * 0.6, t0 + 0.05, 1, pan)
def jingle(t0, g=0.03, n_=9, pan=0.2, d=0.6):
    for i in range(n_): clink(t0 + rng.uniform(0, d), g * rng.uniform(0.4, 1.0), pan + rng.uniform(-0.15, 0.15))
def paper_slide(t0, d=0.5, g=0.05, pan=0.0):
    n, t = tq(d); add(bp(noise(n), 1800, 7000) * np.sin(np.pi * t / d) ** 0.7 * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * t)) * g, t0, 1, pan)
def scan_sweep(t0, d=1.0, g=0.035):
    n, t = tq(d); f = 500 * 2 ** (2.2 * t / d)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 18 * t)) * np.sin(np.pi * t / d)
    add(y.astype(np.float32) * g, t0, 1, 0)
    for i in range(6): blip(t0 + 0.12 + i * 0.14, 1500 + 120 * i, 1500 + 120 * i, 0.04, g * 0.7, -0.3 + 0.12 * i)
def tube_tink(t0, g=0.03, pan=0.1):
    n, t = tq(0.05); add((hp(noise(n), 3500) * np.exp(-t * 160) + np.sin(2 * np.pi * 5200 * t) * np.exp(-t * 120) * 0.3).astype(np.float32) * g, t0, 1, pan)
def glass_tap(t0, g=0.06, pan=-0.1):
    tok(t0, g, 520, pan); bell(t0, 1760.0, g * 0.25, pan, 14.0)

# ================================================================ ep03 scene 5: new SFX
def drip(t0, g=0.03, pan=0.0, f0=1500):
    """one water drop on concrete in a big empty garage: a short plip and two fading echoes."""
    for k, (dt, gg) in enumerate(((0, 1.0), (0.19, 0.3), (0.37, 0.12))):
        n, t = tq(0.1); add((np.sin(2 * np.pi * (f0 * t + 3000 * t * t)) * np.exp(-t * 60)).astype(np.float32) * g * gg, t0 + dt, 1, pan * (1 - 0.3 * k))
def snore(t0, g=0.05, pan=-0.3):
    """a deep slow snore: fluttering low noise in (1 s), a soft whistling breath out (0.9 s).  Synthesised, never from a voice."""
    n, t = tq(1.0); fl = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 27 * t + 3 * np.sin(2 * np.pi * 3 * t)))
    add(bp(noise(n), 90, 520) * fl * np.sin(np.pi * t / 1.0) ** 1.3 * g * 2.2, t0, 1, pan)
    n, t = tq(0.9); add((bp(noise(n), 500, 1800) * 0.5 + np.sin(2 * np.pi * (620 - 160 * t) * t) * 0.02) * np.sin(np.pi * t / 0.9) ** 2 * g * 0.5, t0 + 1.15, 1, pan)
def muffle(fn, *a, fc=650, gain=0.6, **k):
    """run an SFX function and low-pass only what it added (a phone ringing inside a pocket)."""
    global FL, FR
    l0, r0 = FL.copy(), FR.copy(); FL[:] = 0; FR[:] = 0; fn(*a, **k)
    dl, dr = onepole(onepole(FL, fc), fc) * gain, onepole(onepole(FR, fc), fc) * gain
    FL[:] = l0 + dl; FR[:] = r0 + dr
def vib(t0, d=0.45, g=0.05, pan=0.1):
    """a phone vibrating in a hand."""
    n, t = tq(d); y = np.tanh(np.sin(2 * np.pi * 165 * t) * 4) * np.minimum(t / 0.01, 1) * np.clip((d - t) / 0.02, 0, 1)
    add(onepole(y.astype(np.float32), 500) * g, t0, 1, pan)
def hangup(t0, g=0.04):
    click(t0, 0.12, 0.1)
    for i in range(3): blip(t0 + 0.18 + i * 0.3, 480, 480, 0.16, g, 0.1)
def brake(t0, d=0.55, g=0.05, pan=0.4):
    """small electric scooter: motor whine coming in and dropping, then a short rubber skid."""
    n, t = tq(1.1); f = 520 - 300 * (t / 1.1) ** 2
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5 + np.tanh(np.sin(2 * np.pi * np.cumsum(f * 0.5) / SR) * 2) * 0.3
    add(onepole((y * np.minimum(t / 0.5, 1) * np.clip((1.1 - t) / 0.15, 0, 1)).astype(np.float32), 1800) * g * 0.6, t0 - 1.0, 1, pan)
    n, t = tq(d); f = 1900 - 500 * t / d
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 43 * t)) * 0.5 + bp(noise(n), 1200, 5000) * 0.6
    add((y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7).astype(np.float32) * g, t0, 1, pan * 0.5)
def rec_stop(t0, g=0.045):
    """the camera stops recording: two soft falling notes (the reverse of the start beep)."""
    blip(t0, 1760, 1760, 0.09, g, 0.2); blip(t0 + 0.13, 1175, 1175, 0.14, g, 0.2)
def shimmer(t0, g=0.02):
    """a very small, high, glassy shimmer (the glint on the lens)."""
    for i, f in enumerate((2637.0, 3136.0, 3951.0, 4699.0)): bell(t0 + i * 0.07, f, g * (1 - 0.15 * i), -0.2 + 0.15 * i, 3.5)

# ================================================================ ep04 scene 5: new SFX
def glitch(t0, d=0.45, g=0.05):
    """the HUD failing: a stutter of bit-crushed noise bursts and falling blips."""
    n, t = tq(d); gate = (np.sin(2 * np.pi * 23 * t) > 0) * (rng.uniform(0, 1, n) < 0.9)
    y = np.round(noise(n) * 3) / 3 * gate; y = y[(np.arange(n) // 9) * 9]
    add(bp(y.astype(np.float32), 600, 5000) * np.clip((d - t) / 0.05, 0, 1) * g, t0, 1, 0)
    for i in range(4): blip(t0 + 0.04 + i * 0.09, 1500 - 260 * i, 1100 - 260 * i, 0.05, g * 0.8, -0.3 + 0.2 * i)
def whap(t0, g=0.4, pan=0.0):
    """a felt slipper flat on something: broad slap, a soft low thump under it."""
    n, t = tq(0.3)
    y = bp(noise(n), 400, 5000) * np.exp(-t * 45) * 0.9 + np.sin(2 * np.pi * (120 * t - 80 * t * t)) * np.exp(-t * 16) * 0.7
    add(np.tanh(y * 2).astype(np.float32) * g, t0, 1, pan)
def tickup(t0, i, g=0.03): blip(t0, 1200 + 140 * i, 1200 + 140 * i, 0.045, g, -0.4)

# ================================================================ ep05 scene 3: new SFX
def bubble(t0, g=0.03, pan=0.0, f0=None):
    f0 = f0 or rng.uniform(130, 300); n, t = tq(0.09)
    add((np.sin(2 * np.pi * (f0 * t + f0 * 4 * t * t)) * np.sin(np.pi * t / 0.09) ** 2).astype(np.float32) * g, t0, 1, pan)
def gurgle(t0, d=1.7, g=0.2):
    """咕——噜——: the stomach gurgle of ep05 scene 2 row 21 (same synthesis: a wandering low tone broken into wet bubbles, sliding down), louder here."""
    n, t = tq(d); u = t / d
    f = 115 - 45 * u + 22 * np.sin(2 * np.pi * 2.3 * t) + 10 * np.sin(2 * np.pi * 7.1 * t)
    am = (0.5 + 0.5 * np.sin(2 * np.pi * (9 + 9 * u) * t + 3 * np.sin(2 * np.pi * 1.7 * t))) ** 2
    y = (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.02) / SR) + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 3.1) / SR)) * am
    y = y * np.sin(np.pi * np.clip(u, 0, 1)) ** 0.6 + onepole(noise(n), 600) * am * 0.25 * np.sin(np.pi * u)
    add(np.tanh(y * 1.3).astype(np.float32) * g, t0, 1, 0)
    for k in range(5): bubble(t0 + d * (0.72 + 0.06 * k), 0.09 * (1 - 0.12 * k), 0.0, 150 - 14 * k)
def walla(t0, t1, g=0.012, seed=3, k_=10):
    """an outdoor crowd at a railing: overlapping voice-band murmurs with speech-rate envelopes, no words."""
    r = np.random.default_rng(seed); n = int((t1 - t0) * SR); t = np.arange(n) / SR; yl = np.zeros(n, np.float32); yr = np.zeros(n, np.float32)
    for k in range(k_):
        fc = r.uniform(300, 1300); v = bp(r.normal(0, 1, n).astype(np.float32), fc * 0.7, fc * 1.6)
        syl = np.clip(np.sin(2 * np.pi * r.uniform(2.6, 4.6) * t + r.uniform(0, 6)) * 0.7 + np.sin(2 * np.pi * r.uniform(0.25, 0.6) * t + r.uniform(0, 6)) * 0.6, 0, None) ** 1.5
        pn = r.uniform(-0.9, 0.9); yl += v * syl * math.sqrt((1 - pn) / 2); yr += v * syl * math.sqrt((1 + pn) / 2)
    return yl * g, yr * g
def mega_eq(x):
    """the keeper's hand megaphone, close: a horn band (about 380-3600 Hz) with a nasal peak, driven into saturation, one short slap off the bamboo."""
    y = bp(bp(x, 380, 3600), 340, 3900); y = y + 0.3 * bp(y, 1300, 2100)
    y = y / max(1e-6, np.abs(y).max()); y = np.tanh(y * 2.4) / np.tanh(2.4)
    out = np.zeros(len(y) + int(0.3 * SR), np.float32); out[:len(y)] += y
    k = int(0.085 * SR); out[k:k + len(y)] += onepole(y, 2200) * 0.16
    return (out / max(1e-6, np.abs(out).max()) * np.abs(x).max() * 0.95).astype(np.float32)
def squeal(t0, g=0.03, d=0.22):
    """megaphone switch-on: a click and a short feedback chirp."""
    click(t0, 0.08, -0.2); n, t = tq(d); f = 2500 + 700 * np.sin(np.pi * t / d)
    add(bp((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2).astype(np.float32), 800, 3500) * g, t0 + 0.03, 1, -0.2)
def crack(t0, g=0.5):
    """咔嚓！ a thick bamboo stalk snapped in a jaw: a crack like a broken bat (sharp split, hollow wooden ring, two splinter ticks)."""
    n, t = tq(0.5)
    y = hp(noise(n), 1200) * np.exp(-t * 70) * 1.0 + np.sin(2 * np.pi * (340 * t - 180 * t * t)) * np.exp(-t * 16) * 0.7 + np.sin(2 * np.pi * 910 * t) * np.exp(-t * 34) * 0.4
    y += bp(noise(n), 300, 1800) * np.exp(-t * 22) * 0.5
    add(np.tanh(y * 2.2).astype(np.float32) * g, t0, 1, 0.1)
    for dt, gg in ((0.07, 0.5), (0.13, 0.3)):
        n, t = tq(0.05); add((hp(noise(n), 2500) * np.exp(-t * 130)).astype(np.float32) * g * gg, t0 + dt, 1, 0.2)
def bamboo_drop(t0, g=0.12, pan=-0.3):
    """a bundle of bamboo dropped on a heap of bamboo: a handful of hollow knocks."""
    for i in range(7):
        n, t = tq(0.16); f0 = rng.uniform(330, 760)
        y = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 42) * 0.7 + np.sin(2 * np.pi * f0 * 2.6 * t) * np.exp(-t * 60) * 0.3 + bp(noise(n), 900, 4500) * np.exp(-t * 95) * 0.4
        add(y.astype(np.float32) * g * rng.uniform(0.4, 1.0), t0 + i * 0.045 + rng.uniform(0, 0.03), 1, pan + rng.uniform(-0.2, 0.2))
    rustle(t0, 0.4, 0.04, pan)
def aww(t0, g=0.05, d=1.1):
    """the crowd goes "aww": seven synthetic voices (glottal pulse trains through fixed "aw" formants), each sliding down.  Synthesised, never a voice line."""
    r = np.random.default_rng(21)
    for k in range(7):
        dd = d * r.uniform(0.8, 1.1); n = int(dd * SR); t = np.arange(n) / SR; u = t / dd
        f0 = (r.uniform(215, 330) if k < 5 else r.uniform(120, 160)) * (1.06 - 0.22 * u) * (1 + 0.012 * np.sin(2 * np.pi * r.uniform(4.5, 6) * t))
        ph = np.cumsum(f0 / SR) % 1.0
        gl = np.where(ph < 0.45, 0.5 - 0.5 * np.cos(np.pi * ph / 0.45), np.clip(np.cos(np.pi * (ph - 0.45) / 0.36), 0, None)); gl = np.diff(gl, prepend=0)
        src = gl / np.abs(gl).max() + r.normal(0, 1, n) * 0.05
        y = np.zeros(n)
        for fc, bw, gn in ((590, 110, 1.0), (880, 120, 0.8), (2500, 220, 0.25)):
            rr = math.exp(-math.pi * bw / SR); c = 2 * rr * math.cos(2 * math.pi * fc / SR)
            y += gn * lfilter([1 - rr], [1, -c, rr * rr], src)
        e = np.minimum(t / 0.12, 1) * np.clip((dd - t) / 0.35, 0, 1) ** 1.5
        add((y / np.abs(y).max() * e).astype(np.float32) * g * r.uniform(0.6, 1.0), t0 + r.uniform(0, 0.12), 1, r.uniform(-0.8, 0.8))
def shutter(t0, g=0.03, pan=0.0):
    click(t0, g, pan); click(t0 + 0.05, g * 0.7, pan)

# ================================================================ ep06 scene 2: new SFX
def creak(t0, d=0.9, g=0.05, pan=0.0, f0=210):
    """a rope bridge taking weight: a stick-slip groan of wood on chain."""
    n, t = tq(d); f = f0 * (1 + 0.35 * np.sin(np.pi * t / d) + 0.05 * np.sin(2 * np.pi * 9 * t)); ph = np.cumsum(f * 0.11) / SR
    saw = 2 * (ph % 1.0) - 1; y = bp((np.diff(saw, prepend=0) < -0.5).astype(np.float32) * 14, 180, 1500) + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 2.3) / SR) * np.sin(2 * np.pi * np.cumsum(f * 0.11) / SR) ** 2
    add((y * np.sin(np.pi * t / d) ** 0.8).astype(np.float32) * g, t0, 1, pan)
def screech(t0, d=0.4, g=0.05, pan=0.0, f0=1250):
    """a macaque's scream: a rough, fast-fluttered harmonic tone that breaks and falls.  Synthesised."""
    n, t = tq(d); u = t / d; f = f0 * (0.8 + 0.5 * np.sin(np.pi * u ** 0.7) - 0.25 * u) * (1 + 0.05 * np.sin(2 * np.pi * 34 * t) + 0.02 * onepole(noise(n), 200) * 8)
    ph = 2 * np.pi * np.cumsum(f) / SR; y = sum(np.sin(k * ph) / k ** 0.6 for k in (1, 2, 3, 4)) * (0.6 + 0.4 * np.sin(2 * np.pi * 61 * t)) + bp(noise(n), 1500, 6000) * 0.8
    add(bp((np.tanh(y * 1.2) * np.minimum(t / 0.02, 1) * np.clip((d - t) / 0.08, 0, 1)).astype(np.float32), 700, 7000) * g, t0, 1, pan)
def chatter(t0, k=5, g=0.03, pan=0.0, f0=620):
    """a run of short "uk-uk-uk" barks."""
    for i in range(k):
        n, t = tq(0.085); f = f0 * rng.uniform(0.9, 1.15) * (1.25 - 0.5 * t / 0.085); ph = 2 * np.pi * np.cumsum(f) / SR
        y = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph) + bp(noise(n), 800, 3000) * 0.4) * np.sin(np.pi * t / 0.085)
        add(np.tanh(y).astype(np.float32) * g * rng.uniform(0.6, 1), t0 + i * rng.uniform(0.11, 0.15), 1, pan)
def growl(t0, d=0.9, g=0.08, pan=0.0):
    """老六 at arm's length: a low open-mouthed threat."""
    n, t = tq(d); f = 105 + 25 * np.sin(np.pi * t / d); ph = 2 * np.pi * np.cumsum(f) / SR; y = np.tanh(sum(np.sin(k * ph) / k for k in range(1, 9)) * (0.55 + 0.45 * np.sin(2 * np.pi * 27 * t)) * 1.6) + bp(noise(n), 500, 2600) * 0.5
    add(bp((y * np.sin(np.pi * t / d) ** 0.6).astype(np.float32), 90, 3200) * g, t0, 1, pan)
def shriek(t0, g=0.02, pan=0.5):
    """a tourist, far down the bridge."""
    n, t = tq(0.7); f = 900 + 500 * np.sin(np.pi * np.clip(t / 0.5, 0, 1)); y = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
    for dt, gg in ((0, 1), (0.21, 0.3), (0.43, 0.12)): add(onepole((y * np.sin(np.pi * t / 0.7)).astype(np.float32), 2600) * g * gg, t0 + dt, 1, pan)
def chain(t0, g=0.05, n_=6, pan=0.0, d=0.35):
    for i in range(n_):
        n, t = tq(0.25); f = rng.uniform(700, 1500); y = sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * dc) * a_ for r, a_, dc in ((1, 1, 26), (2.3, .5, 34), (3.9, .3, 50)))
        add(y.astype(np.float32) * g * rng.uniform(0.3, 1), t0 + rng.uniform(0, d), 1, pan + rng.uniform(-0.2, 0.2))
def startup(t0, g=0.05):
    """Lantern's start-up chime (four rising bells)."""
    for i, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)): bell(t0 + i * 0.13, f, g, -0.15 + 0.1 * i, 3.0)
def slingshot(t0, g=0.05):
    n, t = tq(0.5); f = 160 + 260 * t / 0.5; add(((np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.sin(2 * np.pi * 31 * t) > 0) * 0.4 + bp(noise(n), 700, 2500) * 0.2) * np.sin(np.pi * t / 0.5)).astype(np.float32) * g, t0, 1, -0.1)


# ================================================================ copied from ep05/scene4/scripts/audio.py (yesterday's crash is the same shatter(), same gains)
def breath(t0, d=0.6, g=0.05, out=True, pan=0.0, lo=500, hi=2600):
    """one breath of air through an open mouth: band-limited noise; exhale = fast attack, long fall; inhale = slow rise, brighter."""
    g *= 0.30                                  # hiss reads as wind: Logan's second note, Dec 30
    n, t = tq(d)
    e = (np.minimum(t / 0.05, 1) * np.exp(-t / (d * 0.38))) if out else (np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6)
    y = bp(noise(n), lo if out else lo * 1.5, hi if out else hi * 1.6) * e
    add((y * g).astype(np.float32), t0, 1, pan)
def pant(t0, n_=3, period=1.15, g=0.05, pan=0.0):
    for i in range(n_): breath(t0 + i * period, 0.42, g * 0.8, False, pan); breath(t0 + i * period + 0.48, 0.55, g, True, pan)
def cloth(t0, d=0.3, g=0.05, pan=0.0):
    n, t = tq(d); add(bp(noise(n), 900, 5000) * np.sin(np.pi * t / d) ** 0.8 * (0.6 + 0.4 * np.sin(2 * np.pi * 19 * t)) * g, t0, 1, pan)
def scuff(t0, g=0.06, pan=0.0):
    g *= 0.60                                  # hiss reads as wind: Logan's second note, Dec 30
    n, t = tq(0.16); add(bp(noise(n), 1200, 6000) * np.exp(-t * 22) * np.minimum(t / 0.01, 1) * g, t0, 1, pan); step(t0, g * 0.8, pan, 120)
def crack5(t0, g=0.3, pan=0.0):
    """concrete cracking: a sharp dry snap, then a run of small crumbling grains."""
    n, t = tq(0.12); add(np.tanh(hp(noise(n), 900) * np.exp(-t * 60) * 2.5).astype(np.float32) * g, t0, 1, pan)
    n, t = tq(0.9); gr = (rng.uniform(0, 1, n) < 0.012 * np.exp(-t * 3)).astype(np.float32) * rng.uniform(0.3, 1, n).astype(np.float32)
    add(bp(gr * 9, 700, 5000) * g * 0.5, t0 + 0.05, 1, pan)
def bodyslam(t0, g=1.0, pan=0.0):
    boom(t0, 0.5 * g, 55); thud(t0, 2.2 * g, pan); hit(t0 + 0.005, 0.22 * g, 82)
def runsteps(t0, t1, period=0.19, g=1.0, pan=0.0, g1=None, hard=True):
    """running feet on a paved path: quick alternating steps; g -> g1 across the run (receding or arriving)."""
    k = 0; t_ = t0
    while t_ < t1:
        u = (t_ - t0) / max(0.01, t1 - t0); gg = g + ((g1 if g1 is not None else g) - g) * u; p_ = pan + (0.18 if k % 2 else -0.18)
        step(t_, 0.11 * gg, p_, 150 if k % 2 else 170)
        if hard: scuff(t_ + 0.02, 0.035 * gg, p_)
        t_ += period * rng.uniform(0.94, 1.06); k += 1
def shatter(t0, g=1.0, pan=0.0):
    """a plastic ring light hitting stone: one dry crack, a metal stand clanging, bits skittering."""
    crack5(t0, 0.4 * g, pan); bell(t0 + 0.01, 410.0, 0.07 * g, pan, 7.0); bell(t0 + 0.02, 1130.0, 0.04 * g, pan + 0.1, 9.0); bell(t0 + 0.16, 620.0, 0.03 * g, pan, 9.0)
    for i in range(16): tube_tink(t0 + 0.05 + rng.uniform(0, 0.8) ** 1.5, 0.05 * g * rng.uniform(0.4, 1), pan + rng.uniform(-0.5, 0.5))
    for i in range(6): tok(t0 + 0.1 + i * 0.1 + rng.uniform(0, 0.04), 0.07 * g * (1 - i / 8), 700 + rng.uniform(-150, 300), pan + rng.uniform(-0.3, 0.3))
def doorslam(t0, g=1.0, pan=0.2):
    boom(t0, 0.32 * g, 70); knock(t0, 0.7 * g, pan); thud(t0 + 0.005, 1.2 * g, pan); click(t0 + 0.09, 0.1 * g, pan); click(t0 + 0.33, 0.12 * g, pan)   # the slam, the frame, the bolt
def swish(t0, g=0.2, pan=0.0, d=0.22):
    """a limb cutting the air: a narrow fast band sweep."""
    g *= 0.45                                  # hiss reads as wind: Logan's second note, Dec 30
    n, t = tq(d); u = t / d; y = np.zeros(n, np.float32)
    for lo, hi, a_, b_ in ((900, 2600, 0.0, 0.55), (2000, 6000, 0.25, 0.85), (4000, 11000, 0.5, 1.0)):
        y += bp(noise(n), lo, hi) * np.exp(-((u - (a_ + b_) / 2) / 0.22) ** 2)
    add((y * g).astype(np.float32), t0, 1, pan)
def tumble_down(t0, n_=7, g=0.8):
    """a man going back down twelve steps: a run of body thuds getting closer together."""
    x = t0
    for i in range(n_): thud(x, g * (1 - 0.07 * i), 0.2 - 0.06 * i); cloth(x, 0.14, 0.07, 0.0); x += 0.13 - 0.008 * i
def bonk(t0, g=0.5):
    """咚！ a forehead on old timber: a hollow low knock with a short ring."""
    n, t = tq(0.7); y = np.sin(2 * np.pi * (150 * t - 40 * t * t)) * np.exp(-t * 11) + 0.6 * np.sin(2 * np.pi * 297 * t) * np.exp(-t * 17) + 0.3 * np.sin(2 * np.pi * 612 * t) * np.exp(-t * 30) + bp(noise(n), 500, 3500) * np.exp(-t * 90) * 0.7
    add(np.tanh(y * 1.8).astype(np.float32) * g, t0, 1, 0)
def oof(t0, g=0.12, pan=0.0, f=170):
    """the air going out of a man: a short blown "hff" with a little chest tone.  Synthesised."""
    n, t = tq(0.42); add(((bp(noise(n), 350, 2400) * np.exp(-t * 8) + np.sin(2 * np.pi * (f * t - 90 * t * t)) * np.exp(-t * 14) * 0.35) * np.minimum(t / 0.012, 1)).astype(np.float32) * g, t0, 1, pan)
def feet(t0, t1, g=1.0, pan=0.0, per=BT / 2, g1=None):
    """his running feet, on the eighth notes of the cue."""
    k = 0; x = t0
    while x < t1 - 0.03:
        gg = g + ((g if g1 is None else g1) - g) * (x - t0) / max(0.01, t1 - t0); step(x, 0.15 * gg, pan + (0.12 if k % 2 else -0.12), 150 if k % 2 else 175); scuff(x + 0.015, 0.05 * gg, pan); k += 1; x = t0 + k * per
def panting(t0, t1, g=0.05, pan=0.0, per=BT * 2):
    x = t0
    while x < t1 - 0.2: breath(x, 0.24, g * 0.8, False, pan); breath(x + per * 0.45, 0.3, g, True, pan); x += per

# ---------------------------------------------------------------- dialogue, dry
VG = {'05': 3.0, '08': 9.0, '16': 9.5, '17': 7.5}                               # dB: the quiet voices up to the shouted ones
for lid in L: vadd(load(AU + lid + '.wav'), L[lid], 10 ** (VG.get(lid, 0) / 20))
# ---------------------------------------------------------------- ambience: cedar forest, wind, a far stream; it stops for nobody
wind = bp(noise(N), 180, 800) * 0.011 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.09 * tt + 1)); leaf = hp(onepole(noise(N), 7000), 2500) * 0.0022 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.17 * tt))
add(0.56 * (wind + leaf).astype(np.float32), 0, 1.6, 0.1)
br = np.random.default_rng(6); tb = 0.9
while tb < STAT0:                                                             # the troop, up in the trees
    if not (BONK - 0.1 < tb < BACK0 + 0.6 or BEAM0 - 0.4 < tb < TURN0 or RUN17 - 0.4 < tb < DUCK0): (chatter(tb, int(br.integers(3, 7)), 0.020 + 0.012 * br.uniform(), br.uniform(-0.9, 0.9), br.uniform(500, 760)) if br.uniform() < 0.6 else screech(tb, br.uniform(0.25, 0.5), 0.020, br.uniform(-0.9, 0.9), br.uniform(1000, 1500)))
    tb += br.uniform(1.3, 2.6)
# ---------------------------------------------------------------- cue sheet
feet(0.0, POV2, 1.0, 0.1); runsteps(0.05, POV2, 0.2, 0.5, -0.5); panting(0.1, POV2, 0.06, 0.1); screech(0.35, 0.5, 0.085, 0.7); chatter(1.6, 5, 0.06, 0.7); whoosh(0.0, 0.4, 0.09, 400, 6000, 0.3)            # 1
feet(POV2, MPOV, 1.1, 0.0); panting(POV2, MPOV, 0.17); screech(POV2 + 0.7, 0.4, 0.05, 0.3)                                                                      # 2: his breathing, close
feet(MPOV, NMISS, 0.5); ding(HUD3, 0.075); scan_sweep(HUD3 + 0.1, 0.4, 0.022); ding(ADV3, 0.085); blip(ADV3 + 0.12, 1300, 1900, 0.08, 0.05, -0.3)                  # 3: a helpful ping
for k in range(3): blip(MPOV + 1.35 + k * BT, 1500 + 150 * k, 1500 + 150 * k, 0.05, 0.035, -0.3)
whoosh(NMISS - 0.18, 0.3, 0.32, 400, 7000, -0.3); knock(NMISS + 0.05, 0.4, -0.3); rustle(NMISS + 0.07, 0.6, 0.14, -0.2); screech(NMISS + 0.25, 0.5, 0.10, 0.3, 1400)       # 4
swish(NLOG - 0.1, 0.35, 0.2); cloth(NLOG, 0.3, 0.16); jingle(NLOG + 0.02, 0.03, 6, 0.3, 0.2); scuff(NLOG + 0.05, 0.16); scuff(NLOG + 0.2, 0.10); panting(NLOG + 0.35, SORRY0, 0.10)
tok(SORRY0 + 0.02, 0.06, 700, -0.3); cloth(L['05'] + wt('05', '不是') - 0.05, 0.2, 0.08)                                                                         # 5
panting(GPOV, GIVE0, 0.10); whoosh(GPOV + 0.35, 0.3, 0.08, 500, 5000, 0.2); tok(GIVE0 + 0.03, 0.12, 640, 0.2); jingle(GIVE0 + 0.04, 0.03, 5, 0.2, 0.2)              # 6
feet(LEFT0, FLIGHT0, 0.8, 0.3, g1=0.5); whoosh(LEFT0, 0.35, 0.10, 400, 5000, 0.3)
feet(FLIGHT0, BEAM0, 1.0, -0.1); panting(FLIGHT0, BEAM0, 0.08); screech(FLIGHT0 + 0.5, 0.4, 0.05, 0.2)                                                           # 7
feet(BEAM0, L['08'] - 0.05, 0.9); feet(end('08') + 0.05, TURN0, 0.8); feet(TURN0, BONK, 1.2); whoosh(BONK - 0.45, 0.45, 0.16, 300, 4000, 0.0)                                                                 # 8-9
bonk(BONK, 0.85); boom(BONK, 0.35, 58); hit(BONK + 0.01, 0.16, 90); tumble_down(BONK + 0.2, 6, 1.0); bodyslam(BACK0 + 0.42, 0.55); oof(BACK0 + 0.45, 0.16)           # 10
pop(CARD10, 0.10, -0.3); buzz(CARD10 + 0.55, 0.045, 0.2)
for i in range(3): chime(BACK0 + 1.0 + i * 0.45, 0.012, notes=(2637.0, 3136.0), pan=0.3 * (-1) ** i)
munch(BAI0 + 0.05, BAI0 + 0.75, 2.2, 3.2, 0.0)                                                                                                                  # he chews, and stops
feet(BAI0 + 0.5, TIE0, 0.4, -0.5, 0.17, 1.0); feet(TIE0, SWAY0, 1.1, 0.0, 0.17, 0.35); whoosh(TIE0 - 0.05, 0.4, 0.18, 400, 6000, 0.2); chatter(TIE0 + 0.1, 6, 0.07, -0.6); rustle(TIE0 + 0.15, 0.5, 0.08, -0.6)       # 11
panting(SWAY0, SPRAWL0, 0.12); runsteps(SWAY0 + 0.2, SPRAWL0, 0.21, 0.4, -0.2, 1.9); scuff(SWAY0 + 0.5, 0.08)                                                    # 12: heavy feet arriving
for k in range(6): thud(PPOV + k * 0.125, 0.35 + 0.12 * k, 0.0)
swish(SPRAWL0 - 0.12, 0.35); bodyslam(SPRAWL0 + 0.01, 1.05); slap(SPRAWL0 + 0.02, 0.30); oof(SPRAWL0 + 0.05, 0.42, -0.1, 150); oof(SPRAWL0 + 0.16, 0.30, 0.2, 120); scuff(SPRAWL0 + 0.03, 0.22, 0.4); scuff(SPRAWL0 + 0.25, 0.12, 0.4)      # 13
panting(SPRAWL0 + 0.95, OH0, 0.09, 0.0, 0.7)
for k in range(5): thud(PAT0 + 0.02 + k * BT, 0.35, 0.2); cloth(PAT0 + 0.02 + k * BT, 0.1, 0.05, 0.2)                                                            # 15: pats
oof(FING0 + 0.02, 0.06)                                                                                                                                         # 16
a_ = L['16'] + wt('16', '七十八') + 0.5
for k in range(8): paper_slide(a_ + 0.05 + k * 0.09, 0.07, 0.10, 0.4)                                                                                            # his pen
whoosh(COB0 - 0.02, 0.22, 0.07, 600, 5000, 0.0); tok(COBHIT, 0.42, 520, 0.0); tok(COBHIT + 0.36, 0.13, 640, 0.4); tok(COBHIT + 0.52, 0.09, 700, 0.5); boing(COBHIT + 0.02, 0.05, 0.0, 330)
chatter(ROOF0 + 0.1, 7, 0.12, 0.0, 560); screech(ROOF0 + 0.95, 0.5, 0.11, 0.0)
feet(RUN17, DUCK0, 0.55); feet(DUCK0, BONK2, 1.1, 0.0, g1=0.7); whoosh(DUCK0 - 0.08, 0.4, 0.22, 300, 6000, 0.0)                                                    # 17
pop(CARD17, 0.12, -0.3); pop(COUNT17, 0.09, 0.3); bell(TICK17, 1568.0, 0.10, 0.2, 3.0); bell(TICK17 + 0.09, 2093.0, 0.11, 0.2, 3.0)                               # the ear card's tick: warm, not Lantern's ping
bonk(BONK2, 0.80); boom(BONK2, 0.3, 58); whoosh(BONK2 + 0.05, 0.6, 0.12, 500, 5000, -0.4); oof(BONK2 + 0.08, 0.2, 0.4, 210); runsteps(SBEAM, SHOW0, 0.2, 1.2, -0.3); tumble_down(SBEAM + 0.8, 5, 0.6); jingle(SBEAM + 0.7, 0.04, 6, -0.5, 0.3)         # 18
whoosh(SHOW0 + 0.6, 0.5, 0.06, 500, 6000, 0.5); screech(SHOW0 + 0.7, 0.4, 0.035, 0.5)                                                                             # 19
feet(RINGP, LEAP0, 1.3); panting(RINGP, LEAP0, 0.10); shimmer(RINGP, 0.05)                                                                                      # 20
whoosh(LEAP0 - 0.06, 0.8, 0.42, 250, 7000, 0.1); cloth(LEAP0 + 0.1, 0.5, 0.16, 0.2); cloth(LEAP0 + 0.5, 0.3, 0.10, 0.3)                                           # 21
thud(LAND0 + 0.01, 0.9, 0.2); feet(LAND0 + 0.1, LFACE, 1.2, 0.2, g1=0.6); twinkle(LAND0 + 0.12, 0.018, 3)
feet(LFACE, ARR0, 0.35, 0.5, g1=0.12); runsteps(LFACE + 0.6, ARR0, 0.19, 0.4, -0.6, 1.5)                                                                         # 22
whoosh(ARR0 - 0.05, 0.75, 0.34, 200, 7000, -0.2); cloth(ARR0 + 0.05, 0.3, 0.12, -0.2)                                                                           # 23
bodyslam(DOWN0, 0.8, 0.1); shatter(DOWN0 + 0.02, 1.0, 0.1); boom(DOWN0 + 0.02, 0.25, 50); oof(DOWN0 + 0.08, 0.2, 0.1)
pop(CARD23, 0.10, -0.3); coin(CARD23 + 0.25, 0.06, -0.3); coin(CARD23 + 0.6, 0.07, -0.3)
feet(STAT0, DIVE0, 0.7, 0.0, g1=0.5); chain(STAT0 + 0.1, 0.05, 8, 0.6, 0.9); thud(STAT0 + 0.06, 0.6, 0.5); screech(STAT0 + 1.55, 0.45, 0.07, 0.6)                   # 25
hm_ = int((DOOR - STAT0) * SR); t_h = np.arange(hm_) / SR; add((onepole(np.tanh(np.sin(2 * np.pi * 98 * t_h) * 2).astype(np.float32), 500) * 0.022 * np.minimum(t_h / 0.3, 1)).astype(np.float32), STAT0, 1, 0.4)      # the winch
whoosh(DIVE0 - 0.05, 1.1, 0.40, 250, 6000, 0.1); cloth(DIVE0 + 0.1, 0.5, 0.14); bell(DIVE0 + 0.25, 1046.5, 0.06, 0.4, 6.0); bell(DIVE0 + 0.5, 1046.5, 0.06, 0.4, 6.0)    # the doors' warning bell
doorslam(DOOR, 1.5, 0.3); knock(DOOR + 0.05, 0.4, 0.3)

# ---------------------------------------------------------------- premix: limit FX vs speech
def rms_win(x, w=0.4):
    k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
v_peak = np.abs(voice).max(); vr = rms_win(voice); v_rms = np.percentile(vr[vr > 1e-3], 95)
fx = np.stack([FL, FR], 1)
fd_ = np.zeros(N, np.float32)                                                 # effects lean back 5 dB under a line
for k_ in L: fd_ = np.maximum(fd_, np.interp(tt, [L[k_] - 0.08, L[k_], end(k_), end(k_) + 0.15], [0, 1, 1, 0]).astype(np.float32))
fx *= (10 ** (-5 * fd_ / 20))[:, None]
f_rms = rms_win(fx.mean(1)).max()
lim = v_rms * 10 ** (6 / 20)
if f_rms > lim: fx *= lim / f_rms
fw_ = rms_win(fx.mean(1), 0.12); fw_ = np.pad(fw_, (int(0.06 * SR), len(fx) - len(fw_) - int(0.06 * SR)), 'edge'); lg_ = np.minimum(1, v_rms * 10 ** (1 / 20) / fw_); k_ = int(0.03 * SR); lg_ = np.convolve(lg_, np.ones(k_) / k_, 'same'); fx *= lg_[:, None]      # background note, Dec 30: no single effect louder than the voices
ceil = v_peak * 10 ** (6 / 20)
fx = np.tanh(fx / ceil) * ceil
NT = int(T_END * SR)
edge = np.clip(np.minimum(tt / 0.004, (T_END - tt) / 0.01), 0, 1)[:, None]     # the scene ends on a hard cut
dry = ((fx + voice[:, None]) * edge)[:NT]
dry = dry / np.abs(dry).max() * 0.5
vo = (voice * edge[:, 0])[:NT]

# ---------------------------------------------------------------- music (ep01/music synth + score)
sys.path.insert(0, E1 + 'music')
import score as SC
import synth as SY
def lvl(x): return SY.level_db(x)
music = np.zeros((NT, 2), np.float32)
def place(x, t0, dur, level, fade_in=0.4, end='cut', tail=0.0):
    x = SY.shelf(SY.filt(x, 40.0, 16000.0), 70.0, -7.0, 1.0)
    nd = int(dur * SR); g = 10 ** ((level - lvl(x[:nd])) / 20); g = min(g, 0.6 / max(1e-6, float(np.abs(x).max()))); x = x * g
    t = np.arange(len(x)) / SR
    if end == 'tape': x = SY.tapestop(x, dur - 0.45, 0.45); x[nd:] = 0
    elif end == 'ring': x = x * np.clip((dur + tail - t) / max(tail, 0.05), 0, 1)[:, None] ** 2
    else: x = x * np.clip((dur - t) / 0.025, 0, 1)[:, None]
    x = x * np.clip(t / max(fade_in, 0.005), 0, 1)[:, None]
    k0 = int(t0 * SR); n = min(len(x), NT - k0); music[k0:k0 + n] += x[:n]
D_LVL = lvl(dry)                                           # reference: the dry mix sits at D_LVL; cue levels are relative to it
# The chase cue goes straight on from scene 2: bar 9 (= bar 1 of the 4-bar cycle, Dm) on frame 1, same generator and EQ (chase_music.py), at the level it had when scene 2 cut (HAND), with scene 2's own
# ring-out under the first moments.  Accents on the two beam hits' bar lines, the sprawl and the crash.  At DOOR, one beat into a bar, it stops dead.
HAND = json.load(open(E + 'scene2/audio/scene2.chase_handoff.json')); GPREV = float(open(AU + 'final_gain.txt').read()) if os.path.exists(AU + 'final_gain.txt') else 1.0
nb_ = int(math.ceil(T_END / BAR)) + 1
ch_ = SC.st_fight(nb_ * BAR, {'bpm': BPM}, {'hits': [BONK, SPRAWL0, DOWN0]}); ch_ = SY.shelf(SY.filt(ch_, 40.0, 16000.0), 70.0, -7.0, 1.0); ch_ = SY.shelf(ch_, 2500.0, -3.0, 1.0)
CH_G = HAND['linear_gain_on_chase()'] / GPREV; n_ = min(len(ch_), NT); music[:n_] += ch_[:n_] * CH_G
w_ = wave.open(E + 'scene2/audio/scene2.chase_tail.wav'); tl_ = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768 / GPREV; m_ = min(len(tl_), NT); music[:m_] += tl_[:m_]
tN = np.arange(NT) / SR
music *= (10 ** (-6.0 * np.interp(tN, [BACK0, BACK0 + 0.3, TIE0 - 0.4, TIE0], [0, 1, 1, 0]) / 20))[:, None].astype(np.float32)      # it leans back while he lies there
music[int(DOOR * SR):] = 0; kd_ = int(0.004 * SR); music[int(DOOR * SR) - kd_:int(DOOR * SR)] *= np.linspace(1, 0, kd_)[:, None].astype(np.float32)
raw_music = music.copy()
# ducking: 6 dB under every spoken line (0.25 s in, 0.45 s out), then a hard guarantee of >= 13 dB under the dialogue+SFX stem in each line
LINES = [(L[k] - 0.05, L[k] + speech_end(k) + 0.1) for k in L]
tN = np.arange(NT) / SR; mask = np.zeros(NT, np.float32)
for a, b in LINES: mask = np.maximum(mask, np.interp(tN, [a - 0.25, a, b, b + 0.45], [0, 1, 1, 0]).astype(np.float32))
music = music * (10 ** (-6 * mask / 20))[:, None]
MARGIN = 13.0; rep = []
for _ in range(2):
    for a, b in LINES:
        ka, kb = max(0, int(a * SR)), min(NT, int(b * SR))
        d = lvl(dry[ka:kb]); m = lvl(music[ka:kb])
        if m > d - MARGIN + 0.05:
            music *= (10 ** ((d - MARGIN - m) * np.interp(tN, [a - 0.3, a - 0.05, b + 0.1, b + 0.5], [0, 1, 1, 0]) / 20))[:, None].astype(np.float32)
for kname, (a, b) in zip(L, LINES):
    ka, kb = max(0, int(a * SR)), min(NT, int(b * SR)); rep.append((kname, round(lvl(dry[ka:kb]) - lvl(music[ka:kb]), 1)))
music *= np.clip((NT - np.arange(NT)) / (0.002 * SR), 0, 1)[:, None].astype(np.float32)      # 2 ms only: a click guard, not a fade
music *= 10 ** (-8 / 20)                    # background note, Dec 30.  Scenes 2 and 3 share the chase cue: keep this the same in both
mix = dry + music

# ---------------------------------------------------------------- normalise to -16 LUFS (same linear gain applied to the stems)
out = sys.argv[1]; base = out[:-4]
def wr(p, x):
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
tmp = base + '.premix.wav'; wr(tmp, mix)
st = subprocess.run(['ffmpeg', '-hide_banner', '-i', tmp, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(st[st.rindex('{'):st.rindex('}') + 1])
gain = 10 ** ((-16.0 - float(js['input_i'])) / 20)
pk = np.abs(mix).max() * gain; ceil_ = 10 ** (-3.8 / 20)
def soft(x):   # transparent below -4 dBFS, tanh knee above, never over -1.6 dBFS
    th = 10 ** (-6 / 20); a = np.abs(x); y = np.where(a <= th, a, th + (ceil_ - th) * np.tanh((a - th) / (ceil_ - th)))
    return np.sign(x) * y
from scipy.signal import resample_poly
def soft4(x): return resample_poly(soft(resample_poly(x, 4, 1, axis=0)), 1, 4, axis=0).astype(np.float32)      # 4x oversampled, so the true peak is held too
wr(out, soft4(mix * gain)); wr(base + '.sfx_dialogue.wav', soft4(dry * gain)); wr(base + '.music.wav', music * gain)
wr(base + '.music_unducked.wav', raw_music * gain)
os.remove(tmp)
st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s_ = st[st.rfind('Summary:'):]
print('audio', out, round(T_END, 2), 's; pre-gain peak', round(20 * math.log10(pk), 1), 'dBFS')
print(' '.join(x.strip() for x in s_.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x))
print('dialogue+SFX minus music, dB, per line:', rep, ' min', min(r[1] for r in rep))
json.dump({'lufs_target': -16, 'gain_db': round(20 * math.log10(gain), 2), 'margin_db_per_line': rep, 'summary': s_}, open(base + '.report.json', 'w'), ensure_ascii=False, indent=1)

open(AU + 'final_gain.txt', 'w').write(repr(float(gain))); print('music gain now', CH_G * gain, 'wanted', HAND['linear_gain_on_chase()'], ' premix level of music', lvl(raw_music), 'dry', D_LVL)
