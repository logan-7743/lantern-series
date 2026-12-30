# Caption cues for ep06 scene 3 (低头, script rows 1-25).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'低头', '地图', '没关系', '帮忙', '让', '公斤', '躲', '灯'}
AN, SH_, BAI, TIE, PA, LU = '安守仁', '瘦哥', '白师父', '铁兰', '胖哥', '陆野'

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
 (SH_, '对不起。……不是！别动！', 'Duìbuqǐ. …Bú shì! Bié dòng!', 'Sorry. …No! I mean, FREEZE!', toks("对不起|duìbuqǐ|sorry ; 。 ; …… ; 不是|bú shì|no, not that ; ！ ; 别|bié|don't ; 动|dòng|move ; ！"), L['05'], end_('05', 0.2), False),
 (AN, '没关系！谢谢帮忙！', 'Méi guānxi! Xièxie bāngmáng!', 'No problem! Thanks for helping!', toks('没关系|méi guānxi|no problem ; ！ ; 谢谢|xièxie|thanks ; 帮忙|bāngmáng|to help out ; ！'), L['06'], end_('06', 0.6), False),
 (BAI, '低头！', 'Dī tóu!', 'Duck!', toks('低头|dī tóu|lower your head, duck ; ！'), L['08'], end_('08', 0.3), False),
 (AN, '地图？我没有地图！', 'Dìtú? Wǒ méiyǒu dìtú!', "A map? I don't HAVE a map!", toks("地图|dìtú|a map (he misheard 低头 dī tóu) ; ？ ; 我|wǒ|I ; 没有|méiyǒu|don't have ; 地图|dìtú|a map ; ！"), L['09'], BONK, False),
 (TIE, '让一下。', 'Ràng yíxià.', 'Coming through.', toks('让|ràng|make way ; 一下|yíxià|a moment ; 。'), L['11'], end_('11', 0.7), False),
 (AN, '……哦。没有眼镜，我也会。', '…Ò. Méiyǒu yǎnjìng, wǒ yě huì.', "…Huh. Didn't need the glasses for that.", toks('…… ; 哦|ò|huh ; 。 ; 没有|méiyǒu|without ; 眼镜|yǎnjìng|glasses ; ， ; 我|wǒ|I ; 也|yě|still ; 会|huì|know how to ; 。'), L['14'], end_('14', 0.4), True),
 (AN, '对不起！你没事吧？', 'Duìbuqǐ! Nǐ méi shì ba?', 'Sorry! Are you all right?', toks('对不起|duìbuqǐ|sorry ; ！ ; 你|nǐ|you ; 没事|méi shì|be all right ; 吧|ba|right? ; ？'), L['15'], end_('15', 0.2), False),
 (PA, '没事。……七十八公斤。没变。', 'Méi shì. …Qīshíbā gōngjīn. Méi biàn.', "I'm fine. …Seventy-eight kilos. No change.", toks("没事|méi shì|I'm fine ; 。 ; …… ; 七十八|qīshíbā|seventy-eight ; 公斤|gōngjīn|kilos ; 。 ; 没|méi|has not ; 变|biàn|changed ; 。"), L['16'], end_('16', 0.2), False),
 (BAI, '低头！', 'Dī tóu!', 'Duck!', toks('低头|dī tóu|lower your head, duck ; ！'), L['17'], end_('17', 0.75), False),
 (LU, '家人们，第二条！我跟猴子比——', 'Jiārenmen, dì èr tiáo! Wǒ gēn hóuzi bǐ——', 'Fam, video two! Me against a monkey for—', toks('家人们|jiārenmen|fam (to viewers) ; ， ; 第二条|dì èr tiáo|the second (video) ; ！ ; 我|wǒ|I ; 跟|gēn|with ; 猴子|hóuzi|a monkey ; 比|bǐ|compete ; ——'), L['19'], RINGP, False),
 (AN, '灯！', 'Dēng!', 'LIGHT!', toks('灯|dēng|a light, a lamp ; ！'), L['20'], end_('20', 0.6), False),
 (LU, '……躲了。', '…Duǒ le.', '…He dodged.', toks('…… ; 躲|duǒ|to dodge ; 了|le|(done) ; 。'), L['22'], end_('22', 0.4), False),
 (LU, '耳光哥！两个了！', 'Ěrguāng gē! Liǎng ge le!', "SLAP BRO! That's TWO!", toks('耳光哥|Ěrguāng gē|Slap Bro ; ！ ; 两个|liǎng ge|two of them ; 了|le|(now) ; ！'), L['24'], L['24'] + wt('24', '一万') - 0.06, False),
 (LU, '一万三千六！', 'Yí wàn sān qiān liù!', 'Thirteen thousand six hundred!', toks('一万三千六|yí wàn sān qiān liù|13,600 ; ！'), L['24'] + wt('24', '一万') - 0.04, STAT0, False),
 (AN, '那个不是我！', 'Nàge bú shì wǒ!', "That one WASN'T ME!", toks('那个|nàge|that one ; 不是|bú shì|was not ; 我|wǒ|me ; ！'), L['25'], end_('25', 0.6), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
