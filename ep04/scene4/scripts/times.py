# Ep04 scene 4 ("妈妈": script rows 1-21) shared timeline.  seconds.   (pipeline copied from ep03/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S4 = E + 'scene4/'; S5 = S4; G = S4 + 'gen/'; AU = S4 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
EST0 = 0.0                                    # 1: night. Logan has dropped into the desk chair (door, chair squeak)
LAP0 = 2.9                                    # the laptop wakes (code): 提醒 · 签证到期 · 还有47天
REM = LAP0 + 0.7                              # the reminder slides in
RING0 = LAP0 + 3.0                            # 2: 来电 · 妈妈 · 视频通话; he sees himself in the dark preview window
CALL0 = RING0 + 2.7                           # he answers: Mum big, self-view small
TIP0 = CALL0 + 0.55; TIP1 = TIP0 + 0.6        # he tips the lid back: the self-view slides up his face to the forehead
L['03'] = TIP1 + 0.3                          # 3: Logan? Honey, all I can see is your forehead.
FORE0 = L['03'] + wt('03', 'forehead') - 0.25 # punch in on the self-view: a forehead
L04_0 = end('03') + 0.55                      # 4: It's a... respect thing. Over here.   (holding the lid back with his LEFT hand)
L['04'] = L04_0 + 0.35
M05_0 = end('04') + 0.4                       # 5: Your uncle says hi.
L['05'] = M05_0 + 0.3
COW0 = L['05'] + wt('05', 'So') - 0.15        # So does the cow.  (the Ep 1 cow)
COWT = L['05'] + wt('05', 'cow') + 0.12       # it turns its head and looks at the camera
L06_0 = max(end('05') + 0.9, COWT + 1.25)     # 6: Mom. I did NOT grow up on that farm.
L['06'] = L06_0 + 0.3
M07_0 = end('06') + 0.4                       # 7: Nobody said you did, sweetie.
L['07'] = M07_0 + 0.3
LIS7_0 = L['07'] + wt('07', "How's") - 0.15   # How's the company?  (Logan, listening, still holding the lid)
M07B_0 = L['07'] + wt('07', "How's", 1) - 0.15  # How's that girl...
L08_0 = L['07'] + wt('07', 'See-you') - 0.2   # ...See-you?  (lands on Logan)
L['08'] = end('07') + 0.45                    # 8: 是“丝雨”。一声，三声。
CARDS = L['08'] + wt('08', '丝雨') + 0.1       # CARD 丝雨 Sīyǔ ✓ / "See you" ✗ + a small gold sparkle
M08_0 = L['08'] + wt('08', '一') - 0.2         # ...一声，三声。 (Mum, not following)
L09_0 = max(end('08') + 0.75, CARDS + 3.0)    # 9: Company's great. We're...
CARDS_END = L09_0
L['09'] = L09_0 + 0.3
PUCK9_0 = L['09'] + wt('09', 'between') - 0.3 # ...between clients.  (the flat puck on the desk)
M10_0 = end('09') + 0.6                       # 10: Your dad found a flight.
L['10'] = M10_0 + 0.3
TICK0 = L['10'] + wt('10', 'One') - 0.2       # One way. Nine hundred dollars.  (she holds her phone up to her camera; the ticket is drawn in code)
M10B_0 = L['10'] + wt('10', "We'd") - 0.2     # We'd pay, honey. Just say the word.
FORE2_0 = end('10') + 0.35                    # a beat too long: the forehead does not move
L11_0 = FORE2_0 + 1.45                        # 11: ...I'm good, Mom. I gotta go. Love you.
L['11'] = L11_0 + 0.45
M12_0 = end('11') + 0.45                      # 12: Love you. Say hi to See-you.
L['12'] = M12_0 + 0.3
FORE3_0 = L['12'] + wt('12', 'And') - 0.15    # And wear your glasses, you squint.  (the self-view: forehead and the top rim of his glasses)
HANG = L['12'] + speech_end('12') + 0.5       # she hangs up
END0 = HANG                                   # 通话结束.  Silence.
GL13_0 = END0 + 1.6                           # 13: glasses off, in his LEFT hand; the flat puck beside them
GLINT = GL13_0 + 1.3                          # a small gold glint crosses one lens
NOG0 = GL13_0 + 3.0                           # 14 (inner voice): Lantern's dead.
L['14a'] = NOG0 + 0.5
PK14_0 = end('14a') + 0.45                    # ...No. Things don't die.  (the puck)
L['14b'] = PK14_0 + 0.35
NOG2_0 = end('14b') + 0.35                    # Lantern's BROKEN.
L['14c'] = NOG2_0 + 0.3
PK14B_0 = L['14c'] + wt('14c', 'And') - 0.2   # And broken, I can fix.
CARDX = L['14c'] + wt('14c', 'fix') - 0.1     # CARD 修 xiū = to repair
MONT0 = max(end('14c') + 1.0, CARDX + 2.6)    # 15: montage, four stills, each stamped
MD = 2.4
M1, M2, M3, M4 = MONT0, MONT0 + MD, MONT0 + 2 * MD, MONT0 + 3 * MD
PALM0 = MONT0 + 4 * MD                        # 16: the finished glasses on his open palm
WEAR0 = PALM0 + 2.4                           # ...on his face, eyes closed
BOOT0 = WEAR0 + 2.1                           # 17: his point of view.  black.  the lantern icon; 灯 · 启动中……; 你好，守仁。
CHIME = BOOT0 + 0.35; BOOT_TXT = BOOT0 + 0.9; HELLO = BOOT0 + 2.3
ALIVE0 = BOOT0 + 3.7                          # 18: 灯！你活了！
L['18'] = ALIVE0 + 0.4
HUD19_0 = end('18') + 0.75                    # 19: the HUD answers in text
PING = HUD19_0 + 0.3; TYPE19 = HUD19_0 + 0.45; CARDF = HUD19_0 + 2.0
L20_0 = max(HUD19_0 + 4.4, CARDF + 2.5)       # 20: ...She's been training you.
L['20'] = L20_0 + 0.6
HUD21_0 = end('20') + 0.7                     # 21: the HUD outlines the chair: 椅子 · 预测：会响 · 99%
TAG21 = HUD21_0 + 0.5
STAT0 = HUD21_0 + 2.2                         # the status corner writes itself bottom left
TICK_Q = STAT0 + 1.3; TICK_V = STAT0 + 2.1; MIDN = STAT0 + 2.7      # 钱够 9→8 · 签证 47→46 · 已过零点
L21_0 = STAT0 + 3.5                           # cut to his face on the line: ...Thanks for the reminder.
L['21'] = L21_0 + 0.35
BLACK0 = end('21') + 0.45                     # hard cut
T_END = BLACK0 + 0.4

SHOTS = [('est', EST0), ('lap', LAP0), ('ring', RING0), ('call', CALL0), ('fore', FORE0), ('l04', L04_0), ('m05', M05_0), ('cow', COW0), ('l06', L06_0),
         ('m07', M07_0), ('lis7', LIS7_0), ('m07b', M07B_0), ('l08', L08_0), ('m08', M08_0), ('l09', L09_0), ('puck9', PUCK9_0), ('m10', M10_0), ('tick', TICK0),
         ('m10b', M10B_0), ('fore2', FORE2_0), ('l11', L11_0), ('m12', M12_0), ('fore3', FORE3_0), ('endc', END0), ('gl13', GL13_0), ('nog', NOG0), ('pk14', PK14_0),
         ('nog2', NOG2_0), ('pk14b', PK14B_0), ('mo1', M1), ('mo2', M2), ('mo3', M3), ('mo4', M4), ('palm', PALM0), ('wear', WEAR0), ('boot', BOOT0),
         ('alive', ALIVE0), ('hud19', HUD19_0), ('l20', L20_0), ('hud21', HUD21_0), ('l21', L21_0), ('black', BLACK0)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2))
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
