# Ep05 scene 4 ("拉": the run to the toilet) sound design.  SFX palette, premix, ducking and loudness code copied from ep03/scene4/scripts/audio.py (v2: the fight);
# TTS dialogue + procedurally synthesised ambience / foley / effort sounds (numpy + scipy, no samples), driving percussion built with ep01/music/synth.py + score.py.
# The music drives from RUN0 and stops dead on KICK0.  Ducked >= 12 dB under dialogue.
# Writes OUT.wav (full mix, -16 LUFS) and, next to it, <name>.sfx_dialogue.wav (music-free stem, same gain) and <name>.music.wav (ducked music stem).   usage: audio.py OUT.wav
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

# ---- more palette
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

# ================================================================ ep03 scene 4: new SFX (all synthesised; no vocal sounds are sent to the voice service)
def breath(t0, d=0.6, g=0.05, out=True, pan=0.0, lo=500, hi=2600):
    """one breath of air through an open mouth: band-limited noise; exhale = fast attack, long fall; inhale = slow rise, brighter."""
    n, t = tq(d)
    e = (np.minimum(t / 0.05, 1) * np.exp(-t / (d * 0.38))) if out else (np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6)
    y = bp(noise(n), lo if out else lo * 1.5, hi if out else hi * 1.6) * e
    add((y * g).astype(np.float32), t0, 1, pan)
def pant(t0, n_=3, period=1.15, g=0.05, pan=0.0):
    for i in range(n_): breath(t0 + i * period, 0.42, g * 0.8, False, pan); breath(t0 + i * period + 0.48, 0.55, g, True, pan)
def cloth(t0, d=0.3, g=0.05, pan=0.0):
    n, t = tq(d); add(bp(noise(n), 900, 5000) * np.sin(np.pi * t / d) ** 0.8 * (0.6 + 0.4 * np.sin(2 * np.pi * 19 * t)) * g, t0, 1, pan)
def scuff(t0, g=0.06, pan=0.0):
    n, t = tq(0.16); add(bp(noise(n), 1200, 6000) * np.exp(-t * 22) * np.minimum(t / 0.01, 1) * g, t0, 1, pan); step(t0, g * 0.8, pan, 120)
def slowwind(t0, d=3.0, g=0.09):
    """slow-motion air: a long low noise swell that rises in pitch, plus a sub rumble."""
    n, t = tq(d); u = t / d
    y = np.zeros(n, np.float32)
    for lo, hi, w in ((120, 420, 1.0), (300, 900, 0.7), (700, 1900, 0.35)):
        y += bp(noise(n), lo, hi) * w * (u ** (1.2 + lo / 400))
    y *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.7 * t)) * np.clip((d - t) / 0.08, 0, 1)
    add((y * g).astype(np.float32), t0, 1, 0)
    add((np.sin(2 * np.pi * 38 * t) * u ** 2 * np.clip((d - t) / 0.08, 0, 1) * g * 1.4).astype(np.float32), t0, 1, 0)
def crack(t0, g=0.3, pan=0.0):
    """concrete cracking: a sharp dry snap, then a run of small crumbling grains."""
    n, t = tq(0.12); add(np.tanh(hp(noise(n), 900) * np.exp(-t * 60) * 2.5).astype(np.float32) * g, t0, 1, pan)
    n, t = tq(0.9); gr = (rng.uniform(0, 1, n) < 0.012 * np.exp(-t * 3)).astype(np.float32) * rng.uniform(0.3, 1, n).astype(np.float32)
    add(bp(gr * 9, 700, 5000) * g * 0.5, t0 + 0.05, 1, pan)
def bodyslam(t0, g=1.0, pan=0.0):
    boom(t0, 0.5 * g, 55); thud(t0, 2.2 * g, pan); hit(t0 + 0.005, 0.22 * g, 82)
def creak(t0, d=0.9, g=0.05, f0=420, f1=120):
    """a big tree going over: a groaning swept creak."""
    n, t = tq(d); f = f0 * (f1 / f0) ** (t / d)
    y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 3) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t * (1 + t))) * np.sin(np.pi * t / d) ** 0.7
    add(onepole(y.astype(np.float32), 1800) * g, t0, 1, 0)
def snore(t0, g=0.12, pan=-0.1, d=1.25):
    """one snore: a rough low rattling inhale (noise gated by a ~27 Hz flutter), a pause, then a soft blown exhale with a little whistle."""
    n, t = tq(d); fl = 27 + 5 * np.sin(2 * np.pi * 0.9 * t)
    gate = np.clip(np.sin(2 * np.pi * np.cumsum(fl) / SR) * 2.2 + 0.2, 0, 1) ** 2
    y = (bp(noise(n), 90, 520) * 1.0 + bp(noise(n), 500, 1400) * 0.25) * gate * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8
    y += np.sin(2 * np.pi * 74 * t) * gate * 0.25 * np.sin(np.pi * t / d)
    add((y * g).astype(np.float32), t0, 1, pan)
    n, t = tq(0.9)
    y = bp(noise(n), 700, 2600) * np.minimum(t / 0.12, 1) * np.exp(-np.maximum(t - 0.12, 0) / 0.3) * 0.35
    y += np.sin(2 * np.pi * (1150 - 250 * t) * t) * np.exp(-((t - 0.25) / 0.16) ** 2) * 0.05
    add((y * g).astype(np.float32), t0 + d + 0.18, 1, pan)
