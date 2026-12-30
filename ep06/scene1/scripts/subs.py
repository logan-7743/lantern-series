# Caption cues for ep06 scene 1 (猴子, script rows 1-17).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'猴子', '孩子', '眼睛', '眼镜', '一根', '后悔', '胆子', '摘'}
AN, SI, PO, LU, SH, PA = '安守仁', '刘丝雨', '婆婆', '陆野', '瘦哥', '胖哥'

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
 (SI, '家人们，今天耳光哥喂猴子。', 'Jiārenmen, jīntiān Ěrguāng gē wèi hóuzi.', 'Fam, today Slap Bro feeds the monkeys.',
  toks('家人们|jiārenmen|fam, everyone ; ， ; 今天|jīntiān|today ; 耳光哥|Ěrguāng gē|Slap Bro ; 喂|wèi|to feed ; 猴子|hóuzi|monkey ; 。'), L['02'], end_('02', 0.3), False),
 (AN, '我不喂。牌子上写了：不准喂。', 'Wǒ bú wèi. Páizi shang xiě le: bù zhǔn wèi.', "I'm not feeding anything. The sign says: no feeding.",
  toks('我|wǒ|I ; 不|bú|not ; 喂|wèi|to feed ; 。 ; 牌子|páizi|sign ; 上|shang|on ; 写了|xiě le|is written ; ： ; 不准|bù zhǔn|not allowed ; 喂|wèi|to feed ; 。'), L['03'], end_('03', 0.6), False),
 (SI, '门票，大巴，缆车。六百九。', 'Ménpiào, dàbā, lǎnchē. Liù bǎi jiǔ.', 'Entry, bus, cable car. Six ninety.',
  toks('门票|ménpiào|entry ticket ; ， ; 大巴|dàbā|coach, bus ; ， ; 缆车|lǎnchē|cable car ; 。 ; 六百九|liù bǎi jiǔ|690 ; 。'), L['04'], end_('04', 0.5), False),
 (PO, '打猴棍！十块一根！不买要后悔！', 'Dǎ hóu gùn! Shí kuài yì gēn! Bù mǎi yào hòuhuǐ!', "Monkey sticks! Ten kuai each! Don't buy one, you'll be sorry!",
  toks('打|dǎ|to hit ; 猴|hóu|monkey ; 棍|gùn|stick ; ！ ; 十块|shí kuài|ten kuai ; 一根|yì gēn|one (long thin thing) ; ！ ; 不|bù|not ; 买|mǎi|buy ; 要|yào|will ; 后悔|hòuhuǐ|to regret ; ！'), L['05'], end_('05', 0.8), False),
 (AN, '阿姨，这个棍子……是打孩子的吗？', 'Āyí, zhège gùnzi… shì dǎ háizi de ma?', 'Auntie, this stick… is it for hitting CHILDREN?',
  toks('阿姨|āyí|auntie ; ， ; 这个|zhège|this ; 棍子|gùnzi|stick ; …… ; 是|shì|is it ; 打|dǎ|to hit ; 孩子|háizi|child (he means 猴子 hóuzi) ; 的|de|(for) ; 吗|ma|? ; ？'), L['06'], end_('06', 0.3), False),
 (PO, '打猴子的！打孩子，用拖鞋。', 'Dǎ hóuzi de! Dǎ háizi, yòng tuōxié.', "It's for hitting MONKEYS! For children, you use a slipper.",
  toks('打|dǎ|to hit ; 猴子|hóuzi|monkey ; 的|de|(for) ; ！ ; 打|dǎ|to hit ; 孩子|háizi|child ; ， ; 用|yòng|use ; 拖鞋|tuōxié|slipper ; 。'), L['07'], end_('07', 0.4), False),
 (SI, '棍不买。玉米，一根。', 'Gùn bù mǎi. Yùmǐ, yì gēn.', 'No stick. One corn cob.',
  toks('棍|gùn|stick ; 不|bù|not ; 买|mǎi|buy ; 。 ; 玉米|yùmǐ|corn ; ， ; 一根|yì gēn|one (long thin thing) ; 。'), L['08'], end_('08', 0.4), False),
 (SI, '标题有了。《玉米地来的老外，喂猴子》。', 'Biāotí yǒu le. "Yùmǐdì lái de lǎowài, wèi hóuzi".', 'Got the title. "The Foreigner from the Cornfield Feeds the Monkeys."',
  toks('标题|biāotí|title ; 有了|yǒu le|got it ; 。 ; 《 ; 玉米地|yùmǐdì|cornfield ; 来的|lái de|who came from ; 老外|lǎowài|foreigner ; ， ; 喂|wèi|to feed ; 猴子|hóuzi|monkey ; 》 ; 。'), L['09'], end_('09', 0.5), False),
 (LU, '家人们！今天，我跟猴子比胆子！', 'Jiārenmen! Jīntiān, wǒ gēn hóuzi bǐ dǎnzi!', 'Fam! Today I out-nerve a monkey!',
  toks('家人们|jiārenmen|fam ; ！ ; 今天|jīntiān|today ; ， ; 我|wǒ|I ; 跟|gēn|with ; 猴子|hóuzi|monkey ; 比|bǐ|compare, compete ; 胆子|dǎnzi|nerve, guts ; ！'), L['10'], end_('10', 0.6), False),
 (LU, '耳光哥！记住：别看它们的眼睛。', 'Ěrguāng gē! Jìzhu: bié kàn tāmen de yǎnjing.', 'Slap Bro! Remember: do NOT look at their eyes.',
  toks('耳光哥|Ěrguāng gē|Slap Bro ; ！ ; 记住|jìzhu|remember ; ： ; 别|bié|do not ; 看|kàn|look at ; 它们的|tāmen de|their ; 眼睛|yǎnjing|eyes ; 。'), L['11'], end_('11', 0.35), False),
 (AN, '眼镜？猴子不戴眼镜。', 'Yǎnjìng? Hóuzi bú dài yǎnjìng.', "Their glasses? Monkeys don't wear glasses.",
  toks('眼镜|yǎnjìng|glasses (he misheard 眼睛 yǎnjing) ; ？ ; 猴子|hóuzi|monkey ; 不|bú|not ; 戴|dài|to wear ; 眼镜|yǎnjìng|glasses ; 。'), L['12'], end_('12', 0.35), False),
 (LU, '眼睛！Eyes！', 'Yǎnjing! Eyes!', 'Yǎnjing! EYES!', toks('眼睛|yǎnjing|eyes ; ！ ; Eyes ; ！'), L['13a'], end_('13b', 0.2), False),
 (LU, '……算了。它们会教你。', '…Suàn le. Tāmen huì jiāo nǐ.', "…Forget it. They'll teach you.",
  toks('…… ; 算了|suàn le|forget it ; 。 ; 它们|tāmen|they (animals) ; 会|huì|will ; 教|jiāo|to teach ; 你|nǐ|you ; 。'), L['13c'], end_('13c', 0.6), False),
 (SH, '桥上人多。我拿眼镜，你拿香蕉。', 'Qiáo shang rén duō. Wǒ ná yǎnjìng, nǐ ná xiāngjiāo.', 'The bridge is crowded. I take the glasses, you hold the bananas.',
  toks('桥|qiáo|bridge ; 上|shang|on ; 人|rén|people ; 多|duō|many ; 。 ; 我|wǒ|I ; 拿|ná|take ; 眼镜|yǎnjìng|glasses ; ， ; 你|nǐ|you ; 拿|ná|hold ; 香蕉|xiāngjiāo|banana ; 。'), L['15'], L['15'] + wt('15', '把') - 0.1, False),
 (SH, '把耳朵摘了。', 'Bǎ ěrduo zhāi le.', 'And take those ears off.',
  toks('把|bǎ|(object marker) ; 耳朵|ěrduo|ears ; 摘|zhāi|to take off ; 了|le|(done) ; 。'), L['15'] + wt('15', '把') - 0.06, end_('15', 0.25), False),
 (PA, '三十块一个。不摘。', 'Sānshí kuài yí ge. Bù zhāi.', 'They were thirty kuai each. They stay on.',
  toks('三十块|sānshí kuài|thirty kuai ; 一个|yí ge|each ; 。 ; 不|bù|not ; 摘|zhāi|to take off ; 。'), L['16'], end_('16', 0.7), False),
 (AN, '……灯，它们为什么都在看我？', '…Dēng, tāmen wèishénme dōu zài kàn wǒ?', '…Lantern. Why are they all looking at ME?',
  toks('…… ; 灯|dēng|Lantern (lamp) ; ， ; 它们|tāmen|they (animals) ; 为什么|wèishénme|why ; 都|dōu|all ; 在|zài|(right now) ; 看|kàn|look at ; 我|wǒ|me ; ？'), L['17'], end_('17', 0.04), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
