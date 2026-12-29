# Ep04 scene 3 (九 / 酒, the noodle shop at night) sound design (copied from ep03/scene5/scripts/audio.py): TTS dialogue + procedurally synthesised ambience / foley / anime SFX (numpy + scipy, no samples),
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

# ================================================================ ep02 scene 2: new SFX
def stamp(t0, g=1.0, pan=0.2):
    """rubber stamp: a short swish, a woody thunk, a tiny ink squelch."""
    whoosh(t0 - 0.09, 0.09, 0.05 * g, 800, 6000, pan)
    n, t = tq(0.3)
    y = np.sin(2 * np.pi * (150 * t - 160 * t * t)) * np.exp(-t * 26) * 0.9 + bp(noise(n), 500, 3500) * np.exp(-t * 70) * 0.8
    add(np.tanh(y * 1.8).astype(np.float32) * 0.34 * g, t0, 1, pan)
    n, t = tq(0.07); add(hp(noise(n), 2500) * np.exp(-t * 60) * 0.05 * g, t0 + 0.04, 1, pan)
def cough(t0, g=0.14, pan=0.25):
    """a choke: three short breathy bursts (noise through a mouth-ish band), not a voice line."""
    for i, (dt, d, f) in enumerate(((0, 0.11, 900), (0.2, 0.09, 1100), (0.36, 0.13, 800))):
        n, t = tq(d); e = np.minimum(t / 0.006, 1) * np.exp(-t * 26)
        y = bp(noise(n), f, f * 3.2) * e + np.sin(2 * np.pi * (240 - 300 * t) * t) * e * 0.35
        add(y.astype(np.float32) * g * (1.0, 0.75, 0.9)[i], t0 + dt, 1, pan)
def slosh(t0, g=0.3, pan=-0.2):
    """face into soup: a wet plop + a burst of splash noise + a few drips."""
    plop(t0, g, pan)
    n, t = tq(0.45); add(bp(noise(n), 700, 6000) * np.minimum(t / 0.004, 1) * np.exp(-t * 11) * g * 0.5, t0 + 0.01, 1, pan)
    for i in range(6): plip(t0 + 0.18 + i * 0.07 + rng.uniform(0, 0.03), rng.uniform(1100, 2200), 0.03, pan + rng.uniform(-0.4, 0.4))
def slurp(t0, g=0.05, pan=0.3):
    n, t = tq(0.32); f = 900 + 2600 * (t / 0.32) ** 2
    y = bp(noise(n), 700, 5000) * np.sin(np.pi * t / 0.32) ** 1.5 * (0.6 + 0.4 * np.sin(2 * np.pi * 38 * t))
    add(y.astype(np.float32) * g, t0, 1, pan)
def scratch(t0, d=0.22, g=0.05, pan=0.0):
    n, t = tq(d); add(bp(noise(n) * (0.5 + 0.5 * np.sin(2 * np.pi * 55 * t)), 1800, 7000) * np.sin(np.pi * t / d) * g, t0, 1, pan)
def creak(t0, g=0.05, pan=-0.3):
    n, t = tq(0.25); f = 520 - 260 * t / 0.25
    add((np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 3) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t)) * np.sin(np.pi * t / 0.25)).astype(np.float32) * g * 0.35, t0, 1, pan)
def droop(t0, g=0.04, pan=0.0, f0=520, f1=240, d=0.7):
    n, t = tq(d); f = f0 + (f1 - f0) * (t / d) ** 0.7
    add((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 0.6 * (1 + 0.1 * np.sin(2 * np.pi * 6 * t))).astype(np.float32) * g, t0, 1, pan)
def bowl(t0, g=0.2, pan=0.0):
    tok(t0, g, 330, pan); bell(t0, 1240.0, g * 0.12, pan, 14.0)