def drip(t0, g=0.02, pan=0.5):
    plip(t0, 1300 + rng.uniform(-150, 150), g, pan)
def fry(t0, d=0.35, g=0.03, f=38):
    """strained throat: a few irregular low glottal clicks (not a word)."""
    n, t = tq(d); ph = np.cumsum(f * (1 + 0.35 * rng.normal(0, 1, n).cumsum() / 4000)) / SR
    pulses = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    y = bp(lfilter([1], [1, -0.992], pulses), 180, 1800) * np.sin(np.pi * t / d)
    add((y / max(1e-6, np.abs(y).max()) * g).astype(np.float32), t0, 1, 0.05)

def grunt(t0, f0=118, d=0.22, g=0.07, pan=0.0, strain=0.0):
    """a short closed-mouth effort sound: a falling glottal pulse train through two low formants plus a puff of breath (not a word, no vowel glide)."""
    n, t = tq(d); f = f0 * (1.08 - 0.22 * t / d) * (1 + 0.02 * np.sin(2 * np.pi * 31 * t))
    ph = np.cumsum(f) / SR; pulses = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    src = lfilter([1], [1, -0.985], pulses) + noise(n) * (0.02 + 0.05 * strain)
    y = bp(src, 380, 760) + 0.45 * bp(src, 950, 1350) + 0.12 * bp(noise(n), 1500, 4200) * np.exp(-t * 14)
    y = y * np.minimum(t / 0.012, 1) * np.exp(-np.maximum(t - d * 0.35, 0) / (d * 0.3))
    add((y / max(1e-6, np.abs(y).max()) * g).astype(np.float32), t0, 1, pan)
def strain(t0, d=1.0, g=0.03, pan=0.0, f=46):
    """held effort through the teeth: a slow irregular creak plus hissed air."""
    fry(t0, d, g, f); n, t = tq(d); add(bp(noise(n), 2200, 6500) * np.sin(np.pi * t / d) ** 0.6 * g * 0.5, t0, 1, pan)
def shoe(t0, g=0.05, pan=0.0, up=True):
    """rubber sole on painted concrete: a short pitched chirp with a gritty edge."""
    n, t = tq(0.13); f = (1500 + 900 * t / 0.13) if up else (2300 - 900 * t / 0.13)
    y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 2.5) * np.sin(np.pi * t / 0.13) ** 0.7 * (0.7 + 0.3 * np.sin(2 * np.pi * 140 * t))
    add((bp(y.astype(np.float32), 900, 5200) * g).astype(np.float32), t0, 1, pan)
def bigstep(t0, g=1.0, pan=0.0): step(t0, 0.16 * g, pan, 80); thud(t0, 0.5 * g, pan); scuff(t0 + 0.04, 0.05 * g, pan)
def grip(t0, g=0.06, pan=0.0): cloth(t0, 0.16, g, pan); tok(t0 + 0.03, g * 0.6, 240, pan)      # a hand clamping on cloth

# ================================================================ ep05 scene 4: new SFX (all synthesised; nothing non-verbal goes to the voice service)
def gurgle(t0, d=0.9, g=0.1, pan=0.0):
    """a stomach turning over: low wandering tones broken into bubbles."""
    n, t = tq(d); y = np.zeros(n, np.float32)
    for k in range(3):
        f = 70 + 60 * k + 45 * np.cumsum(rng.normal(0, 1, n)) / math.sqrt(SR) * 0.6 + 60 * np.sin(2 * np.pi * rng.uniform(1.5, 3.5) * t + rng.uniform(0, 6))
        gate = np.clip(np.sin(2 * np.pi * rng.uniform(7, 13) * t + rng.uniform(0, 6)) * 1.6, 0, 1) ** 2
        y += (np.sin(2 * np.pi * np.cumsum(np.abs(f)) / SR) * gate).astype(np.float32) / (k + 1)
    y = bp(y, 45, 420) * np.sin(np.pi * t / d) ** 0.7
    add((y / max(1e-6, np.abs(y).max()) * g).astype(np.float32), t0, 1, pan)
def eh(t0, f0=180, d=0.42, g=0.03, pan=0.0):
    """one surprised voice in a crowd: a rising glottal pulse train through the two formants of a mid-front vowel (a crowd noise, not a word)."""
    n, t = tq(d); f = f0 * (0.92 + 0.5 * (t / d) ** 1.4) * (1 + 0.015 * np.sin(2 * np.pi * 5.5 * t))
    ph = np.cumsum(f) / SR; pulses = (np.diff(np.floor(ph), prepend=0) > 0).astype(np.float32)
    src = lfilter([1], [1, -0.98], pulses) + noise(n) * 0.02
    y = bp(src, 420, 640) + 0.6 * bp(src, 1700, 2300) + 0.15 * bp(src, 2500, 3200)
    y = y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.8
    add((y / max(1e-6, np.abs(y).max()) * g).astype(np.float32), t0, 1, pan)
