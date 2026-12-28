# Caption cues for ep04 scene 5 (Lantern 眼镜, script rows 1-25).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'戴', '穿', '摘', '拖鞋', '签证', '休息', '素材', '城市'}
AN, SI = '安守仁', '刘丝雨'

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
 (SI, '你没睡。你眼镜上是什么？', 'Nǐ méi shuì. Nǐ yǎnjìng shang shì shénme?', "You didn't sleep. What's that on your glasses?",
  toks('你|nǐ|you ; 没|méi|did not ; 睡|shuì|sleep ; 。 ; 你|nǐ|your ; 眼镜|yǎnjìng|glasses ; 上|shang|on ; 是|shì|is ; 什么|shénme|what ; ？'), L['02'], end_('02', 0.35), False),
 (AN, '是灯！我修好了！我现在穿着它！', 'Shì Dēng! Wǒ xiū hǎo le! Wǒ xiànzài chuānzhe tā!', "It's Lantern! I fixed it! I'm wearing it right now!",
  toks('是|shì|it is ; 灯|Dēng|Lantern (the lamp) ; ！ ; 我|wǒ|I ; 修好了|xiū hǎo le|fixed it ; ！ ; 我|wǒ|I ; 现在|xiànzài|right now ; 穿|chuān|wear (clothes): the wrong verb here ; 着|zhe|(-ing) ; 它|tā|it ; ！'),
  L['03'], end_('03', 0.4), False),
 (SI, '眼镜是“戴”。衣服才是“穿”。', 'Yǎnjìng shì "dài". Yīfu cái shì "chuān".', 'Glasses take "dài". Only clothes take "chuān".',
  toks('眼镜|yǎnjìng|glasses ; 是|shì|is ; “ ; 戴|dài|wear (glasses, hats, watches) ; ” ; 。 ; 衣服|yīfu|clothes ; 才|cái|only then ; 是|shì|is ; “ ; 穿|chuān|wear (clothes, shoes) ; ” ; 。'),
  L['04'], end_('04', 0.45), False),
 (AN, '戴：帽子、手表、口罩、安全……', 'Dài: màozi, shǒubiǎo, kǒuzhào, ānquán…', 'Dài: hats, watches, face masks, safety…',
  toks('戴|dài|wear (glasses, hats, watches) ; ： ; 帽子|màozi|hat ; 、 ; 手表|shǒubiǎo|watch ; 、 ; 口罩|kǒuzhào|face mask ; 、 ; 安全|ānquán|safety ; ……'), L['05'], at('05', 5, -0.12), False),
 (AN, '安全什么？', 'Ānquán shénme?', 'Safety what?', toks('安全|ānquán|safety ; 什么|shénme|what ; ？'), at('05', 5, -0.05), end_('05', 0.1), False),
 (SI, '别念了！', 'Bié niàn le!', 'Stop reading!', toks('别|bié|do not ; 念|niàn|read aloud ; 了|le|(any more) ; ！'), L['06'], end_('06', 0.6), False),
 (AN, '……安全帽。你以为是什么？', '…Ānquánmào. Nǐ yǐwéi shì shénme?', '…Hard hat. What did you think it was?',
  toks('…… ; 安全帽|ānquánmào|hard hat ; 。 ; 你|nǐ|you ; 以为|yǐwéi|(wrongly) thought ; 是|shì|was ; 什么|shénme|what ; ？'), L['07'], end_('07', 0.4), False),
 (SI, '它真的能用吗？', 'Tā zhēn de néng yòng ma?', 'Does it actually work?',
  toks('它|tā|it ; 真的|zhēn de|really ; 能|néng|can ; 用|yòng|be used ; 吗|ma|(question) ; ？'), L['08'], end_('08', 0.4), False),
 (AN, '打我。', 'Dǎ wǒ.', 'Hit me.', toks('打|dǎ|hit ; 我|wǒ|me ; 。'), L['09'], end_('09', 0.6), False),
 (AN, '它能用！', 'Tā néng yòng!', 'It works!', toks('它|tā|it ; 能|néng|can ; 用|yòng|be used ; ！'), L['10'], end_('10', 0.6), False),
 (SI, '再来。', 'Zài lái.', 'Again.', toks('再|zài|again ; 来|lái|come ; 。'), L['11'], end_('11', 0.7), False),
 (SI, '……你把灯给我了。', '…Nǐ bǎ Dēng gěi wǒ le.', '…You handed me the Lantern.',
  toks('…… ; 你|nǐ|you ; 把|bǎ|(took it and) ; 灯|Dēng|Lantern (the lamp) ; 给|gěi|gave ; 我|wǒ|me ; 了|le|(done) ; 。'), L['13'], end_('13', 0.45), False),
 (AN, '……这是个问题。', '…Zhè shì ge wèntí.', '"…That\'s gonna be a problem."',
  toks('…… ; 这|zhè|this ; 是|shì|is ; 个|ge|a ; 问题|wèntí|problem ; 。'), L['14'], end_('14', 0.7), True),
 (SI, '它看不懂你。……跟我一样。', 'Tā kàn bu dǒng nǐ. …Gēn wǒ yíyàng.', "It can't read you. …That makes two of us.",
  toks('它|tā|it ; 看不懂|kàn bu dǒng|cannot read / understand ; 你|nǐ|you ; 。 ; …… ; 跟|gēn|with, like ; 我|wǒ|me ; 一样|yíyàng|the same ; 。'), L['16'], end_('16', 0.35), False),
 (SI, '签证，四十六天。钱，八天。', 'Qiānzhèng, sìshíliù tiān. Qián, bā tiān.', 'Visa: forty-six days. Money: eight.',
  toks('签证|qiānzhèng|visa ; ， ; 四十六|sìshíliù|46 ; 天|tiān|days ; 。 ; 钱|qián|money ; ， ; 八|bā|8 ; 天|tiān|days ; 。'), L['17'], end_('17', 0.4), False),
 (AN, '我妈找到一张单程票。九百美元。', 'Wǒ mā zhǎodào yì zhāng dānchéng piào. Jiǔbǎi měiyuán.', '"My mom found a one-way ticket. Nine hundred bucks."',
  toks('我妈|wǒ mā|my mom ; 找到|zhǎodào|found ; 一张|yì zhāng|one (flat thing) ; 单程|dānchéng|one-way ; 票|piào|ticket ; 。 ; 九百|jiǔbǎi|900 ; 美元|měiyuán|US dollars ; 。'),
  L['18'], end_('18', 0.45), True),
 (SI, '你想回去吗？', 'Nǐ xiǎng huíqù ma?', 'Do you want to go back?',
  toks('你|nǐ|you ; 想|xiǎng|want to ; 回去|huíqù|go back ; 吗|ma|(question) ; ？'), L['19'], end_('19', 0.6), False),
 (AN, '……不想。', '…Bù xiǎng.', '…No.', toks('…… ; 不|bù|not ; 想|xiǎng|want to ; 。'), L['20'], end_('20', 0.8), False),
 (AN, '那个视频，发吧。', 'Nàge shìpín, fā ba.', 'That video. Post it.',
  toks('那个|nàge|that ; 视频|shìpín|video ; ， ; 发|fā|post, send ; 吧|ba|(go on) ; 。'), L['21'], at('21', 4, -0.15), False),
 (AN, '软件没人看。打架有人看。', 'Ruǎnjiàn méi rén kàn. Dǎjià yǒu rén kàn.', 'Nobody watches software. Everybody watches fights.',
  toks('软件|ruǎnjiàn|software ; 没人|méi rén|nobody ; 看|kàn|watches ; 。 ; 打架|dǎjià|fighting ; 有人|yǒu rén|people do ; 看|kàn|watch ; 。'), at('21', 4, -0.08), end_('21', 0.3), False),
 (SI, '……那是我说的。', '…Nà shì wǒ shuō de.', "…That's my line.",
  toks('…… ; 那|nà|that ; 是|shì|is ; 我|wǒ|I ; 说|shuō|said ; 的|de|(what) ; 。'), L['22'], end_('22', 0.35), False),
 ('手机', '我的合伙人被四个人打了。我只拍到一半。', 'Wǒ de héhuǒrén bèi sì ge rén dǎ le. Wǒ zhǐ pāi dào yíbàn.', '(video title) My business partner got beaten up by four guys. I only filmed half.',
  toks('我的|wǒ de|my ; 合伙人|héhuǒrén|business partner ; 被|bèi|(by) ; 四个人|sì ge rén|four people ; 打了|dǎ le|got hit ; 。 ; 我|wǒ|I ; 只|zhǐ|only ; 拍到|pāi dào|got on film ; 一半|yíbàn|half ; 。'),
  POST0 + 0.3, REC0 - 0.1, False),
 (SI, 'Rex说，这个城市没人要我们。', 'Rex shuō, zhège chéngshì méi rén yào wǒmen.', 'Rex said nobody in this city wants us.',
  toks('Rex ; 说|shuō|said ; ， ; 这个|zhège|this ; 城市|chéngshì|city ; 没人|méi rén|nobody ; 要|yào|wants ; 我们|wǒmen|us ; 。'), L['23'], at('23', 7, -0.2), False),
 (SI, '他说的是“这个”城市。', 'Tā shuō de shì "zhège" chéngshì.', 'He said THIS city.',
  toks('他|tā|he ; 说的|shuō de|what (he) said ; 是|shì|was ; “ ; 这个|zhège|THIS ; ” ; 城市|chéngshì|city ; 。'), at('23', 7, -0.1), end_('23', 0.4), False),
 (SI, '你需要休息。我需要素材。', 'Nǐ xūyào xiūxi. Wǒ xūyào sùcái.', 'You need rest. I need content.',
  toks('你|nǐ|you ; 需要|xūyào|need ; 休息|xiūxi|rest ; 。 ; 我|wǒ|I ; 需要|xūyào|need ; 素材|sùcái|footage, material ; 。'), L['24'], end_('24', 0.5), False),
 (AN, '……完了。', '…Wán le.', '"…Oh no."', toks('…… ; 完了|wán le|it\'s over, we\'re done for ; 。'), L['25'], end_('25', 0.7), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep04-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第4集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
