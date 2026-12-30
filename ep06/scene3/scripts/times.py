# Ep06 scene 2 ("低头", the steps: script rows 1-25) shared timeline, seconds.
import json, os, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word, [w[2] for w in J[lid]['words']]))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SH = []
def shot(n, t): SH.append((n, round(t, 4))); return round(t, 4)
BPM = 160.0; BAR = 4 * 60 / BPM; BT = 60 / BPM             # music runs from frame 1 (bar 9 of the cue): every cut sits on a beat (9 frames)
def q(t): return math.ceil(t / BT - 1e-6) * BT              # next beat
def qb(t): return math.ceil(t / BAR - 1e-6) * BAR           # next bar line
WIDE0 = shot('wide', 0.0)                                  # 1
POV2 = shot('pov2', 8 * BT)                                # 2: his view, bare blur
MPOV = shot('mpov', POV2 + 5 * BT); HUD3 = MPOV + 0.2; ADV3 = MPOV + 0.5       # 3
NMISS = shot('net_miss', MPOV + 8 * BT)                    # 4
NLOG = shot('net_logan', NMISS + 3 * BT)
SORRY0 = shot('sorry', NLOG + 4 * BT); L['05'] = SORRY0 + 0.15                 # 5: 对不起。……不是！别动！
GPOV = shot('gpov', q(end('05') + 0.05)); L['06'] = GPOV + 0.2                 # 6: a tall navy smear, then the net goes back
GIVE0 = shot("give", GPOV + 2 * BT)
LEFT0 = shot('left', q(end('06') + 0.1))
FLIGHT0 = shot('flight', LEFT0 + 3 * BT)                   # 7
BEAM0 = shot('beam_low', FLIGHT0 + 5 * BT); L['08'] = BEAM0 + 0.12             # 8: 低头！
TURN0 = shot('turn', q(end('08') + 0.08)); L['09'] = TURN0 + 0.08              # 9: 地图？我没有地图！
BONK = shot('bonk', q(end('09') - 0.02))                   # 10: white frame
BACK0 = shot('on_back', BONK + BT); CARD10 = BACK0 + 0.3
BAI0 = shot('bai_back', BACK0 + 8 * BT)
TIE0 = shot('tielan', BAI0 + 4 * BT); L['11'] = TIE0 + 0.3 # 11
SWAY0 = shot('sway', TIE0 + 5 * BT)                        # 12
PPOV = shot('ppov', SWAY0 + 4 * BT)
SPRAWL0 = shot('sprawl', qb(PPOV + 2 * BT))                # 13: on a bar line, with the music hit
OH0 = shot('oh', SPRAWL0 + 7 * BT); L['14'] = OH0 + 0.15   # 14
PAT0 = shot('pat', q(end('14') + 0.1)); L['15'] = PAT0 + 0.12                  # 15
FING0 = shot('finger', q(end('15') + 0.05)); L['16'] = FING0 + 0.12            # 16
COB0 = shot('cob', q(end('16') + 0.05)); COBHIT = COB0 + 0.21
ROOF0 = shot('roof', COB0 + 3 * BT)
RUN17 = shot('run17', ROOF0 + 4 * BT); L['17'] = RUN17 + 0.1                   # 17: 低头！
DUCK0 = shot('duck', q(end('17') + 0.1)); CARD17 = DUCK0 + 0.25; COUNT17 = DUCK0 + 0.45; TICK17 = DUCK0 + 1.05
BONK2 = shot('bonk2', DUCK0 + 8 * BT)                      # 18
SBEAM = shot('shou_beam', BONK2 + BT)
SHOW0 = shot('show', SBEAM + 5 * BT); L['19'] = SHOW0 + 0.1                    # 19, cut off mid-word
RINGP = shot('ring_pov', q(end('19') - 0.02)); L['20'] = RINGP + 0.12          # 20
LEAP0 = shot('leap', RINGP + 3 * BT)                       # 21
LAND0 = shot('landed', LEAP0 + 3 * BT)
LFACE = shot('luye_face', LAND0 + 3 * BT); L['22'] = LFACE + 0.35              # 22
ARR0 = shot('arrive', q(end('22') + 0.15))                 # 23
DOWN0 = shot('down', ARR0 + 2 * BT); CARD23 = DOWN0 + 0.35
SCR0 = shot('scream', DOWN0 + 8 * BT); L['24'] = SCR0 + 0.05                   # 24
STAT0 = shot('station', q(end('24') + 0.1)); L['25'] = STAT0 + 0.3             # 25
DIVE0 = shot('dive', STAT0 + 6 * BT)
DOOR = DIVE0 + 3 * BT
while abs(DOOR / BAR - round(DOOR / BAR)) < 0.1: DOOR += BT                    # the music dies in the MIDDLE of a bar
shot('shut', DOOR); T_END = DOOR + 14 / FPS                                    # the doors, and nothing else
SHOTS = SH
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[1]: cur = s
    return cur
def shot_end(name):
    for i, s in enumerate(SHOTS):
        if s[0] == name: return SHOTS[i + 1][1] if i + 1 < len(SHOTS) else T_END
def shot_start(name):
    for s in SHOTS:
        if s[0] == name: return s[1]
if __name__ == '__main__':
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [w[2] for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:9s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 3), 'shots', len(SHOTS), 'DOOR', DOOR, 'beat of bar', (DOOR % BAR) / BT)
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