def crowd_eh(t0, n_=14, g=0.03):
    for i in range(n_): eh(t0 + rng.uniform(0, 0.22), rng.choice([118, 132, 150, 196, 220, 247, 262]) * rng.uniform(0.96, 1.04), rng.uniform(0.32, 0.5), g * rng.uniform(0.5, 1.0), rng.uniform(-0.8, 0.8))
def runsteps(t0, t1, period=0.19, g=1.0, pan=0.0, g1=None, hard=True):
    """running feet on a paved path: quick alternating steps; g -> g1 across the run (receding or arriving)."""
    k = 0; t_ = t0
    while t_ < t1:
        u = (t_ - t0) / max(0.01, t1 - t0); gg = g + ((g1 if g1 is not None else g) - g) * u; p_ = pan + (0.18 if k % 2 else -0.18)
        step(t_, 0.11 * gg, p_, 150 if k % 2 else 170)
        if hard: scuff(t_ + 0.02, 0.035 * gg, p_)
        t_ += period * rng.uniform(0.94, 1.06); k += 1
def herd(t0, t1, g=1.0, rate=26, g1=None):
    """thirty-one people running: a dense patter of soft steps spread across the stereo field."""
    for t_ in np.arange(t0, t1, 1 / rate):
        u = (t_ - t0) / max(0.01, t1 - t0); gg = g + ((g1 if g1 is not None else g) - g) * u
        step(t_ + rng.uniform(0, 0.03), 0.035 * gg * rng.uniform(0.5, 1.0), rng.uniform(-0.9, 0.9), rng.uniform(110, 190))
def megaphone(x):
    """a handheld megaphone: narrow band, horn resonance, hard saturation, a short slap off the trees."""
    y = bp(bp(x, 500, 3000), 450, 3200); y = y + 0.5 * bp(y, 1100, 1900)
    y = np.tanh(y * 5.0) / 5.0
    y = y / max(1e-6, np.abs(y).max()) * np.abs(x).max()
    e = np.zeros_like(y); k = int(0.16 * SR); e[k:] = y[:-k] * 0.22
    return (y + onepole(e, 2200)).astype(np.float32)
def squeal(t0, g=0.03, d=0.3, pan=0.0):
    n, t = tq(d); f = 2700 + 260 * t / d
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 0.5 * (1 + 0.2 * np.sin(2 * np.pi * 40 * t))).astype(np.float32) * g, t0, 1, pan)
def leaves_tear(t0, d=0.6, g=0.2, pan=0.0):
    """a body going through a wall of bamboo: dense dry leaf grains, stems knocking."""
    n, t = tq(d); u = t / d
    grains = (rng.uniform(0, 1, n) < 0.22).astype(np.float32) * rng.uniform(0.3, 1, n).astype(np.float32)
    y = hp(noise(n) * grains, 1600) * np.sin(np.pi * u) ** 0.6 + bp(noise(n), 400, 2500) * 0.3 * np.sin(np.pi * u)
    add(np.tanh(y * 1.3).astype(np.float32) * g, t0, 1, pan)
    for i in range(int(d * 14)): tok(t0 + rng.uniform(0, d), g * 0.25 * rng.uniform(0.4, 1), rng.uniform(260, 620), pan + rng.uniform(-0.3, 0.3))     # hollow canes knocking together
def shatter(t0, g=1.0, pan=0.0):
    """a plastic ring light hitting stone: one dry crack, a metal stand clanging, bits skittering."""
    crack(t0, 0.4 * g, pan); bell(t0 + 0.01, 410.0, 0.07 * g, pan, 7.0); bell(t0 + 0.02, 1130.0, 0.04 * g, pan + 0.1, 9.0); bell(t0 + 0.16, 620.0, 0.03 * g, pan, 9.0)
    for i in range(16): tube_tink(t0 + 0.05 + rng.uniform(0, 0.8) ** 1.5, 0.05 * g * rng.uniform(0.4, 1), pan + rng.uniform(-0.5, 0.5))
    for i in range(6): tok(t0 + 0.1 + i * 0.1 + rng.uniform(0, 0.04), 0.07 * g * (1 - i / 8), 700 + rng.uniform(-150, 300), pan + rng.uniform(-0.3, 0.3))
def fizz(t0, d=0.5, g=0.03, pan=0.0):
    n, t = tq(d); y = hp(noise(n) * (rng.uniform(0, 1, n) < 0.05 * np.exp(-t * 4)) * 6, 2500) + np.tanh(np.sin(2 * np.pi * 100 * t) * 4) * 0.2 * np.exp(-t * 9)
    add((y * g).astype(np.float32), t0, 1, pan)
def doorslam(t0, g=1.0, pan=0.2):
    boom(t0, 0.32 * g, 70); knock(t0, 0.7 * g, pan); thud(t0 + 0.005, 1.2 * g, pan); click(t0 + 0.09, 0.1 * g, pan); click(t0 + 0.33, 0.12 * g, pan)   # the slam, the frame, the bolt
def flag(t0, g=0.05, pan=0.0, n_=3):
    for i in range(n_): cloth(t0 + i * 0.11, 0.1, g * (1 - 0.2 * i), pan); 
