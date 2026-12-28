# Caption cues for ep03 scene 2 (Rounds one and two, script rows 1-18).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'看得见', '关注', '废物', '上面', '轮到'}
AN, SI, SHOU, GUN, DA = '安守仁', '刘丝雨', '瘦哥', '阿棍', '大山'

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
def at(lid, w, d=-0.08, nth=0): return L[lid] + wt(lid, w, nth) + d

C = [
 (SI, '我看得见！……是横的。', 'Wǒ kàn de jiàn! …Shì héng de.', "I can see! …It's sideways.",
  toks('我|wǒ|I ; 看得见|kàn de jiàn|can see ; ！ ; …… ; 是|shì|it is ; 横|héng|sideways, horizontal ; 的|de|(describing) ; 。'), L['02'], end_('02b', 0.6), False),
 (SI, '家人们，我的合伙人要挨打了。', 'Jiārenmen, wǒ de héhuǒrén yào ái dǎ le.', 'Fam, my partner is about to get beaten up.',
  toks('家人们|jiārenmen|fam (to followers) ; ， ; 我的|wǒ de|my ; 合伙人|héhuǒrén|business partner ; 要|yào|is about to ; 挨打|ái dǎ|get beaten up ; 了|le|(now) ; 。'), L['03'], at('03', '先', -0.25), False),
 (SI, '先点关注。', 'Xiān diǎn guānzhù.', 'Hit follow first.',
  toks('先|xiān|first ; 点|diǎn|tap ; 关注|guānzhù|follow ; 。'), at('03', '先', -0.1), end_('03', 0.4), False),
 (SHOU, '记下来：胖哥，一百一十二公斤半。', "Jì xiàlái: Pàng gē, yìbǎi yīshí'èr gōngjīn bàn.", 'Noted: Fat Bro, one hundred and twelve and a half kilos.',
  toks("记下来|jì xiàlái|note it down ; ： ; 胖哥|Pàng gē|Fat Bro ; ， ; 一百一十二|yìbǎi yīshí'èr|112 ; 公斤|gōngjīn|kilograms ; 半|bàn|and a half ; 。"), L['06'], end_('06', 0.4), False),
 (GUN, '让开，废物。', 'Ràng kāi, fèiwu.', 'Move, you waste of space.',
  toks('让开|ràng kāi|get out of the way ; ， ; 废物|fèiwu|useless person (rude) ; 。'), L['07'], end_('07', 1.0), False),
 (SI, '灯说：上面！上面！', 'Dēng shuō: shàngmiàn! Shàngmiàn!', 'Lantern says: above! ABOVE!',
  toks('灯|Dēng|Lantern ; 说|shuō|says ; ： ; 上面|shàngmiàn|above ; ！ ; 上面|shàngmiàn|above ; ！'), L['09'], end_('09', 0.25), False),
 (AN, '上面……面？又是面？！', 'Shàngmiàn… miàn? Yòu shì miàn?!', 'Shàngmiàn… noodles? Noodles AGAIN?!',
  toks('上面|shàngmiàn|above ; …… ; 面|miàn|noodles ; ？ ; 又|yòu|again ; 是|shì|is ; 面|miàn|noodles ; ？！'), L['10'], end_('10', 0.3), False),
 (AN, '上面。“上”是上。', 'Shàngmiàn. "Shàng" shì shàng.', '"Above. 上 is up."',
  toks('上面|shàngmiàn|above ; 。 ; “ ; 上|shàng|up ; ” ; 是|shì|is ; 上|shàng|up ; 。'), L['12'], at('12', 'I', -0.2, 1), True),
 (AN, '这个我明明会。', 'Zhège wǒ míngmíng huì.', '"I KNEW that one."',
  toks('这个|zhège|this one ; 我|wǒ|I ; 明明|míngmíng|obviously, clearly ; 会|huì|know (how) ; 。'), at('12', 'I', -0.1, 1), end_('12', 0.3), True),
 (AN, '爱荷华秋收。停车场版。', 'Àihéhuá qiūshōu. Tíngchēchǎng bǎn.', '"Iowa Harvest. Parking edition."',
  toks('爱荷华|Àihéhuá|Iowa ; 秋收|qiūshōu|autumn harvest ; 。 ; 停车场|tíngchēchǎng|car park ; 版|bǎn|edition ; 。'), L['15'], end_('15', 0.45), True),
 (SI, '好！一个！不对，两个！', 'Hǎo! Yí ge! Bú duì, liǎng ge!', 'Yes! One down! No, two!',
  toks('好|hǎo|good, yes ; ！ ; 一个|yí ge|one ; ！ ; 不对|bú duì|no, wrong ; ， ; 两个|liǎng ge|two ; ！'), L['16'], end_('16', 0.2), False),
 (SI, '还有……', 'Hái yǒu…', 'And…',
  toks('还有|hái yǒu|and there is also ; ……'), L['16b'], end_('16b', 0.9), False),
 (DA, '轮到我了。', 'Lún dào wǒ le.', 'My turn.',
  toks('轮到|lún dào|it is (someone\'s) turn ; 我|wǒ|me ; 了|le|(now) ; 。'), L['18'], end_('18', 1.4), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep03-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第3集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
