# Caption cues for ep07 scene 7 (打断了, script rows 1-18).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'打断', '解约', '签约', '没人要', '客户', '增长', '破防', '坐'}
AN, SI, BAI, LY, RX = '安守仁', '刘丝雨', '白师父', '陆野', 'Rex Calloway'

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
 (RX, '我说了打断点什么。', 'Wǒ shuō le dǎduàn diǎn shénme.', 'I said BREAK something.',
  toks('我|wǒ|I ; 说|shuō|to say ; 了|le|(done) ; 打断|dǎduàn|1. to interrupt 2. to break ; 点|diǎn|a bit ; 什么|shénme|something ; 。'), L['02'], at('02', 4), True),
 (RX, '他还是一整个。', 'Tā hái shì yì zhěng gè.', "He's still in one piece.",
  toks('他|tā|he ; 还是|hái shì|is still ; 一整个|yì zhěng gè|one whole piece ; 。'), at('02', 4), at('02', 9), True),
 (RX, '小子，我来告诉你我要为你做什——', 'Xiǎozi, wǒ lái gàosu nǐ wǒ yào wèi nǐ zuò shén—', "Kid, here's what I'm gonna do for y—",
  toks('小子|xiǎozi|kid ; ， ; 我|wǒ|I ; 来|lái|(about to) ; 告诉|gàosu|to tell ; 你|nǐ|you ; 我|wǒ|I ; 要|yào|going to ; 为|wèi|for ; 你|nǐ|you ; 做|zuò|to do ; 什——'), at('02', 9), HANG, True),
 (LY, '他要我打断点什么。', 'Tā yào wǒ dǎduàn diǎn shénme.', 'He told me to dǎduàn something.',
  toks('他|tā|he ; 要|yào|to want ; 我|wǒ|me ; 打断|dǎduàn|1. to interrupt 2. to break ; 点|diǎn|a bit ; 什么|shénme|something ; 。'), L['04'], at('04', 6)),
 (LY, '……打断了。', '…Dǎduàn le.', '…Done.',
  toks('…… ; 打断|dǎduàn|1. to interrupt 2. to break ; 了|le|(done) ; 。'), at('04', 6), end_('04', 1.3)),
 (LY, '签了五年。', 'Qiān le wǔ nián.', 'Signed for five years.',
  toks('签|qiān|to sign ; 了|le|(done) ; 五年|wǔ nián|five years ; 。'), L['07'], at('07', 3)),
 (LY, '五秒，没了。', 'Wǔ miǎo, méi le.', 'Gone in five seconds.',
  toks('五秒|wǔ miǎo|five seconds ; ， ; 没|méi|not have ; 了|le|(now) ; 。'), at('07', 3), end_('07', 0.4)),
 (SI, '恭喜。你也没人要了。', 'Gōngxǐ. Nǐ yě méi rén yào le.', 'Congratulations. Nobody wants you either.',
  toks('恭喜|gōngxǐ|congratulations ; 。 ; 你|nǐ|you ; 也|yě|too, either ; 没人要|méi rén yào|nobody wants (you) ; 了|le|(now) ; 。'), L['08'], end_('08', 0.7)),
 (LY, '等一下。名单管的是签约选手。', 'Děng yíxià. Míngdān guǎn de shì qiānyuē xuǎnshǒu.', 'Hang on. The list is for CONTRACTED fighters.',
  toks('等一下|děng yíxià|wait a moment ; 。 ; 名单|míngdān|list of names ; 管|guǎn|to have a say over ; 的|de|(what it) ; 是|shì|is ; 签约|qiānyuē|to sign a contract ; 选手|xuǎnshǒu|fighter, athlete ; 。'), L['09'], at('09', 8)),
 (LY, '我现在……没签约。', 'Wǒ xiànzài… méi qiānyuē.', "And I'm… not contracted.",
  toks('我|wǒ|I ; 现在|xiànzài|now ; …… ; 没|méi|not ; 签约|qiānyuē|to sign a contract ; 。'), at('09', 8), end_('09', 0.35)),
 (LY, '愿赌服输。', 'Yuàn dǔ fú shū.', "A bet's a bet.",
  toks('愿赌服输|yuàn dǔ fú shū|you lose the bet, you pay up ; 。'), L['10'], at('10', 1)),
 (LY, '灯，给我装上。一个月。', 'Dēng, gěi wǒ zhuāng shàng. Yí ge yuè.', 'Put your Lantern in. One month.',
  toks('灯|dēng|lamp (Lantern) ; ， ; 给|gěi|for ; 我|wǒ|me ; 装上|zhuāng shàng|to install ; 。 ; 一个月|yí ge yuè|one month ; 。'), at('10', 1), end_('10', 0.6)),
 (SI, '打赏五万四千四。', 'Dǎshǎng wǔ wàn sì qiān sì.', 'Tips: fifty-four thousand four hundred.',
  toks('打赏|dǎshǎng|tips (on a live stream) ; 五万四千四|wǔ wàn sì qiān sì|54,400 ; 。'), L['11'], at('11', 2)),
 (SI, '平台拿一半。', 'Píngtái ná yíbàn.', 'The platform takes half.',
  toks('平台|píngtái|platform ; 拿|ná|to take ; 一半|yíbàn|half ; 。'), at('11', 2), SITIP2 - 0.02),
 (SI, '我们的，正好一万三千六。', 'Wǒmen de, zhènghǎo yí wàn sān qiān liù.', 'Our share is exactly thirteen thousand six.',
  toks('我们的|wǒmen de|ours ; ， ; 正好|zhènghǎo|exactly ; 一万三千六|yí wàn sān qiān liù|13,600 ; 。'), at('11', 5), end_('11', 0.8)),
 (AN, '所以……我们有客户，没有钱。', 'Suǒyǐ… wǒmen yǒu kèhù, méiyǒu qián.', 'So… we have a customer and no money.',
  toks('所以|suǒyǐ|so ; …… ; 我们|wǒmen|we ; 有|yǒu|to have ; 客户|kèhù|customer ; ， ; 没有|méiyǒu|not have ; 钱|qián|money ; 。'), L['12'], end_('12', 0.3)),
 (SI, '这叫“增长”。', 'Zhè jiào "zēngzhǎng".', 'That\'s called "growth".',
  toks('这|zhè|this ; 叫|jiào|to be called ; “ ; 增长|zēngzhǎng|growth ; ” ; 。'), L['13'], end_('13', 0.9)),
 (SI, '……我刚才，破防了。', '…Wǒ gāngcái, pòfáng le.', '…I sort of lost it, back there.',
  toks('…… ; 我|wǒ|I ; 刚才|gāngcái|just now ; ， ; 破防|pòfáng|(slang) it got to me ; 了|le|(done) ; 。'), L['14'], end_('14', 0.55)),
 (AN, '破了？！哪儿？！', 'Pò le?! Nǎr?!', 'It BROKE?! WHERE?!',
  toks('破|pò|to break ; 了|le|(done) ; ？！ ; 哪儿|nǎr|where ; ？！'), L['15'], end_('15', 0.6)),
 (SI, '……没哪儿。站得不错。', '…Méi nǎr. Zhàn de búcuò.', '…Nowhere. You stood all right.',
  toks('…… ; 没|méi|no ; 哪儿|nǎr|where ; 。 ; 站|zhàn|to stand ; 得|de|(how well) ; 不错|búcuò|not bad ; 。'), L['16'], end_('16', 0.5)),
 (AN, '师父，现在……可以坐了吗？', 'Shīfu, xiànzài… kěyǐ zuò le ma?', 'Master, can I… sit down now?',
  toks('师父|shīfu|master, teacher ; ， ; 现在|xiànzài|now ; …… ; 可以|kěyǐ|may ; 坐|zuò|to sit ; 了|le|(now) ; 吗|ma|(question) ; ？'), L['17'], end_('17', 0.45)),
 (BAI, '坐。', 'Zuò.', 'Sit.', toks('坐|zuò|to sit ; 。'), L['18'], FLAT - 0.02),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene7', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第七场 (scene 7)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