def swish(t0, g=0.2, pan=0.0, d=0.22):
    """a limb cutting the air: a narrow fast band sweep."""
    n, t = tq(d); u = t / d; y = np.zeros(n, np.float32)
    for lo, hi, a_, b_ in ((900, 2600, 0.0, 0.55), (2000, 6000, 0.25, 0.85), (4000, 11000, 0.5, 1.0)):
        y += bp(noise(n), lo, hi) * np.exp(-((u - (a_ + b_) / 2) / 0.22) ** 2)
    add((y * g).astype(np.float32), t0, 1, pan)

# ---------------------------------------------------------------- dialogue
for lid in L:
    x = load(AU + lid + '.wav'); g_ = 1.0
    if lid == '01': g_ = 0.8                                               # a whisper
    if lid == '09': x = megaphone(x); g_ = 0.95
    if lid == '10': g_ = 1.2                                               # one shouted word over the drums
    if lid == '12': g_ = 0.92
    if lid == '19':                                                        # already ten metres down the path
        x = onepole(x, 4200); e = np.zeros_like(x); k = int(0.12 * SR); e[k:] = x[:-k] * 0.2; x = x + onepole(e, 2500); g_ = 0.8
    vadd(x, L[lid], g_)

# ---------------------------------------------------------------- ambience: a bamboo park on a mild morning
def slowmod(f, lo=0.5): return (lo + (1 - lo) * (0.5 + 0.5 * np.sin(2 * np.pi * f * tt + rng.uniform(0, 6)))).astype(np.float32)
air = bp(noise(N), 250, 1800) * 0.006 * slowmod(0.13) + hp(noise(N), 3500) * 0.0016 * slowmod(0.31, 0.3) + onepole(noise(N), 120) * 0.02
QUIET = np.interp(tt, [0, 0.4, RUN0 - 0.2, RUN0 + 0.3, KICK0 - 0.05, KICK0 + 0.05, T_END], [0, 1, 1, 0.5, 0.5, 1.0, 1.0]).astype(np.float32)
add((air * QUIET).astype(np.float32), 0, 1, 0)
murmur = bp(noise(N), 250, 1100) * slowmod(0.9, 0.4) * slowmod(2.3, 0.5) * 0.012                    # the viewing platform: visitors, a long way off
add((murmur * np.interp(tt, [0, 0.5, POV4_0 - 0.1, POV4_0 + 0.1, PATH0 + 2.5, RUN0], [0, 1, 1, 0.3, 0.3, 0])).astype(np.float32), 0, 1, -0.2)
for b_ in (0.6, 3.4, 8.2, 12.6, 15.5): bird(b_, 0.012, rng.uniform(-0.7, 0.7), int(rng.integers(0, 2)))
for b_ in (KICK0 + 1.7, KICK0 + 3.3, LCLOSE0 + 2.4, RIGID0 + 0.1, POINT0 + 2.2, DOOR0 + 1.5, QUEUE0 + 2.6, QUEUE0 + 4.3, QUEUE0 + 5.1): bird(b_, 0.016, rng.uniform(-0.7, 0.7), int(rng.integers(0, 2)))

# ---------------------------------------------------------------- cue sheet
# rows 1-4: the railing
gurgle(GURGLE, 1.0, 0.13, 0.0); breath(PALE0 + 1.25, 0.35, 0.04, False)
cloth(RAIL0 + 0.1, 0.3, 0.03, -0.2)
keytick(L['02'] - 0.25, 0.02, 0.3); keytick(L['02'] - 0.12, 0.02, 0.3)                                # her thumb on the phone
gurgle(PALE2_0 + 0.9, 0.45, 0.07, 0.0)
breath(SHOUT0 + 0.02, 0.2, 0.06, False); hit(L['03'] + wi('03', 3) - 0.02, 0.1, 150)                  # 是"拉"！
gasp_room(POV4_0 + 0.02, 0.03); cloth(POV4_0 + 0.1, 0.3, 0.03, 0.3)
blip(STAMP - 0.05, 1500, 2100, 0.08, 0.06, 0.3); ding(STAMP + 0.04, 0.05); pop(CARDL, 0.07, 0.3)
step(L['04'] + dur('04') + 0.15, 0.06, 0.3)                                                           # she takes one step away
scan_sweep(ROUTE - 0.05, 1.0, 0.04); blip(HUD4, 1200, 1800, 0.08, 0.06, 0.3); blip(HUD4 + 0.5, 900, 900, 0.06, 0.04, 0.3)
heartbeat(PATH0 + 1.6, 2, 0.14)
breath(RUN0 - 0.4, 0.35, 0.07, False)
# rows 5-11: the run
whoosh(RUN0 - 0.1, 0.4, 0.22, 300, 6000, -0.4)
runsteps(RUN0 + 0.03, GRP0, 0.185, 1.0, 0.0)
cloth(RUN0 + 0.3, 0.5, 0.05, -0.2); breath(RUN0 + 0.5, 0.25, 0.07, False, 0.1); breath(RUN0 + 0.82, 0.3, 0.08, True, 0.1); breath(RUN0 + 1.2, 0.25, 0.07, False, 0.1)
whoosh(FEET0 - 0.08, 0.2, 0.12, 800, 7000, 0.2); breath(FEET0 + 0.1, 0.3, 0.08, True); breath(FEET0 + 0.5, 0.25, 0.07, False)
whoosh(GRP0 - 0.08, 0.2, 0.12, 600, 6000, 0.0); runsteps(GRP0 + 0.05, SQZ0, 0.19, 0.7, 0.0, hard=False)
scan_sweep(GRP0 + 0.12, 0.55, 0.04); buzz(GRP0 + 1.05, 0.045, 0.22); breath(GRP0 + 0.7, 0.3, 0.08, True); breath(GRP0 + 1.3, 0.25, 0.07, False); breath(GRP0 + 1.7, 0.3, 0.08, True)
murm2 = bp(noise(N), 300, 1500) * slowmod(3.1, 0.3) * slowmod(1.3, 0.5) * 0.02                     # the tour group, close
add((murm2 * np.interp(tt, [GRP0, GRP0 + 0.3, SQZ0, OUT0, OUT0 + 0.3], [0, 0.5, 1, 1, 0])).astype(np.float32), 0, 1, 0)
whoosh(SQZ0 - 0.1, 0.25, 0.16, 400, 5000, 0.0)
for i, (dt, pn) in enumerate(((0.05, -0.4), (0.5, 0.4), (0.95, -0.3), (1.4, 0.35), (1.9, -0.2), (2.3, 0.3))):
    thud(SQZ0 + dt, 0.45, pn); cloth(SQZ0 + dt + 0.03, 0.22, 0.08, pn); grunt(SQZ0 + dt + 0.12, rng.choice([110, 140, 190, 230]), 0.14, 0.03, pn * 1.5)       # shoulders; other people's breath knocked out
