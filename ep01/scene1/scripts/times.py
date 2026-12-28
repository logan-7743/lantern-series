# Scene 1 (ep01 beats 1-16) shared timeline for render.py / audio.py / subs.py.  All times in seconds.
import json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S1 = E + 'scene1/'
G0 = E + 'gen/'; G = S1 + 'gen/'
AU = E + 'audio/'
J = json.load(open(AU + 'lines.json'))
# v4 pass (Dec 27): the four re-voiced lines live in scene1/audio/v4/ (ep01/audio/ is shared and left as built)
AU4 = S1 + 'audio/v4/'
J4 = json.load(open(AU4 + 'lines.json'))
V4 = ('003', '005', '006', 's13b')
for _k in V4: J[_k] = J4[_k]
def apath(lid): return (AU4 if lid in V4 else AU) + lid + '.mp3'
FPS = 24

def wt(lid, word, nth=0):
    """clip-relative start of the nth word token starting with `word` (case-insensitive)."""
    k = 0
    for w in J[lid]['words']:
        if w[2].lstrip('…').lower().startswith(word.lower()):
            if k == nth: return w[0]
            k += 1
    raise KeyError((lid, word))
def dur(lid): return J[lid]['dur']
def speech_end(lid): w = J[lid]['words'][-1]; return w[0] + w[1]

# crowd countdown: syllables re-aligned to a common beat
CD = [0.35, 1.15, 1.95]                 # 三 二 一
SPOT = 2.75                             # spotlight bangs on

L = {}
L['002'] = 4.55
L['003'] = L['002'] + dur('002') + 0.30
L['004'] = L['003'] + dur('003') + 0.35
SCRATCH = L['004'] + dur('004') + 0.10   # freeze frame + record scratch
L['005'] = SCRATCH + 0.55
WONDER = L['005'] + wt('005', "You're") - 0.15
KICK = L['005'] + wt('005', 'about') - 0.12   # v4: cut to the frozen 阿彪 on "about to get his ass kicked"
BACKUP = L['005'] + wt('005', 'back') - 0.55 # "Let's back up": rewind
FARM0 = L['005'] + dur('005') + 0.25
L['006'] = FARM0 + 0.0                   # (line has a 300 ms lead-in pause)
COW = L['006'] + wt('006', 'farm') + 0.05 # cow turns to camera on "farm"
APT0 = L['006'] + speech_end('006') + 0.45   # v4: the cow stares through the moo, then "Shut up." lands on its face
L['006a'] = APT0 + 0.3                   # V.O. over Logan coding at night, Lantern + tiny gold wireframe cat
APT2 = L['006a'] + wt('006a', 'built') - 0.35   # cut in on the Lantern + its gold wireframe cat
CALL0 = L['006a'] + dur('006a') + 0.05   # video call: Siyu holding 来中国
L['006b'] = CALL0 + 0.25
PAC0 = L['006b'] + wt('006b', 'So') - 0.15   # plane over the Pacific on "So I sold my pickup truck..."
LAND0 = L['006b'] + dur('006b') + 0.05   # touchdown in Xinhai
L['006c'] = LAND0 + 0.25
TITLE0 = L['006c'] + dur('006c') + 0.35  # title slam
DAYS0 = TITLE0 + 2.9                     # 两天前 card
AIR0 = DAYS0 + 1.35
HERO0 = AIR0 + 2.6
L['009'] = HERO0 + 0.35
# v3 airport order: Siyu already livestreaming -> hotpot-person hug -> lighting -> Ummm -> 算了 -> taxi -> help -> scan
SIYU0 = L['009'] + dur('009') + 0.2
L['s10'] = SIYU0 + 0.3
HUG0 = L['s10'] + dur('s10') + 0.1       # Logan, arms wide: "哇！丝雨！我的……我的火锅人！"
L['s11'] = HUG0 + 0.15
HUG2 = L['s11'] + wt('s11', '我') + 0.9          # punch-in on his face for "...我的火锅人！"
HUGT0 = L['s11'] + dur('s11') - 0.05     # smash cut: the bear hug; she corrects him mid-hug
L['s12'] = HUGT0 + 0.45
RING0 = L['s12'] + dur('s12') + 0.1      # she steps out, fixes the ring light: "还有，光线不好。再抱一次。"
L['s12a'] = RING0 + 0.15
UMM0 = L['s12a'] + dur('s12a') + 0.05    # Logan frozen, arms still out: "Ummm..."
L['s12b'] = UMM0 + 0.25
SIYU2 = L['s12b'] + dur('s12b') + 0.05   # "算了。走吧，先去吃饭。"
L['s12c'] = SIYU2 + 0.15
TAXI0 = L['s12c'] + dur('s12c') + 0.2    # robo-taxi: scan to pay
L['010'] = TAXI0 + 0.25
CASH0 = L['010'] + dur('010') + 0.1      # v5: he fans out the bills, confident: "我可以用现金付！"
L['s13a'] = CASH0 + 0.45
LOAD0 = L['s13a'] + dur('s13a') + 0.15   # taxi: loading wheel (it 'thinks' about the cash)
FAIL0 = LOAD0 + 0.95                     # red X face, flat: "不行。你应该扫一扫支付。"
L['s13b'] = FAIL0 + 0.2
CASHR = L['s13b'] + wt('s13b', '现金') - 0.12   # v4: cut to Logan, smile frozen, bills still fanned, for "现金？你是从哪个年代来的？"
FAIL2 = L['s13b'] + wt('s13b', '请') - 0.2      # v4: back to the red X for "请扫码。"
PLEAD0 = L['s13b'] + dur('s13b') + 0.05   # his face drops, sweat; he turns to her: "刘丝雨……我需要你帮我。我不知道怎么给车付钱。"
L['s14'] = PLEAD0 + 0.35
TAXI2 = L['s14'] + wt('s14', '我', 2) - 0.15   # cut to the red-X taxi on "我不知道怎么给车付钱" (no punch-in)
RING2 = L['s14'] + dur('s14') + 0.1      # "别担心，我帮你。"
L['s15'] = RING2 + 0.12
SCAN = L['s15'] + dur('s15') + 0.05      # she scans: beep, green check
HEART0 = SCAN + 1.1                      # heart face; "我们只剩三十天了。边吃边说。" as they get in
L['s16'] = HEART0 + 0.1
DOOR = L['s16'] + dur('s16') + 0.2
T_END = DOOR + 1.6