# ================================================================ ep04 scene 3: new SFX
def bucket_eq(x):
    """a voice from inside a plastic bucket: band-limited, a short boxy resonance (two close echoes with feedback), kept intelligible."""
    y = bp(x, 220, 3000); out = y.copy()
    for d_, g_ in ((0.0042, 0.55), (0.0087, 0.38), (0.0131, 0.22)):
        k = int(d_ * SR); out[k:] += y[:-k] * g_
    out = out + 0.5 * bp(out, 380, 700)
    return (out / max(1e-6, np.abs(out).max()) * np.abs(x).max() * 0.85).astype(np.float32)
def retch(t0, g=0.2, pan=-0.25, long=1.0):
    """off screen, inside the bucket: a strangled heave (a buzzing pulse train through two dull formants; synthesised, never a voice line)
    and then a wet splash against plastic.  Nothing is shown."""
    d = 0.5 * long; n, t = tq(d)
    f0 = 135 - 55 * (t / d) + 9 * np.sin(2 * np.pi * 21 * t); ph = np.cumsum(f0) / SR
    src = ((np.mod(ph, 1.0) < 0.3).astype(np.float32) - 0.3) + noise(n) * 0.3
    y = bp(src, 320, 820) + 0.45 * bp(src, 900, 1500)
    e = np.minimum(t / 0.035, 1) * np.exp(-np.maximum(t - d * 0.55, 0) * 10)
    y = (y * e).astype(np.float32); k = int(0.0045 * SR); y[k:] += y[:-k] * 0.5          # the bucket
    add(np.tanh(y * 1.5) * g, t0, 1, pan)
    n, t = tq(0.75)                                                                       # the splash
    sp = bp(noise(n), 450, 3800) * np.minimum(t / 0.012, 1) * np.exp(-t * 6.5) * (0.75 + 0.25 * np.sin(2 * np.pi * 17 * t))
    sp = sp + 0.6 * bp(sp, 280, 520)
    add(sp.astype(np.float32) * g * 0.75, t0 + d * 0.7, 1, pan)
    for i in range(5): plip(t0 + d * 0.7 + 0.25 + i * 0.09 + rng.uniform(0, 0.03), rng.uniform(700, 1400), 0.025, pan + rng.uniform(-0.2, 0.2))
def pourfx(t0, d=1.4, g=0.03, pan=0.0):
    """liquor poured into a tiny cup: a thin trickle whose pitch rises as the cup fills."""
    n, t = tq(d); fc = 1400 + 2600 * (t / d)
    y = np.zeros(n, np.float32); x = noise(n)
    for i in range(0, n, 480):
        seg_ = x[i:i + 480]; lo = fc[i]; y[i:i + 480] = bp(np.concatenate([x[max(0, i - 480):i], seg_]), lo * 0.8, lo * 1.5)[-len(seg_):]
    add(y * np.minimum(t / 0.05, 1) * np.clip((d - t) / 0.08, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 13 * t)) * g, t0, 1, pan)
def gulp(t0, g=0.06, pan=0.0):
    n, t = tq(0.16); add((np.sin(2 * np.pi * (260 - 700 * t) * t) * np.exp(-t * 26) * np.minimum(t / 0.01, 1)).astype(np.float32) * g, t0, 1, pan)
def pen(t0, d=0.3, g=0.04, pan=0.0):
    """a ballpoint on a paper napkin."""
    n, t = tq(d); add(bp(noise(n) * (0.5 + 0.5 * np.sin(2 * np.pi * 47 * t)), 2200, 8000) * np.sin(np.pi * t / d) ** 0.6 * g, t0, 1, pan)
def tick(t0, f=1500, g=0.02, pan=0.5): plip(t0, f, g, pan)

# ---------------------------------------------------------------- dialogue
for lid in L:
    x = load(AU + lid + '.wav')
    if lid == '20': vadd(bucket_eq(x), L[lid], 1.05)                                       # row 20: his voice from inside the bucket
    else: vadd(x * (1.05 if J[lid]['speaker'] == '面馆老板' else 1.0), L[lid], 1.0)