runsteps(SQZ0 + 0.1, OUT0, 0.24, 0.5, 0.0, hard=False); pop(CARDJ, 0.07, -0.3)
whoosh(OUT0 - 0.1, 0.3, 0.2, 300, 6000, 0.3); flag(OUT0 + 0.08, 0.07, 0.2, 4); runsteps(OUT0 + 0.04, CHASE0, 0.185, 1.0, 0.1)
crowd_eh(EH, 16, 0.035); breath(OUT0 + 0.3, 0.3, 0.08, True, 0.1); breath(OUT0 + 1.0, 0.25, 0.07, False, 0.1)
whoosh(CHASE0 - 0.1, 0.25, 0.16, 400, 6000, 0.0); runsteps(CHASE0 + 0.03, KEEP0, 0.185, 1.0, 0.0); herd(CHASE0, KEEP0, 0.6, 26, 1.1); flag(CHASE0 + 0.5, 0.05, 0.1, 3); flag(CHASE0 + 1.4, 0.05, 0.1, 3)
blip(CHASE0 + 0.3, 1200, 1800, 0.08, 0.06, 0.4); breath(CHASE0 + 0.6, 0.3, 0.08, True); breath(CHASE0 + 1.1, 0.25, 0.07, False); breath(CHASE0 + 1.6, 0.3, 0.08, True)
whoosh(KEEP0 - 0.08, 0.2, 0.12, 600, 6000, 0.0); squeal(KEEP0 + 0.02, 0.022, 0.2, 0.0); runsteps(KEEP0 + 0.03, PAST0, 0.185, 0.8, 0.0, hard=False); herd(KEEP0, PAST0, 0.7, 22)
whoosh(PAST0 - 0.12, 0.35, 0.26, 250, 7000, 0.5); runsteps(PAST0 + 0.03, BAM0, 0.185, 1.0, 0.0); herd(PAST0, BAM0, 0.9, 26)
twinkle(SPARK, 0.03, 4); chime(SPARK, 0.03, notes=(2093.0, 2637.0, 3136.0), pan=0.3)
tok(PAST0 + 0.9, 0.06, 300, -0.5)                                                                     # the wheelbarrow gets a knock
whoosh(BAM0 - 0.08, 0.2, 0.12, 600, 6000, 0.0); runsteps(BAM0 + 0.03, DIVE0, 0.18, 0.8, 0.0, hard=False); herd(BAM0, DIVE0, 0.6, 22, 0.4)
ding(PING11, 0.06); blip(PING11 + 0.35, 1200, 1800, 0.08, 0.06, 0.4); breath(BAM0 + 0.9, 0.3, 0.08, True); breath(BAM0 + 1.4, 0.3, 0.09, False); breath(BAM0 + 1.85, 0.3, 0.1, False)
whoosh(DIVE0 - 0.15, 0.5, 0.3, 200, 7000, 0.0); leaves_tear(DIVE0 + 0.08, 0.36, 0.22, 0.0)
# rows 12-15: the clearing
for i, dt in enumerate((0.12, 0.42, 1.0, 1.9)): swish(JAB0 + dt, 0.05, 0.1, 0.12); shoe(JAB0 + dt + 0.1, 0.02, 0.0, i % 2 == 0)      # shadow-boxing at the lens
pop(CARDY, 0.07, 0.3)
for i, dt in enumerate(np.arange(1.5, 0.0, -0.17)): rustle(BURST0 - dt, 0.22, 0.03 + 0.06 * (1 - dt / 1.5), -0.5); step(BURST0 - dt, 0.03 + 0.07 * (1 - dt / 1.5), -0.5)     # something coming through the bamboo
herd(BURST0 - 1.2, BURST0, 0.15, 20, 0.5)
leaves_tear(BURST0 - 0.06, 0.6, 0.34, -0.3); whoosh(BURST0 - 0.1, 0.5, 0.3, 200, 7000, -0.2); flag(BURST0 + 0.1, 0.07, -0.1, 3); runsteps(BURST0 + 0.05, CRASH0, 0.17, 1.1, -0.1)
bodyslam(CRASH0, 0.8, 0.1); shatter(CRASH0 + 0.02, 1.0, 0.1); boom(CRASH0 + 0.02, 0.25, 50)
fizz(BROKEN0 + 0.15, 0.6, 0.05, 0.1); tok(BROKEN0 + 0.5, 0.05, 520, 0.2); tube_tink(BROKEN0 + 0.8, 0.04, 0.3)
gasp_room(BROKEN0 + 1.0, 0.035)                                                                       # the assistant, somewhere behind the reflector
swish(SPIN0 - 0.1, 0.16, 0.0, 0.3); shoe(SPIN0 + 0.03, 0.07, 0.1); scuff(SPIN0 + 0.08, 0.08, 0.1)
for i in range(4): blip(HUDK + i * 0.09, 1900, 1900, 0.05, 0.06, 0.3)
slowwind(HUDK, KICK0 - HUDK, 0.12)
buzz(STILL, 0.06, 0.3); blip(STILL + 0.05, 700, 700, 0.14, 0.07, 0.0); blip(STILL + 0.3, 700, 700, 0.14, 0.07, 0.0); heartbeat(STILL + 0.45, 1, 0.2)
swish(KICK0 - 0.2, 0.5, 0.2, 0.2); whoosh(KICK0 - 0.3, 0.3, 0.4, 300, 9000, 0.2)
# 15: the freeze.  Nothing but the air settling, one leaf, and him.
n_, t_ = tq(0.05); add(hp(noise(n_), 2500) * np.exp(-t_ * 90) * 0.2, KICK0, 1, 0.1)                 # the air stopping
cloth(KICK0 + 0.12, 0.35, 0.05, -0.1); rustle(KICK0 + 0.9, 0.3, 0.02, 0.4); heartbeat(KICK0 + 1.3, 2, 0.13)
gurgle(KICK0 + 3.2, 0.55, 0.06, -0.1)
# rows 16-20
pop(CARDD, 0.07, 0.3)
strain(RIGID0 + 0.05, 0.4, 0.02); gurgle(L['17'] + 2.02, 0.5, 0.08, -0.1)
hit(LFACE0 + 0.02, 0.07, 82); gloom(LFACE0 + 0.75, 0.2)
whoosh(POINT0 - 0.1, 0.25, 0.14, 400, 6000, 0.3); scuff(POINT0 + 0.02, 0.07, 0.1); swish(POINT0 + 0.05, 0.08, 0.3, 0.15)
whoosh(TOIL0 - 0.1, 0.3, 0.2, 300, 6000, 0.2); runsteps(TOIL0 + 0.03, DOOR0 + 0.12, 0.17, 0.9, 0.1, 0.35); flag(TOIL0 + 0.4, 0.05, 0.1, 3); flag(TOIL0 + 1.5, 0.035, 0.15, 3)
pop(CNT0, 0.06, -0.4); ding(CNT1 + 0.06, 0.06); chime(CNT1 + 0.1, 0.025, notes=(1568.0, 2093.0, 2637.0), pan=-0.4)
tok(DOOR0 + 0.14, 0.05, 380, 0.1)                                                                     # the flag goes into the flower bed
doorslam(SLAM, 1.0, 0.2)
herd(QUEUE0 - 0.5, QUEUE0 + 1.3, 0.9, 24, 0.15)                                                       # thirty-one people arrive and stop
for i in range(5): scuff(QUEUE0 + 1.3 + i * 0.12 + rng.uniform(0, 0.05), 0.03, rng.uniform(-0.6, 0.6))
step(QUEUE0 + 0.3, 0.05, 0.6); step(QUEUE0 + 0.75, 0.05, 0.55)                                        # 丝雨 walks in
rec_beep(REC_ON, 0.04)
_x = np.zeros(int(1.4 * SR), np.float32); _n, _t = tq(1.3)                                            # from behind the door, a long breath out (muffled)
_x[:_n] = onepole(bp(noise(_n), 300, 1500) * np.minimum(_t / 0.15, 1) * np.exp(-np.maximum(_t - 0.15, 0) / 0.45), 900) * 0.05
add(_x, QUEUE0 + 3.2, 1, 0.2)
# ---------------------------------------------------------------- premix: limit FX vs speech
def rms_win(x, w=0.4):
    k = int(w * SR); c = np.cumsum(np.concatenate([[0], x.astype(np.float64) ** 2]))
    return np.sqrt(np.maximum((c[k:] - c[:-k]) / k, 1e-12))
