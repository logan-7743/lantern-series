# Ep08 scene 9 (十天) sound design (copied from ep06/scene8/scripts/audio.py): TTS dialogue + procedurally synthesised ambience / foley / anime SFX (numpy + scipy, no samples),
# plus a light score built with ep01/music/synth.py + score.py (numpy only), ducked >= 12 dB under dialogue.
# Writes OUT.wav (full mix, -16 LUFS) and, next to it, <name>.sfx_dialogue.wav (music-free stem, same gain) and <name>.music.wav (ducked music stem).
# SFX palette copied from ep02/scene8/scripts/audio.py (itself from ep01/scene6).   usage: audio.py OUT.wav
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
    g *= 0.60                                                            # hiss reads as wind (brief)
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

def formant(src, F):
    y = np.zeros(len(src))
    for fc, bw, gn in F:
        rr = math.exp(-math.pi * bw / SR); c = 2 * rr * math.cos(2 * math.pi * fc / SR); y += gn * lfilter([1 - rr], [1, -c, rr * rr], src)
    return y / (np.abs(y).max() + 1e-9)
def pulse(f0):
    ph = np.cumsum(f0 / SR) % 1.0; gl = np.where(ph < 0.4, 0.5 - 0.5 * np.cos(np.pi * ph / 0.4), np.clip(np.cos(np.pi * (ph - 0.4) / 0.3), 0, None)); return np.diff(gl, prepend=0)
def coo(t0, g=0.03, pan=0.0, f=520, d=0.42):
    """a macaque's contact call, "ooh": a clear tone that rises, bends and falls.  Synthesised."""
    n, t = tq(d); u = t / d; f0 = f * (0.82 + 0.42 * np.sin(np.pi * u ** 0.8)) * (1 + 0.012 * np.sin(2 * np.pi * 9 * t))
    y = formant(pulse(f0) + rng.normal(0, 0.004, n), ((620, 160, 1.0), (1250, 220, 0.5), (3100, 400, 0.12))); add((y * np.minimum(t / 0.05, 1) * np.clip((d - t) / 0.12, 0, 1)).astype(np.float32) * g, t0, 1, pan)
def bark(t0, g=0.05, pan=0.0, f=330, d=0.13):
    """a macaque's short rough alarm bark, "kra"."""
    n, t = tq(d); f0 = f * (1.25 - 0.5 * t / d) * (1 + 0.25 * np.sign(np.sin(2 * np.pi * 62 * t)))
    y = formant(pulse(f0) + rng.normal(0, 0.03, n), ((950, 220, 1.0), (1900, 300, 0.7), (3300, 500, 0.35))); add((np.tanh(y * 2.4) * np.minimum(t / 0.006, 1) * np.exp(-t * 11)).astype(np.float32) * g, t0, 1, pan)
def growl(t0, d=1.4, g=0.14, pan=0.0):
    """the big male on the ridge: a slow, wet, low rattle that swells as the lip goes up."""
    n, t = tq(d); f0 = 74 * (1 + 0.10 * np.sin(2 * np.pi * 1.1 * t)) * (1 + 0.05 * rng.normal(0, 1, n).cumsum() / math.sqrt(n)); am = 0.55 + 0.45 * np.sin(2 * np.pi * 23 * t)
    y = formant(pulse(f0) * am + rng.normal(0, 0.012, n), ((330, 90, 1.0), (720, 160, 0.6), (1500, 300, 0.22))); add((np.tanh(y * 1.8) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7).astype(np.float32) * g, t0, 1, pan)
def sad_ping(t0, g=0.05, pan=-0.3):
    for i, f in enumerate((1175.0, 880.0)): bell(t0 + i * 0.16, f, g * (1 - 0.2 * i), pan, 4.0)