# livestream chat bubbles: (text, seconds after the shot starts).  v4: 这老外能活几天？ added third.
CHATS = [('哈哈哈', 0.2), ('老外加油', 0.8), ('这老外能活几天？', 1.45), ('笑死', 2.15), ('CEO会扫码吗？', 2.85), ('哈哈哈哈哈', 3.6), ('加油！', 4.3), ('他拿的是现金？？', 5.0)]

SHOTS = [('open', 0.0), ('lei', L['002'] - 0.2), ('biao', L['003'] - 0.15), ('logan', L['004'] - 0.15), ('freeze', SCRATCH),
         ('wide_f', WONDER), ('biao_f', KICK), ('rewind', BACKUP), ('farm', FARM0), ('apt', APT0), ('apt2', APT2), ('call', CALL0), ('pac', PAC0), ('land', LAND0), ('title', TITLE0),
         ('air', AIR0), ('hero', HERO0), ('siyu', SIYU0), ('hug', HUG0), ('hug2', HUG2), ('hugt', HUGT0), ('ring', RING0), ('umm', UMM0),
         ('siyu2', SIYU2), ('taxi', TAXI0), ('cash', CASH0), ('load', LOAD0), ('fail', FAIL0), ('cashr', CASHR), ('fail2', FAIL2), ('plead', PLEAD0), ('taxi2', TAXI2),
         ('ring2', RING2), ('scan', SCAN), ('heart', HEART0)]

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
    for k in L: print(k, round(L[k], 2), round(L[k] + dur(k), 2))
    for n, t in SHOTS: print(f'{n:8s} {t:6.2f} {shot_end(n) - t:5.2f}')
    print('T_END', round(T_END, 2), 'shots', len(SHOTS))
