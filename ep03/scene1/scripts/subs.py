# Caption cues for ep03 scene 1 (Friday, script rows 1-18).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'星期五', '卖', '帽子', '秤', '拿', '不客气'}
AN, SI, REX, PANG, SHOU = '安守仁', '刘丝雨', 'Rex Calloway', '胖哥', '瘦哥'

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
def at(lid, w, d=-0.08, nth=0): return L[lid] + wt(lid, w, nth) + d

C = [
 (SI, '今天星期五。他要是来了，你就说两个字。', 'Jīntiān xīngqīwǔ. Tā yàoshi lái le, nǐ jiù shuō liǎng ge zì.', "It's Friday. If he shows up, you say two words.",
  toks('今天|jīntiān|today ; 星期五|xīngqīwǔ|Friday ; 。 ; 他|tā|he ; 要是|yàoshi|if ; 来|lái|come ; 了|le|(happens) ; ， ; 你|nǐ|you ; 就|jiù|then just ; 说|shuō|say ; 两个|liǎng ge|two ; 字|zì|characters, words ; 。'), L['02'], end_('02', 0.25), False),
 (AN, '不卖。四声。', 'Bú mài. Sì shēng.', 'Not for sale. Fourth tone.',
  toks('不|bú|not ; 卖|mài|sell ; 。 ; 四声|sì shēng|fourth tone ; 。'), L['03'], end_('03', 0.4), False),
 (SI, '对。别说“不买”。', 'Duì. Bié shuō "bù mǎi".', 'Right. Don\'t say "not buying".',
  toks('对|duì|right ; 。 ; 别|bié|don\'t ; 说|shuō|say ; “ ; 不|bù|not ; 买|mǎi|buy ; ” ; 。'), L['04'], at('04', '也', -0.2), False),
 (SI, '也别说“我爱你”。', 'Yě bié shuō "wǒ ài nǐ".', 'And don\'t say "I love you".',
  toks('也|yě|also ; 别|bié|don\'t ; 说|shuō|say ; “ ; 我|wǒ|I ; 爱|ài|love ; 你|nǐ|you ; ” ; 。'), at('04', '也', -0.1), end_('04', 0.6), False),
 (REX, '星期五了，小子。', 'Xīngqīwǔ le, xiǎozi.', '"Friday, kid."',
  toks('星期五|xīngqīwǔ|Friday ; 了|le|(it is now) ; ， ; 小子|xiǎozi|kid ; 。'), L['06'], at('06', "Here's", -0.2), True),
 (REX, '我来告诉你，我要为你做什么。', 'Wǒ lái gàosu nǐ, wǒ yào wèi nǐ zuò shénme.', '"Here\'s what I\'m gonna do for you."',
  toks('我|wǒ|I ; 来|lái|(let me) ; 告诉|gàosu|tell ; 你|nǐ|you ; ， ; 我|wǒ|I ; 要|yào|am going to ; 为|wèi|for ; 你|nǐ|you ; 做|zuò|do ; 什么|shénme|what ; 。'), at('06', "Here's", -0.1), at('06', 'Nine', -0.3), True),
 (REX, '九千九百九十九。', 'Jiǔ qiān jiǔ bǎi jiǔ shí jiǔ.', '"Nine thousand nine hundred ninety-nine."',
  toks('九千|jiǔ qiān|nine thousand ; 九百|jiǔ bǎi|nine hundred ; 九十九|jiǔ shí jiǔ|ninety-nine ; 。'), at('06', 'Nine', -0.1), at('06', 'I', -0.3, 1), True),
 (REX, '我涨价了。', 'Wǒ zhǎng jià le.', '"I went up."',
  toks('我|wǒ|I ; 涨价|zhǎng jià|raise the price ; 了|le|(did) ; 。'), at('06', 'I', -0.1, 1), end_('06', 0.5), True),
 (AN, '不卖。', 'Bú mài.', 'Not for sale.', toks('不|bú|not ; 卖|mài|sell ; 。'), L['07'], end_('07', 0.9), False),
 (AN, '还有，你的免费帽子还给你。', 'Hái yǒu, nǐ de miǎnfèi màozi huán gěi nǐ.', '"And here\'s your free hat back."',
  toks('还有|hái yǒu|and also ; ， ; 你的|nǐ de|your ; 免费|miǎnfèi|free (no charge) ; 帽子|màozi|hat ; 还给|huán gěi|give back to ; 你|nǐ|you ; 。'), L['08'], end_('08', 0.5), True),
 (REX, '……从来没人把帽子还回来。', '…Cónglái méi rén bǎ màozi huán huílai.', '"…Nobody gives the hat back."',
  toks('…… ; 从来|cónglái|ever (never, with a negative) ; 没人|méi rén|nobody ; 把|bǎ|(takes the object) ; 帽子|màozi|hat ; 还|huán|return ; 回来|huílai|back ; 。'), L['10'], end_('10', 0.45), True),
 (REX, '好吧。兄弟们，', 'Hǎo ba. Xiōngdìmen,', '"Okay. Boys?"',
  toks('好吧|hǎo ba|okay then ; 。 ; 兄弟们|xiōngdìmen|boys, brothers ; ，'), L['11'], at('11', 'Get', -0.2), True),
 (REX, '把那个灯给我拿来。', 'bǎ nàge dēng gěi wǒ ná lái.', '"Get me the lamp."',
  toks('把|bǎ|(takes the object) ; 那个|nàge|that ; 灯|dēng|lamp ; 给|gěi|for ; 我|wǒ|me ; 拿|ná|take, bring ; 来|lái|here ; 。'), at('11', 'Get', -0.1), at('11', 'And', -0.25), True),
 (REX, '再打断一样他用得着的东西。', 'Zài dǎduàn yí yàng tā yòng de zháo de dōngxi.', '"And break something he needs."',
  toks('再|zài|and then ; 打断|dǎduàn|break (snap) ; 一样|yí yàng|one (item) ; 他|tā|he ; 用得着|yòng de zháo|has a use for ; 的|de|(that) ; 东西|dōngxi|thing ; 。'), at('11', 'And', -0.1), end_('11', 0.7), True),
 (SI, '守仁？他们是谁？', 'Shǒurén? Tāmen shì shéi?', 'Shouren? Who are they?',
  toks('守仁|Shǒurén|Shouren ; ？ ; 他们|tāmen|they ; 是|shì|are ; 谁|shéi|who ; ？'), L['13'], at('13', '那个', -0.25), False),
 (SI, '……那个人为什么拿着秤？', '…Nàge rén wèishénme názhe chèng?', '…Why is that man holding a scale?',
  toks('…… ; 那个|nàge|that ; 人|rén|person ; 为什么|wèishénme|why ; 拿|ná|hold ; 着|zhe|(is doing) ; 秤|chèng|scale ; ？'), at('13', '那个', -0.1), end_('13', 0.6), False),
 (PANG, '老板要你的 weights。上秤。', 'Lǎobǎn yào nǐ de weights. Shàng chèng.', 'The boss wants your weights. Get on the scale.',
  toks('老板|lǎobǎn|the boss ; 要|yào|wants ; 你的|nǐ de|your ; \u2009weights\u2009 ; 。 ; 上|shàng|get on ; 秤|chèng|scale ; 。'), L['14'], end_('14', 0.7), False),
 (SHOU, '我帮你拿。', 'Wǒ bāng nǐ ná.', "I'll hold those for you.",
  toks('我|wǒ|I ; 帮|bāng|help ; 你|nǐ|you ; 拿|ná|hold ; 。'), L['16'], end_('16', 0.6), False),
 (AN, '……谢谢。', '…Xièxie.', '…Thanks.', toks('…… ; 谢谢|xièxie|thanks ; 。'), L['17'], end_('17', 0.5), False),
 (SHOU, '不客气。', 'Bú kèqi.', "You're welcome.", toks('不客气|bú kèqi|you\'re welcome ; 。'), L['18'], end_('18', 0.55), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep03-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第3集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