# ================================================================ Ep08 scene 9: new SFX
def cwind(t0, t1, g=0.05, seed=2, fc=(250, 1400)):
    """wind: slowly swelling band noise with a whistling edge, decorrelated left / right."""
    n = int((t1 - t0) * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    out = []
    for c in (0, 1):
        x = r.normal(0, 1, n).astype(np.float32); e = 0.65 + 0.25 * np.sin(2 * np.pi * 0.45 * t + c) + 0.10 * np.sin(2 * np.pi * 1.3 * t + 2 * c)
        w = bp(x, *fc) * e + bp(bp(x, 900, 1500), 950, 1400) * 0.8 * np.clip(np.sin(2 * np.pi * 0.37 * t + 0.5 + c), 0, 1) ** 2
        out.append((w * np.minimum(t / 0.05, 1) * g).astype(np.float32))
    k = int(t0 * SR); m = min(n, N - k); FL[k:k + m] += out[0][:m]; FR[k:k + m] += out[1][:m]
def slide_door(t0, d=0.45, g=0.08, shut=True):
    n, t = tq(d); add(bp(noise(n), 250, 2200) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.6 * (0.8 + 0.2 * np.sin(2 * np.pi * 34 * t)) * g, t0, 1, 0)
    if shut: thud(t0 + d - 0.02, 1.0); puff(t0 + d, 0.04)
def creak(t0, d=0.5, g=0.03, f0=310, f1=220, pan=0.0):
    """the hanger complaining: a slow stick-slip groan of metal."""
    n, t = tq(d); f = f0 + (f1 - f0) * t / d; ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.tanh(np.sin(ph) * 3) * 0.5 + np.sin(2.7 * ph) * 0.3) * (0.5 + 0.5 * np.sin(2 * np.pi * (19 + 9 * t) * t)); add((bp(y.astype(np.float32), 200, 2600) * np.sin(np.pi * t / d) ** 0.8).astype(np.float32) * g, t0, 1, pan)
def pa(t0, on=True, g=0.09):
    """the ceiling speaker opening / closing: a click and a breath of hiss."""
    click(t0, g, 0.0); n, t = tq(0.12); add(bp(noise(n), 700, 3200) * np.exp(-t * (18 if on else 40)) * g * 0.25, t0 + 0.005, 1, 0)
def thin_ping(t0, g=0.05):
    for i, f in enumerate((2349.3, 3136.0)):
        n, t = tq(0.5); add(hp((np.sin(2 * np.pi * f * t) * np.exp(-t * 11)).astype(np.float32), 1500) * g, t0 + 0.1 * i, 1, 0.35)
def clack(t0, g=0.05, pan=0.0):
    """one rail joint under the carriage: two close low thumps with a little steel click (ta-tak).  (ep05 scene 1)"""
    for dt, gg in ((0.0, 1.0), (0.13, 0.75)):
        n, t = tq(0.16)
        y = np.sin(2 * np.pi * (86 * t - 60 * t * t)) * np.exp(-t * 26) + bp(noise(n), 700, 2600) * np.exp(-t * 70) * 0.25
        add(np.tanh(y * 1.3).astype(np.float32) * g * gg, t0 + dt, 1, pan)
def trolley_rattle(t0, d, g0=0.03, g1=0.03, pan0=0.0, pan1=0.0):
    """a loaded steel snack trolley rolling.  (ep05 scene 1)"""
    r = np.random.default_rng(int(t0 * 100)); k = 0.0
    while k < d:
        u = k / d; g = g0 + (g1 - g0) * u; pan = pan0 + (pan1 - pan0) * u
        clink(t0 + k, g * r.uniform(0.3, 1.0), pan + r.uniform(-0.1, 0.1)); k += r.uniform(0.05, 0.13)
    k = 0.0
    while k < d:
        u = k / d; g = g0 + (g1 - g0) * u; n, t = tq(0.11); f = 1500 + 500 * t / 0.11
        add((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.11) ** 2).astype(np.float32) * g * 0.35, t0 + k, 1, pan0 + (pan1 - pan0) * u); k += 0.36
    n, t = tq(d); e = (g0 + (g1 - g0) * t / d) * np.minimum(t / 0.2, 1) * np.clip((d - t) / 0.2, 0, 1)
    add(bp(noise(n), 120, 600) * e * 0.9, t0, 1, (pan0 + pan1) / 2)
