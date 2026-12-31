# Caption cues for ep07 scene 2 (提款, script rows 1-18).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'提款', '踢馆', '银行', '取号', '白干', '胳膊', '负责', '表情', '打断'}
AN, SI, BAI, QT = '安守仁', '刘丝雨', '白师父', '前台'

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

RX = 'Rex（短信）'
X4, X5, X5B, X6, X7, X13, X17 = at('04', 4), at('05', 1), at('05', 6), at('06', 1), at('07', 2), at('13', 13), at('17', 1)
C = [
 (SI, '今天不站着，明天没饭吃。', 'Jīntiān bú zhànzhe, míngtiān méi fàn chī.', "If you're not standing tonight, we're not eating tomorrow.",
  toks('今天|jīntiān|today ; 不|bù|not ; 站着|zhànzhe|standing ; ， ; 明天|míngtiān|tomorrow ; 没|méi|not have ; 饭|fàn|food, a meal ; 吃|chī|to eat ; 。'), L['01'], end_('01', 0.3)),
 (QT, '游泳健身，了解一下？', 'Yóuyǒng jiànshēn, liǎojiě yíxià?', 'Swimming, fitness, interested in a membership?',
  toks('游泳|yóuyǒng|to swim ; 健身|jiànshēn|to work out ; ， ; 了解|liǎojiě|to find out about ; 一下|yíxià|a little ; ？'), L['03'], end_('03', 0.3)),
 (AN, '你好！我叫安守仁！', 'Nǐ hǎo! Wǒ jiào Ān Shǒurén!', 'Hello! I am An Shouren!',
  toks('你好|nǐ hǎo|hello ; ！ ; 我|wǒ|I ; 叫|jiào|to be called ; 安守仁|Ān Shǒurén|Logan\'s Chinese name ; ！'), L['04'], X4),
 (AN, '我来提款！', 'Wǒ lái tíkuǎn!', 'I am here to make a WITHDRAWAL!',
  toks('我|wǒ|I ; 来|lái|to come (to do) ; 提款|tíkuǎn|to withdraw cash ; ！'), X4, end_('04', 0.8)),
 (QT, '提款？', 'Tíkuǎn?', 'A withdrawal?', toks('提款|tíkuǎn|to withdraw cash ; ？'), L['05'], X5),
 (QT, '先生，我们是拳馆，', 'Xiānsheng, wǒmen shì quánguǎn,', 'Sir, this is a boxing gym.',
  toks('先生|xiānsheng|sir ; ， ; 我们|wǒmen|we ; 是|shì|are ; 拳馆|quánguǎn|a boxing gym ; ，'), X5, X5B),
 (QT, '不是银行。', 'bú shì yínháng.', 'Not a bank.', toks('不是|bú shì|is not ; 银行|yínháng|bank ; 。'), X5B, end_('05', 0.35)),
 (SI, '踢馆。', 'Tīguǎn.', 'Tīguǎn: to challenge a gym.', toks('踢馆|tīguǎn|to challenge a gym ; 。'), L['06'], X6),
 (SI, '他是来挨打的，不是来拿钱的。', 'Tā shì lái ái dǎ de, bú shì lái ná qián de.', "He's here to get beaten up, not to get paid.",
  toks('他|tā|he ; 是|shì|is ; 来|lái|to come (to do) ; 挨打|ái dǎ|to take a beating ; 的|de|(emphasis) ; ， ; 不是|bú shì|is not ; 来|lái|to come (to do) ; 拿|ná|to take ; 钱|qián|money ; 的|de|(emphasis) ; 。'), X6, end_('06', 0.35)),
 (QT, '哦，踢馆！', 'Ò, tīguǎn!', 'Oh, a CHALLENGE!', toks('哦|ò|oh ; ， ; 踢馆|tīguǎn|to challenge a gym ; ！'), L['07'], X7),
 (QT, '踢馆请取号。', 'Tīguǎn qǐng qǔ hào.', 'For challenges, please take a number.',
  toks('踢馆|tīguǎn|to challenge a gym ; 请|qǐng|please ; 取号|qǔ hào|to take a number ; 。'), X7, end_('07', 1.4)),
 (QT, '师父姓名？', 'Shīfu xìngmíng?', 'Name of your master?', toks('师父|shīfu|master, teacher ; 姓名|xìngmíng|full name ; ？'), L['08'], end_('08', 0.3)),
 (BAI, '白、师、父。', 'Bái, shī, fu.', 'Bai. Shi. Fu.', toks('白|bái|Bai (a surname) ; 、 ; 师|shī|master ; 、 ; 父|fu|father ; 。'), L['09'], end_('09', 0.5)),
 (QT, '哪个白？', 'Nǎge bái?', 'Which Bai?', toks('哪个|nǎge|which ; 白|bái|Bai; white ; ？'), L['10'], end_('10', 0.35)),
 (BAI, '……白干了四十年的白。', '…Bái gàn le sìshí nián de bái.', '…Bai as in "forty years for nothing".',
  toks('…… ; 白干|bái gàn|to work for nothing ; 了|le|(done) ; 四十年|sìshí nián|forty years ; 的|de|(as in) ; 白|bái|"for nothing"; white; Bai ; 。'), L['11'], end_('11', 0.5)),
 (QT, '您是我太奶奶的偶像！', 'Nín shì wǒ tàinǎinai de ǒuxiàng!', "You're my GREAT-GRANDMOTHER'S idol!",
  toks('您|nín|you (polite) ; 是|shì|are ; 我|wǒ|my ; 太奶奶|tàinǎinai|great-grandmother ; 的|de|(possessive) ; 偶像|ǒuxiàng|idol ; ！'), L['12'], end_('12', 0.5)),
 (QT, '断胳膊断腿，本馆不负责，不退款，不删视频。', 'Duàn gēbo duàn tuǐ, běn guǎn bú fùzé, bú tuìkuǎn, bù shān shìpín.', 'Broken arms, broken legs: not our problem, no refunds, and the video stays up.',
  toks('断|duàn|to break ; 胳膊|gēbo|arm ; 断|duàn|to break ; 腿|tuǐ|leg ; ， ; 本馆|běn guǎn|this gym ; 不|bù|not ; 负责|fùzé|to be responsible ; ， ; 不|bù|not ; 退款|tuìkuǎn|to refund ; ， ; 不|bù|not ; 删|shān|to delete ; 视频|shìpín|video ; 。'), L['13'], X13),
 (QT, '听懂了吗？', 'Tīng dǒng le ma?', 'Understood?', toks('听懂|tīng dǒng|to hear and understand ; 了|le|(done) ; 吗|ma|(question) ; ？'), X13, end_('13', 0.2)),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!', toks('听懂|tīng dǒng|to hear and understand ; 了|le|(done) ; ！'), L['14'], end_('14', 0.3)),
 (AN, '他们什么时候训练？', 'Tāmen shénme shíhou xùnliàn?', 'When do they train?',
  toks('他们|tāmen|they ; 什么时候|shénme shíhou|when ; 训练|xùnliàn|to train ; ？'), L['15'], end_('15', 0.5)),
 (SI, '他们在练。', 'Tāmen zài liàn.', 'They ARE training.', toks('他们|tāmen|they ; 在|zài|(right now) ; 练|liàn|to train, to practise ; 。'), L['16'], at('16', 3)),
 (SI, '练表情。', 'Liàn biǎoqíng.', "They're training their faces.", toks('练|liàn|to train, to practise ; 表情|biǎoqíng|facial expression ; 。'), at('16', 3), end_('16', 0.8)),
 (AN, '不好意思，打断一下！', 'Bù hǎoyìsi, dǎduàn yíxià!', 'Sorry to interrupt!',
  toks('不好意思|bù hǎoyìsi|excuse me, sorry ; ， ; 打断|dǎduàn|to interrupt ; 一下|yíxià|a little, for a moment ; ！'), L['17'], end_('17', 0.6)),
 (RX, '下周不是切磋。打断点什么。直播。', 'Xià zhōu bú shì qiēcuō. Dǎduàn diǎn shénme. Zhíbō.', "Next week isn't sparring. BREAK something. Live.",
  toks("下周|xià zhōu|next week ; 不是|bú shì|is not ; 切磋|qiēcuō|a friendly sparring match ; 。 ; 打断|dǎduàn|to BREAK (also: to interrupt) ; 点什么|diǎn shénme|something ; 。 ; 直播|zhíbō|to stream live ; 。"), MSG18 + 0.05, T_END - 0.05),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