rv = np.zeros_like(voice)                      # open-air street: a faint short slap-back off the shop front (as in Ep 1 and Ep 2 at this stall)
for d_, g_ in ((0.035, 0.05), (0.075, 0.03)):
    k = int(d_ * SR); rv[k:] += voice[:-k] * g_
voice = voice + onepole(rv, 3000)

# ---------------------------------------------------------------- ambience: the stall at night (far traffic, the soup pot, a murmur); it drops away for the phone inserts and the hush after 脱
def win(a, b, f=0.03): return ramp_(a - f, a + f, tt) * (1 - ramp_(b - f, b + f, tt))
HUSH = win(COAT0 - 0.05, OB0 + 0.2, 0.05)
NIGHT_W = (1 - 0.45 * win(MSG0, LPH0)) * (1 - 0.3 * win(FLIP0, L13_0)) * (1 - 0.3 * win(DR0, S15_0)) * (1 - 0.8 * HUSH) * ramp_(0, 0.5, tt) * (1 - ramp_(BLACK0 - 0.02, BLACK0, tt))
mur = np.zeros(N, np.float32)
for k in range(5):
    lo = rng.uniform(250, 600); am = 0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(1.2, 3.0) * tt + rng.uniform(0, 6.28)) * np.sin(2 * np.pi * rng.uniform(0.1, 0.4) * tt + rng.uniform(0, 6.28))
    mur += bp(noise(N), lo, lo * 2.2) * am.astype(np.float32) * 0.0026
night = mur + onepole(noise(N), 80) * 0.02 + hp(noise(N), 4500) * 0.0016 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * tt)).astype(np.float32)
FL += (night * NIGHT_W).astype(np.float32); FR += (np.roll(night, 4801) * NIGHT_W).astype(np.float32)
t_ = 1.6
while t_ < BLACK0 - 0.6:                       # spot sounds from the other tables and the kitchen; the far-left customer slurps now and then until 脱
    if not (MSG0 - 0.3 <= t_ < LPH0 or COAT0 - 1.5 <= t_ < BW0 or FLIP0 <= t_ < L13_0 or DR0 <= t_ < S15_0):
        k = int(rng.integers(0, 4))
        if k == 0: clink(t_, 0.008, rng.uniform(-0.9, -0.3))
        elif k == 1: puff(t_, 0.02, rng.uniform(-0.9, -0.3))
        elif k == 2: slurp(t_, 0.018, -0.8)
        else: scooter(t_, 2.0, 0.004, 0.9, 0.2)
    t_ += rng.uniform(1.7, 3.3)
