# Caption cues for Ep09 scene 8 (陪, script rows 1-15).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'以前', '更', '后面', '陪', '视频', '票', '回家', '折'}
TL, TM, AN, SI, MOM, FXN = '铁兰', '铁妈', '安守仁', '刘丝雨', '妈妈', '音效'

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
 (TL, '以前的陪练，给钱就来。', 'Yǐqián de péiliàn, gěi qián jiù lái.', 'The old ones came when they were paid.',
  toks('以前|yǐqián|before ; 的|de|(of) ; 陪练|péiliàn|sparring partner ; ， ; 给|gěi|to give ; 钱|qián|money ; 就|jiù|then ; 来|lái|to come ; 。'), L['01'], end_('01', 0.3), False),
 (TL, '给更多的钱，就走了。', 'Gěi gèng duō de qián, jiù zǒu le.', 'When they were paid more, they left.',
  toks('给|gěi|to give ; 更|gèng|even more ; 多的|duō de|much ; 钱|qián|money ; ， ; 就|jiù|then ; 走|zǒu|to leave ; 了|le|(done) ; 。'), L['02'], end_('02', 0.6), False),
 (AN, '我没走。', 'Wǒ méi zǒu.', "I didn't leave.",
  toks('我|wǒ|I ; 没|méi|did not ; 走|zǒu|to leave ; 。'), L['03'], L['03'] + wi('03', 3) - 0.15, False),
 (AN, '……我没地方去。', '…Wǒ méi dìfang qù.', "…I've got nowhere to go.",
  toks('…… ; 我|wǒ|I ; 没|méi|not have ; 地方|dìfang|place ; 去|qù|to go ; 。'), L['03'] + wi('03', 3) - 0.10, end_('03', 0.5), False),
 (TL, '星期天，我怕没人在我后面。', 'Xīngqītiān, wǒ pà méi rén zài wǒ hòumian.', "On Sunday… I'm afraid there'll be nobody behind me.",
  toks('星期天|xīngqītiān|Sunday ; ， ; 我|wǒ|I ; 怕|pà|to be afraid ; 没人|méi rén|nobody ; 在|zài|to be at ; 我|wǒ|my ; 后面|hòumian|behind ; 。'), L['04'], end_('04', 0.45), False),
 (TM, '陪练的“陪”，是“陪着你”的“陪”。', 'Péiliàn de "péi", shì "péizhe nǐ" de "péi".', 'The "péi" in péiliàn is the "péi" in "I\'m here with you".',
  toks('陪练|péiliàn|sparring partner ; 的|de|(of) ; “ ; 陪|péi|to keep company ; ”， ; 是|shì|is ; “ ; 陪|péi|to keep company ; 着|zhe|(ongoing) ; 你|nǐ|you ; ” ; 的|de|(of) ; “ ; 陪|péi|to keep company ; ”。'), L['06'], end_('06', 0.8), False),
 (AN, '星期天，我陪你。', 'Xīngqītiān, wǒ péi nǐ.', "Sunday, I'll be there with you.",
  toks('星期天|xīngqītiān|Sunday ; ， ; 我|wǒ|I ; 陪|péi|to keep company ; 你|nǐ|you ; 。'), L['07'], end_('07', 0.8), False),
 (MOM, '宝贝，天台那个视频，我们看了。', 'Bǎobèi, tiāntái nàge shìpín, wǒmen kàn le.', '"Honey, we saw the roof video."',
  toks('宝贝|bǎobèi|honey ; ， ; 天台|tiāntái|roof ; 那个|nàge|that ; 视频|shìpín|video ; ， ; 我们|wǒmen|we ; 看|kàn|to watch ; 了|le|(done) ; 。'), L['09'], L['09'] + wt('09', 'your') - 0.12, True),
 (MOM, '你爸到现在没说话。', 'Nǐ bà dào xiànzài méi shuōhuà.', '"Your dad hasn\'t talked since."',
  toks('你爸|nǐ bà|your dad ; 到现在|dào xiànzài|until now ; 没|méi|has not ; 说话|shuōhuà|to speak ; 。'), L['09'] + wt('09', 'your') - 0.08, end_('09', 0.2), True),
 (MOM, '我知道你没说。', 'Wǒ zhīdao nǐ méi shuō.', '"I know you didn\'t say the word."',
  toks('我|wǒ|I ; 知道|zhīdao|to know ; 你|nǐ|you ; 没|méi|did not ; 说|shuō|to say ; 。'), L['10'], L['10'] + wi('10', 7) - 0.12, True),
 (MOM, '票，我还是买了。', 'Piào, wǒ háishi mǎi le.', '"I bought it anyway."',
  toks('票|piào|ticket ; ， ; 我|wǒ|I ; 还是|háishi|still, all the same ; 买|mǎi|to buy ; 了|le|(done) ; 。'), L['10'] + wi('10', 7) - 0.08, end_('10', 0.3), True),
 (MOM, '你不用变成什么人。', 'Nǐ bú yòng biànchéng shénme rén.', '"You don\'t have to be anybody."',
  toks('你|nǐ|you ; 不用|bú yòng|no need to ; 变成|biànchéng|to become ; 什么人|shénme rén|somebody ; 。'), L['11'], L['11'] + wt('11', 'just') - 0.12, True),
 (MOM, '回家就行。', 'Huí jiā jiù xíng.', '"Just come home."',
  toks('回家|huí jiā|to go home ; 就行|jiù xíng|is enough ; 。'), L['11'] + wt('11', 'just') - 0.08, end_('11', 0.5), True),
 (AN, '……我妈，也想我陪她。', '…Wǒ mā, yě xiǎng wǒ péi tā.', '…My mom wants me there with her, too.',
  toks('…… ; 我妈|wǒ mā|my mom ; ， ; 也|yě|also ; 想|xiǎng|to want ; 我|wǒ|me ; 陪|péi|to keep company ; 她|tā|her ; 。'), L['12'], end_('12', 0.65), False),
 (SI, '……这张，折不了飞机。', '…Zhè zhāng, zhé bu liǎo fēijī.', "…This one you can't fold into a plane.",
  toks('…… ; 这张|zhè zhāng|this one (flat thing) ; ， ; 折|zhé|to fold ; 不了|bu liǎo|cannot ; 飞机|fēijī|airplane ; 。'), L['13'], end_('13', 0.6), False),
 (FXN, '（眼镜亮了。）', '(Yǎnjìng liàng le.)', '(The glasses light up by themselves.)',
  toks('（ ; 眼镜|yǎnjìng|glasses ; 亮|liàng|to light up ; 了|le|(now) ; 。）'), LIT + 0.05, NAME - 0.1, False),
 (TL, '守仁！还有两下！', 'Shǒurén! Hái yǒu liǎng xià!', 'Shouren! You still owe me TWO!',
  toks('守仁|Shǒurén|(his name) ; ！ ; 还有|hái yǒu|there are still ; 两下|liǎng xià|two hits ; ！'), L['15'], end_('15', 0.7), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene8', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第八场 (scene 8)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
