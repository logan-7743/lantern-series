# Ep07 scene 8 (换锁, the closing tag: script rows 1-14) shared timeline, seconds.   (pipeline copied from ep06/scene8/scripts/times.py)
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene8/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
LOCK0 = 0.0                                   # 1: a key that will not turn.  CARD 星期二 · 夜里 11:40
KEYT = (0.45, 0.95, 1.40, 1.55)               #    the key jams
CARD1 = 0.30
WIDE0 = 2.2                                   #    the three of them in front of the door
LUG0 = WIDE0 + 2.2                            #    suitcase, backpack, chair, lined up
CARD1E = CARD1 + 3.0
READ0 = LUG0 + 2.2                            # 2: 租约第9条
L['02'] = READ0 + 0.35
NOTE0 = L['02'] + wt('02', '只能') - 0.10     #    the notice.  CARD 换锁
CARD_HS = NOTE0 + 0.45
PENC = NOTE0 + 2.35                           #    down to the pencil line
BAI0 = NOTE0 + 5.0                            # 3: 我站着睡，也算？
L['03'] = BAI0 + 0.40
SIT0 = end('03') + 0.75                       # 4: the chair does not squeak
CHAIR0 = SIT0 + 2.9                           # 4a
L['4a'] = CHAIR0 + 0.55
RING0 = end('4a') + 0.35                      #    来电 · 老板
CALL0 = RING0 + 1.55                          # 5: he has picked up
L['05'] = CALL0 + 0.30
LIS0 = L['05'] + wt('05', "You're") - 0.12    #    You're still standing. Here's what I'm gonna do for you.
CALL2 = L['05'] + wt('05', "I'm", 1) - 0.12   #    I'm gonna let you keep standing.
DOOR0 = L['05'] + wt('05', 'Outside') - 0.04  #    Outside.
L['06'] = DOOR0 + 1.35                        # 6: There's something in the envelope.
GLINT = L['06'] + wt('06', 'envelope') + 0.05
CALL3 = L['06'] + wt('06', 'This') - 0.12     #    This one, don't give back.
HANG0 = end('06') + 0.10                      #    通话结束
OPEN0 = HANG0 + 0.95                          # 7: he opens it, 丝雨 leans in
RIP = OPEN0 + 0.30
TICK0 = OPEN0 + 2.2                           # 8: the ticket
PAID = TICK0 + 0.9
REACT0 = TICK0 + 3.9                          #    丝雨 reads it
TPOV0 = REACT0 + 1.15                         #    his POV: 还有3天.  CARD 单程 / 头等舱
HUD8 = TPOV0 + 0.35
CARD_T = TPOV0 + 0.90
MSG0 = TPOV0 + 4.1                            # 9: How's the horse? Did you eat?
MSGIN = MSG0 + 0.40
TYPE0 = MSG0 + 2.7
SEND = TYPE0 + 1.75
FACE0 = SEND + 0.80                           #    his face, lit by it
SENTT = "He's good. I'm good."
ASK0 = FACE0 + 2.2                            # 10: 去你家，行吗？
L['10'] = ASK0 + 0.55
MINE0 = end('10') + 0.35                      # 11: 我家？
L['11'] = MINE0 + 0.60
MINE1 = L['11'] + wt('11', '六个') - 0.12     #    六个人，两张床。 (on him)
MINE2 = L['11'] + wt('11', '我', 1) - 0.14    #    我睡沙发。
STAIR0 = end('11') + 0.70                     # 12: 我在新海有个地方。没有门。
L['12'] = STAIR0 + 0.60
STAIR1 = L['12'] + wt('12', '没有', 1) - 0.12 #    没有门，就不用锁。
HAT0 = end('12') + 0.55                       # 13: the cap goes back on the handle
POCK0 = HAT0 + 1.75                           #     the ticket goes into the pocket
SAW0 = POCK0 + 1.9                            #     she saw.  帽子，你还了。
L['13'] = SAW0 + 0.55
LAST0 = end('13') + 0.45                      # 14: he opens his mouth
PART0 = LAST0 + 1.15
FLICK = LAST0 + 2.25
DARK0 = LAST0 + 2.75                           #     the bulb goes out
BLACK0 = DARK0 + 0.5
ENDC0 = BLACK0 + 1.1                          # end card, two pages of gold words
NW1, NW2 = 30, 25
ENDC2 = ENDC0 + 0.2 + NW1 * 0.05 + 1.7
TITLE0 = ENDC2 + 0.1 + NW2 * 0.05 + 1.8       # 未完待续…… 第8集：《天台》
T_END = TITLE0 + 3.4
SHOTS = [('lock', LOCK0), ('wide', WIDE0), ('lug', LUG0), ('read', READ0), ('note', NOTE0), ('bai', BAI0), ('sit', SIT0), ('chair', CHAIR0), ('ring', RING0), ('call', CALL0), ('lis', LIS0), ('call2', CALL2),
         ('door', DOOR0), ('call3', CALL3), ('hang', HANG0), ('open', OPEN0), ('tick', TICK0), ('react', REACT0), ('tpov', TPOV0), ('msg', MSG0), ('face', FACE0), ('ask', ASK0), ('mine', MINE0), ('mine1', MINE1), ('mine2', MINE2),
         ('stair', STAIR0), ('stair1', STAIR1), ('hat', HAT0), ('pock', POCK0), ('saw', SAW0), ('last', LAST0), ('black', BLACK0), ('endc', ENDC0), ('endc2', ENDC2), ('title', TITLE0)]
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
