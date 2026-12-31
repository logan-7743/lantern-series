# Ep07 scene 6 (站, script rows 1-19) shared timeline, seconds.
import json, math
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'; E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene6/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json')); FPS = 24
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}; SHOTS = []
def shot(n, t): t = round(t * FPS) / FPS; SHOTS.append((n, t)); return t
KOB = shot('kob', 0.0); CARD1 = 0.12; L['01'] = 0.62              # 1: the knee lands on frame 0
PRESS = shot('press', 2.70)
PARM = shot('pov_arm', PRESS + 0.92); HUD2 = PARM + 0.16          # 2
WRIST = shot('wrist', PARM + 2.70); L['03'] = WRIST + 0.42        # 3
UNDER = shot('ly_under', end('03') + 0.55)                        #    no answer
FOLD = shot('fold', UNDER + 1.30); L['04'] = FOLD + 0.42          # 4
ROPE = shot('si_rope', end('04') + 0.75); L['05'] = ROPE + 0.10   # 5
CARD5 = L['05'] + wi('05', 5) - 0.06
OH = shot('logan_oh', end('05') + 0.10)
ANKLE = shot('ankle', max(OH + 1.05, CARD5 + 2.6)); GRAB = ANKLE + 0.42      # 6
FALL = shot('fall', ANKLE + 1.40)
GIFT = shot('wall_g', FALL + 1.75); BELT = GIFT + 0.35            # 7
GOLDF = shot('ly_gold', GIFT + 2.95)
BAIF = shot('bai_face', GOLDF + 1.60); L['08'] = BAIF + 0.50      # 8
STUP = shot('standup', end('08') + 0.42)
POV9 = shot('pov9', STUP + 2.70)                                  # 9
NAME = shot('si_name', POV9 + 2.35); L['10'] = NAME + 0.06        # 10
WIND = shot('wind', end('10') + 0.04)
FREEZE = shot('freeze', WIND + 0.625)                             # 11: nothing at all from here ...
FWALL = shot('ly_wall', FREEZE + 3.0)                             # 12
FARM = shot('ly_arm', FWALL + 1.75)
FLOG = shot('logan_up', FARM + 1.75)
FOOT = shot('foot', FLOG + 1.85); SET = FOOT + 0.42               # 13: ... to here
PBRK = shot('pov_break', FOOT + 1.40); BREAK = PBRK + 0.45
HIPS = shot('hips', PBRK + 1.75)                                  # 14
LEGB = shot('legback', HIPS + 0.92)
UP = shot('up', LEGB + 0.75); BELL = round((UP + 0.75) * FPS) / FPS
PAIR = shot('pair', BELL + 2.30)                                  # 15
LY15 = shot('ly15', PAIR + 1.75); L['15'] = LY15 + 0.45
LG16 = shot('lg16', end('15') + 0.50); L['16'] = LG16 + 0.40; CARD16 = LG16 + 0.30            # 16
HARD = shot('hard', max(end('16') + 0.35, CARD16 + 2.6)); L['17'] = HARD + 0.45               # 17
WALLQ = shot('wall_q', end('17') + 0.85); QS = WALLQ + 1.0; REN = QS + 1.05                    # 18: one full second of nothing
AWAY = shot('ly_away', REN + 2.05); L['19'] = AWAY + 0.40         # 19
PAPER = shot('bai_paper', end('19') + 0.40)
T_END = round((PAPER + 1.55) * FPS) / FPS
# ---- the round clock, seconds left.  Played time is longer than the clock in this scene: it runs evenly between the values the script gives, never backward, and reaches 0:00 on the bell.
KNOT = [(0, 20.95), (WRIST, 16.0), (ROPE, 13.0), (FALL, 9.0), (FREEZE, 4.0), (FARM, 3.0), (FLOG, 2.0), (FOOT, 1.0), (BELL, 0.0), (999, 0.0)]
def clock(t):
    for (a, x), (b, y) in zip(KNOT, KNOT[1:]):
        if a <= t < b: return x + (y - x) * (t - a) / (b - a)
    return 0.0
def shot_at(t):
    cur = SHOTS[0]
    for s in SHOTS:
        if t >= s[1] - 1e-6: cur = s
    return cur
def shot_end(name):
    for i, s in enumerate(SHOTS):
        if s[0] == name: return SHOTS[i + 1][1] if i + 1 < len(SHOTS) else T_END
def shot_start(name):
    for s in SHOTS:
        if s[0] == name: return s[1]
if __name__ == '__main__':
    ct = lambda s: f'0:{int(math.ceil(s - 1e-6)):02d}'
    for n, t in SHOTS: print(f'{n:10s} {t:6.2f} {shot_end(n) - t:5.2f}  {ct(clock(t))} -> {ct(clock(shot_end(n) - .02))}')
    for k in L: print(k, round(L[k], 2), round(end(k), 2), end='; ')
    print('\nT_END', T_END, len(SHOTS)); assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:]))
