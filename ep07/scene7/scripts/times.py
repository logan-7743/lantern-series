# Ep07 scene 7 (打断了: script rows 1-18) shared timeline, seconds.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene7/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
def at(lid, word, nth=0, d=-0.08): return L[lid] + wt(lid, word, nth) + d
ASSIST = 0.0                                    # 1: the phone at arm's length.  RING = the two rings
RING = (0.05, 1.55)
CALL = 1.45                                     #    insert: 来电 · 老板
LYPH = CALL + 1.65                              #    陆野, gloves off, speaker on
TAP = LYPH + 0.35
L['02'] = TAP + 0.40                            # 2: Rex
LGRIB = at('02', "he's", 0, -0.10)              #    "still in one piece": Logan is about to object
LYHARD = at('02', 'kid', 0, -0.22)              #    陆野 stops being afraid
HANG = end('02')                                # 3: cut INSIDE Rex's word: the thumb on the red button, the beep
CUTB = HANG + 0.02
ENDED = HANG + 0.50                             #    通话结束
STEP = HANG + 2.05                              #    the assistant takes one step away
LYCAM = STEP + 1.55                             # 4: to the camera
L['04'] = LYCAM + 0.45
CARD4 = at('04', '打断', 0, -0.06)               #    the card from scene 5
TICK = at('04', '打断', 1, 0.30)                 #    the gold tick on line 1: to interrupt
HUNG = TICK + 0.75                              #    the wall: 挂了？！
MAIL = TICK + 2.55                              # 5: the mail
MAILS = [MAIL + 0.35, MAIL + 0.75, MAIL + 1.20, MAIL + 1.65]
CARD5 = MAIL + 1.70
GLASS = MAIL + 4.25                             # 6: both hands on the glasses
POV6 = GLASS + 1.35                             #    his view, sharp again
SHARP = POV6 + 0.35
HUD6 = POV6 + 0.75; STRIKE = HUD6 + 0.65; PRED = STRIKE + 0.75
LYSIT = PRED + 1.40                             # 7
L['07'] = LYSIT + 0.35
SIWAT = end('07') + 0.45                        # 8
L['08'] = SIWAT + 0.40
CARD8 = at('08', '没', 0, -0.06)
LYDAWN = max(end('08') + 0.35, CARD8 + 2.55)    # 9
L['09'] = LYDAWN + 0.45
SIWAIT = at('09', '是', 0, 1.42)                 #    she is already there and waiting for him
LYD2 = at('09', '现在', 0, 0.55)
L['10'] = end('09') + 0.60                       # 10: 愿赌服输 on his face, then the hand
SHAKE = at('10', '灯', 0, -0.28)
HUD10 = at('10', '一个月', 0, 0.10)
SITIP = max(end('10') + 0.4, HUD10 + 2.55)       # 11
L['11'] = SITIP + 0.30
TIPS = at('11', '五万', 0, -0.10)                #    her phone, line by line
SITIP2 = at('11', '我们', 0, -0.62)
TIPS2 = at('11', '正好', 0, -0.10)
T11 = [TIPS + 0.08, at('11', '拿', 0, 0.0), TIPS2 + 0.10, at('11', '一万', 0, 0.05), at('11', '一万', 0, 1.55), at('11', '一万', 0, 2.55)]     # one time per row of the sum
COUNT = T11[5] + 2.35                           # 12
L['12'] = COUNT + 0.40
SIGROW = end('12') + 0.30                       # 13
L['13'] = SIGROW + 0.25
CARD13 = at('13', '增长', 0, -0.05)
OFF = max(end('13') + 0.6, CARD13 + 2.6)        # 14: the thumb, the REC dot goes out
PRESS = OFF + 0.75
SIPACK = PRESS + 1.05
L['14'] = SIPACK + 0.75
WIPE = end('14') + 0.55
GUARD = WIPE + 1.85                             # 15: ruined
L['15'] = GUARD + 0.10
GUARD2 = at('15', '哪儿', 0, -0.18)
CARD15 = end('15') + 0.52                       #    after the caption has gone: the card lies on his chest, not on his face
POV15 = CARD15 + 2.55
HUD15 = POV15 + 0.20
L['16'] = HUD15 + 1.55                          # 16: she does not turn round
SISOFT = at('16', '站', 0, -0.30)
WIDE17 = end('16') + 0.75                       # 17
L['17'] = WIDE17 + 1.05
GREY = at('17', '现在', 0, -0.25)
BAI = end('17') + 0.55                          # 18
L['18'] = BAI + 0.85
FLAT = end('18') + 0.55
T_END = FLAT + 2.9                              # hard cut
SHOTS = [('assist', ASSIST), ('call', CALL), ('lyph', LYPH), ('lgrib', LGRIB), ('lyhard', LYHARD), ('hang', HANG), ('step', STEP), ('lycam', LYCAM), ('mail', MAIL), ('glass', GLASS), ('pov6', POV6), ('lysit', LYSIT),
         ('siwat', SIWAT), ('lydawn', LYDAWN), ('siwait', SIWAIT), ('lyd2', LYD2), ('shake', SHAKE), ('sitip', SITIP), ('tips', TIPS), ('sitip2', SITIP2), ('tips2', TIPS2), ('count', COUNT), ('sigrow', SIGROW),
         ('off', OFF), ('sipack', SIPACK), ('wipe', WIPE), ('guard', GUARD), ('guard2', GUARD2), ('pov15', POV15), ('sisoft', SISOFT), ('wide17', WIDE17), ('grey', GREY), ('bai', BAI), ('flat', FLAT)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2), [(round(L[k] + w[0], 2), w[2]) for w in J[k]['words']])
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