# ---------------------------------------------------------------- cue sheet
step(0.25, 0.04, -0.2, 150); step(0.6, 0.04, -0.1, 150)                                                  # 1: the owner comes out
bowl(BOWLS, 0.2, -0.15); bowl(BOWLS + 0.28, 0.2, 0.2); clink(BOWLS + 0.75, 0.03, -0.25); tok(BOWLS + 0.76, 0.04, 700, -0.25)   # two bowls, then the fork
pop(DAY0, 0.05, -0.4)
rustle(OLOOK0 + 0.2, 0.3, 0.015, 0.0)
plop(EGGP, 0.11, 0.2); plip(EGGP + 0.12, 1300, 0.03, 0.3); plop(EGGP + 0.55, 0.08, -0.2)                   # a free egg in each bowl
step(EGGP + 0.95, 0.035, -0.3, 150); step(EGGP + 1.3, 0.028, -0.5, 150)                                    # ...and he walks off without a word
vib(BUZZ, 0.42, 0.07, -0.2); vib(BUZZ + 0.6, 0.38, 0.06, -0.2)                                             # 2: the pink phone buzzes
plip(BUB1, 1300, 0.05, 0.0); pop(BUB1 + 0.02, 0.05, 0.0)
gloom(BUB1 + 1.0, 0.13)
vib(BUB2 - 0.12, 0.3, 0.06, 0.0); plip(BUB2, 1300, 0.05, 0.0); pop(BUB2 + 0.02, 0.05, 0.0)                 # P.S.
hit(BUB2 + 0.5, 0.08, 98)
pop(CARDR, 0.08, 0.3)
rustle(NAP0 + 0.1, 0.4, 0.035, 0.1)                                                                       # 4: the napkin comes out
pen(STRIKE, 0.24, 0.05, 0.1); pen(NINE, 0.2, 0.05, -0.1); pen(NINE + 0.24, 0.26, 0.05, -0.05)
for i in range(7): tick(SPIN + i * 0.085, 1900 - 110 * i, 0.03, 0.5)                                       # the counter runs down
buzz(SPIN + 0.6, 0.05, 0.3); droop(SPIN + 0.75, 0.025, 0.4, 420, 230, 0.6)
whoosh(L['05'] - 0.12, 0.16, 0.06, 500, 5000, 0.2)                                                         # 5: her arm goes up
plip(L['06'] + wt('06', '他') - 0.5, 900, 0.035, -0.2)                                                     # 6: ?
tok(BOT0 + 0.08, 0.13, 520, 0.0); bell(BOT0 + 0.08, 2100.0, 0.02, 0.0, 12.0); clink(BOT0 + 0.3, 0.03, 0.2); clink(BOT0 + 0.42, 0.03, 0.3)   # 7: bottle, two cups
pop(CARDJ, 0.08, -0.3); chime(CARDJ + 0.05, 0.02, notes=(1568.0, 1568.0), step=0.16, pan=-0.3)             # one sound, twice
click(POUR0 - 0.15, 0.06, 0.2)                                                                             # the cap
pourfx(POUR0 + 0.15, 1.5, 0.035, 0.1)
ding(CNT4, 0.045); buzz(CNT4 + 0.12, 0.035, 0.22)                                                          # 假装听懂: 4
clink(CLINKT, 0.11, -0.1); clink(CLINKT + 0.012, 0.09, 0.1); bell(CLINKT, 3100.0, 0.03, 0.0, 9.0)           # 10: 干杯
pop(CARDG, 0.07, -0.3)
gulp(RED0 - 0.12, 0.07, -0.2)
puff(RED0 + 0.12, 0.11, -0.2); puff(RED0 + 0.5, 0.07, -0.25); boing(RED0 + 0.1, 0.03, -0.2, 300)           # steam off his head
cough(RED0 + 0.9, 0.09, -0.25)
pourfx(RED0 + 1.5, 1.0, 0.03, 0.3)                                                                         # she is already pouring again
tok(L11_0 + 0.15, 0.05, 700, -0.2)
rustle(FLIP0 + 0.1, 0.25, 0.03, 0.2); click(FLIP0 + 0.43, 0.07, 0.1); whoosh(FLIP0 + 0.2, 0.3, 0.035, 800, 6000, 0.1)   # 12: the phone is turned over
for i in range(8): tick(FLIP0 + 0.72 + i * 0.1, 1700 - 90 * i, 0.022, 0.0)
droop(FLIP0 + 1.55, 0.02, 0.0, 380, 220, 0.6)
rustle(L13_0 + 0.2, 0.3, 0.02, -0.2)                                                                       # 13: a one-shoulder shrug
plip(DR0 + 0.15, 1100, 0.03, 0.0)
tok(DRINK0 + 0.25, 0.07, 520, 0.2)                                                                         # 15: the phone goes face-down again
pop(CARDX, 0.07, 0.3)
gulp(DRINK0 + 2.0, 0.06, 0.1); tok(DRINK0 + 2.7, 0.05, 800, 0.1)
droop(SICK0 + 0.15, 0.03, -0.2, 300, 170, 0.9); tok(SICK0 + 0.3, 0.05, 800, -0.2)                           # 16: the second cup, and his stomach
for i in range(3): plip(SICK0 + 0.9 + i * 0.45, 500 - 60 * i, 0.03, -0.2)
whoosh(COAT0 + 0.02, 0.18, 0.09, 600, 6000, 0.3); rustle(COAT0 + 0.1, 0.3, 0.05, 0.3)                       # 17: the coat
slurp(SLURP0 - 0.5, 0.03, -0.8)
cricket(SLURP0 + 0.25, 1.1, 0.012); plip(SLURP0 + 0.35, 900, 0.03, -0.5)                                   # ...the slurp has stopped
step(OB0 - 0.35, 0.05, -0.2, 150); step(OB0 - 0.05, 0.05, -0.1, 150); tok(OB0 + 0.1, 0.06, 240, -0.1)       # 18: the owner is already there
pop(CARDT, 0.08, -0.3); chime(CARDT + 0.05, 0.02, notes=(1568.0, 2093.0), pan=-0.3)
whoosh(BW0 - 0.08, 0.2, 0.06, 400, 4000, -0.2)
retch(RETCH, 0.2, -0.25, 1.0); retch(RETCH + 1.05, 0.16, -0.25, 0.8)                                       # 19: off screen
rustle(BW0 + 1.6, 0.4, 0.03, 0.4)                                                                          # her bowl slides to the far side
plip(SR19 + 0.9, 800, 0.02, -0.3)

