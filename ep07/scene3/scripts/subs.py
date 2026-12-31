# Caption cues for ep07 scene 3 (打断, script rows 1-18).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'打断', '躺', '算', '输', '一半', '扛', '朋友', '站', '站着'}
AN, SI, BAI, LY = '安守仁', '刘丝雨', '白师父', '陆野'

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

X2, X3, X7A, X7B, X9, X12A, X12B, X13 = at('02', 2), at('03', 4), at('07', 1), at('07', 5), at('09', 2), at('12', 3), at('12', 7), at('13', 8)
C = [
 (LY, '家人们！今晚，有人来踢馆！', 'Jiārenmen! Jīnwǎn, yǒu rén lái tīguǎn!', "Fam! Tonight somebody's come to kick my gym!",
  toks("家人们|jiārenmen|family (what streamers call their viewers) ; ！ ; 今晚|jīnwǎn|tonight ; ， ; 有人|yǒu rén|somebody ; 来|lái|to come ; 踢馆|tīguǎn|to challenge a gym ; ！"), L['01'], end_('01', 0.12)),
 (SI, '一个回合。', 'Yí ge huíhé.', 'One round.',
  toks('一个|yí ge|one ; 回合|huíhé|round ; 。'), L['02'], X2),
 (SI, '他站着，你试用我们的灯，一个月。', 'Tā zhànzhe, nǐ shìyòng wǒmen de Dēng, yí ge yuè.', "If he's standing, you try our Lantern. One month.",
  toks('他|tā|he ; 站着|zhànzhe|is standing ; ， ; 你|nǐ|you ; 试用|shìyòng|to try out ; 我们的|wǒmen de|our ; 灯|Dēng|Lantern (the glasses) ; ， ; 一个月|yí ge yuè|one month ; 。'), X2, end_('02', 0.25)),
 (LY, '躺十秒，算输。', 'Tǎng shí miǎo, suàn shū.', 'Ten seconds down is a loss.',
  toks('躺|tǎng|to lie down ; 十秒|shí miǎo|ten seconds ; ， ; 算|suàn|to count as ; 输|shū|to lose ; 。'), L['03'], X3),
 (LY, '输了，一万三千六，今晚还。', 'Shū le, yí wàn sānqiān liù, jīnwǎn huán.', "Lose, and it's thirteen thousand six, tonight.",
  toks('输|shū|to lose ; 了|le|(done) ; ， ; 一万三千六|yí wàn sānqiān liù|13,600 ; ， ; 今晚|jīnwǎn|tonight ; 还|huán|to pay back ; 。'), X3, end_('03', 0.35)),
 (SI, '打赏，一人一半。', 'Dǎshǎng, yì rén yíbàn.', 'And we split the tips.',
  toks('打赏|dǎshǎng|tips from viewers ; ， ; 一人|yì rén|each person ; 一半|yíbàn|half ; 。'), L['04'], end_('04', 0.08)),
 (AN, '……Rex要他……打断什么？', '…Rex yào tā… dǎduàn shénme?', '…Rex wants him to INTERRUPT something?',
  toks('…… ; Rex|Rex|the owner of the GFC ; 要|yào|to want ; 他|tā|him ; …… ; 打断|dǎduàn|to interrupt ; 什么|shénme|something ; ？'), L['06'], end_('06', 0.33), True),
 (AN, '陆野。', 'Lù Yě.', 'Lu Ye.', toks('陆野|Lù Yě|(his name) ; 。'), L['07'], X7A),
 (AN, '我看到了。没关系。', 'Wǒ kàndào le. Méi guānxi.', "I saw it. It's okay.",
  toks('我|wǒ|I ; 看到|kàndào|to see ; 了|le|(done) ; 。 ; 没关系|méi guānxi|it does not matter ; 。'), X7A, X7B),
 (AN, '你可以打断我。', 'Nǐ kěyǐ dǎduàn wǒ.', 'You can interrupt me.',
  toks('你|nǐ|you ; 可以|kěyǐ|may ; 打断|dǎduàn|to interrupt; to break ; 我|wǒ|me ; 。'), X7B, end_('07', 0.13)),
 (LY, '……你说什么？', '…Nǐ shuō shénme?', '…What did you say?',
  toks('…… ; 你|nǐ|you ; 说|shuō|to say ; 什么|shénme|what ; ？'), L['08'], end_('08', 0.7)),
 (AN, '打断！', 'Dǎduàn!', 'Dǎduàn!', toks('打断|dǎduàn|to interrupt; to break ; ！'), L['09'], X9),
 (AN, '我不生气。朋友嘛。', 'Wǒ bù shēngqì. Péngyou ma.', "I won't be angry. We're friends.",
  toks('我|wǒ|I ; 不|bù|not ; 生气|shēngqì|to get angry ; 。 ; 朋友|péngyou|friend ; 嘛|ma|(it is obvious) ; 。'), X9, end_('09', 0.18)),
 (LY, '……你真的很能扛。', '…Nǐ zhēn de hěn néng káng.', '…You really can take it.',
  toks('…… ; 你|nǐ|you ; 真的|zhēn de|really ; 很|hěn|very ; 能|néng|able to ; 扛|káng|to carry; to take punishment ; 。'), L['10'], end_('10', 0.55)),
 (AN, '我叫安守仁。', 'Wǒ jiào Ān Shǒurén.', 'I am An Shouren.',
  toks('我|wǒ|I ; 叫|jiào|to be called ; 安守仁|Ān Shǒurén|(his Chinese name) ; 。'), L['12'], X12A),
 (AN, '我师父是白师父。', 'Wǒ shīfu shì Bái shīfu.', 'My master is Master Bai.',
  toks('我|wǒ|my ; 师父|shīfu|master, teacher ; 是|shì|is ; 白师父|Bái shīfu|Master Bai ; 。'), X12A, X12B),
 (AN, '我来踢馆。', 'Wǒ lái tīguǎn.', "I'm here to kick your gym.",
  toks('我|wǒ|I ; 来|lái|to come ; 踢馆|tīguǎn|to challenge a gym ; 。'), X12B, end_('12', 0.5)),
 (LY, '白师父。我爷爷看了您二十遍。', 'Bái shīfu. Wǒ yéye kàn le nín èrshí biàn.', 'Master Bai. My grandpa watched you twenty times.',
  toks("白师父|Bái shīfu|Master Bai ; 。 ; 我|wǒ|my ; 爷爷|yéye|grandfather (dad's side) ; 看|kàn|to watch ; 了|le|(done) ; 您|nín|you (respectful) ; 二十遍|èrshí biàn|twenty times ; 。"), L['13'], X13),
 (LY, '对不起。', 'Duìbuqǐ.', "I'm sorry.", toks('对不起|duìbuqǐ|sorry ; 。'), X13, end_('13', 0.6)),
 (SI, '上一位用户，听建议……', 'Shàng yí wèi yònghù, tīng jiànyì…', 'Previous user, advice taken…',
  toks('上一位|shàng yí wèi|the previous (person) ; 用户|yònghù|user ; ， ; 听|tīng|to listen to ; 建议|jiànyì|advice ; ……'), L['15'], at('15', 6)),
 (SI, '百分之十二？！', "Bǎi fēn zhī shí'èr?!", 'Twelve PERCENT?!',
  toks("百分之|bǎi fēn zhī|percent ; 十二|shí'èr|twelve ; ？！"), at('15', 6), end_('15', 0.5)),
 (AN, '猴子九十六。', 'Hóuzi jiǔshíliù.', 'Monkey got ninety-six.',
  toks('猴子|hóuzi|monkey ; 九十六|jiǔshíliù|ninety-six ; 。'), L['16'], end_('16', 0.35), True),
 (BAI, '他打。你？', 'Tā dǎ. Nǐ?', 'He hits. And you?',
  toks('他|tā|he ; 打|dǎ|to hit ; 。 ; 你|nǐ|you ; ？'), L['17'], end_('17', 0.3)),
 (AN, '我站。', 'Wǒ zhàn.', 'I stand.', toks('我|wǒ|I ; 站|zhàn|to stand ; 。'), L['18'], end_('18', 0.45)),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
