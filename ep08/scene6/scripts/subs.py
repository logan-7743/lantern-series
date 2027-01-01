# Caption cues for Ep08 scene 6 (左勾拳, script rows 1-17).   usage: subs.py OUT.json     (nothing in these captions changes for Bilibili)
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'输', '左手', '退休', '戴', '够', '停', '结束', '招'}
AN, SI, LU, BA, SH = '安守仁', '刘丝雨', '陆野', '白师父', '瘦哥'

def toks(spec):
    out = []
    for part in spec.split(' ; '):
        f = part.split('|')
        d = {'t': f[0]}
        if len(f) > 1: d['p'] = f[1]
        if len(f) > 2: d['e'] = f[2]
        if f[0] in TARGET: d['target'] = True
        out.append(d)
    return out
def end_(lid, pad=0.3): return L[lid] + speech_end(lid) + pad
def at(lid, i, d=-0.08): return L[lid] + wi(lid, i) + d

C = [
 (LU, '他没输过。', 'Tā méi shūguo.', "He's never lost.", toks('他|tā|he ; 没|méi|never ; 输|shū|to lose ; 过|guo|(ever) ; 。'), L['02'], L['02'] + wt('02', '他', 1) - 0.12, False),
 (LU, '他的左手……让三个人退休了。', 'Tā de zuǒshǒu… ràng sān ge rén tuìxiū le.', 'That left hand… has retired three people.', toks('他的|tā de|his ; 左手|zuǒshǒu|left hand ; …… ; 让|ràng|made ; 三个|sān ge|three ; 人|rén|people ; 退休|tuìxiū|retire ; 了|le|(done) ; 。'), L['02'] + wt('02', '他', 1) - 0.08, BAOZI - 0.05, False),
 (LU, '我先来。', 'Wǒ xiān lái.', "I'll go first.", toks('我|wǒ|I ; 先|xiān|first ; 来|lái|come, go ; 。'), L['03'], end_('03', 0.3), False),
 (SI, '这次，戴着。', 'Zhè cì, dàizhe.', 'This time, keep them on.', toks('这次|zhè cì|this time ; ， ; 戴|dài|to wear (glasses) ; 着|zhe|(keep on) ; 。'), L['06'], end_('06', 0.35), False),
 (AN, '我站。', 'Wǒ zhàn.', 'I stand.', toks('我|wǒ|I ; 站|zhàn|to stand ; 。'), L['07'], end_('07', 0.7), False),
 (BA, '打草惊蛇！', 'Dǎ cǎo jīng shé!', 'Hit the grass!', toks('打草惊蛇|dǎ cǎo jīng shé|hit the grass, startle the snake: a feint ; ！'), L['09'], end_('09', 0.7), False),
 (AN, '守猪……', 'Shǒu zhū…', 'Guard the PIG…', toks('守|shǒu|to guard ; 猪|zhū|pig (he means 株, a tree stump) ; ……'), L['10'], L['10'] + wt('10', '待') - 0.06, False),
 (AN, '待兔！！', 'dài tù!!', 'wait for the RABBIT!!', toks('待|dài|to wait for ; 兔|tù|rabbit ; ！ ; ！'), L['10'] + wt('10', '待') - 0.02, CTR + 0.55, False),
 (AN, '……哦。他喜欢。', '…Ò. Tā xǐhuan.', '"…Oh. He LIKED that."', toks('…… ; 哦|ò|oh ; 。 ; 他|tā|he ; 喜欢|xǐhuan|likes (it) ; 。'), L['12'], end_('12', 0.2), True),
 (SI, '够了！他输了！', 'Gòu le! Tā shū le!', 'ENOUGH! He LOSES!', toks('够|gòu|enough ; 了|le|(now) ; ！ ; 他|tā|he ; 输|shū|to lose ; 了|le|(now) ; ！'), L['14'], end_('14', 0.55), False),
 (SH, '……老板说，不能停。', '…Lǎobǎn shuō, bù néng tíng.', "…The boss says he can't stop.", toks('…… ; 老板|lǎobǎn|the boss ; 说|shuō|says ; ， ; 不能|bù néng|cannot ; 停|tíng|to stop ; 。'), L['15'], end_('15', 0.4), False),
 (BA, '第三招。', 'Dì sān zhāo.', 'Technique three.', toks('第三|dì sān|third ; 招|zhāo|move, technique ; 。'), L['17'], end_('17', 0.38), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene6', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第六场 (scene 6)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