def notify(t0, g=0.05):
    """a message arriving: two soft marimba-ish notes.  (ep05 scene 5)"""
    bell(t0, 880.0, g, 0.3, 6.0); bell(t0 + 0.13, 1174.7, g, 0.3, 5.0)

# ---------------------------------------------------------------- dialogue: 13 is Rex out of the phone in Logan's hand (deepened as in every episode, then the phone speaker)
def act(x): r = np.sqrt(np.convolve(x.astype(np.float64) ** 2, np.ones(2400) / 2400, 'same')); return float(np.sqrt(np.mean(x[r > r.max() * 0.12] ** 2)))
VT = {'01': 0.0, '02': 0.0, '03': 1.0, '05': -0.5, '06': -0.3, '08': 0.0, '09': -0.8, '10': 0.0, '12': -0.8, '13': 0.8, '15': -0.3, '16': 0.0, '17': 1.2}      # dB against one common spoken level
for lid in L:
    x = speaker_eq(load_deep(AU + lid + '.wav')) if lid == '13' else load(AU + lid + '.wav'); vadd(x, L[lid], 0.10 / act(x) * 10 ** (VT[lid] / 20))
VREF = 0.10                                                                                              # spoken level of the stem; the beds below are set against it
def gate_(a, b, f=0.03): return ramp_(a - f, a + f, tt) * (1 - ramp_(b - f, b + f, tt))
# ---------------------------------------------------------------- ambience: NO wind and no hiss.  The city far below is a dull tone bed under 180 Hz, about 40 dB under the voices; nothing after the last line
def low(n, fc): return onepole(onepole(onepole(noise(n), fc), fc), fc)
city = low(N, 130); city = city / float(np.sqrt(np.mean(city[:SR * 5] ** 2))) * VREF * 10 ** (-38 / 20) * gate_(0.0, BLACK0, 0.25); add(city.astype(np.float32), 0, 1, 0)
# ---------------------------------------------------------------- cue sheet
def tick_(t0, g=0.05): n, t = tq(0.03); add((hp(noise(n), 1800) * np.exp(-t * 240) + np.sin(2 * np.pi * 3600 * t) * np.exp(-t * 200) * 0.4).astype(np.float32) * g, t0, 1, 0.0)
def foot(t0, g=0.06, pan=0.4): step(t0, g, pan, 150)
def jet(t0, d, g, pk=0.45, pan0=-0.6, pan1=0.6):
    """the airliner: a LOW rumble only, everything under about 160 Hz (three poles at 95 Hz) with two slow engine tones.  No white noise, nothing that can read as wind."""
    n, t = tq(d); u = t / d; e = np.where(u < pk, np.sin(np.pi / 2 * u / pk) ** 2, np.cos(np.pi / 2 * (u - pk) / (1 - pk)) ** 2); r = low(n, 95); r = r / (np.std(r) + 1e-9)
    f = 74 - 14 * u; y = r * 0.55 + (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.6 * np.sin(2 * np.pi * np.cumsum(f * 1.507) / SR + 1)) * (0.75 + 0.25 * np.sin(2 * np.pi * 1.3 * t)); y = (y * e).astype(np.float32) * g
    p = np.linspace(pan0, pan1, n); k = int(t0 * SR); m = min(n, N - k); FL[k:k + m] += (y * np.sqrt(0.5 * (1 - p)) * 1.414).astype(np.float32)[:m]; FR[k:k + m] += (y * np.sqrt(0.5 * (1 + p)) * 1.414).astype(np.float32)[:m]
