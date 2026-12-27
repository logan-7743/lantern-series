# Cue styles for the ep01 score.  Every style is `fn(dur, p, marks) -> stereo float32 array` that holds `dur` seconds of
# music followed by a ring-out tail.  `p` is the cue's params dict from cues.json; `marks` maps mark names to times
# (seconds from the cue start) resolved from the scene's shots / captions.  All styles fit themselves to `dur`,
# so the score survives scene re-renders.
import math
import numpy as np
from synth import *   # noqa

# ---- the main theme (G major; opens on the same G-C-D-G figure as the scene 1 title SFX motif)
THEME = [[('G4', 0, .5), ('C5', .5, .5), ('D5', 1, 1), ('G5', 2, 2)],
         [('E5', 0, 1), ('D5', 1, .5), ('B4', 1.5, .5), ('D5', 2, 2)],
         [('G4', 0, .5), ('C5', .5, .5), ('D5', 1, 1), ('E5', 2, 2)],
         [('F#5', 0, 1), ('E5', 1, .5), ('D5', 1.5, .5), ('A5', 2, 2)]]
TCH = [('G', ''), ('E', 'm'), ('C', ''), ('D', '')]


def _marks(marks, name):
    v = marks.get(name, [])
    return v if isinstance(v, list) else [v]


def brass(m, dur, bright=1.0):
    return tone(hz(m), dur, 'saw', fc0=3200.0 * bright, fc1=1300.0 * bright, fdec=0.25, a=0.03, d=0.3, s=0.8, r=0.12, det=9.0, voices=2)


def pad(m, dur, fc=1400.0, a=0.5, r=0.6):
    return tone(hz(m), dur, 'saw', fc0=fc, a=a, d=1.0, s=1.0, r=r, det=14.0, voices=3)


def bassn(m, dur, fc=1400.0):
    return tone(hz(m), dur, 'saw', fc0=fc, fc1=260.0, fdec=0.08, res=0.2, a=0.004, d=0.15, s=0.6, r=0.04) + \
        tone(hz(m), dur, 'sine', a=0.004, d=0.15, s=0.8, r=0.04) * 0.6


def pizz(m, bright=0.7): return pluck(hz(m), 0.5, bright=bright, damp=6.0)


def st_tension(dur, p, marks):
    bpm = p.get('bpm', 92); b = 60 / bpm; soft = p.get('soft', False); build = p.get('build', 0.0); root = P(p.get('root', 'D2'))
    B = Buf(dur, 3.0)
    step = b if soft else b / 2
    for i in range(int(dur / step)):
        t = i * step; u = t / dur; acc = 1.0 if (soft or i % 2 == 0) else 0.55
        g = (0.6 + 0.4 * build * u) * acc
        B.add(tone(hz(root), b * 0.42, 'saw', fc0=900.0 + 300 * round(2 * build * u), fc1=220.0, fdec=0.08, a=0.004, d=0.1, s=0.5, r=0.05), t, 0.45 * g)
        B.add(tone(hz(root), b * 0.45, 'sine', a=0.005, d=0.1, s=0.8, r=0.05), t, 0.25 * g)
    if soft:
        for i in range(int(dur / (4 * b)) + 1):                      # heartbeat
            for dt, g in ((0, 0.8), (0.32 * b * 2, 0.5)):
                if i * 4 * b + dt < dur - 0.05: B.add(kick(90.0, 40.0, 7.0, 0.5, 0.05), i * 4 * b + dt, g)
    else:
        for i in range(int(dur / (8 * b)) + 1):
            for bt, g in ((0, 1.0), (2.5, 0.5), (3, 0.7), (4, 0.9), (6, 0.6), (6.5, 0.5), (7, 0.75)):
                t = (i * 8 + bt) * b
                if t < dur - 0.05 and (g > 0.55 or t / dur > 0.4 * (1 - build)): B.add(taiko(), t, 0.9 * g, pan=-0.15 if bt % 2 else 0.15)
    n = int(dur * SR); t = np.arange(B.n) / SR; u = np.clip(t / dur, 0, 1)
    env = (0.35 + 0.65 * u ** 1.5) if build else np.full(B.n, 0.6)
    trem = 0.75 + 0.25 * np.sin(2 * np.pi * 6.3 * t)
    cl = np.zeros(B.n, np.float32)
    for m, g in ((root + 36, 0.10), (root + 37, 0.06), (root + 19, 0.10)):
        y = pad(m, dur, 2200.0, a=min(1.5, dur * 0.3), r=0.15); cl[: len(y)] += y[: B.n] * g
    B.add((cl * env * trem).astype(np.float32), 0, 1.0)
    for th in _marks(marks, 'hits'):
        B.add(taiko(52.0, 1.8, 0.8), th, 1.3)
        for m in (root + 12, root + 19): B.add(brass(m, 0.5, 0.6), th, 0.25)
    return reverb(B.x, 1.8, 0.22)


