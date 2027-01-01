# Caption cues for Ep08 scene 8 (纸飞机, script rows 1-16).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'只', '票', '怕', '签', '飞', '折', '走', '飞机'}
AN, SI, FXN, CON = '安守仁', '刘丝雨', '音效', '合同'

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
 (FXN, '（扫地的声音）', '(Sǎodì de shēngyīn)', '(sweeping)',
  toks('（ ; 扫地|sǎodì|to sweep the floor ; 的|de|(of) ; 声音|shēngyīn|sound ; ）'), SWEEP0 + 0.25, BAG0 - 0.04, False),
 (CON, '五年，每月五万，只签一人：刘丝雨。', 'Wǔ nián, měi yuè wǔ wàn, zhǐ qiān yì rén: Liú Sīyǔ.', '(printed) Five years, 50,000 a month, signing one person only: Liu Siyu.',
  toks('五年|wǔ nián|five years ; ， ; 每月|měi yuè|every month ; 五万|wǔ wàn|fifty thousand ; ， ; 只|zhǐ|only ; 签|qiān|to sign ; 一人|yì rén|one person ; ：刘丝雨。'), PAGE0 + 0.35, FING0 - 0.04, False),
 (AN, '“只……签……一人。”', '"Zhǐ… qiān… yì rén."', '"Signing… one person… only."',
  toks('“ ; 只|zhǐ|only ; …… ; 签|qiān|to sign ; …… ; 一人|yì rén|one person ; 。”'), L['03'], end_('03', 0.3), False),
 (AN, '……这个，我看懂了。', '…Zhège, wǒ kàndǒng le.', '…This one, I understood.',
  toks('…… ; 这个|zhège|this one ; ， ; 我|wǒ|I ; 看懂|kàndǒng|to read and understand ; 了|le|(done) ; 。'), L['04'], end_('04', 0.7), False),
 (SI, '你的票，我也看见了。', 'Nǐ de piào, wǒ yě kànjian le.', 'And I saw your ticket.',
  toks('你的|nǐ de|your ; 票|piào|ticket ; ， ; 我|wǒ|I ; 也|yě|also ; 看见|kànjian|to see ; 了|le|(done) ; 。'), L['05'], POCK0, False),
 (SI, '星期五。……今天。', 'Xīngqīwǔ. …Jīntiān.', "Friday. …That's today.",
  toks('星期五|xīngqīwǔ|Friday ; 。…… ; 今天|jīntiān|today ; 。'), POCK0, end_('05', 0.5), False),
 (AN, '我怕。', 'Wǒ pà.', "I'm scared.",
  toks('我|wǒ|I ; 怕|pà|to be afraid ; 。'), L['06'], end_('06', 0.65), False),
 (SI, '我也怕。', 'Wǒ yě pà.', 'Me too.',
  toks('我|wǒ|I ; 也|yě|also ; 怕|pà|to be afraid ; 。'), L['07'], L['07'] + wi('07', 3) - 0.15, False),
 (SI, '……我家六个人，两张床。', '…Wǒ jiā liù ge rén, liǎng zhāng chuáng.', '…Six people, two beds.',
  toks('…… ; 我家|wǒ jiā|my home ; 六个|liù ge|six ; 人|rén|person ; ， ; 两张|liǎng zhāng|two (flat things) ; 床|chuáng|bed ; 。'), L['07'] + wi('07', 3) - 0.10, end_('07', 0.45), False),
 (AN, '五万。你签吧。', 'Wǔ wàn. Nǐ qiān ba.', 'Fifty thousand. Sign it.',
  toks('五万|wǔ wàn|fifty thousand ; 。 ; 你|nǐ|you ; 签|qiān|to sign ; 吧|ba|(go on) ; 。'), L['08'], end_('08', 0.4), False),
 (SI, '头等舱。你飞吧。', 'Tóuděngcāng. Nǐ fēi ba.', 'First class. Go fly.',
  toks('头等舱|tóuděngcāng|first class ; 。 ; 你|nǐ|you ; 飞|fēi|to fly ; 吧|ba|(go on) ; 。'), L['09'], end_('09', 0.35), False),
 (SI, '……你会折飞机吗？', '…Nǐ huì zhé fēijī ma?', '…Can you fold a plane?',
  toks('…… ; 你|nǐ|you ; 会|huì|can, know how to ; 折|zhé|to fold ; 飞机|fēijī|airplane ; 吗|ma|(question) ; ？'), L['11'], end_('11', 0.7), False),
 (AN, '我是工程师。', 'Wǒ shì gōngchéngshī.', '"I\'m an ENGINEER."',
  toks('我|wǒ|I ; 是|shì|am ; 工程师|gōngchéngshī|engineer ; 。'), L['12'], end_('12', 0.6), True),
 (AN, '我不走。', 'Wǒ bù zǒu.', "I'm not leaving.",
  toks('我|wǒ|I ; 不|bù|not ; 走|zǒu|to leave ; 。'), L['13'], end_('13', 0.8), False),
 (SI, '……我也不走。', '…Wǒ yě bù zǒu.', '…Me neither.',
  toks('…… ; 我|wǒ|I ; 也|yě|also ; 不|bù|not ; 走|zǒu|to leave ; 。'), L['14'], end_('14', 0.7), False),
 (FXN, '（呼——）', '(Hū—)', '(two paper planes)',
  toks('（ ; 呼|hū|whoosh ; ——）'), REL, FLY0 - 0.1, False),
 (AN, '……我的飞机，走了。', '…Wǒ de fēijī, zǒu le.', "…Well. My plane's left.",
  toks('…… ; 我的|wǒ de|my ; 飞机|fēijī|airplane ; ， ; 走|zǒu|to leave ; 了|le|(done) ; 。'), L['16'], end_('16', 0.4), False),
 (FXN, '（丝雨笑了。）', '(Sīyǔ xiào le.)', '(She laughs. First time all season.)',
  toks('（丝雨 ; 笑|xiào|to laugh ; 了|le|(started) ; 。）'), LAUGH0 + 0.1, VAN0 - 0.05, False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene8', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第八场 (scene 8)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