pop(CARD1, 0.045, -0.3); tick_(OBIT0, 0.02); bell(OBIT0 + 0.05, 220.0, 0.022, 0.1, 1.8)                  # 1: the bad photo
foot(GO0 + 0.10, 0.05, 0.4); [foot(end('02') + 0.10 + 0.34 * i, 0.05 * 0.72 ** i, 0.5) for i in range(3)]     # 2: down he goes
rustle(WAVE0 + 0.08, 0.3, 0.018, 0.3); bell(SHUT, 1174.7, 0.014, -0.4, 7.0); bell(SHUT + 0.13, 830.6, 0.014, -0.4, 6.0)      # 3: she shuts her eyes
wl, wr_ = walla(STREET0, POST0, 0.010, 5, 9); e_ = np.minimum(np.arange(len(wl)) / SR / 0.3, 1) * np.clip((len(wl) - np.arange(len(wl))) / SR / 0.3, 0, 1); k_ = int(STREET0 * SR); FL[k_:k_ + len(wl)] += (wl * e_).astype(np.float32); FR[k_:k_ + len(wl)] += (wr_ * e_).astype(np.float32)      # 4: hundreds of quiet people
for i_ in range(6): foot(STREET0 + 0.35 + 0.56 * i_, 0.042, -0.1 + 0.12 * i_)
bell(STREET0 + 0.6, 196.0, 0.030, -0.2, 1.1); [clink(CANDLE0 + 0.25 + 0.17 * i, 0.020, 0.45) for i in range(3)]; coin(CANDLE0 + 1.9, 0.020, 0.4)
whoosh(L['05'] + wt('05', '发') + 0.05, 0.2, 0.015, 900, 6000, 0.1); pop(VID0 + 0.02, 0.03, -0.3); munch(VID0 + 0.25, VID0 + 0.95, 1.1, 2.6, -0.3); munch(VID0 + 2.4, VID0 + 3.4, 0.7, 2.2, -0.3)      # 5: her video
pop(CMT, 0.055, 0.3); twinkle(CMT + 0.35, 0.006, 4)
for i_ in range(3): keytick(L['06'] - 0.12 + i_ * 0.07, 0.008, 0.0)                                      # 6
tok(DOOR0 + 1.95, 0.05, 420, 0.3)                                                                          #    the marker laid down
paper_slide(NOTE0 + 0.12, 0.30, 0.020, 0.0); tok(NOTE0 + 0.45, 0.025, 760, 0.2)                          # 7
jet(PLOOK0 + 0.35, HAPPY0 - PLOOK0 + 3.6, 0.034, 0.42)                                                    # 8 to 10: it comes, crosses, and goes
notify(MSG0 + 0.03, 0.040); vib(MSG0, 0.32, 0.045, 0.1)                                                 # 11
for b_ in BUB[1:]: pop(b_, 0.028, 0.0)
pop(BUB4, 0.035, 0.0); tickup(FLIP - 0.16, 3, 0.03); buzz(FLIP, 0.040, 0.24); hit(FLIP + 0.02, 0.05, 73)
jet(MSG0 + 0.4, 5.5, 0.010, 0.05, 0.6, 0.9)                                                                #    the plane, fading
paper_slide(SI0 + 0.10, 0.3, 0.022, -0.2); paper_slide(LEI0 + 0.02, 0.25, 0.020, 0.0); tok(LEI0 + 1.05, 0.035, 300, 0.0)      # 12
for k_ in (0.0, 0.62): vib(RING0 + 0.03 + k_, 0.38, 0.055, 0.1)                                         # 13
tick_(CALL0, 0.045); hangup(HANG, 0.028)
notify(BT[0], 0.040); vib(BT[0], 0.30, 0.040, 0.1); [pop(b_, 0.028, 0.0) for b_ in BT[1:]]               # 14
munch(BDOOR0 + 0.02, BDOOR0 + 0.30, 1.0, 3.0, 0.2); pop(CARD16 + 0.55, 0.0, -0.3); munch(L['16'] + 1.2, L['16'] + 2.1, 0.8, 2.4, 0.2)      # 16: chewing
whoosh(YES0, 0.22, 0.020, 600, 5000, 0.0); chime(SPARK, 0.014); shimmer(SPARK, 0.010)                    # 17
for i_ in range(NW1): plip(ENDC0 + 0.25 + i_ * 0.05, 1500 + 60 * (i_ % 9), 0.010, -0.45 + 0.3 * (i_ // 9 % 4))
for i_ in range(NW2): plip(ENDC2 + 0.15 + i_ * 0.05, 1500 + 60 * (i_ % 9), 0.010, -0.45 + 0.3 * (i_ // 9 % 4))
hit(TITLE0 + 0.15, 0.06, 98); bell(TITLE0 + 0.2, 392.0, 0.025, 0.0, 1.4)

# ---------------------------------------------------------------- premix: limit FX vs speech
def rms_win(x, w=0.4):
    k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
v_peak = np.abs(voice).max(); vr = rms_win(voice); v_rms = np.percentile(vr[vr > 1e-3], 95)
fx = np.stack([FL, FR], 1)
f_rms = rms_win(fx.mean(1)).max()
lim = v_rms * 10 ** (6 / 20)
if f_rms > lim: fx *= lim / f_rms
fw_ = rms_win(fx.mean(1), 0.12); fw_ = np.pad(fw_, (int(0.06 * SR), len(fx) - len(fw_) - int(0.06 * SR)), 'edge'); lg_ = np.minimum(1, v_rms * 10 ** (-3 / 20) / fw_); k_ = int(0.03 * SR); lg_ = np.convolve(lg_, np.ones(k_) / k_, 'same'); fx *= lg_[:, None]      # background note, Dec 30: no single effect louder than the voices
ceil = v_peak * 10 ** (6 / 20)
fx = np.tanh(fx / ceil) * ceil
NT = int(T_END * SR)
edge = np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.7), 0, 1)[:, None]     # end of the episode: 0.7 s fade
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
# One soft piano.
def pnote(f, d, g):
    """a felt piano: soft partials, slightly detuned, dull hammer."""
    n = int(d * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, a_ in enumerate((1.0, 0.42, 0.16, 0.07, 0.03)): fk = f * (k + 1) * math.sqrt(1 + 0.0004 * (k + 1) ** 2); y += a_ * (np.sin(2 * np.pi * fk * t) + 0.5 * np.sin(2 * np.pi * fk * 1.0009 * t + 0.4)) * np.exp(-t * (0.9 + 0.8 * k) * (f / 300) ** 0.35)
    y += onepole(noise(n), 500) * np.exp(-t * 60) * 0.5
    return (y * np.minimum(t / 0.008, 1) * np.clip((d - t) / 0.3, 0, 1) * g).astype(np.float32)
def nf(m): return 440.0 * 2 ** ((m - 69) / 12)
def piano(t0, t1, seq, step, level):
    n = int((t1 - t0 + 0.02) * SR); y = np.zeros(n, np.float32)
    for i, ch in enumerate(seq):
        k = int(i * step * SR)
        if k >= n: break
        for j, m in enumerate(ch): z = pnote(nf(m), 3.6, 0.55 if m < 55 else 1.0); q = k + int(0.012 * j * SR); y[q:q + len(z)] += z[:max(0, n - q)]
    y = y + 0.22 * np.concatenate([np.zeros(int(0.09 * SR), np.float32), y])[:n] + 0.12 * np.concatenate([np.zeros(int(0.17 * SR), np.float32), y])[:n]
    place(np.stack([y, np.concatenate([np.zeros(int(0.011 * SR), np.float32), y])[:n]], 1), t0, t1 - t0 - 0.6, level, fade_in=0.02, end='ring', tail=0.6)
place(SC.st_lofi(NOTE0 + 1.0, {'up': True}, {}), 0.1, STREET0 - 0.3, D_LVL - 11.0, fade_in=0.5, end='ring', tail=0.5)                                    # rows 1-3: easy, a good day
place(SC.st_comedy(NOTE0 - POST0 + 1.0, {'bpm': 100}, {}), POST0, NOTE0 - POST0 - 0.1, D_LVL - 11.0, fade_in=0.1, end='ring', tail=0.6)                      # rows 5-6
piano(NOTE0 + 0.3, PLOOK0 + 0.2, [(48, 67), (), (72,), (), (76,)], 0.72, D_LVL - 9.0)                                                                        # row 7: the note
place(SC.st_hopeful(MSG0 - SKY0 + 2.0, {'bpm': 92}, {}), SKY0 + 0.1, MSG0 - SKY0 - 0.16, D_LVL - 8.0, fade_in=0.9, end='cut')                               # rows 8-10; the ping cuts it dead
place(SC.st_drone(HANG - RING0 + 1.0, {'root': 'D1', 'build': 0.3}, {}), CALL0, HANG - CALL0 - 0.1, D_LVL - 13.0, fade_in=0.8, end='ring', tail=0.4)          # row 13: hardly there
place(SC.st_sneak(BLACK0 - TL0 + 1.0, {'bpm': 100}, {}), BT[0] + 0.5, YES0 - BT[0] - 0.55, D_LVL - 11.0, fade_in=0.3, end='cut')                            # rows 14-16
place(SC.st_triumph(3.0, {}, {}), end('17') + 0.02, BLACK0 - end('17') + 0.25, D_LVL - 8.0, fade_in=0.01, end='ring', tail=0.5)                              # row 17
place(SC.st_theme(TITLE0 - ENDC0 + 0.5, {'variant': 'musicbox'}, {}), ENDC0 + 0.1, TITLE0 - ENDC0, D_LVL - 10.0, fade_in=0.2, end='ring', tail=0.8)      # end card and title as in ep05
place(SC.st_drone(T_END - TITLE0, {'root': 'D1', 'build': 0.4}, {}), TITLE0 + 0.1, T_END - TITLE0 - 0.4, D_LVL - 12.0, fade_in=0.4, end='ring', tail=0.3)
music = SY.shelf(music, 2500.0, -3.0, 1.0)
raw_music = music.copy()
# ducking: 6 dB under every spoken line (0.25 s in, 0.45 s out), then a hard guarantee of >= 13 dB under the dialogue+SFX stem in each line
LINES = [(L[k] - 0.05, L[k] + speech_end(k) + 0.1) for k in L]
tN = np.arange(NT) / SR; mask = np.zeros(NT, np.float32)
for a, b in LINES: mask = np.maximum(mask, np.interp(tN, [a - 0.25, a, b, b + 0.45], [0, 1, 1, 0]).astype(np.float32))
music = music * (10 ** (-6 * mask / 20))[:, None]
MARGIN = 14.0; rep = []
for _ in range(2):
    for k_, (a, b) in zip(L, LINES):
        ka, kb = max(0, int(a * SR)), min(NT, int(b * SR))
        d = lvl(dry[ka:kb]); m = lvl(music[ka:kb])
        if m > d - MARGIN + 0.05:
            music *= (10 ** ((d - MARGIN - m) * np.interp(tN, [a - 0.3, a - 0.05, b + 0.1, b + 0.5], [0, 1, 1, 0]) / 20))[:, None].astype(np.float32)
for kname, (a, b) in zip(L, LINES):
    ka, kb = max(0, int(a * SR)), min(NT, int(b * SR)); rep.append((kname, round(lvl(dry[ka:kb]) - lvl(music[ka:kb]), 1)))
music *= np.clip((NT - np.arange(NT)) / (0.7 * SR), 0, 1)[:, None].astype(np.float32)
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
pk = np.abs(mix).max() * gain; ceil_ = 10 ** (-3.6 / 20)
def soft(x):   # transparent below -4 dBFS, tanh knee above, never over -1.6 dBFS
    th = 10 ** (-5 / 20); a = np.abs(x); y = np.where(a <= th, a, th + (ceil_ - th) * np.tanh((a - th) / (ceil_ - th)))
    return np.sign(x) * y
wr(out, soft(mix * gain)); wr(base + '.sfx_dialogue.wav', soft(dry * gain)); wr(base + '.music.wav', music * gain)
wr(base + '.music_unducked.wav', raw_music * gain)
os.remove(tmp)
st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s_ = st[st.rfind('Summary:'):]
print('audio', out, round(T_END, 2), 's; pre-gain peak', round(20 * math.log10(pk), 1), 'dBFS')
print(' '.join(x.strip() for x in s_.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x))
print('dialogue+SFX minus music, dB, per line:', rep, ' min', min(r[1] for r in rep))
json.dump({'lufs_target': -16, 'gain_db': round(20 * math.log10(gain), 2), 'margin_db_per_line': rep, 'summary': s_}, open(base + '.report.json', 'w'), ensure_ascii=False, indent=1)
