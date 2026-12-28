# Ep02 scene 3 ("Rex at the door": script lines 1-25) shared timeline.  seconds.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/'
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S3 = E + 'scene3/'; G = S3 + 'gen/'; AU = S3 + 'audio/'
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
HALL0 = 0.0                                   # 1: night corridor, flickering tube; Logan trudges up (noodle on the cap, backpack glowing)
STOP0 = 3.6                                   # 2: he stops; the noodle drops off the cap
NOODLE = STOP0 + 0.45
SIL0 = STOP0 + 1.9                            # a big silhouette by his door
ARMS0 = SIL0 + 2.4                            # 3 (EN): Logan! Big fan. BIG fan.   CARD Rex Calloway
L['03'] = ARMS0 + 0.35
CARDR = ARMS0 + 0.55
LQ0 = end('03') + 1.0                         # 4 (EN): ...How did you get in my building?
L['04'] = LQ0 + 0.55
KEYS0 = end('04') + 0.35                      # 5 (EN): I own the building. Bought it this morning.  (keys)
L['05'] = KEYS0 + 0.3
KREACT0 = L['05'] + wt('05', 'Your') - 0.15   # v3: Your landlord cried.  (Logan, not amused)
KEYS2_0 = L['05'] + wt('05', 'liked') - 0.25  # v3: I liked that.  (Rex's grin, closer; keys jingle after)
POINT0 = end('05') + 0.75                     # 6 (EN) v4: That hat?  (Rex points at it)
L['06'] = POINT0 + 0.35
MAT0 = L['06'] + wt('06', 'I') - 0.1          # v4 flash insert on "I left it on your doormat. With the envelope.": the Ep 1 doormat drawing (gold envelope + the cap), desaturated, white flash in and out   CARD 昨晚
CAPC0 = POINT0 + 1.05                              # v4: a beat, close on the grey cap on Logan's head (the pause in Rex's line)
CARDY = MAT0 + 0.08
PT2_0 = L['06'] + wt('06', 'You', 1) - 0.02   # v4: You wore the free hat and skipped the letter.  (back on Rex, the push-in carried on)
CAPT0 = L['06'] + speech_end('06') + 0.3    # 7 (EN) v4: ...I thought it was a free hat.  (his hand goes up to the cap)
L['07'] = CAPT0 + 0.7
FREE0 = L['07'] + speech_end('07') + 0.35     # 7a (EN) v4: Kid. There's no such thing as a free hat.  (Rex, arms wide)
L['07a'] = FREE0 + 0.3
IN0 = L['07a'] + speech_end('07a') + 0.75                         # 8: inside; Rex walks in first, picks up the sealed envelope
TEAR0 = IN0 + 2.6                             # he tears it open himself
RIP = TEAR0 + 0.35
SIT0 = TEAR0 + 2.2                            # 9 (EN): Here's what I'm gonna do for you.  (sits; chair squeaks)
L['09'] = SIT0 + 0.75
PSET0 = end('09') + 0.5                       # Logan sets the Lantern on the desk
BUY0 = PSET0 + 1.4                            # 10 (EN): I buy Lantern. All of it.
L['10'] = BUY0 + 0.2
TAP0 = L['10'] + wt('10', 'The') - 0.12       # The model, the weights, the little lamp.  (taps the puck)
SLIDE0 = end('10') + 0.5                      # 11: he slides a cheque across the desk
CHQ0 = SLIDE0 + 1.5                           # the cheque: Y8,888
THUMB0 = CHQ0 + 3.0                           # 12: Bah chee-en bah!
L['12'] = THUMB0 + 0.25
REACT0 = L['12'] + wt('12', 'Very') - 0.12    # Very... jee-lee!  (Logan, flat)
CORR0 = end('12') + 0.55                      # 13: It's "ba qian ba".
L['13'] = CORR0 + 0.3
PROUD = L['13'] + speech_end('13') + 0.05
BLANK0 = end('13') + 0.5                      # ba - qian - ba.  (Rex, corrected)   CARD 八千八 / 吉利
L['13b'] = BLANK0 + 0.35
CARD8 = BLANK0 + 0.12
CHK0 = end('13b') + 1.25                      # 14 (EN): Eight thousand eight... that's like twelve hundred dollars.
L['14'] = CHK0 + 0.45
CARD8_END = CHK0 + 0.75
LAP0 = L['14'] + wt('14', 'My') - 0.15         # v3: My laptop cost more than that.  (deadpan, at Rex)
AND0 = end('14') + 0.45                       # 15 (EN): AND a hat.
L['15'] = AND0 + 0.15
L['15a'] = end('15') + 0.45                   # v3 15a (EN): Kid, (still pointing) ...
SIT2_0 = L['15a'] + wt('15a', 'you') - 0.12   # ...you beat a guy named A-Biao in a gym that smells like feet.  (Rex in the chair)
HURT0 = L['15a'] + wt('15a', 'Twelve') - 0.3  # Twelve hundred bucks is more than your ass is worth.  (Logan's face)
SCAN0 = end('15a') + 0.75                      # 16: the Lantern scans Rex.  HUD 预测：先笑 · 然后威胁 · 97%
HUD1 = SCAN0 + 1.15
# ---- v5 (Dec 27): Logan turns Rex down himself, Rex threatens and leaves, and only THEN Logan calls 丝雨 (nobody phones while Rex is in the room)
NS0 = SCAN0 + 3.75                            # 17 (EN) v5: It's not for sale.  (Logan looking up at Rex)
L['17'] = NS0 + 0.45
COLD0 = L['17'] + speech_end('17') + 0.85     # 22 (EN): Everybody sells, kid.  (the grin is gone; he stands, the chair squeaks)
L['22'] = COLD0 + 0.6
FING0 = L['22'] + wt('22', 'while') - 0.1     # v3: ...while they've still got all ten fingers.  (Logan's pointing hand)
COLD2_0 = L['22'] + wt('22', "You've") - 0.2 # You've got till Friday.
HUD2 = L['22'] + wt('22', 'all') - 0.05    # HUD tick: 威胁 ✓ (stays over the next shot)
DOOR0 = end('22') + 0.7                       # 23 (EN): Keep the hat.  (in the doorway, back to camera)
L['23'] = DOOR0 + 0.55
HUD2_END = HUD2 + 2.7
SPY0 = max(end('23') + 0.8, HUD2_END)         # the two spies peek round the corner
import os as _os
GESTURE = _os.path.exists(G + 'spies_gesture.png')   # v3 optional: fat bro's thumb across the throat, thin bro slaps it down (a separate complete drawing)
SPY2_0 = SPY0 + 2.3
SLAP = SPY2_0 + 0.9
ALONE0 = SPY2_0 + 2.4 if GESTURE else SPY0 + 2.6     # 23a v5: Rex is gone.  Logan alone, looking down at the desk
DIAL0 = ALONE0 + 2.0                          # 23a: the phone next to the cheque: 刘丝雨 · 呼叫中 (HE calls HER; ringback tone)
PICK = DIAL0 + 1.8                            # she picks up on the first ring: 通话中 · 免提
PH18_0 = DIAL0                                # 18: Did you open it? What's inside?  (same shot: the phone on the desk)
L['18'] = PICK + 0.3
WAIT0 = L['18'] + wt('18', '里面') - 0.08      # ...What's inside?  over Logan's face; he carries straight on:
L['19a'] = end('18') + 0.25                   # 19 v5: Rex Calloway was just in my apartment.
CQ0 = L['19a'] + speech_end('19a') + 0.12     # He wants to buy our company.  (the cheque on the desk, the phone beside it)
L['19'] = CQ0 + 0.2
PT0 = end('19') + 0.15                        # I said: I'm not BUYING!  (wrong tone; standing tall, pointing at the empty doorway)
L['19b'] = PT0 + 0.2
PH20_0 = end('19b') + 0.3                     # 20: It's "bu MAI"! Fourth tone!   CARD 卖 / 买
L['20'] = PH20_0 + 0.1
CARDM = L['20'] + wt('20', '不') - 0.05
PT21_0 = max(end('20') + 0.9, CARDM + 2.7)    # 21: Not for sale!
L['21'] = PT21_0 + 0.35
FINE0 = end('21') + 0.75                      # 21 v5: ...It's fine, I said it to him in English.  (finger up, pleased with himself)
L['21b'] = FINE0 + 0.3
PH24_0 = L['21b'] + speech_end('21b') + 0.45  # 24 v5: Wait. Rex Calloway came to your APARTMENT?!
L['24'] = PH24_0 + 0.25
OFF0 = end('24') + 0.45                       # 25: Siyu... I think...  (cap off, looks at it)
L['25'] = OFF0 + 0.5
POV0 = L['25'] + wt('25', '我们') - 0.12       # ...we're in trouble.  HUD 预测：麻烦 · 100%   CARD 麻烦
HUD3 = POV0 + 0.15
CARDT = L['25'] + wt('25', '麻烦') - 0.05
PH25A_0 = max(end('25') + 0.55, CARDT + 2.7, HUD3 + 2.9)   # v3 25a: That's not "trouble". That's "screwed".  (phone next to the cheque)   CARD 完蛋
L['25a'] = PH25A_0 + 0.3
CARDW = L['25a'] + wt('25a', '那', 1) - 0.05
T_END = max(end('25a') + 0.9, CARDW + 2.6)   # hard cut

