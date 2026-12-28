# Caption cues for ep02 scene 1 v2 (The morning run, script lines 1-20).  (EN) line 3: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'外国人', '青', '熊猫', '胸毛', '变态', '装', '越快越好', '马上', '支付'}   # v3: + 胸毛, 变态
AN, SI, KID, MUM, AYI = '安守仁', '刘丝雨', '小孩', '妈妈', '包子阿姨'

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

C = [
 (AN, '他妈的。', 'Tā mā de.', 'Son of a bitch.', toks('他妈的|tā mā de|damn it (rude) ; 。'), L['02a'], end_('02a', 0.5), True),
 (AN, '不。先跑步。', 'Bù. Xiān pǎobù.', 'Nope. Run first.', toks('不|bù|no ; 。 ; 先|xiān|first ; 跑步|pǎobù|go for a run ; 。'), L['03'], end_('03', 0.6), True),
 (AYI, '帅哥！包子！刚出锅的包子！', 'Shuàigē! Bāozi! Gāng chū guō de bāozi!', 'Handsome! Buns! Fresh out of the steamer!',
  toks('帅哥|shuàigē|handsome ; ！ ; 包子|bāozi|steamed buns ; ！ ; 刚|gāng|just ; 出锅|chū guō|out of the pot ; 的|de|(that) ; 包子|bāozi|buns ; ！'), L['05'], end_('05'), False),
 (AYI, '哎哟，这眼睛！被老婆打的吧？', 'Āiyō, zhè yǎnjing! Bèi lǎopo dǎ de ba?', 'Ooh, that eye! Wife hit you, huh?',
  toks('哎哟|āiyō|ooh, oh my ; ， ; 这|zhè|this ; 眼睛|yǎnjing|eye ; ！ ; 被|bèi|by (passive) ; 老婆|lǎopo|wife ; 打|dǎ|hit ; 的|de|(it was) ; 吧|ba|(I bet) ; ？'), L['05a'], end_('05a'), False),
 (KID, '妈妈，快看！外国人！', 'Māma, kuài kàn! Wàiguó rén!', 'Mum, look! A foreigner!',
  toks('妈妈|māma|mum ; ， ; 快|kuài|quick ; 看|kàn|look ; ！ ; 外国人|wàiguó rén|foreigner ; ！'), L['06'], end_('06'), False),
 (AN, '你好！对，我是外国人！', 'Nǐ hǎo! Duì, wǒ shì wàiguó rén!', "Hi! Yep, I'm a foreigner!",
  toks('你好|nǐ hǎo|hello ; ！ ; 对|duì|right ; ， ; 我|wǒ|I ; 是|shì|am ; 外国人|wàiguó rén|foreigner ; ！'), L['07'], end_('07'), False),
 (KID, '哇！他会说中文！', 'Wā! Tā huì shuō Zhōngwén!', 'Whoa! He speaks Chinese!',
  toks('哇|wā|whoa ; ！ ; 他|tā|he ; 会|huì|can ; 说|shuō|speak ; 中文|Zhōngwén|Chinese ; ！'), L['08'], end_('08'), False),
 (KID, '叔叔，你的眼睛怎么了？', 'Shūshu, nǐ de yǎnjing zěnme le?', 'Mister, what happened to your eye?',
  toks('叔叔|shūshu|uncle, mister ; ， ; 你的|nǐ de|your ; 眼睛|yǎnjing|eye ; 怎么了|zěnme le|what happened ; ？'), L['09'], end_('09'), False),
 (AN, 'Ummm……我的眼睛……很……黑色。', 'Ummm… wǒ de yǎnjing… hěn… hēisè.', 'Ummm… my eye is… very… the colour black.',
  toks('Ummm ; …… ; 我的|wǒ de|my ; 眼睛|yǎnjing|eye ; …… ; 很|hěn|very ; …… ; 黑色|hēisè|the colour black ; 。'), L['10'], end_('10'), False),
 (KID, '不对！是"青了"！熊猫眼！', 'Bú duì! Shì "qīng le"! Xióngmāo yǎn!', 'Wrong! It\'s "qīng le"! Panda eye!',
  toks('不对|bú duì|wrong ; ！ ; 是|shì|it is ; " ; 青|qīng|bruised (black and blue) ; 了|le|(has become) ; " ; ！ ; 熊猫|xióngmāo|panda ; 眼|yǎn|eye ; ！'), L['11'], end_('11', 0.3), False),
 (AN, '对！胸毛！我有很大的胸毛！', 'Duì! Xiōngmáo! Wǒ yǒu hěn dà de xiōngmáo!', 'Right! Chest hair! I have really big CHEST HAIR!',
  toks('对|duì|right ; ！ ; 胸毛|xiōngmáo|chest hair ; ！ ; 我|wǒ|I ; 有|yǒu|have ; 很|hěn|very ; 大|dà|big ; 的|de|(of) ; 胸毛|xiōngmáo|chest hair ; ！'), L['11a'], end_('11a'), False),
 (MUM, '走了走了！别跟变态说话！', 'Zǒu le zǒu le! Bié gēn biàntài shuōhuà!', "Come on! Don't talk to perverts!",
  toks('走了|zǒu le|let\'s go ; 走了|zǒu le|let\'s go ; ！ ; 别|bié|don\'t ; 跟|gēn|with ; 变态|biàntài|pervert ; 说话|shuōhuà|talk ; ！'), L['12'], end_('12', 0.5), False),
 (KID, '胸毛叔叔再见！', 'Xiōngmáo shūshu zàijiàn!', 'Bye, Uncle Chest Hair!',
  toks('胸毛|xiōngmáo|chest hair ; 叔叔|shūshu|uncle, mister ; 再见|zàijiàn|goodbye ; ！'), KIDBYE0, KIDBYE1, False),   # caption only, no voice (script v3)
 (SI, '守仁！你在哪儿？！雷总打电话来了！', 'Shǒurén! Nǐ zài nǎr?! Léi zǒng dǎ diànhuà lái le!', 'Shouren! Where are you?! Boss Lei just called!',
  toks('守仁|Shǒurén|Shouren ; ！ ; 你|nǐ|you ; 在|zài|at ; 哪儿|nǎr|where ; ？！ ; 雷总|Léi zǒng|Boss Lei ; 打电话|dǎ diànhuà|phoned ; 来了|lái le|(came in) ; ！'), L['14'], end_('14', 0.15), False),
 (SI, '他要我们今天就装好。十家店！', 'Tā yào wǒmen jīntiān jiù zhuāng hǎo. Shí jiā diàn!', 'He wants it installed today. All ten gyms!',
  toks('他|tā|he ; 要|yào|wants ; 我们|wǒmen|us ; 今天|jīntiān|today ; 就|jiù|already ; 装|zhuāng|install ; 好|hǎo|(finished) ; 。 ; 十家店|shí jiā diàn|ten gyms ; ！'), L['15'], end_('15'), False),
 (AN, '今天？！十家？！他马得！', 'Jīntiān?! Shí jiā?! Tā mǎ dé!', 'Today?! Ten?! Damn it!',
  toks('今天|jīntiān|today ; ？！ ; 十家|shí jiā|ten (gyms) ; ？！ ; 他马得|tā mǎ dé|he means 他妈的 tā mā de (two tones wrong) ; ！'), L['16'], end_('16'), False),
 (SI, '"他妈的"，三个字，你错了两个声调。', '"Tā mā de", sān ge zì, nǐ cuò le liǎng ge shēngdiào.', '"Damn it" is three syllables and you got two of the tones wrong.',
  toks('" ; 他妈的|tā mā de|damn it (rude) ; " ; ， ; 三|sān|three ; 个|ge|(measure word) ; 字|zì|characters ; ， ; 你|nǐ|you ; 错了|cuò le|got wrong ; 两|liǎng|two ; 个|ge|(measure word) ; 声调|shēngdiào|tones ; 。'), L['16a'], end_('16a', 0.4), False),
 (SI, '他说：越快越好。', 'Tā shuō: yuè kuài yuè hǎo.', 'He said: the sooner the better.',
  toks('他|tā|he ; 说|shuō|said ; ： ; 越快越好|yuè kuài yuè hǎo|the sooner the better ; 。'), L['17'], end_('17', 0.8), False),
 (AN, '好！我马上到！', 'Hǎo! Wǒ mǎshàng dào!', "Okay! I'll be right there!",
  toks('好|hǎo|okay ; ！ ; 我|wǒ|I ; 马上|mǎshàng|right away ; 到|dào|arrive ; ！'), L['18'], end_('18'), False),
 (SI, '你上次说"马上"，就睡着了。', 'Nǐ shàng cì shuō "mǎshàng", jiù shuìzháo le.', 'Last time you said "right away", you fell asleep.',
  toks('你|nǐ|you ; 上次|shàng cì|last time ; 说|shuō|said ; " ; 马上|mǎshàng|right away ; " ; ， ; 就|jiù|then ; 睡着了|shuìzháo le|fell asleep ; 。'), L['19'], end_('19', 0.6), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep02-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第2集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