def st_banjo(dur, p, marks):
    B = Buf(dur, 1.5)
    seq = ['G3', 'B3', 'D4', 'G4', 'B3', 'D4', 'G4', 'B4', 'D5', 'B4', 'G4', 'D4', 'G4', 'B4']
    tail = min(0.7, dur * 0.3); step = min(0.15, max(0.095, (dur - tail) / len(seq))); n = min(len(seq), int((dur - tail) / step))
    for i in range(n): B.add(pluck(hz(seq[i]), 0.5, bright=2.4, damp=5.0, body=0.3), i * step, 0.8 if i % 4 else 1.0, pan=0.25 * (-1) ** i)
    for j, m in enumerate(('G3', 'D4', 'G4', 'B4', 'D5')): B.add(pluck(hz(m), 0.9, bright=2.4, damp=3.0, body=0.3), n * step + 0.022 * j, 0.8)
    return reverb(B.x, 0.6, 0.1)


def st_hopeful(dur, p, marks):
    bar0 = 240 / p.get('bpm', 100); bars = max(2, round(dur / bar0)); bar = dur / bars; b = bar / 4
    cyc = [('G', ''), ('D', ''), ('E', 'm'), ('C', ''), ('G', ''), ('C', ''), ('A', 'm7'), ('D', '')]
    B = Buf(dur, 2.0)
    for i in range(bars):
        root, q = cyc[(i - bars) % 8]; t0 = i * bar; u = i / bars; ch = chord(root + '3', q)
        for m in ch: B.add(pad(m + 12, bar, 900.0 + 300 * round(4 * u), a=0.35, r=0.5), t0, 0.07 * (0.5 + 0.6 * u))
        for j in range(8):
            m = ch[j % len(ch)] + 12 + (12 if j % 4 == 3 else 0)
            B.add(epiano(hz(m), b * 0.9, 0.5 + 0.3 * u), t0 + j * b / 2, 0.22 * (0.6 + 0.4 * u), pan=0.3 * (-1) ** j)
        if u >= 0.25:
            for j in (range(8) if u >= 0.66 else (0, 4)):
                B.add(bassn(P(root + '2'), b * (0.45 if u >= 0.66 else 1.8), 700.0), t0 + j * b / 2, 0.3)
        if u >= 0.33:
            for j in range(8): B.add(shaker(), t0 + j * b / 2, 0.10 if j % 2 else 0.16, pan=0.3)
        if u >= 0.5:
            for j in range(4): B.add(kick(120.0, 48.0, 11.0, 0.4, 0.1), t0 + j * b, 0.45)
    if bars >= 4:                                                   # theme opening figure on bells over the G bar
        t0 = (bars - 4) * bar
        for m, bt, d in THEME[0]: B.add(bell(hz(m) * 2, 1.2, 0.3), t0 + bt * b, 0.16, pan=-0.2)
    t0 = (bars - 1) * bar                                           # lift into the title: snare roll + riser on the last bar
    for j in range(16): B.add(snare(22.0, 0.3, 0.2), t0 + j * b / 4, 0.05 + 0.3 * (j / 16) ** 2)
    B.add(riser(round(bar, 3), 1500.0, 2.5), t0, 0.35)
    return reverb(B.x, 1.8, 0.25)


