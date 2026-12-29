# Caption cues for ep04 scene 3 (九 / 酒, script rows 1-21).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'房租', '九', '酒', '干杯', '挨打', '相信', '吐', '脱'}
AN, SI, BOSS, LL = '安守仁', '刘丝雨', '面馆老板', '新房东'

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
 (LL, '您的房租由 ¥2,400 调整为 ¥7,200，', 'Nín de fángzū yóu ¥2,400 tiáozhěng wéi ¥7,200,', '(text message) Dear tenant: your rent goes from ¥2,400 to ¥7,200.',
  toks('您的|nín de|your (polite) ; 房租|fángzū|rent ; 由|yóu|from ; ¥2,400 ; 调整为|tiáozhěng wéi|is adjusted to ; ¥7,200 ; ，'), BUB1 + 0.3, BUB1 + 2.15, False),
 (LL, '三天内付清，逾期换锁。祝您生活愉快。', 'Sān tiān nèi fù qīng, yúqī huàn suǒ. Zhù nín shēnghuó yúkuài.', 'Pay within three days, or the locks get changed. Have a wonderful day.',
  toks('三天内|sān tiān nèi|within three days ; 付清|fù qīng|pay in full ; ， ; 逾期|yúqī|past the deadline ; 换锁|huàn suǒ|change the locks ; 。 ; 祝|zhù|wishing ; 您|nín|you (polite) ; 生活|shēnghuó|life ; 愉快|yúkuài|happy ; 。'),
  BUB1 + 2.17, BUB2 - 0.15, False),
 (LL, '附言：没人把帽子还回去。', 'Fùyán: méi rén bǎ màozi huán huíqù.', '"P.S. Nobody gives the hat back. — R"',
  toks('附言|fùyán|P.S. ; ： ; 没人|méi rén|nobody ; 把|bǎ|(takes) ; 帽子|màozi|hat ; 还回去|huán huíqù|give back ; 。'), BUB2 + 0.25, LPH0 - 0.1, False),
 (AN, '他把我的房租涨了三倍。就为了一顶帽子。', 'Tā bǎ wǒ de fángzū zhǎng le sān bèi. Jiù wèile yì dǐng màozi.', '"He tripled my rent. Over a HAT."',
  toks('他|tā|he ; 把|bǎ|(took) ; 我的|wǒ de|my ; 房租|fángzū|rent ; 涨了|zhǎng le|raised ; 三倍|sān bèi|threefold ; 。 ; 就|jiù|just ; 为了|wèile|for ; 一顶|yì dǐng|one (measure word for hats) ; 帽子|màozi|hat ; 。'),
  L['03'], end_('03', 0.5), True),
 (SI, '十六天，变成九天。', 'Shíliù tiān, biànchéng jiǔ tiān.', 'Sixteen days just became nine.',
  toks('十六|shíliù|sixteen ; 天|tiān|days ; ， ; 变成|biànchéng|become ; 九|jiǔ|nine ; 天|tiān|days ; 。'), L['04'], end_('04', 0.6), False),
 (SI, '老板！酒！', 'Lǎobǎn! Jiǔ!', 'Boss! Booze!', toks('老板|lǎobǎn|boss ; ！ ; 酒|jiǔ|alcohol ; ！'), L['05'], end_('05', 0.25), False),
 (AN, '对，九天。', 'Duì, jiǔ tiān.', 'Right, nine days.', toks('对|duì|right ; ， ; 九|jiǔ|nine ; 天|tiān|days ; 。'), L['06'], at('06', '他', -0.25), False),
 (AN, '……他怎么知道？', '…Tā zěnme zhīdào?', '…How does HE know?', toks('…… ; 他|tā|he ; 怎么|zěnme|how ; 知道|zhīdào|know ; ？'), at('06', '他', -0.15), end_('06', 0.4), False),
 (SI, '酒。喝的酒。', 'Jiǔ. Hē de jiǔ.', 'Booze. The kind you drink.', toks('酒|jiǔ|alcohol ; 。 ; 喝的|hē de|for drinking ; 酒|jiǔ|alcohol ; 。'), L['07'], at('07', '这次', -0.22), False),
 (SI, '这次不是你的错，音一样。', 'Zhè cì bú shì nǐ de cuò, yīn yíyàng.', 'Not your fault for once: same sound.',
  toks('这次|zhè cì|this time ; 不是|bú shì|is not ; 你的|nǐ de|your ; 错|cuò|fault ; ， ; 音|yīn|sound ; 一样|yíyàng|the same ; 。'), at('07', '这次', -0.12), end_('07', 0.5), False),
 (AN, '医生说……不能喝酒？', 'Yīshēng shuō… bù néng hē jiǔ?', 'Did the doctor say… no drinking?',
  toks('医生|yīshēng|doctor ; 说|shuō|said ; …… ; 不能|bù néng|must not ; 喝|hē|drink ; 酒|jiǔ|alcohol ; ？'), L['08'], end_('08', 0.35), False),
 (SI, '她说了。你说“听懂了”。', 'Tā shuō le. Nǐ shuō "tīng dǒng le".', 'She did. You said "totally got it".',
  toks('她|tā|she ; 说了|shuō le|said so ; 。 ; 你|nǐ|you ; 说|shuō|said ; “ ; 听懂了|tīng dǒng le|understood ; ” ; 。'), L['09'], end_('09', 0.5), False),
 (SI, '干杯。', 'Gānbēi.', 'Cheers.', toks('干杯|gānbēi|cheers ("dry the cup") ; 。'), L['10'], end_('10', 0.7), False),
 (AN, '十家拳馆。没人要我们。', 'Shí jiā quánguǎn. Méi rén yào wǒmen.', 'Ten gyms. Nobody wants us.',
  toks('十|shí|ten ; 家|jiā|(measure word for businesses) ; 拳馆|quánguǎn|fight gym ; 。 ; 没人|méi rén|nobody ; 要|yào|wants ; 我们|wǒmen|us ; 。'), L['11'], end_('11', 0.45), False),
 (SI, '我也掉了两千个粉丝。', 'Wǒ yě diào le liǎng qiān ge fěnsī.', 'I lost two thousand followers, too.',
  toks('我|wǒ|I ; 也|yě|too ; 掉了|diào le|lost, dropped ; 两千|liǎng qiān|two thousand ; 个|ge|(measure word) ; 粉丝|fěnsī|followers, fans ; 。'), L['12'], at('12', '因为', -0.22), False),
 (SI, '因为我没发你挨打的视频。', 'Yīnwèi wǒ méi fā nǐ ái dǎ de shìpín.', 'Because I never posted the video of you getting beaten up.',
  toks('因为|yīnwèi|because ; 我|wǒ|I ; 没|méi|did not ; 发|fā|post ; 你|nǐ|you ; 挨打|ái dǎ|get beaten up ; 的|de|(of) ; 视频|shìpín|video ; 。'), at('12', '因为', -0.12), end_('12', 0.5), False),
 (AN, '那你发吧。', 'Nà nǐ fā ba.', 'Then post it.', toks('那|nà|then ; 你|nǐ|you ; 发|fā|post ; 吧|ba|(go on) ; 。'), L['13'], end_('13', 0.4), False),
 (SI, '我只拍到你挨打。没拍到你赢。', 'Wǒ zhǐ pāi dào nǐ ái dǎ. Méi pāi dào nǐ yíng.', "I only got you losing. I didn't get you winning.",
  toks('我|wǒ|I ; 只|zhǐ|only ; 拍到|pāi dào|caught on camera ; 你|nǐ|you ; 挨打|ái dǎ|get beaten up ; 。 ; 没|méi|did not ; 拍到|pāi dào|catch on camera ; 你|nǐ|you ; 赢|yíng|win ; 。'), L['14'], end_('14', 0.55), False),
 (SI, '我相信你赢了。', 'Wǒ xiāngxìn nǐ yíng le.', 'I believe you won.',
  toks('我|wǒ|I ; 相信|xiāngxìn|believe ; 你|nǐ|you ; 赢了|yíng le|won ; 。'), L['15'], at('15', '可是', -0.22), False),
 (SI, '可是“相信”没有播放量。', 'Kěshì "xiāngxìn" méiyǒu bōfàngliàng.', 'But "believe" doesn\'t get views.',
  toks('可是|kěshì|but ; “ ; 相信|xiāngxìn|believe ; ” ; 没有|méiyǒu|has no ; 播放量|bōfàngliàng|view count ; 。'), at('15', '可是', -0.12), end_('15', 0.6), False),
 (AN, '丝雨……我想脱……', 'Sīyǔ… wǒ xiǎng tuō…', 'Siyu… I want to take off my…',
  toks('丝雨|Sīyǔ|Siyu ; …… ; 我|wǒ|I ; 想|xiǎng|want to ; 脱|tuō|take off (clothes) ; ……'), L['16'], end_('16', 0.3), False),
 (SI, '……在这儿？！', '…Zài zhèr?!', '…HERE?!', toks('…… ; 在|zài|at ; 这儿|zhèr|here ; ？！'), L['17'], end_('17', 0.6), False),
 (BOSS, '是“吐”。四声。', 'Shì "tù". Sì shēng.', 'It\'s "tù". Fourth tone.',
  toks('是|shì|it is ; “ ; 吐|tù|to throw up ; ” ; 。 ; 四声|sì shēng|fourth tone ; 。'), L['18'], end_('18', 0.7), False),
 (AN, '……也许我该回家了。', '…Yěxǔ wǒ gāi huí jiā le.', '"…Maybe I should just go home."',
  toks('…… ; 也许|yěxǔ|maybe ; 我|wǒ|I ; 该|gāi|should ; 回家|huí jiā|go home ; 了|le|(now) ; 。'), L['20'], end_('20', 0.55), True),
 (SI, '回家？……哪个家？', 'Huí jiā? …Nǎge jiā?', 'Home? …Which home?',
  toks('回家|huí jiā|go home ; ？ ; …… ; 哪个|nǎge|which ; 家|jiā|home ; ？'), L['21'], end_('21', 0.7), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep04-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第4集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
