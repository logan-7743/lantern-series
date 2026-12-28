# Caption cues for ep02 scene 2 (script lines 4-21).  (EN) line 9: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'记得', '忘不了', '下面', '够', '信封', '害怕', '打开', '又', '一样'}
AN, SI, BOSS = '安守仁', '刘丝雨', '面馆老板'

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
 (AN, '老板！你记得我！', 'Lǎobǎn! Nǐ jìde wǒ!', 'Boss! You remember me!', toks('老板|lǎobǎn|boss ; ！ ; 你|nǐ|you ; 记得|jìde|remember ; 我|wǒ|me ; ！'), L['04'], end_('04'), False),
 (BOSS, '忘不了。', 'Wàng bu liǎo.', "Couldn't forget.", toks('忘不了|wàng bu liǎo|can\'t forget ; 。'), L['05'], end_('05', 1.2), False),
 (AN, '老板！你下面真好吃！', 'Lǎobǎn! Nǐ xiàmiàn zhēn hǎochī!', 'Boss! Your noodles are delicious!',
  toks('老板|lǎobǎn|boss ; ！ ; 你|nǐ|you(r) ; 下面|xiàmiàn|"down there" (he means 你下的面, the noodles you cooked) ; 真|zhēn|really ; 好吃|hǎochī|delicious ; ！'), L['05a'], end_('05a', 0.7), False),
 (SI, '……是“你下的面”。差一个字，差很多。', '…Shì “nǐ xià de miàn”. Chà yí ge zì, chà hěn duō.', "…It's “the noodles you cooked”. One word off. A long way off.",
  toks('…… ; 是|shì|it is ; “ ; 你|nǐ|you ; 下|xià|to cook (noodles) ; 的|de|(that) ; 面|miàn|noodles ; ” ; 。 ; 差|chà|off by ; 一个|yí ge|one ; 字|zì|character ; ， ; 差|chà|differ ; 很多|hěn duō|a lot ; 。'), L['05c'] - 0.3, end_('05c'), False),
 (SI, '十家店，一天。我们做到了。', 'Shí jiā diàn, yì tiān. Wǒmen zuò dào le.', 'Ten gyms, one day. We did it.',
  toks('十家店|shí jiā diàn|ten gyms ; ， ; 一天|yì tiān|one day ; 。 ; 我们|wǒmen|we ; 做到|zuò dào|did it, managed ; 了|le|(done) ; 。'), L['06'], end_('06'), False),
 (AN, '我的腿……我的眼睛……我的全部……都疼。', 'Wǒ de tuǐ… wǒ de yǎnjing… wǒ de quánbù… dōu téng.', 'My leg… my eye… my everything… hurts.',
  toks('我的|wǒ de|my ; 腿|tuǐ|leg ; …… ; 我的|wǒ de|my ; 眼睛|yǎnjing|eye ; …… ; 我的|wǒ de|my ; 全部|quánbù|everything ; …… ; 都|dōu|all ; 疼|téng|hurts ; 。'), L['07'], end_('07'), False),
 (SI, '雷总很满意。现在我们的钱够两个月了。', 'Léi zǒng hěn mǎnyì. Xiànzài wǒmen de qián gòu liǎng ge yuè le.', 'Boss Lei is very happy. Now we have enough money for two months.',
  toks('雷总|Léi zǒng|Boss Lei ; 很|hěn|very ; 满意|mǎnyì|satisfied ; 。 ; 现在|xiànzài|now ; 我们的|wǒmen de|our ; 钱|qián|money ; 够|gòu|enough ; 两个月|liǎng ge yuè|two months ; 了|le|(now) ; 。'), L['08'], end_('08', 0.9), False),
 (AN, '六十天。我们发财了。', 'Liùshí tiān. Wǒmen fācái le.', "Sixty days. We're rich.", toks('六十天|liùshí tiān|sixty days ; 。 ; 我们|wǒmen|we ; 发财|fācái|get rich ; 了|le|(now) ; 。'), L['09'], end_('09', 0.5), True),
 (AN, '丝雨……昨天晚上，有人在我门口……', 'Sīyǔ… zuótiān wǎnshang, yǒu rén zài wǒ ménkǒu…', 'Siyu… last night, at my door, someone…',
  toks('丝雨|Sīyǔ|Siyu ; …… ; 昨天|zuótiān|yesterday ; 晚上|wǎnshang|night ; ， ; 有人|yǒu rén|someone ; 在|zài|at ; 我|wǒ|my ; 门口|ménkǒu|door ; ……'), L['10'], L['10'] + wt('10', '放') - 0.02, False),
 (AN, '……放了一个……Ummm……信……袋子？', '…fàng le yí ge… Ummm… xìn… dàizi?', '…left a… ummm… letter… bag?',
  toks('…… ; 放了|fàng le|put, left ; 一个|yí ge|a ; …… ; Ummm ; …… ; 信|xìn|letter ; …… ; 袋子|dàizi|bag ; ？'), L['10'] + wt('10', '放'), end_('10'), False),
 (SI, '信封。', 'Xìnfēng.', 'An envelope.', toks('信封|xìnfēng|envelope ; 。'), L['11'], end_('11', 0.25), False),
 (AN, '对！信封。金色的。上面写着 GFC。', 'Duì! Xìnfēng. Jīnsè de. Shàngmiàn xiězhe GFC.', 'Yes! An envelope. Gold. It says GFC on it.',
  toks('对|duì|right ; ！ ; 信封|xìnfēng|envelope ; 。 ; 金色的|jīnsè de|gold-coloured ; 。 ; 上面|shàngmiàn|on it ; 写着|xiězhe|is written ;  GFC ; 。'), L['12'], end_('12'), False),
 (SI, '卧槽！GFC？！全球格斗冠军赛？！你打开了吗？！', 'Wòcào! GFC?! Quánqiú Gédòu Guànjūnsài?! Nǐ dǎkāi le ma?!', 'Holy sh—! GFC?! The Global Fighting Championship?! Did you OPEN it?!',
  toks('卧槽|wòcào|holy sh— (rude) ; ！ ; GFC ; ？！ ; 全球|quánqiú|global ; 格斗|gédòu|fighting ; 冠军赛|guànjūnsài|championship ; ？！ ; 你|nǐ|you ; 打开|dǎkāi|open ; 了|le|(did) ; 吗|ma|? ; ？！'), L['13'], end_('13', 0.25), False),
 (AN, '没有。我……害怕。', 'Méiyǒu. Wǒ… hàipà.', "No. I'm… scared.", toks('没有|méiyǒu|no, did not ; 。 ; 我|wǒ|I ; …… ; 害怕|hàipà|scared ; 。'), L['14'], end_('14', 0.8), False),
 (SI, '你飞身三角都不怕，怕一个信封？！', 'Nǐ fēishēn sānjiǎo dōu bú pà, pà yí ge xìnfēng?!', "You're not scared of a flying triangle, but you're scared of an ENVELOPE?!",
  toks('你|nǐ|you ; 飞身三角|fēishēn sānjiǎo|flying triangle ; 都|dōu|even ; 不怕|bú pà|not afraid ; ， ; 怕|pà|afraid of ; 一个|yí ge|an ; 信封|xìnfēng|envelope ; ？！'), L['15'], end_('15'), False),
 (AN, '……对。', '…Duì.', '…Yes.', toks('…… ; 对|duì|right, yes ; 。'), L['16'] - 0.35, end_('16', 0.4), False),
 (SI, '回家马上打开！然后给我打电话！听懂了吗？', 'Huí jiā mǎshàng dǎkāi! Ránhòu gěi wǒ dǎ diànhuà! Tīng dǒng le ma?', 'Go home and open it right away! Then call me! Got it?',
  toks('回家|huí jiā|go home ; 马上|mǎshàng|right away ; 打开|dǎkāi|open ; ！ ; 然后|ránhòu|then ; 给我|gěi wǒ|(to) me ; 打电话|dǎ diànhuà|phone ; ！ ; 听懂|tīng dǒng|understand ; 了|le|(did) ; 吗|ma|? ; ？'), L['17'], end_('17', 0.2), False),
 (AN, '听……懂……', 'Tīng… dǒng…', 'Got… it…', toks('听|tīng|hear ; …… ; 懂|dǒng|understand ; ……'), L['18'], end_('18', 0.25), False),
 (SI, '你又在面里睡觉了！', 'Nǐ yòu zài miàn lǐ shuìjiào le!', "You're asleep in the noodles AGAIN!",
  toks('你|nǐ|you ; 又|yòu|again (already happened) ; 在|zài|in ; 面|miàn|noodles ; 里|lǐ|inside ; 睡觉|shuìjiào|sleep ; 了|le|(again) ; ！'), L['19'], end_('19', 1.0), False),
 (BOSS, '要不要叫救护车？', 'Yào bu yào jiào jiùhùchē?', 'Should I call an ambulance?',
  toks('要不要|yào bu yào|should (I) or not ; 叫|jiào|call ; 救护车|jiùhùchē|ambulance ; ？'), L['20'], end_('20'), False),
 (SI, '不用。跟上次一样。', 'Búyòng. Gēn shàng cì yíyàng.', 'No need. Same as last time.',
  toks('不用|búyòng|no need ; 。 ; 跟|gēn|with, as ; 上次|shàng cì|last time ; 一样|yíyàng|the same ; 。'), L['21'], end_('21', 0.25), False),
 (SI, '家人们，他没死。点个赞。', 'Jiārenmen, tā méi sǐ. Diǎn ge zàn.', "Fam, he's not dead. Smash that like.",
  toks('家人们|jiārenmen|fam (how streamers address viewers) ; ， ; 他|tā|he ; 没|méi|not ; 死|sǐ|dead ; 。 ; 点|diǎn|tap ; 个|ge|a ; 赞|zàn|like ; 。'), L['21a'], end_('21a', 0.6), False),
]
cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep02-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第2集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