def st_theme(dur, p, marks):
    var = p.get('variant', 'title'); key = p.get('key', 0); fb = p.get('from_bar', 0)
    bpm = p.get('bpm', {'title': 150, 'hero': 150, 'soft': 100, 'end': 150, 'musicbox': 112}[var]); bar = 240 / bpm
    ring = 0.9
    k = int(max(1, min(4 - fb, (dur - ring) // bar)))
    if dur < bar + 0.5: bar = max(0.6, dur - 0.5); k = 1
    b = bar / 4; B = Buf(dur, 2.5)
    tend = k * bar; fin = max(0.5, dur - tend)

    def mel(m, t, d, last=False):
        m = P(m) + key
        if var in ('title', 'hero'):
            B.add(brass(m + (12 if var == 'hero' else 0), d * 0.95), t, 0.30); B.add(brass(m - (0 if var == 'hero' else 12), d * 0.95, 0.8), t, 0.22)
            B.add(bell(hz(m + 12), min(1.5, d + 0.6), 0.2), t, 0.10, pan=0.25)
        elif var == 'soft':
            B.add(epiano(hz(m), d + 0.3, 0.6), t, 0.4, pan=-0.1); B.add(bell(hz(m + 12), 1.0, 0.7), t, 0.05, pan=0.3)
        elif var == 'end':
            B.add(bell(hz(m + 12), min(1.6, d + 0.8), 0.25), t, 0.20, pan=0.2); B.add(epiano(hz(m), d + 0.3, 0.7), t, 0.35, pan=-0.2)
        else:
            B.add(bell(hz(m + 12), 1.4, 0.5), t, 0.3)

    def harm(root, q, t, d, down=False):
        ch = [m + key for m in chord(root + '3', q)]; r2 = P(root + '2') + key
        if var == 'musicbox':
            B.add(bell(hz(ch[0] + 12), 1.2, 0.8), t, 0.12, pan=-0.3); return
        for m in ch: B.add(pad(m + (12 if m < 55 else 0), d, 1100.0 if var == 'soft' else 1800.0, a=0.25 if var == 'soft' else 0.05, r=0.5), t, 0.07)
        B.add(bassn(r2, d * 0.95, 500.0 if var in ('soft', 'end') else 900.0), t, 0.30 if var != 'soft' else 0.2)
        if var in ('title', 'hero') and down:
            B.add(timp(hz(r2)), t, 0.8); B.add(crash(), t, 0.22)
        if var == 'end' and down: B.add(timp(hz(r2)), t, 0.35); B.add(crash(1.6, 5000.0), t, 0.08)

    for i in range(k):
        t0 = i * bar; root, q = TCH[fb + i]
        harm(root, q, t0, bar, down=(i == 0))
        for m, bt, d in THEME[fb + i]: mel(m, t0 + bt * b, d * b)
        if var == 'hero':
            for j in range(8):
                B.add(taiko(70.0, 0.8, 0.4), t0 + j * b / 2, 0.55 if j % 2 == 0 else 0.3, pan=0.2 * (-1) ** j)
            for j in range(4): B.add(kick(), t0 + j * b, 0.5)
            for j in (2, 6): B.add(snare(), t0 + j * b / 2, 0.3)
    harm('G', '', tend, fin, down=True)
    mel('G5', tend, fin, last=True)
    if var in ('title', 'hero', 'end'):
        for j, m in enumerate(('G5', 'B5', 'D6', 'G6')): B.add(bell(hz(P(m) + key), 1.5, 0.2), tend + 0.09 * j, 0.10, pan=0.4 * (-1) ** j)
    if var == 'soft':
        for j, m in enumerate(('B4', 'D5', 'G5')): B.add(epiano(hz(P(m) + key), 1.5, 0.4), tend + 0.12 * (j + 1), 0.18, pan=0.2)
    return reverb(B.x, 2.0 if var != 'hero' else 1.5, 0.3 if var in ('soft', 'end', 'musicbox') else 0.2)


def st_citypop(dur, p, marks):
    bpm = p.get('bpm', 112); b = 60 / bpm; s = b / 4; inten = p.get('intensity', 1.0); B = Buf(dur, 2.0)
    prog = [('C', 'maj7'), ('B', 'm7'), ('A', 'm7'), ('D', '9')]
    riff = [[(0, 'E5'), (3, 'G5'), (6, 'B5'), (10, 'A5')], [(0, 'F#5'), (3, 'A5'), (6, 'D6'), (10, 'B5')],
            [(0, 'E5'), (3, 'G5'), (6, 'C6'), (10, 'B5'), (12, 'A5')], [(0, 'F#5'), (4, 'E5'), (8, 'D5')]]
    lim = dur - 0.03

    def at(i, st): return i * 16 * s + st * s
    for i in range(int(math.ceil(dur / (16 * s)))):
        root, q = prog[i % 4]; ch = chord(root + '3', q); r = P(root + '2')
        ev = []
        for st in (0, 6, 8) + ((10,) if i % 2 else ()): ev.append((st, kick(), 0.7, 0))
        for st in (4, 12): ev.append((st, snare() if inten > 0.7 else rim(), 0.42 if inten > 0.7 else 0.3, 0.05))
        for st in range(0, 16, 2): ev.append((st, hat(), 0.22 if st % 4 == 0 else 0.13, 0.3))
        if inten > 0.7: ev.append((14, hat(True), 0.14, 0.3))
        for st, m in ((0, r), (3, r), (6, r + 12), (8, r), (11, r + 7), (14, r + 12)): ev.append((st, bassn(m, s * 1.6, 1500.0), 0.42, 0))
        for st in (0, 3, 6, 10, 13):
            for m in ch: ev.append((st, epiano(hz(m + 12), s * 1.8, 0.7), 0.11 * inten, -0.25))
        if p.get('lead', True) and inten > 0.7:
            for st, m in riff[i % 4]: ev.append((st, marimba(hz(m), 0.5) + 0.5 * bell(hz(m), 0.5, 0.6)[: int(0.5 * SR)], 0.17, 0.35))
        for st, y, g, pan in ev:
            if at(i, st) < lim: B.add(y, at(i, st), g, pan)
    return reverb(B.x, 1.0, 0.12)


def st_lofi(dur, p, marks):
    sl = p.get('sleepy', 0.0); bpm = p.get('bpm', 78 - 10 * sl); b = 60 / bpm; sw = 0.6; B = Buf(dur, 2.5)
    prog = [('C', 'maj9'), ('D', '6'), ('E', 'm9'), ('G', 'maj7')] if p.get('up') else [('E', 'm9'), ('A', 'm9'), ('C', 'maj7'), ('B', 'm7')]
    licks = [[('B4', 2), ('D5', 2 + sw), ('E5', 3)], [('G5', 2), ('E5', 2 + sw), ('D5', 3)], [('E5', 2), ('G5', 3), ('A5', 3 + sw)], [('D5', 2), ('B4', 3)]]
    lim = dur - 0.03
    for i in range(int(math.ceil(dur / (4 * b)))):
        t0 = i * 4 * b; root, q = prog[i % 4]; ch = chord(root + '3', q); r = P(root + '2')
        ev = [(j * 0.02, epiano(hz(m), 2.6 * b, 0.45), 0.2, -0.2) for j, m in enumerate(ch)]
        ev += [((2 + sw) * b + j * 0.015, epiano(hz(m), 1.2 * b, 0.35), 0.13, 0.2) for j, m in enumerate(ch[1:])]
        ev += [(0, bassn(r, 1.5 * b, 400.0), 0.4, 0), ((2 + sw) * b, bassn(r, 0.8 * b, 400.0), 0.3, 0)]
        ev += [(0, kick(110.0, 45.0, 10.0, 0.4, 0.05), 0.6, 0), ((2 + sw) * b, kick(110.0, 45.0, 10.0, 0.4, 0.05), 0.45, 0)]
        for j in (1, 3): ev.append((j * b + 0.018, rim() if sl > 0.5 else snare(14.0, 0.4, 0.3, 900.0), 0.22 if sl > 0.5 else 0.3, 0.1))
        if sl < 0.6:
            for j in range(4): ev += [(j * b, hat(False, 6000.0), 0.10, 0.3), ((j + sw) * b, hat(False, 6000.0), 0.06, 0.3)]
        if p.get('melody', True) and i % 2 == 1 and sl < 0.5:
            for m, bt in licks[(i // 2) % 4]: ev.append((bt * b, tone(hz(m), 0.5 * b, 'tri', fc0=3000.0, a=0.01, d=0.2, s=0.5, r=0.15, vib=0.02), 0.2, 0.25))
        for dt, y, g, pan in ev:
            if t0 + dt < lim: B.add(y, t0 + dt, g, pan)
    rng = np.random.default_rng(4)                                   # vinyl crackle
    cr = np.zeros(B.n, np.float32); k = rng.integers(0, int(dur * SR), int(dur * 7)); cr[k] = rng.uniform(-1, 1, len(k)) * 0.5
    B.add(filt(cr, 1200, 7000, 1), 0, 0.12)
    x = filt(B.x, 35, 3400.0 - 1500 * sl)
    x = wow(x, 0.5, 0.0015 + 0.002 * sl)
    return reverb(np.tanh(x * 1.5) / 1.5, 1.2, 0.12 + 0.15 * sl)


def _button(B, dur, lo, hi, g=0.5):
    B.add(pizz(lo), dur - 0.72, g); B.add(pizz(hi), dur - 0.42, g * 1.2)
    for m in (hi + 12, hi + 19): B.add(pizz(m, 1.2), dur - 0.42, g * 0.5, pan=0.2)


def st_sneak(dur, p, marks):
    bpm = p.get('bpm', 100); b = 60 / bpm; B = Buf(dur, 1.5); btn = p.get('button', False); lim = dur - (1.0 if btn else 0.03)
    bl = ['G2', None, 'Bb2', None, 'C3', None, 'C#3', 'D3', 'G2', None, 'Bb2', None, 'D3', 'C#3', 'C3', 'Bb2']
    hi = [(1.5, 'G4'), (1.75, 'Bb4'), (3.5, 'D5'), (5.5, 'Bb4'), (5.75, 'G4'), (7.5, 'C#5'), (9.5, 'G4'), (9.75, 'Bb4'), (11.5, 'D5'), (13.5, 'F5'), (13.75, 'D5'), (15.5, 'A4')]
    for i in range(int(math.ceil(dur / (16 * b)))):
        t0 = i * 16 * b
        for j, m in enumerate(bl):
            if m and t0 + j * b < lim: B.add(pizz(P(m), 0.6), t0 + j * b, 0.7)
            if j % 2 == 1 and t0 + j * b < lim: B.add(wood(700.0), t0 + j * b, 0.07, pan=0.4)
        for bt, m in hi:
            if t0 + bt * b < lim: B.add(pluck(hz(m), 0.3, bright=1.2, damp=10.0), t0 + bt * b, 0.35, pan=-0.35)
    if btn: _button(B, dur, P('D3'), P('G2'), 0.7)
    return reverb(B.x, 0.9, 0.14)


def st_drone(dur, p, marks):
    build = p.get('build', 0); root = P(p.get('root', 'G1')); B = Buf(dur, 3.0)
    n = int(dur * SR); t = np.arange(n) / SR; u = t / dur
    low = tone(hz(root + 12), dur, 'saw', fc0=260.0, a=0.6, d=1.0, s=1.0, r=0.3, det=20.0, voices=3)[:n] * 0.5 \
        + tone(hz(root + 19), dur, 'saw', fc0=300.0, a=0.8, d=1.0, s=1.0, r=0.3, det=16.0, voices=3)[:n] * 0.25 \
        + tone(hz(root + 12), dur, 'sine', a=0.5, d=1.0, s=1.0, r=0.3)[:n] * 0.4
    low *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.23 * t)
    eer = (np.sin(2 * np.pi * hz(root + 48) * t) + np.sin(2 * np.pi * hz(root + 49) * t + 1.0) * 0.8) * 0.035 * np.clip(t / 2.0, 0, 1)
    y = low + eer * (1 + 2 * u * build)
    if build:
        gl = np.zeros(n)
        for st_, g in ((24, 1.0), (25, 0.7), (30, 0.8), (31, 0.6)):
            f = hz(root + st_) * 2 ** (u * 1.0); ph = 2 * np.pi * np.cumsum(f) / SR
            gl += g * (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph))
        y = y + gl * 0.07 * u ** 2 * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * t))
        y = y * (0.35 + 0.65 * u ** 1.5)
        for tb in _marks(marks, 'bell'): y = y * (1 - 0.55 * np.exp(-((t - tb - 0.4) / 0.6) ** 2))
    y = y * np.clip(t / 0.4, 0, 1)
    B.add(y.astype(np.float32), 0, 1.0)
    if build:
        tt = 0.3
        while tt < dur - 0.3:
            uu = tt / dur; g = 0.25 + 0.75 * uu
            B.add(taiko(50.0, 1.4, 0.3), tt, 0.5 * g); B.add(taiko(50.0, 1.4, 0.3), tt + 0.22, 0.3 * g)
            tt += 1.5 - 1.0 * uu
    return reverb(B.x, 2.5, 0.3)


def st_comedy(dur, p, marks):
    bpm = p.get('bpm', 108); b = 60 / bpm; key = p.get('key', 0); lead = p.get('lead', 'clar'); btn = p.get('button', False)
    B = Buf(dur, 1.5); lim = dur - (1.0 if btn else 0.03)
    prog = [('C', ''), ('C', ''), ('F', ''), ('G', '')]
    mel = [[(0, 'E5'), (.5, 'G5'), (1.5, 'E5'), (2, 'C5'), (3, 'G4')], [(0, 'E5'), (.5, 'G5'), (1.5, 'C6'), (2, 'B5'), (2.5, 'A5'), (3, 'G5')],
           [(0, 'A5'), (.5, 'F5'), (1.5, 'A5'), (2, 'C6'), (3, 'A5')], [(0, 'B5'), (.5, 'G5'), (1, 'D5'), (2, 'G5'), (3.5, 'G4')]]
    for i in range(int(math.ceil(dur / (4 * b)))):
        t0 = i * 4 * b; root, q = prog[i % 4]; r = P(root + '3') + key; ch = [m + key for m in chord(root + '4', q)]
        ev = [(0, pizz(r - 12 if r > 50 else r, 0.6), 0.6, 0), (2, pizz(r - 5, 0.6), 0.5, 0)]
        for bt in (1, 3):
            ev += [(bt, pluck(hz(m), 0.2, bright=1.0, damp=14.0), 0.2, 0.3) for m in ch]
            ev.append((bt, wood(), 0.05, -0.4))
        if not (p.get('sparse') and i % 2 == 1):
            for bt, m in mel[i % 4]:
                f = hz(P(m) + key)
                y = marimba(f, 0.5) if lead == 'marimba' else tone(f, 0.16, 'square', fc0=2400.0, a=0.012, d=0.1, s=0.6, r=0.05)
                ev.append((bt, y, 0.32 if lead == 'marimba' else 0.16, -0.25))
        for bt, y, g, pan in ev:
            if t0 + bt * b < lim: B.add(y, t0 + bt * b, g, pan)
    if btn: _button(B, dur, P('G2') + key, P('C3') + key, 0.7)
    return reverb(B.x, 0.8, 0.12)


def st_wonder(dur, p, marks):
    big = p.get('big', False); B = Buf(dur, 3.0)
    for m in ('G3', 'D4', 'A4', 'B4', 'F#5'): B.add(pad(P(m), dur, 1800.0, a=min(1.2, dur * 0.4), r=0.8), 0, 0.09)
    B.add(tone(hz('G2'), dur, 'sine', a=min(1.0, dur * 0.4), d=1.0, s=1.0, r=0.8), 0, 0.25)
    pool = ['D5', 'G5', 'A5', 'B5', 'D6', 'F#6', 'A6', 'B6']; step = 0.16; rng = np.random.default_rng(8)
    for j in range(int((dur - 0.2) / step)):
        if not big and j % 2: continue
        idx = j % 14; idx = idx if idx < 8 else 14 - idx
        B.add(bell(hz(pool[idx]), 1.2, 0.3), 0.1 + j * step, 0.09 * (0.6 + 0.4 * min(1, j * step / 1.5)), pan=float(rng.uniform(-0.7, 0.7)))
    if big:
        t0 = min(dur * 0.3, 1.6)
        for j, m in enumerate(('G5', 'C6', 'D6', 'G6')): B.add(bell(hz(m), 1.8, 0.1), t0 + 0.2 * j, 0.22); B.add(epiano(hz(P(m) - 12), 1.2, 0.7), t0 + 0.2 * j, 0.25)
    return reverb(B.x, 2.6, 0.4)


def st_swagger(dur, p, marks):
    bpm = p.get('bpm', 96); b = 60 / bpm; s = b / 4; B = Buf(dur, 1.5); btn = p.get('button', False); lim = dur - (0.9 if btn else 0.03)
    ra = {0: 'D2', 3: 'D2', 4: 'F2', 6: 'G2', 8: 'D2', 10: 'C3', 11: 'A2', 12: 'G2', 14: 'F2'}
    rb = {0: 'D2', 3: 'D2', 4: 'F2', 6: 'G2', 8: 'A2', 10: 'C3', 12: 'D3', 14: 'C3'}
    for i in range(int(math.ceil(dur / (16 * s)))):
        t0 = i * 16 * s; ev = []
        for st, m in (rb if i % 2 else ra).items(): ev.append((st, bassn(P(m), s * 1.5, 1700.0), 0.5, 0))
        st_ch = ('F4', 'G4', 'B4') if i % 4 == 3 else ('F4', 'A4', 'C5')
        for st in (2, 7, 10, 15): ev += [(st, pluck(hz(m), 0.25, bright=3.0, damp=14.0), 0.2, 0.35) for m in st_ch]
        for st in (0, 7, 10): ev.append((st, kick(), 0.7, 0))
        for st in (4, 12): ev += [(st, snare(), 0.4, 0.05), (st, snap(), 0.25, -0.4)]
        for st in range(0, 16, 2): ev.append((st, hat(), 0.2 if st % 4 == 0 else 0.12, 0.3))
        ev.append((14, hat(True), 0.13, 0.3))
        for st, y, g, pan in ev:
            if t0 + st * s < lim: B.add(y, t0 + st * s, g, pan)
    if btn:
        B.add(bassn(P('A2'), 0.15, 1700.0), dur - 0.62, 0.5); B.add(bassn(P('D2'), 0.3, 1700.0), dur - 0.4, 0.6); B.add(kick(), dur - 0.4, 0.7)
        for m in ('F4', 'A4', 'C5', 'E5'): B.add(pluck(hz(m), 0.4, bright=3.0, damp=9.0), dur - 0.4, 0.25, 0.3)
    return reverb(B.x, 0.8, 0.1)


def st_fight(dur, p, marks):
    bpm = p.get('bpm', 160); b = 60 / bpm; e = b / 2; half = p.get('half', False); B = Buf(dur, 2.0); lim = dur - 0.03
    prog = [('D2', ('D4', 'F4', 'A4')), ('D2', ('D4', 'F4', 'A4')), ('Bb1', ('D4', 'F4', 'Bb4')), ('C2', ('E4', 'G4', 'C5'))]
    ost = ['D5', 'D5', 'F5', 'D5', 'A5', 'D5', 'F5', 'D5']
    for i in range(int(math.ceil(dur / (4 * b)))):
        t0 = i * 4 * b; root, ch = prog[i % 4]; r = P(root); ev = []
        if half:
            for bt in (0, 2.5): ev.append((bt, pizz(r + 12, 0.6), 0.7, 0))
            for j in range(8): ev.append((j / 2, hat(), 0.12 if j % 2 == 0 else 0.07, 0.3))
            ev.append((3, rim(), 0.25, -0.2))
        else:
            for j in range(8): ev.append((j / 2, bassn(r + (12 if j % 4 == 3 else 0), e * 0.8, 1800.0), 0.42, 0))
            for bt in (0, 1.5, 2): ev.append((bt, kick(), 0.75, 0))
            for bt in (1, 3): ev.append((bt, snare(), 0.5, 0.05))
            for j in range(8): ev.append((j / 2, hat(), 0.2 if j % 2 == 0 else 0.12, 0.3))
            for bt, g in ((0, 0.7), (3.5, 0.4)): ev.append((bt, taiko(), g, -0.2))
            for bt in (0, 2.5):
                for m in ch: ev.append((bt, brass(P(m), e * 1.4, 0.9), 0.12, 0.15))
            for j in range(16):
                m = P(ost[j % 8]) + (r - P('D2'))
                ev.append((j / 4, tone(hz(m), 0.07, 'saw', fc0=2600.0, a=0.004, d=0.05, s=0.3, r=0.03), 0.09, -0.4))
        for bt, y, g, pan in ev:
            if t0 + bt * b < lim: B.add(y, t0 + bt * b, g, pan)
    for th in _marks(marks, 'hits'):
        B.add(taiko(52.0, 1.8, 0.8), th, 1.2); B.add(crash(1.2), th, 0.2)
        for m in ('D3', 'A3', 'D4'): B.add(brass(P(m), 0.35), th, 0.22)
    return reverb(B.x, 0.9, 0.1)


def st_riser(dur, p, marks):
    B = Buf(dur, 0.5); n = max(4, int(dur / 0.09))
    for j in range(n): B.add(snare(22.0, 0.3, 0.2), j * dur / n, 0.1 + 0.6 * (j / n) ** 2)
    B.add(riser(round(dur, 3), 1500.0, 2.0), 0, 0.5)
    t = np.arange(int(dur * SR)) / SR; f = hz('D3') * 2 ** (t / dur); ph = 2 * np.pi * np.cumsum(f) / SR
    B.add(((np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * (t / dur) ** 1.5 * np.clip((dur - t) / 0.01, 0, 1)).astype(np.float32), 0, 0.3)
    return B.x


def st_waltz(dur, p, marks):
    bpm = p.get('bpm', 174); b = 60 / bpm; B = Buf(dur, 1.5); lim = dur - 0.03
    G, D7 = ('G2', ('B3', 'D4', 'G4')), ('D2', ('C4', 'D4', 'F#4'))
    prog = [G, G, D7, D7, D7, D7, G, G]
    mel = [[(0, 'B4', 1), (1, 'D5', 1), (2, 'G5', 1)], [(0, 'B5', 3)], [(0, 'A4', 1), (1, 'C5', 1), (2, 'F#5', 1)], [(0, 'A5', 3)],
           [(0, 'C5', 1), (1, 'F#5', 1), (2, 'A5', 1)], [(0, 'C6', 3)], [(0, 'B4', 1), (1, 'D5', 1), (2, 'G5', 1)], [(0, 'D6', 3)]]
    for i in range(int(math.ceil(dur / (3 * b)))):
        t0 = i * 3 * b; root, ch = prog[i % 8]
        ev = [(0, pizz(P(root) + (5 if (i % 2 and root == 'D2') else 0), 0.6), 0.8, 0)]
        for bt in (1, 2): ev += [(bt, tone(hz(m), 0.16, 'saw', fc0=1800.0, a=0.015, d=0.1, s=0.6, r=0.05), 0.11, 0.3) for m in ch]
        for bt, m, d in mel[i % 8]:
            ev.append((bt, tone(hz(m), d * b * 0.9, 'saw', fc0=2600.0, fc1=1500.0, fdec=0.3, a=0.04, d=0.2, s=0.8, r=0.1, vib=0.025, det=6.0, voices=2), 0.2, -0.2))
            ev.append((bt, bell(hz(m) * 2, 0.9, 0.5), 0.10, 0.4))
        for bt, y, g, pan in ev:
            if t0 + bt * b < lim: B.add(y, t0 + bt * b, g, pan)
    return reverb(B.x, 1.6, 0.25)


def st_triumph(dur, p, marks):
    key = p.get('key', 0); B = Buf(dur, 2.5)

    def hit(t, notes, d, g=1.0):
        B.add(timp(hz(P(notes[0]) - 12 + key)), t, 0.9 * g); B.add(crash(), t, 0.25 * g); B.add(taiko(52.0, 1.8, 0.8), t, 0.8 * g)
        for m in notes: B.add(brass(P(m) + key, d), t, 0.16 * g)
    slam = (_marks(marks, 'slam') + [None])[0]
    if slam is not None and 0.5 < slam < dur - 0.3:
        hit(0, ('D3', 'A3', 'D4', 'F#4'), slam * 0.9)
        for j, m in enumerate(('A4', 'D5', 'F#5')): B.add(brass(P(m) + key, 0.13), 0.14 * (j + 1), 0.25)
        hit(slam, ('G2', 'G3', 'B3', 'D4', 'G4'), 0.55, 1.1)
        t1 = slam + 0.6
    else:
        t1 = 0
    hit(t1, ('D3', 'A3', 'D4', 'F#4', 'A4'), max(0.4, dur - t1), 1.0)
    for j, m in enumerate(('A4', 'D5', 'F#5', 'A5')):
        B.add(brass(P(m) + key, 0.13 if j < 3 else max(0.3, dur - t1 - 0.6)), t1 + 0.14 * (j + 1), 0.28)
    tt = t1 + 0.8
    while tt < dur - 0.1: B.add(taiko(70.0, 0.8, 0.4), tt, 0.3); tt += 0.1875
    return reverb(B.x, 1.6, 0.22)


def st_fall(dur, p, marks):
    full = p.get('full', False); B = Buf(dur, 1.5)
    notes = [('D4', .30), ('C#4', .30), ('C4', .30), ('B3', .85)] if full else [('F3', .22), ('E3', .6)]
    k = min(1.0, dur / sum(d for _, d in notes)); t = 0.0
    if not full: B.add(taiko(60.0, 1.0, 0.6), 0, 0.8); B.add(wood(600.0), 0, 0.3)
    for i, (m, d) in enumerate(notes):
        last = i == len(notes) - 1
        B.add(tone(hz(m), d * k * 0.92, 'saw', fc0=1500.0, fc1=450.0 if last else 800.0, fdec=0.3, res=0.3, a=0.03, d=0.2, s=0.8, r=0.08,
                   vib=0.04 if last else 0.0, vibr=4.5, vibdel=0.1), t, 0.5)
        t += d * k
    return reverb(B.x, 0.9, 0.15)


STYLES = {k[3:]: v for k, v in list(globals().items()) if k.startswith('st_')}