v_peak = np.abs(voice).max(); vr = rms_win(voice); v_rms = np.percentile(vr[vr > 1e-3], 95)
fx = np.stack([FL, FR], 1)
f_rms = rms_win(fx.mean(1)).max()
lim = v_rms * 10 ** (3 / 20)
if f_rms > lim: fx *= lim / f_rms
ceil = v_peak * 10 ** (2 / 20)
fx = np.tanh(fx / ceil) * ceil
NT = int(T_END * SR)
edge = np.clip(np.minimum(tt / 0.05, (T_END - tt) / 0.03), 0, 1)[:, None]     # hard cut at the end: 30 ms, no fade-out
dry = ((fx + voice[:, None]) * edge)[:NT]
dry = dry / np.abs(dry).max() * 0.5
vo = (voice * edge[:, 0])[:NT]

# ---------------------------------------------------------------- music (ep01/music synth + score)
sys.path.insert(0, '/Users/loganbishop/Documents/Personal/lantern-series/ep01/music')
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
# The run: percussion-led (taiko, kick, snare, low strings ostinato), written to the cut.
#   RUN0 .. CHASE0   full drive, a hit on every cut
#   CHASE0 .. JAB0   the same a tone higher (thirty-one people are now behind him)
#   JAB0 .. BURST0   half-time and low: the other side of the bamboo, 陆野's line on top
#   BURST0 .. CRASH0 full again
#   CRASH0 .. SPIN0  half-time (the wreck, the assistant)
#   SPIN0 .. KICK0   full, higher, climbing; everything stops dead on the kick
#   KICK0 .. CNT1    nothing at all
#   CNT1 .. SLAM     the series theme, soft, as 真的听懂: 3 lands; the door cuts it off.  Then quiet to the end.
BPM = 168.0; BT = 60 / BPM
def drive(dur, root='D2', level=1.0, lift=0, half=False, cres=False, hits=()):
    B = SY.Buf(dur, 1.5); r = SY.P(root) + lift; nb = int(dur / BT) + 1
    for i in range(nb * 4):                                            # sixteenths
        t = i * BT / 4
        if t > dur - 0.02: break
        u = t / dur; g = (0.45 + 0.55 * u) if cres else 1.0; b16 = i % 16
        if half:
            if b16 in (0, 6, 8, 14): B.add(SY.taiko(58.0, 1.2, 0.5), t, 0.7 * g, -0.15)
            if b16 % 2 == 0: B.add(SY.hat(), t, 0.10 * g, 0.3)
            if b16 in (0, 8): B.add(SC.bassn(r, BT * 1.6, 900.0), t, 0.5 * g)
            if b16 == 12: B.add(SY.rim(), t, 0.3 * g, -0.3)
        else:
            if b16 in (0, 3, 6, 8, 11, 14): B.add(SY.taiko(62.0, 0.9, 0.6), t, (0.8 if b16 in (0, 8) else 0.5) * g, -0.15)
            if b16 in (0, 6, 8): B.add(SY.kick(), t, 0.7 * g)
            if b16 in (4, 12): B.add(SY.snare(), t, 0.45 * g, 0.05)
            if b16 in (10, 13, 15): B.add(SY.taiko(96.0, 0.5, 0.7), t, 0.35 * g, 0.35)                 # a higher drum answering
            B.add(SY.hat(), t, (0.16 if b16 % 2 == 0 else 0.08) * g, 0.3)
            if b16 % 2 == 0: B.add(SC.bassn(r + (12 if b16 in (6, 14) else 0), BT * 0.42, 1500.0), t, 0.42 * g)
            if b16 in (0, 6): 
                for m_ in (r + 24, r + 31): B.add(SY.tone(SY.hz(m_), BT * 0.5, 'saw', fc0=1800.0, a=0.01, d=0.12, s=0.4, r=0.05, det=10.0, voices=2), t, 0.07 * g, -0.3)
    if cres:                                                            # a rising string line under the build
        n = int(dur * SR); t = np.arange(n) / SR; f = SY.hz(r + 24) * 2 ** (t / dur * 5 / 12); ph = 2 * np.pi * np.cumsum(f) / SR
        B.add(((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * (t / dur) ** 1.3 * (0.75 + 0.25 * np.sin(2 * np.pi * BPM / 60 * 2 * t)) * np.clip((dur - t) / 0.02, 0, 1)).astype(np.float32), 0, 0.16)
    for th in hits:
        if 0 <= th < dur:
            B.add(SY.taiko(50.0, 1.6, 0.8), th, 1.1); B.add(SY.crash(1.0), th, 0.14)
            for m_ in (r + 12, r + 19, r + 24): B.add(SC.brass(m_, 0.32), th, 0.2, 0.1)
    return SY.reverb(B.x * level, 0.9, 0.12)
def rel(a, *ts): return tuple(t - a for t in ts)
place(drive(CHASE0 - RUN0, 'D2', hits=rel(RUN0, RUN0, GRP0, SQZ0, OUT0)), RUN0, CHASE0 - RUN0, D_LVL - 1.0, fade_in=0.01, end='cut')
place(drive(JAB0 - CHASE0, 'D2', lift=2, hits=rel(CHASE0, CHASE0, KEEP0, PAST0, BAM0, DIVE0)), CHASE0, JAB0 - CHASE0, D_LVL - 0.5, fade_in=0.01, end='cut')
place(drive(BURST0 - JAB0, 'D2', lift=2, half=True), JAB0, BURST0 - JAB0, D_LVL - 9.0, fade_in=0.01, end='cut')
place(drive(CRASH0 - BURST0, 'D2', lift=2, hits=(0.0,)), BURST0, CRASH0 - BURST0, D_LVL - 1.5, fade_in=0.01, end='cut')
place(drive(SPIN0 - CRASH0, 'D2', lift=2, half=True, hits=(0.0,)), CRASH0, SPIN0 - CRASH0, D_LVL - 7.0, fade_in=0.01, end='cut')
place(drive(KICK0 - SPIN0, 'D2', lift=4, cres=True, hits=rel(SPIN0, SPIN0, STILL)), SPIN0, KICK0 - SPIN0, D_LVL - 0.0, fade_in=0.01, end='cut')
_r = SY.riser(round(KICK0 - HUDK, 3), 1200.0, 2.2); place(_r if _r.ndim == 2 else np.stack([_r, _r], 1), HUDK, KICK0 - HUDK, D_LVL - 9.0, fade_in=0.05, end='cut')
M0 = CNT1 - 0.05
place(SC.st_theme(SLAM - M0, {'variant': 'soft'}, {}), M0, SLAM - M0, D_LVL - 9.0, fade_in=0.2, end='cut')
music = SY.shelf(music, 2500.0, -3.0, 1.0)
raw_music = music.copy()
# ducking: 10 dB under every spoken line (0.25 s in, 0.45 s out), then a hard guarantee of >= 13 dB under the dialogue+SFX stem in each line
LINES = [(L[k] - 0.05, L[k] + speech_end(k) + 0.1) for k in L]
tN = np.arange(NT) / SR; mask = np.zeros(NT, np.float32)
for a, b in LINES: mask = np.maximum(mask, np.interp(tN, [a - 0.25, a, b, b + 0.45], [0, 1, 1, 0]).astype(np.float32))
music = music * (10 ** (-10 * mask / 20))[:, None]
MARGIN = 13.0; rep = []
for _ in range(2):
    for a, b in LINES:
        ka, kb = max(0, int(a * SR)), min(NT, int(b * SR))
        d = lvl(dry[ka:kb]); m = lvl(music[ka:kb])
        if m > d - MARGIN + 0.05:
            music *= (10 ** ((d - MARGIN - m) * np.interp(tN, [a - 0.3, a - 0.05, b + 0.1, b + 0.5], [0, 1, 1, 0]) / 20))[:, None].astype(np.float32)
for kname, (a, b) in zip(L, LINES):
    ka, kb = max(0, int(a * SR)), min(NT, int(b * SR)); rep.append((kname, round(lvl(dry[ka:kb]) - lvl(music[ka:kb]), 1)))
music *= np.clip((NT - np.arange(NT)) / (0.03 * SR), 0, 1)[:, None].astype(np.float32)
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
def soft(x):   # look-ahead peak limiter (ep03 scene 4: a quiet scene with a few big hits needs ~11 dB of make-up gain; a tanh clip overshot in true peak)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    c = 10 ** (-3.0 / 20); k = int(0.004 * SR) | 1
    a = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    env = maximum_filter1d(a, 2 * k + 1)                       # peak over +-4 ms
    g = np.minimum(1.0, c / np.maximum(env, 1e-9))
    g = uniform_filter1d(maximum_filter1d(-g, int(0.03 * SR)) * -1, k)   # hold the reduction 30 ms, smooth 4 ms
    y = x * (g[:, None] if x.ndim == 2 else g)
    return np.clip(y, -c * 1.02, c * 1.02)
for _ in range(3):   # the limiter takes a little loudness off: correct the gain until the limited mix measures -16 LUFS
    wr(tmp, soft(mix * gain))
    st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    li = float(st[st.rfind('I:') + 2:].split('LUFS')[0])
    if abs(li + 16.0) < 0.15: break
    gain *= 10 ** ((-16.0 - li) / 20)
wr(out, soft(mix * gain)); wr(base + '.sfx_dialogue.wav', soft(dry * gain)); wr(base + '.music.wav', music * gain)
wr(base + '.music_unducked.wav', raw_music * gain)
st = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
s_ = st[st.rfind('Summary:'):]
os.remove(tmp)
print('audio', out, round(T_END, 2), 's; pre-gain peak', round(20 * math.log10(pk), 1), 'dBFS')
print(' '.join(x.strip() for x in s_.splitlines() if 'I:' in x or 'Peak:' in x or 'LRA:' in x))
print('dialogue+SFX minus music, dB, per line:', rep, ' min', min(r[1] for r in rep))
sec = []
for nm, a_, b_ in (('railing', 0.5, PATH0), ('route', PATH0, RUN0), ('run1', RUN0, CHASE0), ('run2', CHASE0, JAB0), ('clearing', JAB0, BURST0), ('burst', BURST0, CRASH0), ('wreck', CRASH0, SPIN0), ('spin', SPIN0, KICK0), ('freeze', KICK0, LCLOSE0), ('talk', LCLOSE0, TOIL0), ('toilet', TOIL0, SLAM), ('queue', SLAM, T_END)):
    ka, kb = int(a_ * SR), int(b_ * SR); sec.append((nm, round(lvl(music[ka:kb] * gain), 1), round(lvl(dry[ka:kb] * gain), 1)))
print('section levels dB (music, dialogue+SFX):', sec)
json.dump({'sections_music_vs_dry_db': sec, 'lufs_target': -16, 'gain_db': round(20 * math.log10(gain), 2), 'margin_db_per_line': rep, 'summary': s_}, open(base + '.report.json', 'w'), ensure_ascii=False, indent=1)
