# Ep04 scene 5 ("Lantern 眼镜": script rows 1-25 + end card) shared timeline.  seconds.   (pipeline copied from ep03/scene5/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S5 = E + 'scene5/'; G = S5 + 'gen/'; AU = S5 + 'audio/'
J = json.load(open(AU + 'lines2.json'))
FPS = 24
def wt(lid, word, nth=0):
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…“”"').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def wi(lid, i): return J[lid]['words'][i][0]          # start of the i-th word boundary (some boundary texts come back garbled; index is safer)
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return min(w[0] + w[1], dur(lid))
def end(lid): return L[lid] + dur(lid)
L = {}
EST0 = 0.0                                    # 1: his desk in morning light, through the glasses (status corner).  CARD 星期四 · 早上.  knocking
KNOCK = 0.7; LATCH = 2.0
DOOR0 = 2.45                                   # his POV: 丝雨 in the doorway, a gold wireframe that fills in to her
FILL0 = DOOR0 + 0.7; TAG0 = DOOR0 + 1.35      # tag: 刘丝雨 · 合伙人 / 预测：翻白眼 · 97%
TWO0 = DOOR0 + 3.4                            # 2: normal view: she points at the module by his right temple
L['02'] = TWO0 + 0.45
ARMS0 = end('02') + 0.4                       # 3: 是灯！我修好了！我现在穿着它！ (arms out)
L['03'] = ARMS0 + 0.3
PUNCH = L['03'] + wi('03', 5) - 0.08          # punch in on 我现在穿着它 (the wrong verb)
ROLL0 = end('03') + 0.5                       # 4: his POV: she rolls her eyes; the tag ticks 翻白眼 ✓
ROLL_T = ROLL0 + 0.3; TICK = ROLL_T + 0.25
L['04'] = ROLL0 + 0.95
CARDD = L['04'] + wi('04', 2) - 0.1           # CARD 戴眼镜 ✓ / 穿眼镜 ✗
LIST0 = end('04') + 0.55                      # 5: his POV: the HUD writes a list, he reads it out   (eyes back to normal)
CARDD_END = max(CARDD + 2.8, LIST0 + 0.3)
L['05'] = LIST0 + 0.55
ITEMS = [L['05'] + wi('05', i) - 0.22 for i in range(5)]      # 戴： / 帽子 / 手表 / 口罩 / 安全——   each appears just before he says it
READ0 = L['05'] + wi('05', 3) - 0.28          # normal view: Logan reading off his own lens (口罩、安全……)
LIST2_0 = L['05'] + wi('05', 5) - 0.3         # POV: 安全什么？  the list has stopped at 安全——
L['06'] = end('05') + 0.12                    # 6: 别念了！
PALM0 = L['06'] + 0.16                        # ...her palm lands flat on the lens: dark
HAT0 = max(end('06') + 0.6, PALM0 + 1.25)     # 7: the palm comes away; the list finishes: 安全帽 + a tiny hard hat
PALM_OFF = 0.3
L['07'] = HAT0 + 0.9
HATDONE = L['07'] - 0.12
CARDHAT = L['07'] + 0.55                      # CARD 安全帽 ānquánmào = hard hat
INN0 = L['07'] + wi('07', 1) - 0.25           # normal view: 你以为是什么？ (innocent)
TWO8_0 = max(end('07') + 0.5, CARDHAT + 2.6)  # 8: 它真的能用吗？ (she is still pointing at it; steps inside)
CARDHAT_END = TWO8_0
L['08'] = TWO8_0 + 0.3
SLIP0 = end('08') + 0.55                      # 9: his POV: she already has a slipper raised
DOORSHUT = SLIP0 - 0.35
L['09'] = SLIP0 + 0.6                         # 打我。
HUDN = L['09'] + 0.8                          # HUD 下一招：拖鞋 · 左边 · 0.7秒  + the gold ghost of her arm finishing the throw
THROW = HUDN + 2.5                            # the count runs 0.7 -> 0.0 over the last 0.7 s
FLY0 = THROW                                  # the slipper in flight (cutout over a blurred room, speed lines)
DODGE0 = FLY0 + 7 / 24                        # 10: already moved: leaning to HIS right, slipper flat on the door by his left ear, left hand making an L
L['10'] = DODGE0 + 0.6
STANCE0 = max(end('10') + 0.7, DODGE0 + 2.2)  # 11: 再来。 he drops into a stance, glasses off, folded, held out to the side without looking
L['11'] = STANCE0 + 0.2                      # 丝雨, off screen: 再来。
HAND0 = STANCE0 + 2.0                         # insert: her hand takes them (both hands on the glasses); hold on the gold module
FLY2_0 = HAND0 + 2.2                          # 12: the second slipper in flight
HIT0 = FLY2_0 + 6 / 24                        # 啪！ impact: flat across his face, square on the nose tape
FLOOR0 = HIT0 + 0.9                           # on his back on the floor, the slipper on his chest
HOLDS0 = FLOOR0 + 1.8                         # 13: the glasses in her own hand ...你把灯给我了。
L['13'] = HOLDS0 + 1.15
FLOOR2_0 = end('13') + 0.55                   # 14 (EN): ...That's gonna be a problem.
L['14'] = FLOOR2_0 + 0.45
CARDZ = L['14'] + 0.7                         # CARD 戴 ↔ 摘 · 穿 ↔ 脱 / 打架要摘眼镜。摘了眼镜，没有灯。
WEARS0 = max(end('14') + 0.8, CARDZ + 2.9)    # 15: she puts them on; too big, they slide down her nose
SCAN_T = WEARS0 + 0.8
HPOV0 = WEARS0 + 1.5                          # her POV: Logan as a gold wireframe; the ghost poses scatter five ways; red HUD
SCAT = HPOV0 + 0.7; REDHUD = HPOV0 + 1.05
WEARS2_0 = REDHUD + 2.6                      # 16: 它看不懂你。……跟我一样。
L['16'] = WEARS2_0 + 0.35
HPOV2_0 = end('16') + 0.5                     # 17: her POV: the status corner, which she reads aloud (she looks round his room)
L['17'] = HPOV2_0 + 0.55
CARDV = L['17'] + 0.35                        # CARD 签证 qiānzhèng = visa
SIT0 = end('17') + 0.55                       # 18 (EN): My mom found a one-way ticket. Nine hundred bucks.  (sitting on the floor, not looking at her)
L['18'] = SIT0 + 0.6
ASK0 = end('18') + 0.6                       # 19: 你想回去吗？ (she has taken the glasses off and holds them)
L['19'] = ASK0 + 0.4
GIVE0 = end('19') + 0.8                       # 20: insert: both their hands on the glasses  ...不想。
L['20'] = GIVE0 + 0.55
ON0 = GIVE0 + 2.05                            # ...and they are on his face.  21: 那个视频，发吧。软件没人看。
BOOT = ON0 + 0.3
L['21'] = ON0 + 0.85
HER0 = L['21'] + wi('21', 8) - 0.22           # 打架有人看。 on her (her own Ep 1 line)
L['22'] = end('21') + 0.55                    # 22: ……那是我说的。
POST0 = end('22') + 0.45                      # insert (code): her phone: the title, 发布 -> 已发布
TAP = POST0 + 1.3; POSTED = TAP + 0.3
REC0 = POSTED + 1.3                          # his POV: she raises the phone at him; the REC dot comes on (first time this episode)
REC_ON = REC0 + 0.65
L['23'] = REC0 + 1.15                         # 23: Rex说，这个城市没人要我们。
LOG23_0 = L['23'] + wi('23', 7) - 0.2         # 他说的是“这个”城市。 (on Logan)
TRIP0 = end('23') + 0.55                      # 24: his POV: 你需要休息。我需要素材。  the tag rewrites itself: 预测：麻烦 · 100%
L['24'] = TRIP0 + 0.45
TAGRW = L['24'] + wi('24', 3) - 0.15
CARDS = L['24'] + wi('24', 5) - 0.1                          # CARD 素材 sùcái = footage, material
OHNO0 = max(end('24') + 0.8, CARDS + 2.6)     # 25 (EN): ...Oh no.
L['25'] = OHNO0 + 0.55
BLACK0 = end('25') + 0.85                     # cut to black
ENDC0 = BLACK0 + 0.7                          # end card: the episode's gold words
TITLE0 = ENDC0 + 5.8                          # 未完待续…… 第5集：《四川》（上）
T_END = TITLE0 + 3.3

SHOTS = [('est', EST0), ('door', DOOR0), ('two', TWO0), ('arms', ARMS0), ('arms2', PUNCH), ('roll', ROLL0), ('list', LIST0), ('read', READ0), ('list2', LIST2_0),
         ('palm', PALM0), ('hat', HAT0), ('inn', INN0), ('two8', TWO8_0), ('slip', SLIP0), ('fly', FLY0), ('dodge', DODGE0), ('stance', STANCE0), ('hand', HAND0),
         ('fly2', FLY2_0), ('hit', HIT0), ('floor', FLOOR0), ('holds', HOLDS0), ('floor2', FLOOR2_0), ('wears', WEARS0), ('hpov', HPOV0), ('wears2', WEARS2_0),
         ('hpov2', HPOV2_0), ('sit', SIT0), ('ask', ASK0), ('give', GIVE0), ('on', ON0), ('her', HER0), ('post', POST0), ('rec', REC0), ('log23', LOG23_0),
         ('trip', TRIP0), ('ohno', OHNO0), ('black', BLACK0), ('endc', ENDC0), ('title', TITLE0)]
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
    assert all(a[1] < b[1] for a, b in zip(SHOTS, SHOTS[1:])), 'shots out of order'