# ---------------------------------------------------------------- premix: limit FX vs speech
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
NT = int(T_END * SR)
edge = np.clip(np.minimum(tt / 0.05, (BLACK0 + 0.03 - tt) / 0.03), 0, 1)[:, None]     # hard cut to black with the picture (30 ms)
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
# 1) rows 1-2: a slow, sleepy e-piano bed for two tired people and a free egg; it stops dead when the phone buzzes
place(SC.st_lofi(BUZZ - 0.3, {'sleepy': 0.7}, {}), 0.3, BUZZ - 0.3, D_LVL - 12.0, fade_in=1.0, end='cut')
# 2) rows 2-3: the rent message: a low drone that swells on the P.S. and rings out under "Over a HAT."
place(SC.st_drone(NAP0 - BUB1, {'root': 'D1', 'build': 0.5}, {}), BUB1 + 0.2, NAP0 - BUB1 - 0.4, D_LVL - 11.5, fade_in=0.8, end='ring', tail=0.4)
# 3) rows 5-10: 九 / 酒: a small pizzicato comedy bounce from her shout to the toast; it stops on the swallow
place(SC.st_comedy(RED0 - ARM0, {'bpm': 100, 'sparse': True}, {}), ARM0, RED0 - ARM0 - 0.05, D_LVL - 11.5, fade_in=0.3, end='cut')
# 4) rows 11-15: the bottom of the episode: the sleepy bed again, minor, no melody, until he goes green
place(SC.st_lofi(SICK0 - L11_0, {'sleepy': 0.8, 'melody': False}, {}), L11_0 + 0.1, SICK0 - L11_0 - 0.3, D_LVL - 11.5, fade_in=1.2, end='ring', tail=0.5)
# 5) rows 16-18: 脱 / 吐: tiptoe pizzicato (sneak) with a button on the owner's correction
place(SC.st_sneak(BW0 - SICK0, {'bpm': 92, 'button': True}, {}), SICK0 + 0.2, BW0 - SICK0 - 0.2, D_LVL - 11.5, fade_in=0.2, end='cut')
# 6) rows 20-21: after the bucket, nothing but the street; then the theme, soft and slow, starts under "go home" and is cut off with the picture
place(SC.st_theme(BLACK0 - L['20'] + 0.5, {'variant': 'soft', 'bpm': 84}, {}), L['20'] - 0.2, BLACK0 - L['20'] + 0.2, D_LVL - 11.0, fade_in=1.0, end='cut')
music = SY.shelf(music, 2500.0, -3.0, 1.0)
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
music *= np.clip((BLACK0 + 0.03 - np.arange(NT) / SR) / 0.03, 0, 1)[:, None].astype(np.float32)   # hard cut with the picture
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