SHOTS = [('hall', HALL0), ('stop', STOP0), ('sil', SIL0), ('arms', ARMS0), ('lq', LQ0), ('keys', KEYS0), ('kreact', KREACT0), ('keys2', KEYS2_0), ('point', POINT0), ('capc', CAPC0), ('mat', MAT0), ('point2', PT2_0), ('capt', CAPT0), ('free', FREE0),
         ('in', IN0), ('tear', TEAR0), ('sit', SIT0), ('pset', PSET0), ('buy', BUY0), ('tap', TAP0), ('slide', SLIDE0), ('chq', CHQ0),
         ('thumb', THUMB0), ('react', REACT0), ('corr', CORR0), ('blank', BLANK0), ('chk', CHK0), ('lap', LAP0), ('and', AND0), ('sit2', SIT2_0), ('hurt', HURT0), ('scan', SCAN0), ('ns', NS0),
         ('cold', COLD0), ('fing', FING0), ('cold2', COLD2_0), ('door', DOOR0), ('spy', SPY0)] + ([('spy2', SPY2_0)] if GESTURE else []) + [
         ('alone', ALONE0), ('ph18', PH18_0), ('wait', WAIT0), ('cq', CQ0), ('pt', PT0), ('ph20', PH20_0), ('pt21', PT21_0), ('fine', FINE0),
         ('ph24', PH24_0), ('off', OFF0), ('pov', POV0), ('ph25a', PH25A_0)]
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
