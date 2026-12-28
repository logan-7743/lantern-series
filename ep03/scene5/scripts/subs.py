# Caption cues for ep03 scene 5 (After, script rows 1-20).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'眼镜', '眼睛', '坏了', '死了', '完蛋', '暂停', '医院'}
AN, SI, REX = '安守仁', '刘丝雨', 'Rex Calloway'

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

PANG, SHOU = '胖哥', '瘦哥'
C = [
 (SHOU, '你的眼镜！', 'Nǐ de yǎnjìng!', 'Your glasses!',
  toks('你的|nǐ de|your ; 眼镜|yǎnjìng|glasses ; ！'), L['02'], end_('02', 0.7), False),
 (AN, '谢谢。我的眼睛……', 'Xièxie. Wǒ de yǎnjing…', 'Thanks. My eyes…',
  toks('谢谢|xièxie|thanks ; 。 ; 我的|wǒ de|my ; 眼睛|yǎnjing|eyes ; ……'), L['03a'], end_('03a', 0.1), False),
 (AN, 'Ummm……', '', '', toks('Ummm ; ……'), L['03b'], end_('03b', 0.15), False),
 (AN, '……眼镜。', '…yǎnjìng.', '…glasses.', toks('…… ; 眼镜|yǎnjìng|glasses ; 。'), L['03c'], end_('03c', 0.6), False),
 (SHOU, '对了。', 'Duì le.', 'Correct.', toks('对|duì|right, correct ; 了|le|(now) ; 。'), L['04'], end_('04', 0.25), False),
 (PANG, '快跑！', 'Kuài pǎo!', 'Run!', toks('快|kuài|quick ; 跑|pǎo|run ; ！'), L['05'], end_('05', 0.6), False),
 ('手机', '老板', 'lǎobǎn', '(caller ID) Boss', toks('老板|lǎobǎn|boss'), PHR0 + 0.35, ANS + 0.4, False),
 (REX, '灯拿到了吗？', 'Dēng ná dào le ma?', '"Did you get the lamp?"',
  toks('灯|dēng|lamp ; 拿到|ná dào|get hold of ; 了|le|(done) ; 吗|ma|(question) ; ？'), L['07'], end_('07', 0.4), True),
 (AN, '你的人用两根手指把它捏扁了。', 'Nǐ de rén yòng liǎng gēn shǒuzhǐ bǎ tā niē biǎn le.', '"Your guy crushed it. With two fingers."',
  toks('你的|nǐ de|your ; 人|rén|guy ; 用|yòng|using ; 两|liǎng|two ; 根|gēn|(measure word for fingers) ; 手指|shǒuzhǐ|fingers ; 把|bǎ|(took it and) ; 它|tā|it ; 捏扁|niē biǎn|pinch flat ; 了|le|(done) ; 。'),
  L['08'], at('08', 'Also', -0.2), True),
 (AN, '还有，他睡着了。', 'Hái yǒu, tā shuìzháo le.', '"Also, he\'s asleep."',
  toks('还有|hái yǒu|also ; ， ; 他|tā|he ; 睡着|shuìzháo|fall asleep ; 了|le|(now) ; 。'), at('08', 'Also', -0.1), end_('08', 0.5), True),
 (REX, '……小子，这种冠军我有四十个。', '…Xiǎozi, zhè zhǒng guànjūn wǒ yǒu sìshí ge.', '"…Kid, I own forty slap champions."',
  toks('…… ; 小子|xiǎozi|kid ; ， ; 这种|zhè zhǒng|this kind of ; 冠军|guànjūn|champion ; 我|wǒ|I ; 有|yǒu|have ; 四十|sìshí|forty ; 个|ge|(measure word) ; 。'), L['09a'], end_('09a', 0.25), True),
 (REX, '我来告诉你我要为你做什么。', 'Wǒ lái gàosu nǐ wǒ yào wèi nǐ zuò shénme.', '"Here\'s what I\'m gonna do for you."',
  toks('我|wǒ|I ; 来|lái|(let me) ; 告诉|gàosu|tell ; 你|nǐ|you ; 我|wǒ|I ; 要|yào|am going to ; 为|wèi|for ; 你|nǐ|you ; 做|zuò|do ; 什么|shénme|what ; 。'),
  L['09b'], at('09b', 'Nothing', -0.25), True),
 (REX, '什么都不做。', 'Shénme dōu bú zuò.', '"Nothing."',
  toks('什么|shénme|anything ; 都|dōu|at all ; 不|bú|not ; 做|zuò|do ; 。'), at('09b', 'Nothing', -0.1), end_('09b', 0.4), True),
 (REX, '从今晚起，这个城市里别的人也一样。', 'Cóng jīnwǎn qǐ, zhège chéngshì lǐ bié de rén yě yíyàng.', '"And starting tonight, neither will anybody else in this city."',
  toks('从|cóng|from ; 今晚|jīnwǎn|tonight ; 起|qǐ|starting ; ， ; 这个|zhège|this ; 城市|chéngshì|city ; 里|lǐ|in ; 别的|bié de|other ; 人|rén|people ; 也|yě|also ; 一样|yíyàng|the same ; 。'),
  L['09c'], end_('09c', 0.35), True),
 (SI, '家人们，他还——', 'Jiārenmen, tā hái—', "Fam, he's still—",
  toks('家人们|jiārenmen|fam (what a streamer calls viewers) ; ， ; 他|tā|he ; 还|hái|still ; ——'), L['11'], end_('11', 0.45), False),
 (SI, '……你还好吗？', '…Nǐ hái hǎo ma?', '…Are you okay?',
  toks('…… ; 你|nǐ|you ; 还|hái|still ; 好|hǎo|okay ; 吗|ma|(question) ; ？'), L['12'], end_('12', 0.5), False),
 (AN, '丝雨……灯……死了。', 'Sīyǔ… Dēng… sǐ le.', 'Siyu… Lantern… is dead.',
  toks('丝雨|Sīyǔ|Siyu ; …… ; 灯|Dēng|Lantern (the lamp) ; …… ; 死了|sǐ le|dead ; 。'), L['13'], end_('13', 0.5), False),
 (SI, '东西不说“死了”。说“坏了”。', 'Dōngxi bù shuō "sǐ le". Shuō "huài le".', 'Things don\'t "die". You say "broke".',
  toks('东西|dōngxi|things ; 不|bù|not ; 说|shuō|say ; “ ; 死了|sǐ le|dead ; ” ; 。 ; 说|shuō|say ; “ ; 坏了|huài le|broken ; ” ; 。'), L['14'], end_('14', 0.4), False),
 (AN, '灯坏了。我们……完蛋了。', 'Dēng huài le. Wǒmen… wándàn le.', 'Lantern broke. And we… are screwed.',
  toks('灯|Dēng|Lantern (the lamp) ; 坏了|huài le|broken ; 。 ; 我们|wǒmen|we ; …… ; 完蛋|wándàn|done for, screwed ; 了|le|(now) ; 。'), L['15'], end_('15', 0.4), False),
 (SI, '……这次你用对了。', '…Zhè cì nǐ yòng duì le.', '…You used that one right.',
  toks('…… ; 这次|zhè cì|this time ; 你|nǐ|you ; 用|yòng|use ; 对|duì|correctly ; 了|le|(done) ; 。'), L['16'], end_('16', 0.3), False),
 ('雷总', '合同先暂停。对不起，有人给我打了电话。', 'Hétong xiān zàntíng. Duìbuqǐ, yǒu rén gěi wǒ dǎ le diànhuà.', '(text message) Contract on hold. Sorry. Somebody called me.',
  toks('合同|hétong|contract ; 先|xiān|for now ; 暂停|zàntíng|pause, put on hold ; 。 ; 对不起|duìbuqǐ|sorry ; ， ; 有人|yǒu rén|somebody ; 给|gěi|to ; 我|wǒ|me ; 打了|dǎ le|made ; 电话|diànhuà|phone call ; 。'), BUB + 0.3, P17_0 - 0.15, False),
 (SI, '先去医院。然后吃面。', 'Xiān qù yīyuàn. Ránhòu chī miàn.', 'Hospital first. Then noodles.',
  toks('先|xiān|first ; 去|qù|go to ; 医院|yīyuàn|hospital ; 。 ; 然后|ránhòu|then ; 吃|chī|eat ; 面|miàn|noodles ; 。'), L['18'], end_('18', 0.4), False),
 (AN, '……下面？', '…Xiàmiàn?', '…Down-there?',
  toks('…… ; 下面|xiàmiàn|"down there" / "cook noodles" ; ？'), L['19'], end_('19', 0.5), False),
 (SI, '闭嘴。', 'Bì zuǐ.', 'Shut up.', toks('闭嘴|bì zuǐ|shut up ; 。'), L['20'], end_('20', 0.9), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep03-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第3集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
