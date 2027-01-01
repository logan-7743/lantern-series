# Caption cues for Ep08 scene 7 (假戏真做, script rows 1-17).   usage: subs.py OUT.json [--bili]
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
BILI = '--bili' in sys.argv
TARGET = {'走', '碰', '差', '吓', '哭', '假戏真做', '因为', '扶'}
AN, SI, BAI, DA, SH = '安守仁', '刘丝雨', '白师父', '大妈', '瘦哥'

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
if BILI: J['07'] = json.load(open(AU + 'bili/lines2.json'))['07']      # the milder line is a little longer; the cut to 石脸 stays where it is
W2 = [w[0] for w in J['07']['words'] if w[2].startswith('我')][0]
SF = '师父|shīfu|master'
C = [
 (DA, '白师父！！！', 'Bái shīfu!!!', 'MASTER BAI!!!', toks('白|Bái|Bai (surname) ; ' + SF + ' ; ！！！'), L['05'], end_('05', 0.45)),
 (SH, '……你把白师父打倒了。', '…Nǐ bǎ Bái shīfu dǎdǎo le.', '…You knocked Master Bai down.', toks('…… ; 你|nǐ|you ; 把|bǎ|(marks the object) ; 白|Bái|Bai (surname) ; ' + SF + ' ; 打倒|dǎdǎo|to knock down ; 了|le|(done) ; 。'), L['07'], L['07'] + W2 - 0.12) if BILI else
 (SH, '……你打死了白师父。', '…Nǐ dǎ sǐ le Bái shīfu.', '…You killed Master Bai.', toks('…… ; 你|nǐ|you ; 打死|dǎsǐ|to beat to death ; 了|le|(done) ; 白|Bái|Bai (surname) ; ' + SF + ' ; 。'), L['07'], L['07'] + W2 - 0.12),
 (SH, '我妈最喜欢他。', 'Wǒ mā zuì xǐhuan tā.', "He's my mum's favourite.", toks("我|wǒ|my ; 妈|mā|mum ; 最|zuì|most ; 喜欢|xǐhuan|to like ; 他|tā|him ; 。"), L['07'] + W2 - 0.08, end_('07', 0.4)),
 (SI, '师父？……师父！', 'Shīfu? …Shīfu!', 'Master? …MASTER!', toks(SF + ' ; ？…… ; ' + SF + ' ; ！'), L['09'], end_('09', 0.35)),
 (BAI, '……他走了吗？', '…Tā zǒu le ma?', '…Has he gone?', toks('…… ; 他|tā|he ; 走|zǒu|to leave ; 了|le|(done) ; 吗|ma|(question) ; ？'), L['10'], end_('10', 0.55)),
 (BAI, '没碰到。差一厘米。', 'Méi pèngdào. Chà yì límǐ.', 'Never touched me. One centimetre short.', toks('没|méi|did not ; 碰|pèng|to touch ; 到|dào|(reach) ; 。 ; 差|chà|to be short by ; 一|yì|one ; 厘米|límǐ|centimetre ; 。'), L['12'], end_('12', 0.6)),
 (AN, '……假戏真做。', '…Jiǎ xì zhēn zuò.', '…Play it fake, do it real.', toks('…… ; 假戏真做|jiǎ xì zhēn zuò|act out a pretence as if it were real ; 。'), L['13'], end_('13', 0.5)),
 (SI, '你吓死我了！！', 'Nǐ xià sǐ wǒ le!!', 'You scared me to DEATH!!', toks("你|nǐ|you ; 吓|xià|to scare ; 死|sǐ|to death ; 我|wǒ|me ; 了|le|(done) ; ！！"), L['14'], end_('14', 0.8)),
 (SI, '真的，他们说是假的。', 'Zhēn de, tāmen shuō shì jiǎ de.', 'The real one, they called fake.', toks("真的|zhēn de|the real one ; ， ; 他们|tāmen|they ; 说|shuō|to say ; 是|shì|is ; 假的|jiǎ de|fake ; 。"), L['15'], L['15'] + wi('15', 7) - 0.12),
 (SI, '假的，他们都哭了。', 'Jiǎ de, tāmen dōu kū le.', 'The fake one, they all cried.', toks("假的|jiǎ de|the fake one ; ， ; 他们|tāmen|they ; 都|dōu|all ; 哭|kū|to cry ; 了|le|(done) ; 。"), L['15'] + wi('15', 7) - 0.06, end_('15', 0.7)),
 (BAI, '因为，摔是真的。', 'Yīnwèi, shuāi shì zhēn de.', "That's because the fall was real.", toks("因为|yīnwèi|because ; ， ; 摔|shuāi|the fall ; 是|shì|is ; 真的|zhēn de|real ; 。"), L['16'], end_('16', 0.75)),
 (BAI, '……扶我一下。腿没醒。', '…Fú wǒ yíxià. Tuǐ méi xǐng.', "…Give me a hand. My legs aren't awake.", toks("…… ; 扶|fú|to help up ; 我|wǒ|me ; 一下|yíxià|for a moment ; 。 ; 腿|tuǐ|legs ; 没|méi|not ; 醒|xǐng|awake ; 。"), L['17'], end_('17', 0.75)),
]
C = [c[:7] + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene7', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第七场 假戏真做 (scene 7)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
