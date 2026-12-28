# Ep03 scene 3 ("大山": script rows 1-20) shared timeline.  seconds.   (pipeline copied from ep02/scene3/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'; REF = E + 'ref/'
TMP = '/private/tmp/claude-501/s/727487045136/scratchpad/e3s3/'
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
# hazard lights of the car 阿棍 is lying on: a steady beat from the first frame until the phone is crushed (orange tint in render.py, alarm beeps in audio.py)
HZ_PER = 0.84; HZ_ON = 0.42
def hazard(t): return (t % HZ_PER) < HZ_ON and t < CRACK2

SLAP1_0 = 0.0                                 # 1: the slap.  the palm rushes the lens, white impact frame
CRACK1 = SLAP1_0 + 0.38
CAR0 = CRACK1 + 1.0                           # 2: Logan on his back across car C's bonnet, windscreen webbed; blood, split lip, handprint (his LEFT cheek)
SIDE0 = CAR0 + 3.1                            # 3: her sideways view (the same drawing turned 90 degrees inside her laptop's call window, in code)
L['03'] = SIDE0 + 0.3                         # 丝雨: 守仁！！起来！你流血了！
SIYU03_0 = L['03'] + wt('03', '你') - 0.10     # ...at her desk, REC on
CARD_LX = L['03'] + wt('03', '流血') - 0.05    # CARD 流血
TOUCH0 = max(end('03') + 0.5, CARD_LX + 2.6)  # 4 (EN): He SLAPPED me. Who SLAPS?  (touching the handprint)
L['04'] = TOUCH0 + 0.45
FAT0 = end('04') + 0.45                       # 5: 胖哥, still face-down by the scale, one finger up: 他是冠军。扇耳光的冠军。
L['05'] = FAT0 + 0.5
CARD_EG = L['05'] + wt('05', '扇') - 0.05     # CARD 耳光
SCAN0 = max(end('05') + 0.4, CARD_EG + 2.6)   # 6: gold ghost of 大山's other hand; HUD 下一招：右边 · 0.6秒
HUD1 = SCAN0 + 0.75
SIYU07_0 = SCAN0 + 3.8                        # 7: 右边！右边！
L['07'] = SIYU07_0 + 0.2
THUMBS0 = end('07') + 0.3                     # 8: 右……右是哪边？！  (both hands up, thumbs out)   CARD 左 / 右
L['08'] = THUMBS0 + 0.45
CARD_ZY = L['08'] + wt('08', '右', 1) - 0.1
SLAP2_0 = max(end('08') + 0.35, CARD_ZY + 2.6)  # 9: the second slap (impact frame)
CRACK2A = SLAP2_0 + 0.25
SIT0 = CRACK2A + 0.8                          # ...Logan sitting on the concrete, stars, the matching handprint on his RIGHT cheek
SIYU10_0 = SIT0 + 2.9                         # 10 (EN): RIGHT! Your OTHER right!
L['10'] = SIYU10_0 + 0.2
SIYU11_0 = end('10') + 0.45                   # 11: 踢他下面！
L['11'] = SIYU11_0 + 0.3
YELL0 = end('11') + 0.4                       # 12: 下面？现在不是吃面的时候！  (on the floor, shouting at the phone)
L['12'] = YELL0 + 0.4
CHAIR0 = end('12') + 0.3                      # 13: 不是面！是蛋！踢他的蛋！  (standing on her chair)   CARD 蛋
L['13'] = CHAIR0 + 0.3
CARD_DAN = L['13'] + wt('13', '蛋') - 0.05
KICK0 = max(end('13') + 0.45, CARD_DAN + 2.6)  # 14: the kick.  one drawing, low angle; a temple bell, then nothing
DONG = KICK0 + 0.3
HIPS0 = DONG + 4.6                            # 15: 大山 looks down.  铁裆功。练了十年。   CARD 铁裆功
L['15'] = HIPS0 + 0.9
CARD_TDG = L['15'] + 0.05
FLAT0 = max(end('15') + 0.5, CARD_TDG + 2.9)  # 16 (EN): ...Of course you did.  (flat on his back)
L['16'] = FLAT0 + 1.0
PUCK0 = end('16') + 0.7                       # 17: 老板要这个灯。  (his hand beside the puck on the bonnet; the hologram still up)
L['17'] = PUCK0 + 1.2
PINCH0 = end('17') + 0.7                      # 18, before: finger and thumb close on it (the hologram still up)
CRUNCH = PINCH0 + 1.6                         # ...crunch (2-frame impact on the same drawing)
DISC0 = CRUNCH + 2 / FPS                      # 18, after: the flat disc in his palm.  the hologram stutters, the gold scatters, HUD 预测：—— and out
GOLD_OUT = DISC0 + 2.5                        # the last gold pixel (the HUD line) is gone here; nothing gold is drawn after this
LOOK0 = GOLD_OUT + 0.8                        # 19: ……坏了。  (大山 looking at it)   CARD 坏了
L['19'] = LOOK0 + 1.1
CARD_HL = L['19'] + 0.0
FAT2_0 = max(end('19') + 0.6, CARD_HL + 2.7)  # 20: 胖哥, from the floor: 老板会杀了我们的。
L['20'] = FAT2_0 + 0.45
HEEL0 = end('20') + 0.4                       # 大山 steps back: insert, his heel comes down on Logan's phone, 丝雨 on the screen
L['20b'] = HEEL0 + 0.35                       # 丝雨 (phone): 守—— (cut off)
CRACK2 = L['20b'] + 0.34                      # the phone goes; her voice, the alarm and the hazard lights all stop on this frame
T_END = CRACK2 + 2.6                          # silence, hard cut

SHOTS = [('slap1', SLAP1_0), ('car', CAR0), ('side', SIDE0), ('siyu03', SIYU03_0), ('touch', TOUCH0), ('fat', FAT0), ('scan', SCAN0), ('siyu07', SIYU07_0),
         ('thumbs', THUMBS0), ('slap2', SLAP2_0), ('sit', SIT0), ('siyu10', SIYU10_0), ('siyu11', SIYU11_0), ('yell', YELL0), ('chair', CHAIR0),
         ('kick', KICK0), ('hips', HIPS0), ('flat', FLAT0), ('puck', PUCK0), ('pinch', PINCH0), ('disc', DISC0), ('look', LOOK0), ('fat2', FAT2_0), ('heel', HEEL0)]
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
