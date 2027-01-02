# Caption cues for Ep09 scene 3 (替身, script rows 1-15).   usage: subs.py OUT.json     (no row of this scene has a milder version)
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
TARGET = {'陪练', '感冒', '左撇子', '摔跤', '对手', '合同', '腰带', '替身'}
AN, SI, BAI, LY, TL = '安守仁', '刘丝雨', '白师父', '陆野', '铁兰'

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
 (SI, '世界冠军，没有陪练？', 'Shìjiè guànjūn, méiyǒu péiliàn?', 'World champion, and no sparring partners?', toks('世界|shìjiè|world ; 冠军|guànjūn|champion ; ， ; 没有|méiyǒu|to not have ; 陪练|péiliàn|a sparring partner ; ？'), L['01'], end_('01', .35)),
 (TL, '有十二个。', 'Yǒu shí\'èr ge.', 'I had twelve.', toks('有|yǒu|there is, to have ; 十二|shí\'èr|twelve ; 个|ge|(counter) ; 。'), L['02'], at('02', 2)),
 (TL, '星期三，都感冒了。', 'Xīngqīsān, dōu gǎnmào le.', 'On Wednesday they all caught a cold.', toks('星期三|xīngqīsān|Wednesday ; ， ; 都|dōu|all ; 感冒|gǎnmào|to have a cold ; 了|le|(now) ; 。'), at('02', 2), end_('02', .9)),
 ('瘦哥 · 纸条', '十二个人。每人五千。还送帽子。', "Shí'èr ge rén. Měi rén wǔqiān. Hái sòng màozi.", '(pencil note) Twelve people. Five thousand each. And a free hat.', toks('十二|shí\'èr|twelve ; 个|ge|(counter) ; 人|rén|person ; 。 ; 每|měi|each ; 人|rén|person ; 五千|wǔqiān|five thousand ; 。 ; 还|hái|also ; 送|sòng|to give for free ; 帽子|màozi|a hat ; 。'), NOTE + .15, LY4 - .05),
 (LY, '我也是左撇子。找我啊！', 'Wǒ yě shì zuǒpiězi. Zhǎo wǒ a!', "I'm left-handed too. Use ME!", toks('我|wǒ|I ; 也|yě|also ; 是|shì|am ; 左撇子|zuǒpiězi|a left-hander ; 。 ; 找|zhǎo|to look for ; 我|wǒ|me ; 啊|a|(!) ; ！'), L['04'], end_('04', .5)),
 (TL, '你不会摔跤。', 'Nǐ bú huì shuāijiāo.', "You can't wrestle.", toks('你|nǐ|you ; 不|bú|not ; 会|huì|to know how to ; 摔跤|shuāijiāo|to wrestle ; 。'), L['05'], end_('05', .3)),
 (LY, '……那我再来一碗。', '…Nà wǒ zài lái yì wǎn.', "…I'll have another bowl, then.", toks('…… ; 那|nà|in that case ; 我|wǒ|I ; 再|zài|again ; 来|lái|(to order) ; 一|yì|one ; 碗|wǎn|bowl ; 。'), L['06'], end_('06', .35)),
 (TL, '我的对手，会。', 'Wǒ de duìshǒu, huì.', 'My opponent can.', toks('我的|wǒ de|my ; 对手|duìshǒu|an opponent ; ， ; 会|huì|can ; 。'), L['07'], PO7 - .03),
 ('海报', '收割机。23胜0负。', 'Shōugējī. Èrshísān shèng líng fù.', '(poster) "THE COMBINE." 23 wins, 0 losses.', toks('收割机|shōugējī|a combine harvester ; 。 ; 23|èrshísān|twenty-three ; 胜|shèng|win ; 0|líng|zero ; 负|fù|loss ; 。'), PO7 + .05, LG8 - .05),
 (AN, '凯西·布恩？！她在州比赛赢过我。', 'Kǎixī Bù\'ēn?! Tā zài zhōu bǐsài yíng guo wǒ.', '"Casey BOONE?! She beat me at State."', toks('凯西|Kǎixī|Casey ; · ; 布恩|Bù\'ēn|Boone ; ？！ ; 她|tā|she ; 在|zài|at ; 州|zhōu|state ; 比赛|bǐsài|a competition ; 赢|yíng|to beat, to win ; 过|guo|(once) ; 我|wǒ|me ; 。'), L['08'], end_('08', .3), True),
 (AN, '我高三。她十四岁。', 'Wǒ gāosān. Tā shísì suì.', '"I was a senior. She was FOURTEEN."', toks('我|wǒ|I ; 高三|gāosān|last year of high school ; 。 ; 她|tā|she ; 十四|shísì|fourteen ; 岁|suì|years old ; 。'), L['09'], end_('09', .6), True),
 (TL, '你们那儿的人，都这样摔。', 'Nǐmen nàr de rén, dōu zhèyàng shuāi.', 'Everyone from there wrestles like that.', toks('你们|nǐmen|you (all) ; 那儿|nàr|there ; 的|de|(from) ; 人|rén|people ; ， ; 都|dōu|all ; 这样|zhèyàng|like this ; 摔|shuāi|to wrestle, throw ; 。'), L['10'], at('10', 7)),
 (TL, '所以，是你。', 'Suǒyǐ, shì nǐ.', 'So: you.', toks('所以|suǒyǐ|so ; ， ; 是|shì|it is ; 你|nǐ|you ; 。'), at('10', 7), end_('10', .6)),
 (SI, 'Rex想让你输？', 'Rex xiǎng ràng nǐ shū?', 'Rex WANTS you to lose?', toks('Rex|Rex|Rex ; 想|xiǎng|to want ; 让|ràng|to make, let ; 你|nǐ|you ; 输|shū|to lose ; ？'), L['11'], end_('11', .35)),
 (TL, '合同最后一场。', 'Hétong zuìhòu yì chǎng.', 'Last fight on my contract.', toks('合同|hétong|a contract ; 最后|zuìhòu|last ; 一|yì|one ; 场|chǎng|(a match) ; 。'), L['12'], at('12', 4)),
 (TL, '赢了，我带着腰带走。', 'Yíng le, wǒ dàizhe yāodài zǒu.', 'If I win, I leave, and the belt leaves with me.', toks('赢|yíng|to win ; 了|le|(once) ; ， ; 我|wǒ|I ; 带着|dàizhe|taking with me ; 腰带|yāodài|a belt ; 走|zǒu|to leave ; 。'), at('12', 4), end_('12', .8)),
 (BAI, '你不是你。你是她。', 'Nǐ bú shì nǐ. Nǐ shì tā.', "You aren't you. You're HER.", toks('你|nǐ|you ; 不是|bú shì|are not ; 你|nǐ|you ; 。 ; 你|nǐ|you ; 是|shì|are ; 她|tā|her ; 。'), L['13'], at('13', 6)),
 (BAI, '你是替身。', 'Nǐ shì tìshēn.', "You're a stunt double.", toks('你|nǐ|you ; 是|shì|are ; 替身|tìshēn|a stunt double ; 。'), at('13', 6), end_('13', .7)),
 (AN, '……我是女的？', '…Wǒ shì nǚ de?', "…I'm a WOMAN?", toks('…… ; 我|wǒ|I ; 是|shì|am ; 女的|nǚ de|a woman ; ？'), L['14'], end_('14', .4)),
 (BAI, '头发，对了。', 'Tóufa, duì le.', "The hair's right.", toks('头发|tóufa|hair ; ， ; 对|duì|right ; 了|le|(now) ; 。'), L['15'], end_('15', .7)),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
for c in cues: assert ''.join(k['t'] for k in c['tokens']) == c['zh'], (c['zh'], ''.join(k['t'] for k in c['tokens']))
json.dump({'id': 'ep09-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
