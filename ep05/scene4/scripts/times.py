# Ep05 scene 4 ("拉": the run to the toilet, script rows 1-20) shared timeline.  seconds.   (pipeline copied from ep04/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/'
S4 = E + 'scene4/'; G = S4 + 'gen/'; AU = S4 + 'audio/'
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
def q(t): return round(t * FPS) / FPS                 # cuts land on frames
L = {}
# ---------------------------------------------------------------- rows 1-4: the railing
PALE0 = 0.0                                   # close on Logan: pale, a bead of sweat; his stomach turns over
GURGLE = 0.25
RAIL0 = q(1.8)                                # 1: from behind, at the railing: 丝雨……我要拉。 (a whisper)
L['01'] = RAIL0 + 0.45
L['02'] = end('01') + 0.4                     # 2: 还要辣？ (she does not look up from her phone)
PALE2_0 = q(L['02'] + wi('02', 2) - 0.1)      # ...你疯了吗？ over his face
SHOUT0 = q(end('02') + 0.35)                  # 3: 不是"辣"！是"拉"！一声！ (loud; the flat hand draws the first tone)
L['03'] = SHOUT0 + 0.22
POV4_0 = q(L['03'] + wi('03', 6) - 0.14)      # ...拉肚子的拉！ his POV: heads have turned; she finally looks up
STAMP = L['03'] + wi('03', 8) + 0.25          # HUD stamp 发音：正确 ✓ on the last 拉
CARDL = STAMP + 0.4                          # CARD 拉肚子 ✓ / 辣 ✗
L['04'] = end('03') + 0.6                    # 4: ……这次你说对了。
PATH0 = q(max(end('04') + 0.5, CARDL + 2.6)) # his POV down the path: the gold route unrolls
ROUTE = PATH0 + 0.25; HUD4 = PATH0 + 0.75
# ---------------------------------------------------------------- rows 5-15: the run (music from RUN0, dead stop at KICK0)
RUN0 = q(PATH0 + 3.4)                         # 5: side-on sprint
FACE0 = q(RUN0 + 1.5)                         #    his face, bouncing (drawing: caps_chase is not used here; see render)
FEET0 = q(RUN0 + 1.5)                         #    feet: tiny fast steps, knees together
GRP0 = q(FEET0 + 0.85)                        # 6: his POV: a wall of yellow caps.  HUD 人 ×31 · 会让路吗：不会 · 310米
SQZ0 = q(GRP0 + 2.1)                          # 7: in among them: 借过！借过！对不起！
L['07'] = SQZ0 + 0.18
CARDJ = L['07'] + 0.25                        # CARD 借过
OUT0 = q(end('07') + 0.2)                     # 8: out the far side, the flag in his LEFT fist; the guide's hand closed on nothing
EH = OUT0 + 0.45                              #    thirty-one people: "诶？"
CHASE0 = q(OUT0 + 1.6)                        #    from in front: thirty-one yellow caps after the flag.  HUD 跟着你的人 ×31 · 280米
KEEP0 = q(CHASE0 + 2.2)                       # 9: his POV: the keeper, megaphone up, palm out
L['09'] = KEEP0 + 0.22
PAST0 = q(end('09') + 0.2)                    # 10: already past her: 啥子？！
L['10'] = PAST0 + 0.22
SPARK = L['10'] + 0.5
BAM0 = q(PAST0 + 1.75)                        # 11: his POV: the route leaves the path and goes into the bamboo.  HUD 近路 · 省120米 · 78%
PING11 = BAM0 + 0.2
DIVE0 = q(BAM0 + 2.2)                         #     ...and he goes in (the same drawing rushing at the camera, leaves)
JAB0 = q(DIVE0 + 0.42)                        # 12: the clearing: 陆野 and his ring light.  家人们！今天，我跟熊猫比速度——
L['12'] = JAB0 + 0.35
CARDY = L['12'] + 0.3                         # CARD 陆野 Lù Yě · GFC 雏量级 · 粉丝 812万
BURST0 = q(end('12') - 0.02)                  # 13: out of the bamboo wall, flag first, the lit ring directly in front of his chest
CRASH0 = q(BURST0 + 0.72)                     #     white / black impact frames (no bodies)
BROKEN0 = CRASH0 + 4 / FPS                    #     the ring light on the paving, cracked and dark
SPIN0 = q(BROKEN0 + 1.75)                         # 14: his POV: 陆野 has spun round; the gold ghost of his left leg is already at head height
HUDK = SPIN0 + 0.3                            #     HUD 下一招：高扫腿 · 右边 · 0.3秒
STILL = SPIN0 + 1.55                          #     HUD, larger: 建议：别动
KICK0 = q(SPIN0 + 3.0)                        # 15: the freeze.  The music stops dead.
# ---------------------------------------------------------------- rows 16-20
LCLOSE0 = q(KICK0 + 4.2)                      # 16: ……你没躲。
L['16'] = LCLOSE0 + 0.7
CARDD = L['16'] + 0.1                         # CARD 躲 duǒ = to dodge
RIGID0 = q(max(end('16') + 0.9, CARDD + 2.7)) # 17: 我不敢动。一动…… (through his teeth; the foot still beside his glasses)
L['17'] = RIGID0 + 0.45
LFACE0 = q(L['17'] + wi('17', 5) - 0.12)      #     ……就出来了。 on 陆野's face as it lands
POINT0 = q(end('17') + 0.75)                  # 18: already two steps back, pointing: ……厕所在那边。快滚。
L['18'] = POINT0 + 0.4
TOIL0 = q(end('18') + 0.3)                    # 19: already ten metres down the path, flag up: 听懂了！
L['19'] = TOIL0 + 0.3
CNT0 = TOIL0 + 1.25; CNT1 = CNT0 + 0.9         #     counter 假装听懂: 5 / 真的听懂: 2 -> 3
DOOR0 = q(CNT1 + 1.5)       # 20: the toilet block; the door slams; quiet.  The flag planted in the flower bed.
SLAM = DOOR0 + 0.3
QUEUE0 = q(DOOR0 + 2.4)                       #     thirty-one yellow caps have formed a queue behind the flag; 丝雨 films them (REC on)
REC_ON = QUEUE0 + 0.9
T_END = q(QUEUE0 + 5.9)
MUS = [RUN0, CHASE0, JAB0, BURST0, CRASH0, SPIN0]     # where each music section starts (the bar restarts on these cuts)

SHOTS = [('pale', PALE0), ('rail', RAIL0), ('pale2', PALE2_0), ('shout', SHOUT0), ('pov4', POV4_0), ('path', PATH0), ('run', RUN0), ('feet', FEET0), ('grp', GRP0),
         ('sqz', SQZ0), ('out', OUT0), ('chase', CHASE0), ('keep', KEEP0), ('past', PAST0), ('bam', BAM0), ('dive', DIVE0), ('jab', JAB0), ('burst', BURST0),
         ('crash', CRASH0), ('broken', BROKEN0), ('spin', SPIN0), ('kick', KICK0), ('lclose', LCLOSE0), ('rigid', RIGID0), ('lface', LFACE0), ('point', POINT0),
         ('toil', TOIL0), ('door', DOOR0), ('queue', QUEUE0)]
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
    for k in L: print(k, round(L[k], 2), round(end(k), 2))
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS), ' run section', round(KICK0 - RUN0, 2), 's')
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
