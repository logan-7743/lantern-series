# Caption cues for ep04 scene 2 (十家, script rows 1-24).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'帽子', '免费', '坏了', '股份', '屁股', '没人要', '滚', '着火', '惹不起'}
AN, SI, PANG, SHOU, ZH, OW, HE = '安守仁', '刘丝雨', '胖哥', '瘦哥', '郑教练', '拳馆老板', '何奶奶'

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
def at(lid, w, d=-0.08): return L[lid] + wt(lid, w) + d

C = [
 (SI, '雷总的钱没到。', 'Léi zǒng de qián méi dào.', "Mr. Lei's money never came.",
  toks('雷总|Léi zǒng|Boss Lei ; 的|de|\'s ; 钱|qián|money ; 没|méi|did not ; 到|dào|arrive ; 。'), L['01'], at('01', '六十', -0.12), False),
 (SI, '六十天，没有了。', 'Liùshí tiān, méi yǒu le.', 'The sixty days are gone.',
  toks('六十|liùshí|sixty ; 天|tiān|days ; ， ; 没有|méi yǒu|there is none ; 了|le|(now) ; 。'), at('01', '六十'), end_('01', 0.3), False),
 (SI, '还有十九天。', 'Hái yǒu shíjiǔ tiān.', 'We have nineteen days.',
  toks('还有|hái yǒu|still have ; 十九|shíjiǔ|nineteen ; 天|tiān|days ; 。'), L['02'], at('02', '减去', -0.12), False),
 (SI, '减去你的屁股，十八。', 'Jiǎnqù nǐ de pìgu, shíbā.', 'Minus your butt: eighteen.',
  toks('减去|jiǎnqù|minus ; 你的|nǐ de|your ; 屁股|pìgu|butt ; ， ; 十八|shíbā|eighteen ; 。'), at('02', '减去'), end_('02', 0.6), False),
 (ZH, '我知道你们是谁。', 'Wǒ zhīdào nǐmen shì shéi.', 'I know who you are.',
  toks('我|wǒ|I ; 知道|zhīdào|know ; 你们|nǐmen|you (plural) ; 是|shì|are ; 谁|shéi|who ; 。'), L['04'], at('04', '今天', -0.12), False),
 (ZH, '今天早上有人送来这个，还打了个电话。', 'Jīntiān zǎoshang yǒu rén sòng lái zhège, hái dǎ le ge diànhuà.', 'Somebody dropped this off this morning. And made a phone call.',
  toks('今天|jīntiān|today ; 早上|zǎoshang|morning ; 有人|yǒu rén|somebody ; 送来|sòng lái|delivered ; 这个|zhège|this ; ， ; 还|hái|also ; 打了|dǎ le|made ; 个|ge|a ; 电话|diànhuà|phone call ; 。'),
  at('04', '今天'), end_('04', 0.3), False),
 (AN, '那个帽子不是免费的。', 'Nàge màozi bú shì miǎnfèi de.', "That hat isn't free.",
  toks('那个|nàge|that ; 帽子|màozi|hat ; 不是|bú shì|is not ; 免费|miǎnfèi|free of charge ; 的|de|(one) ; 。'), L['05'], end_('05', 0.35), False),
 (ZH, '我知道。所以我没戴。', 'Wǒ zhīdào. Suǒyǐ wǒ méi dài.', "I know. That's why I'm not wearing it.",
  toks('我|wǒ|I ; 知道|zhīdào|know ; 。 ; 所以|suǒyǐ|so ; 我|wǒ|I ; 没|méi|did not ; 戴|dài|wear (a hat) ; 。'), L['06'], at('06', '你们', -0.12), False),
 (ZH, '你们的灯呢？', 'Nǐmen de dēng ne?', "Where's your Lantern?",
  toks('你们的|nǐmen de|your ; 灯|dēng|Lantern (the lamp) ; 呢|ne|(and... ?) ; ？'), at('06', '你们'), end_('06', 0.3), False),
 (AN, '灯……坏了。', 'Dēng… huài le.', 'Lantern… broke.',
  toks('灯|dēng|Lantern (the lamp) ; …… ; 坏了|huài le|broken ; 。'), L['07'], end_('07', 0.6), False),
 (ZH, '没有产品，还有Rex。', 'Méi yǒu chǎnpǐn, hái yǒu Rex.', 'No product. And Rex on top of it.',
  toks('没有|méi yǒu|no ; 产品|chǎnpǐn|product ; ， ; 还有|hái yǒu|and also ; Rex ; 。'), L['08'], L['08'] + wi('08', 4) - 0.12, False),
 (ZH, '小伙子，我有老婆孩子。', 'Xiǎohuǒzi, wǒ yǒu lǎopo háizi.', 'Son, I have a wife and a kid.',
  toks('小伙子|xiǎohuǒzi|young man ; ， ; 我|wǒ|I ; 有|yǒu|have ; 老婆|lǎopo|wife ; 孩子|háizi|child ; 。'), L['08'] + wi('08', 4) - 0.08, end_('08', 0.3), False),
 (AN, '等一下！我不要钱！我给你公司的……', 'Děng yíxià! Wǒ bú yào qián! Wǒ gěi nǐ gōngsī de…', "Wait! I don't want money! I'll give you… of the company…",
  toks('等一下|děng yíxià|wait a second ; ！ ; 我|wǒ|I ; 不要|bú yào|do not want ; 钱|qián|money ; ！ ; 我|wǒ|I ; 给|gěi|give ; 你|nǐ|you ; 公司|gōngsī|company ; 的|de|\'s ; ……'), L['09a'], end_('09a', 0.2), False),
 (AN, 'Ummm……', '', '', toks('Ummm ; ……'), L['09b'], end_('09b', 0.3), False),
 (AN, '……屁股！百分之十的屁股！', '…pìgu! Bǎi fēn zhī shí de pìgu!', '…butt! Ten percent of the butt!',
  toks('…… ; 屁股|pìgu|butt (he means 股份 gǔfèn, shares) ; ！ ; 百分之十|bǎi fēn zhī shí|ten percent ; 的|de|of ; 屁股|pìgu|butt ; ！'), L['09c'], end_('09c', 0.5), False),
 (ZH, '……是“股份”吧。', '…Shì "gǔfèn" ba.', '…You mean "shares".',
  toks('…… ; 是|shì|it is ; “ ; 股份|gǔfèn|shares, equity ; ” ; 吧|ba|(I suppose) ; 。'), L['10'], end_('10', 0.8), False),
 (ZH, '你的股份，你的屁股，我都不要。', 'Nǐ de gǔfèn, nǐ de pìgu, wǒ dōu bú yào.', "Your shares, your butt: I don't want either.",
  toks('你的|nǐ de|your ; 股份|gǔfèn|shares, equity ; ， ; 你的|nǐ de|your ; 屁股|pìgu|butt ; ， ; 我|wǒ|I ; 都|dōu|both, all ; 不要|bú yào|do not want ; 。'), L['11'], at('11', '对不起', -0.12), False),
 (ZH, '对不起。', 'Duìbuqǐ.', "I'm sorry.", toks('对不起|duìbuqǐ|sorry ; 。'), at('11', '对不起'), end_('11', 0.6), False),
 (SI, '连屁股都没人要。', 'Lián pìgu dōu méi rén yào.', 'Nobody even wants the butt.',
  toks('连|lián|even ; 屁股|pìgu|butt ; 都|dōu|(even) ; 没人要|méi rén yào|nobody wants it ; 。'), L['12'], end_('12', 0.7), False),
 (OW, '滚。', 'Gǔn.', 'Get out.', toks('滚|gǔn|"get lost" / "roll" ; 。'), L['13'], end_('13', 0.5), False),
 (AN, '滚？肩滚的滚？好！', 'Gǔn? Jiān gǔn de gǔn? Hǎo!', '"Roll"? Like a shoulder roll? Okay!',
  toks('滚|gǔn|"get lost" / "roll" ; ？ ; 肩滚|jiān gǔn|shoulder roll ; 的|de|as in ; 滚|gǔn|roll ; ？ ; 好|hǎo|okay ; ！'), L['14'], end_('14', 0.2), False),
 (OW, '我是叫你滚出去！', 'Wǒ shì jiào nǐ gǔn chūqù!', 'I was telling you to GET OUT!',
  toks('我|wǒ|I ; 是|shì|(what I meant) ; 叫|jiào|tell ; 你|nǐ|you ; 滚|gǔn|"get lost" / "roll" ; 出去|chūqù|out ; ！'), L['16'], end_('16', 0.9), False),
 (PANG, '您好，这里是GFC。我们给您送了一顶免费的帽子。', 'Nín hǎo, zhèlǐ shì GFC. Wǒmen gěi nín sòng le yì dǐng miǎnfèi de màozi.', 'Hello, this is GFC. We sent you a free hat.',
  toks('您好|nín hǎo|hello (polite) ; ， ; 这里|zhèlǐ|this ; 是|shì|is ; GFC ; 。 ; 我们|wǒmen|we ; 给|gěi|to ; 您|nín|you (polite) ; 送了|sòng le|sent ; 一顶|yì dǐng|one (measure word for hats) ; 免费|miǎnfèi|free of charge ; 的|de|(describing) ; 帽子|màozi|hat ; 。'),
  L['17'], end_('17', 0.25), False),
 (PANG, '那个美国人来了，请说“不”。', 'Nàge Měiguórén lái le, qǐng shuō "bù".', 'When the American shows up, please say "no".',
  toks('那个|nàge|that ; 美国人|Měiguórén|American ; 来了|lái le|comes ; ， ; 请|qǐng|please ; 说|shuō|say ; “ ; 不|bù|no ; ” ; 。'), L['18'], at('18', '不然', -0.12), False),
 (PANG, '不然，您的拳馆会着火。', 'Bùrán, nín de quánguǎn huì zháohuǒ.', 'Otherwise your gym will catch fire.',
  toks('不然|bùrán|otherwise ; ， ; 您的|nín de|your (polite) ; 拳馆|quánguǎn|fight gym ; 会|huì|will ; 着火|zháohuǒ|catch fire ; 。'), at('18', '不然'), at('18', '祝', -0.12), False),
 (PANG, '祝您生活愉快！', 'Zhù nín shēnghuó yúkuài!', 'Have a wonderful day!',
  toks('祝|zhù|wishing ; 您|nín|you (polite) ; 生活|shēnghuó|life ; 愉快|yúkuài|happy ; ！'), at('18', '祝'), end_('18', 0.25), False),
 (SHOU, '“着火”要说慢一点。客户听不清。', '"Zháohuǒ" yào shuō màn yìdiǎn. Kèhù tīng bu qīng.', 'Say "catch fire" slower. The customers can\'t make it out.',
  toks('“ ; 着火|zháohuǒ|catch fire ; ” ; 要|yào|should ; 说|shuō|say ; 慢|màn|slow ; 一点|yìdiǎn|a bit ; 。 ; 客户|kèhù|customer ; 听不清|tīng bu qīng|cannot hear clearly ; 。'), L['19'], end_('19', 0.4), False),
 (HE, '孩子，走吧。', 'Háizi, zǒu ba.', 'Go on, child.',
  toks('孩子|háizi|child ; ， ; 走|zǒu|go ; 吧|ba|(go on) ; 。'), L['21'], at('21', '那个', -0.12), False),
 (HE, '那个人，我惹不起。', 'Nàge rén, wǒ rě bu qǐ.', "That man… I can't afford to cross him.",
  toks('那个|nàge|that ; 人|rén|man ; ， ; 我|wǒ|I ; 惹不起|rě bu qǐ|cannot afford to provoke ; 。'), at('21', '那个'), end_('21', 0.5), False),
 ('海报', 'GFC · 重量级冠军 · 至今没人真正赢过他 · 门票售完', 'GFC · zhòngliàngjí guànjūn · zhìjīn méi rén zhēnzhèng yíng guo tā · ménpiào shòu wán', '(poster) GFC heavyweight champion. To this day nobody has truly beaten him. SOLD OUT.',
  toks('GFC ; · ; 重量级|zhòngliàngjí|heavyweight ; 冠军|guànjūn|champion ; · ; 至今|zhìjīn|to this day ; 没人|méi rén|nobody ; 真正|zhēnzhèng|truly ; 赢过|yíng guo|has beaten ; 他|tā|him ; · ; 门票|ménpiào|tickets ; 售完|shòu wán|sold out'), PO0 + 0.3, PO0 + 2.25, False),
 (AN, '听懂了。这次是真的。', 'Tīng dǒng le. Zhè cì shì zhēn de.', 'I understood. For real this time.',
  toks('听懂|tīng dǒng|understand (by listening) ; 了|le|(done) ; 。 ; 这次|zhè cì|this time ; 是|shì|is ; 真的|zhēn de|real ; 。'), L['23'], end_('23', 0.6), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep04-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第4集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
