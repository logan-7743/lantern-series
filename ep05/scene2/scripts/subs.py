# Caption cues for ep05 scene 2 (微辣, script rows 1-21).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'啥子', '傻子', '微辣', '特辣', '不准', '哭', '正好', '巴适'}
AN, SI, JI = '安守仁', '刘丝雨', '蒋老板'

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
 (JI, '耳光哥！来了！吃啥子？', 'Ěrguāng gē! Lái le! Chī sházi?', "Slap Bro! You made it! What'll you eat?",
  toks('耳光|ěrguāng|a slap ; 哥|gē|bro ; ！ ; 来了|lái le|you came ; ！ ; 吃|chī|eat ; 啥子|sházi|what (Sichuan) = 什么 ; ？'), L['02'], end_('02', 0.4), False),
 (AN, '傻子？他叫我傻子？', 'Shǎzi? Tā jiào wǒ shǎzi?', 'Idiot? Did he just call me an idiot?',
  toks('傻子|shǎzi|idiot ; ？ ; 他|tā|he ; 叫|jiào|called ; 我|wǒ|me ; 傻子|shǎzi|idiot ; ？'), L['03'], end_('03', 0.4), False),
 (SI, '是“啥子”。四川话的“什么”。', 'Shì "sházi". Sìchuān huà de "shénme".', 'It\'s "sházi". Sichuanese for "what".',
  toks('是|shì|it is ; “ ; 啥子|sházi|what (Sichuan) = 什么 ; ” ; 。 ; 四川话|Sìchuān huà|Sichuan dialect ; 的|de|\'s ; “ ; 什么|shénme|what ; ” ; 。'), L['04'], at('04', 7, -0.16), False),
 (SI, '不过他也没说错。', 'Búguò tā yě méi shuō cuò.', "He's not wrong, though.",
  toks('不过|búguò|but, though ; 他|tā|he ; 也|yě|also ; 没|méi|did not ; 说错|shuō cuò|say it wrong ; 。'), at('04', 7, -0.1), end_('04', 0.45), False),
 (AN, '我要不辣的。', 'Wǒ yào bú là de.', 'I want the not-spicy one.',
  toks('我|wǒ|I ; 要|yào|want ; 不|bú|not ; 辣|là|spicy ; 的|de|(one) ; 。'), L['05'], end_('05', 0.3), False),
 (JI, '没得不辣。最少，微辣。', 'Méi dé bú là. Zuìshǎo, wēi là.', 'No such thing as not spicy. The least is "mild".',
  toks('没得|méi dé|there is no (Sichuan) = 没有 ; 不|bú|not ; 辣|là|spicy ; 。 ; 最少|zuìshǎo|at the least ; ， ; 微辣|wēi là|"mild" ; 。'), L['06'], end_('06', 0.45), False),
 (AN, '“微”是“一点点”。好！微辣！', '"Wēi" shì "yìdiǎndiǎn". Hǎo! Wēi là!', '"Wēi" means "a tiny bit". Okay! Mild!',
  toks('“ ; 微|wēi|tiny, micro ; ” ; 是|shì|is ; “ ; 一点点|yìdiǎndiǎn|a tiny bit ; ” ; 。 ; 好|hǎo|okay ; ！ ; 微辣|wēi là|"mild" ; ！'), L['07'], end_('07', 0.4), False),
 (SI, '合同上写的是特辣。', 'Hétong shang xiě de shì tè là.', 'The contract says extra hot.',
  toks('合同|hétong|contract ; 上|shang|on ; 写的|xiě de|what is written ; 是|shì|is ; 特辣|tè là|extra hot ; 。'), L['09'], end_('09', 0.5), False),
 (AN, '医生说……不能吃辣！', 'Yīshēng shuō… bù néng chī là!', 'The doctor said… no spicy food!',
  toks('医生|yīshēng|doctor ; 说|shuō|said ; …… ; 不能|bù néng|cannot ; 吃|chī|eat ; 辣|là|spicy ; ！'), L['10'], end_('10', 0.35), False),
 (SI, '她说一个星期。今天正好一个星期。', 'Tā shuō yí ge xīngqī. Jīntiān zhènghǎo yí ge xīngqī.', 'She said one week. Today is exactly one week.',
  toks('她|tā|she ; 说|shuō|said ; 一个|yí ge|one ; 星期|xīngqī|week ; 。 ; 今天|jīntiān|today ; 正好|zhènghǎo|exactly, just right ; 一个|yí ge|one ; 星期|xīngqī|week ; 。'),
  L['11'], end_('11', 0.45), False),
 (JI, '汤要喝完，不准喝水，不准哭。', 'Tāng yào hē wán, bù zhǔn hē shuǐ, bù zhǔn kū.', 'Finish the soup, no water, no crying.',
  toks('汤|tāng|soup ; 要|yào|must ; 喝完|hē wán|drink up ; ， ; 不准|bù zhǔn|not allowed ; 喝水|hē shuǐ|drink water ; ， ; 不准|bù zhǔn|not allowed ; 哭|kū|cry ; 。'),
  L['12'], at('12', 8, -0.14), False),
 (JI, '听懂没得？', 'Tīng dǒng méi dé?', 'Got it?', toks('听懂|tīng dǒng|understand (by ear) ; 没得|méi dé|or not (Sichuan) = 没有 ; ？'), at('12', 8, -0.08), end_('12', 0.3), False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!', toks('听懂|tīng dǒng|understand (by ear) ; 了|le|(done) ; ！'), L['13'], end_('13', 0.6), False),
 (AN, '灯，这个我真的不想知道。', 'Dēng, zhège wǒ zhēn de bù xiǎng zhīdào.', '"Lantern. I did NOT need to know that."',
  toks('灯|Dēng|Lantern (the lamp) ; ， ; 这个|zhège|this ; 我|wǒ|I ; 真的|zhēn de|really ; 不想|bù xiǎng|do not want to ; 知道|zhīdào|know ; 。'), L['15'], end_('15', 0.5), True),
 (AN, '水！水！', 'Shuǐ! Shuǐ!', 'Water! WATER!', toks('水|shuǐ|water ; ！ ; 水|shuǐ|water ; ！'), L['17'], end_('17', 0.6), False),
 (JI, '那是油碟！蘸的，不是喝的！', 'Nà shì yóudié! Zhàn de, bú shì hē de!', "That's the dipping oil! You dip in it, you don't DRINK it!",
  toks('那|nà|that ; 是|shì|is ; 油碟|yóudié|dipping oil (bowl) ; ！ ; 蘸|zhàn|to dip ; 的|de|(for) ; ， ; 不是|bú shì|not ; 喝|hē|to drink ; 的|de|(for) ; ！'),
  L['18'], end_('18', 0.45), False),
 (JI, '你哭了。两千块没得了。', 'Nǐ kū le. Liǎng qiān kuài méi dé le.', 'You cried. There goes your two thousand.',
  toks('你|nǐ|you ; 哭|kū|cry ; 了|le|(did) ; 。 ; 两千|liǎng qiān|2,000 ; 块|kuài|yuan ; 没得|méi dé|gone (Sichuan) = 没有 ; 了|le|(now) ; 。'), L['19'], at('19', 5, -0.16), False),
 (JI, '巴适！', 'Bāshì!', 'Lovely!', toks('巴适|bāshì|lovely, just right (Sichuan) ; ！'), at('19', 5, -0.1), end_('19', 0.7), False),
 (SI, '别擦。眼泪就是播放量。', 'Bié cā. Yǎnlèi jiù shì bōfàngliàng.', "Don't wipe them. Tears are views.",
  toks('别|bié|do not ; 擦|cā|wipe ; 。 ; 眼泪|yǎnlèi|tears ; 就是|jiù shì|simply are ; 播放量|bōfàngliàng|view count ; 。'), L['20'], end_('20', 0.5), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep05-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第5集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
