# Caption cues for Ep08 scene 5 (上来, script rows 1-14).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'先', '再', '只有', '低头', '年轻人', '电梯', '付钱', '地址'}
AN, SI, DM, LEI, RD = '安守仁', '刘丝雨', '大妈', '雷总', '外卖小哥'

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

X2, X10, X11, X11B, X13 = at('02', 2), at('10', 3), at('11', 4), at('11', 7), at('13', 2)
C = [
 (SI, '家人们！', 'Jiārenmen!', 'Fam!', toks('家人们|jiārenmen|family (what streamers call their viewers) ; ！'), L['02'], X2),
 (SI, '灯先说，你再打！', 'Dēng xiān shuō, nǐ zài dǎ!', 'Lantern says it FIRST. Then you hit!',
  toks('灯|dēng|Lantern (the glasses) ; 先|xiān|first ; 说|shuō|to say ; ， ; 你|nǐ|you ; 再|zài|then, only after that ; 打|dǎ|to hit ; ！'), X2, end_('02', 0.55)),
 (RD, '快点。我只有两分钟。', 'Kuài diǎn. Wǒ zhǐ yǒu liǎng fēnzhōng.', "Hurry up. I've got two minutes.",
  toks('快点|kuài diǎn|hurry up ; 。 ; 我|wǒ|I ; 只有|zhǐ yǒu|to have only ; 两分钟|liǎng fēnzhōng|two minutes ; 。'), L['03'], end_('03', 0.12)),
 (DM, '我早就想打他了。', 'Wǒ zǎo jiù xiǎng dǎ tā le.', "I've been wanting to hit him for weeks.",
  toks('我|wǒ|I ; 早就|zǎo jiù|for a long time already ; 想|xiǎng|to want to ; 打|dǎ|to hit ; 他|tā|him ; 了|le|(by now) ; 。'), L['05'], end_('05', 0.18)),
 (AN, '低头！', 'Dītóu!', 'DUCK!', toks('低头|dītóu|to lower your head: duck! ; ！'), L['06'], end_('06', 0.9)),
 (DM, '两下。', 'Liǎng xià.', 'Two.', toks('两下|liǎng xià|two times (two blows) ; 。'), L['08'], at('08', 1)),
 (DM, '年轻人只会算一下。', 'Niánqīng rén zhǐ huì suàn yí xià.', 'Young people only ever count one.',
  toks('年轻人|niánqīng rén|young people ; 只|zhǐ|only ; 会|huì|to know how to ; 算|suàn|to count ; 一下|yí xià|one time (one blow) ; 。'), at('08', 1), end_('08', 0.4)),
 (LEI, '九楼……没电梯？！', 'Jiǔ lóu… méi diàntī?!', 'Nine floors… no LIFT?!',
  toks('九楼|jiǔ lóu|the ninth floor ; …… ; 没|méi|there is no ; 电梯|diàntī|a lift ; ？！'), L['10'], X10),
 (LEI, '……我自己来！', '…Wǒ zìjǐ lái!', "…I'll do it myself!", toks('…… ; 我|wǒ|I ; 自己|zìjǐ|myself ; 来|lái|to do it ; ！'), X10, end_('10', 0.17)),
 (LEI, '……灯，是真的。', '…Dēng, shì zhēn de.', '…Lantern is real.', toks('…… ; 灯|dēng|Lantern (the glasses) ; ， ; 是|shì|is ; 真的|zhēn de|real ; 。'), L['11'], X11),
 (LEI, '我付钱。', 'Wǒ fù qián.', "I'm paying.", toks('我|wǒ|I ; 付钱|fù qián|to pay ; 。'), X11, X11B),
 (LEI, '……今天。', '…Jīntiān.', '…TODAY.', toks('…… ; 今天|jīntiān|today ; 。'), X11B, end_('11', 0.9)),
 (SI, '一百天！！', 'Yìbǎi tiān!!', 'A HUNDRED DAYS!!', toks('一百|yìbǎi|a hundred ; 天|tiān|days ; ！！'), L['12'], end_('12', 0.4)),
 (SI, '公司地址……', 'Gōngsī dìzhǐ…', 'Company address…', toks('公司|gōngsī|company ; 地址|dìzhǐ|address ; ……'), L['13'], X13),
 (SI, '天台。', 'Tiāntái.', 'The roof.', toks('天台|tiāntái|a rooftop ; 。'), X13, end_('13', 0.8)),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
