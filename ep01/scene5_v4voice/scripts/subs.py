# Caption cues for ep01 scene 5 (beats 59-89, THE FIGHT) (same JSON shape as scene 3).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'认输', '客户', '投资', '合伙人', '抱腿', '冰', '说人话', '打败'}
AN, SI, LEI, BIAO, CO = '安守仁', '刘丝雨', '雷总', '阿彪', '教练'

def toks(spec):
    """'词|pinyin|gloss ; ，' -> token list (punctuation tokens have no pinyin)"""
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
def at(lid, word, nth=0): return L[lid] + wt(lid, word, nth)

C = [
 (LEI, '开始！', 'Kāishǐ!', 'Begin!', toks('开始|kāishǐ|begin ; ！'), L['060'], end_('060', 0.4), False),
 (AN, '踢小腿。现代打法。我讨厌现代打法。', 'Tī xiǎotuǐ. Xiàndài dǎfǎ. Wǒ tǎoyàn xiàndài dǎfǎ.', '(thinking) "Calf kicks. Goddamn calf kicks. I hate the modern game."',
  toks('踢|tī|kick ; 小腿|xiǎotuǐ|calf ; 。 ; 现代|xiàndài|modern ; 打法|dǎfǎ|way of fighting ; 。 ; 我|wǒ|I ; 讨厌|tǎoyàn|hate ; 现代|xiàndài|modern ; 打法|dǎfǎ|game ; 。'),
  L['063'], end_('063'), True),
 (SI, '灯，看阿彪！安守仁！他要出右拳！', 'Dēng, kàn Ā Biāo! Ān Shǒurén! Tā yào chū yòuquán!', 'Lantern, watch Biao! Logan! He\'s throwing the right!',
  toks('灯|dēng|Lantern (lamp) ; ， ; 看|kàn|watch ; 阿彪|Ā Biāo|Biao ; ！ ; 安守仁|Ān Shǒurén|Logan ; ！ ; 他|tā|he ; 要|yào|is about to ; 出|chū|throw ; 右拳|yòuquán|right punch ; ！'),
  L['064'], end_('064'), False),
 (AN, '好！', 'Hǎo!', 'Got it!', toks('好|hǎo|OK ; ！'), L['065'], end_('065'), False),
 (LEI, '好！肩滚！这个老外懂行！', 'Hǎo! Jiān gǔn! Zhège lǎowài dǒngháng!', 'YES! Shoulder roll! This foreigner knows his stuff!',
  toks('好|hǎo|good ; ！ ; 肩滚|jiān gǔn|shoulder roll ; ！ ; 这个|zhège|this ; 老外|lǎowài|foreigner ; 懂行|dǒngháng|knows the trade ; ！'), L['067'], end_('067'), False),
 (SI, '费城在哪儿？', 'Fèichéng zài nǎr?', 'Where\'s Philadelphia?', toks('费城|Fèichéng|Philadelphia ; 在|zài|is at ; 哪儿|nǎr|where ; ？'), L['070'], end_('070', 0.15), False),
 (AN, '不重要——', 'Bú zhòngyào——', 'Doesn\'t mat—', toks('不|bú|not ; 重要|zhòngyào|important ; ——'), L['071'], JB + 0.5, False),
 (SI, '灯说：抱腿！抱腿！', 'Dēng shuō: bào tuǐ! Bào tuǐ!', 'Lantern says: grab the legs! Double leg!',
  toks('灯|dēng|Lantern ; 说|shuō|says ; ： ; 抱腿|bào tuǐ|grab the legs (double leg) ; ！ ; 抱腿|bào tuǐ|double leg ; ！'), L['072'], end_('072'), False),
 (AN, '抱……退？', 'Bào… tuì?', 'Hug… and back up?', toks('抱|bào|hug ; …… ; 退|tuì|retreat ✗ ; ？'), L['073'], end_('073'), False),
 (LEI, '……他们在跳舞吗？', '…Tāmen zài tiàowǔ ma?', '…Are they DANCING?', toks('…… ; 他们|tāmen|they ; 在|zài|(are -ing) ; 跳舞|tiàowǔ|dance ; 吗|ma|? ; ？'), L['074'], end_('074'), False),
 (SI, '双腿抱摔！你这个蠢货！', 'Shuāngtuǐ bàoshuāi! Nǐ zhège chǔnhuò!', 'DOUBLE LEG, YOU DUMBASS!', toks('双腿|shuāngtuǐ|both legs ; 抱摔|bàoshuāi|takedown ; ！ ; 你|nǐ|you ; 这个|zhège|this ; 蠢货|chǔnhuò|dumbass ; ！'), L['075'], end_('075'), True),
 (AN, '你会说英语？！', 'Nǐ huì shuō Yīngyǔ?!', '"You speak ENGLISH?!"', toks('你|nǐ|you ; 会|huì|can ; 说|shuō|speak ; 英语|Yīngyǔ|English ; ？！'), L['076'], end_('076'), True),
 (SI, '我是做营销的。', 'Wǒ shì zuò yíngxiāo de.', 'I\'m in marketing.', toks('我|wǒ|I ; 是|shì|am ; 做营销的|zuò yíngxiāo de|in marketing ; 。'),
  L['077'], at('077', '我', 1) - 0.05, False),
 (SI, '我什么都会一点。', 'Wǒ shénme dōu huì yìdiǎn.', 'I know a little of everything.', toks('我|wǒ|I ; 什么都|shénme dōu|everything ; 会|huì|can ; 一点|yìdiǎn|a little ; 。'),
  at('077', '我', 1), end_('077'), False),
 (AN, '这招叫"爱荷华大丰收"！', 'Zhè zhāo jiào "Àihéhuá dà fēngshōu"!', '"This one\'s called the IOWA HARVEST!"',
  toks('这招|zhè zhāo|this move ; 叫|jiào|is called ; " ; 爱荷华|Àihéhuá|Iowa ; 大丰收|dà fēngshōu|big harvest ; "！'), L['079'], end_('079'), True),
 (LEI, '阿彪！他妈的起来！膝盖！', 'Ā Biāo! Tā mā de qǐlái! Xīgài!', 'Biao! Get the hell UP! KNEE!', toks('阿彪|Ā Biāo|Biao ; ！ ; 他妈的|tā mā de|damn it (rude) ; 起来|qǐlái|get up ; ！ ; 膝盖|xīgài|knee ; ！'), L['080'], end_('080'), False),
 (LEI, '飞身三角！连AI都猜不到他！', 'Fēishēn sānjiǎo! Lián AI dōu cāi bú dào tā!', 'Flying triangle! Even the AI can\'t read him!',
  toks('飞身|fēishēn|flying ; 三角|sānjiǎo|triangle ; ！ ; 连|lián|even ; AI ; 都|dōu|(even) ; 猜不到|cāi bú dào|can\'t guess ; 他|tā|him ; ！'), L['082'], end_('082'), False),
 (BIAO, '我认输！我认输！', 'Wǒ rènshū! Wǒ rènshū!', 'I give up! I GIVE UP!', toks('我|wǒ|I ; 认输|rènshū|give up (tap) ; ！ ; 我|wǒ|I ; 认输|rènshū|give up ; ！'), L['084'], end_('084'), False),
 (AN, '认识？你认识我？你好，我叫安守仁！', 'Rènshi? Nǐ rènshi wǒ? Nǐ hǎo, wǒ jiào Ān Shǒurén!', 'Know me? You KNOW me? Hi, I\'m Logan!',
  toks('认识|rènshi|know (someone) ✗ ; ？ ; 你|nǐ|you ; 认识|rènshi|know ; 我|wǒ|me ; ？ ; 你好|nǐ hǎo|hello ; ， ; 我|wǒ|I ; 叫|jiào|am called ; 安守仁|Ān Shǒurén|Logan ; ！'),
  L['085'], end_('085'), False),
 (BIAO, '不是认识！是认输！认——输——！', 'Bú shì rènshi! Shì rènshū! Rèn—— shū——!', 'Not KNOW! GIVE UP! GIVE—— UP——!',
  toks('不是|bú shì|not ; 认识|rènshi|know ; ！ ; 是|shì|it\'s ; 认输|rènshū|give up ✓ ; ！ ; 认——|rèn|give— ; 输——|shū|—up ; ！'), L['086'], end_('086'), False),
 (SI, '放开他！他认输了！', 'Fàngkāi tā! Tā rènshū le!', 'Let him go! He TAPPED!', toks('放开|fàngkāi|let go ; 他|tā|him ; ！ ; 他|tā|he ; 认输了|rènshū le|gave up ; ！'), L['087'], end_('087'), False),
 (AN, '哦！抱歉！在我们老家，拍一拍就行了！', 'Ò! Bàoqiàn! Zài wǒmen lǎojiā, pāi yì pāi jiù xíng le!', '"Oh! Sorry! Back home we just TAP!"',
  toks('哦|ò|oh ; ！ ; 抱歉|bàoqiàn|sorry ; ！ ; 在|zài|in ; 我们|wǒmen|our ; 老家|lǎojiā|hometown ; ， ; 拍一拍|pāi yì pāi|tap ; 就行了|jiù xíng le|is enough ; ！'),
  L['089'], end_('089', 0.6), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
