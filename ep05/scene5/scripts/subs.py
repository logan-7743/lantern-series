# Caption cues for ep05 scene 5 (耳光哥, script rows 1-21).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'合作', '赔', '灯', '名单', '敢', '要得', '猴子', '眼镜'}
AN, SI, LY, SH, PA, RX = '安守仁', '刘丝雨', '陆野', '瘦哥', '胖哥', 'Rex Calloway'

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
 (LY, '等一下。我见过你。', 'Děng yíxià. Wǒ jiànguo nǐ.', "Hold on. I've seen you.",
  toks('等|děng|wait ; 一下|yíxià|a moment ; 。 ; 我|wǒ|I ; 见过|jiànguo|have seen ; 你|nǐ|you ; 。'), L['02a'], end_('02a', 0.3), False),
 ('手机', '《我的合伙人被四个人打了。我只拍到一半。》 播放 61.2万', 'Wǒ de héhuǒrén bèi sì ge rén dǎ le. Wǒ zhǐ pāi dào yíbàn.  Bōfàng liùshíyī diǎn èr wàn',
  '(her video) "My partner got beaten up by four guys. I only filmed half." · 612,000 views',
  toks('《 ; 我的|wǒ de|my ; 合伙人|héhuǒrén|business partner ; 被|bèi|(by) ; 四个人|sì ge rén|four people ; 打了|dǎ le|got hit ; 。 ; 我|wǒ|I ; 只|zhǐ|only ; 拍到|pāi dào|got on film ; 一半|yíbàn|half ; 。 ; 》 ;   ; 播放|bōfàng|plays, views ;  61.2万|liùshíyī diǎn èr wàn|612,000'),
  PH0 + 0.2, LP2_0 - 0.05, False),
 (LY, '……耳光哥！', '…Ěrguāng gē!', '…SLAP BRO!', toks('…… ; 耳光|ěrguāng|a slap in the face ; 哥|gē|bro ; ！'), L['02b'], end_('02b', 0.3), False),
 (SI, '陆野！八百万粉丝！我们合作吧！', 'Lù Yě! Bā bǎi wàn fěnsī! Wǒmen hézuò ba!', "Lu Ye! Eight million followers! Let's do a collab!",
  toks('陆野|Lù Yě|Lu Ye ; ！ ; 八百万|bā bǎi wàn|eight million ; 粉丝|fěnsī|followers, fans ; ！ ; 我们|wǒmen|we ; 合作|hézuò|work together, collab ; 吧|ba|(let\'s) ; ！'),
  L['03'], end_('03', 0.35), False),
 (LY, '先赔我的灯。六千八。', 'Xiān péi wǒ de dēng. Liù qiān bā.', 'First you pay for my light. Six thousand eight hundred.',
  toks('先|xiān|first ; 赔|péi|pay for (what you broke) ; 我的|wǒ de|my ; 灯|dēng|light, lamp ; 。 ; 六千八|liù qiān bā|6,800 ; 。'), L['04'], end_('04', 0.6), False),
 (AN, '我的灯没坏……', 'Wǒ de Dēng méi huài…', "My Lantern's not broken…",
  toks('我的|wǒ de|my ; 灯|Dēng|Lantern (lamp) ; 没|méi|not ; 坏|huài|broken ; ……'), L['05'], at('05', 5, -0.2), False),
 (AN, '哦。那个灯。', 'Ò. Nàge dēng.', 'Oh. THAT light.', toks('哦|ò|oh ; 。 ; 那个|nàge|that ; 灯|dēng|light, lamp ; 。'), at('05', 5, -0.1), end_('05', 0.35), False),
 (SI, '我们没钱。不过，你可以打他。我来拍。', 'Wǒmen méi qián. Búguò, nǐ kěyǐ dǎ tā. Wǒ lái pāi.', "We have no money. But you can hit him. I'll film it.",
  toks('我们|wǒmen|we ; 没钱|méi qián|have no money ; 。 ; 不过|búguò|but ; ， ; 你|nǐ|you ; 可以|kěyǐ|may ; 打|dǎ|hit ; 他|tā|him ; 。 ; 我|wǒ|I ; 来|lái|will (do it) ; 拍|pāi|film ; 。'),
  L['06'], end_('06', 0.3), False),
 (LY, '合作不行。Rex的名单上有他。', 'Hézuò bù xíng. Rex de míngdān shang yǒu tā.', "A collab, no. He's on Rex's list.",
  toks('合作|hézuò|collab ; 不行|bù xíng|no good, not allowed ; 。 ; Rex ; 的|de|\'s ; 名单|míngdān|list of names ; 上|shang|on ; 有|yǒu|there is ; 他|tā|him ; 。'),
  L['07'], end_('07', 0.35), False),
 (LY, '不过打他，Rex喜欢。', 'Búguò dǎ tā, Rex xǐhuan.', 'Beating him up, though? Rex would like that.',
  toks('不过|búguò|but ; 打|dǎ|hit ; 他|tā|him ; ， ; Rex ; 喜欢|xǐhuan|likes ; 。'), L['08'], end_('08', 0.4), False),
 (LY, '下个星期。我的拳馆。我亲你的屁股。', 'Xià ge xīngqī. Wǒ de quánguǎn. Wǒ qīn nǐ de pìgu.', '"Next week. My gym. I KISS your ass."',
  toks('下个|xià ge|next ; 星期|xīngqī|week ; 。 ; 我的|wǒ de|my ; 拳馆|quánguǎn|fight gym ; 。 ; 我|wǒ|I ; 亲|qīn|kiss ; 你的|nǐ de|your ; 屁股|pìgu|butt ; 。'),
  L['09'], end_('09', 0.35), True),
 (AN, '……是 kick。踢，不是亲。', '…Shì kick. Tī, bú shì qīn.', '"…KICK. You kick my ass. You don\'t kiss it."',
  toks('…… ; 是|shì|it is ; kick ; 。 ; 踢|tī|kick ; ， ; 不是|bú shì|not ; 亲|qīn|kiss ; 。'), L['10'], end_('10', 0.35), True),
 (LY, '……都一样。你敢来吗？', '…Dōu yíyàng. Nǐ gǎn lái ma?', '…Same thing. Do you dare come?',
  toks('…… ; 都|dōu|all ; 一样|yíyàng|the same ; 。 ; 你|nǐ|you ; 敢|gǎn|dare ; 来|lái|come ; 吗|ma|(question) ; ？'), L['11'], end_('11', 0.25), False),
 (AN, '我干！', 'Wǒ gàn!', "I'll f— it!  (he means 我敢 wǒ gǎn: I dare!)", toks('我|wǒ|I ; 干|gàn|the F-word (he means 敢 gǎn, dare) ; ！'), L['12'], CAPS0 + 1.2, False),
 (SI, '是“敢”。三声。“干”是脏话。', 'Shì "gǎn". Sān shēng. "Gàn" shì zānghuà.', 'It\'s "gǎn". Third tone. "Gàn" is a swear word.',
  toks('是|shì|it is ; “ ; 敢|gǎn|dare ; ” ; 。 ; 三声|sān shēng|third tone ; 。 ; “ ; 干|gàn|the F-word ; ” ; 是|shì|is ; 脏话|zānghuà|swearing ; 。'),
  L['13'], end_('13', 0.4), False),
 (LY, '要得。我明天去峨眉山。', 'Yàodé. Wǒ míngtiān qù Éméi Shān.', "Deal. Tomorrow I'm up Mount Emei.",
  toks('要得|yàodé|okay, deal (Sichuan) ; 。 ; 我|wǒ|I ; 明天|míngtiān|tomorrow ; 去|qù|go to ; 峨眉山|Éméi Shān|Mount Emei ; 。'), L['14'], at('14', 6, -0.14), False),
 (LY, '山上的猴子，比我还凶。', 'Shān shang de hóuzi, bǐ wǒ hái xiōng.', 'The monkeys up there are meaner than me.',
  toks('山上|shān shang|on the mountain ; 的|de|(of) ; 猴子|hóuzi|monkeys ; ， ; 比|bǐ|than ; 我|wǒ|me ; 还|hái|even ; 凶|xiōng|fierce, mean ; 。'), at('14', 6, -0.08), end_('14', 0.4), False),
 (AN, '……要得。', '…Yàodé.', '…Deal.', toks('…… ; 要得|yàodé|okay, deal (Sichuan) ; 。'), L['15'], end_('15', 0.6), False),
 (SH, '老板，灯没坏。在他的眼镜上。', 'Lǎobǎn, Dēng méi huài. Zài tā de yǎnjìng shang.', "Boss. The Lantern isn't broken. It's on his glasses.",
  toks('老板|lǎobǎn|boss ; ， ; 灯|Dēng|the Lantern ; 没|méi|not ; 坏|huài|broken ; 。 ; 在|zài|(it is) on ; 他的|tā de|his ; 眼镜|yǎnjìng|glasses ; 上|shang|on ; 。'),
  L['16'], end_('16', 0.3), False),
 (RX, '那就把眼镜给我拿来。他的脸还在上面，我也不管。', 'Nà jiù bǎ yǎnjìng gěi wǒ ná lái. Tā de liǎn hái zài shàngmiàn, wǒ yě bù guǎn.', '"Then get me the glasses. I don\'t care if his face is still in \'em."',
  toks('那就|nà jiù|then ; 把|bǎ|(take) ; 眼镜|yǎnjìng|glasses ; 给我|gěi wǒ|for me ; 拿来|ná lái|bring here ; 。 ; 他的|tā de|his ; 脸|liǎn|face ; 还|hái|still ; 在|zài|is ; 上面|shàngmiàn|on them ; ， ; 我|wǒ|I ; 也|yě|even so ; 不管|bù guǎn|don\'t care ; 。'),
  L['17'], end_('17', 0.3), True),
 (PA, '老板，他的胸毛，我们还没找到。', 'Lǎobǎn, tā de xiōngmáo, wǒmen hái méi zhǎodào.', "Boss, we still haven't found his chest hair.",
  toks('老板|lǎobǎn|boss ; ， ; 他的|tā de|his ; 胸毛|xiōngmáo|chest hair ; ， ; 我们|wǒmen|we ; 还没|hái méi|still have not ; 找到|zhǎodào|found ; 。'), L['18'], end_('18', 0.5), False),
 ('牌子', '明日发车　峨眉山一日游　¥98', 'Míngrì fāchē   Éméi Shān yí rì yóu   jiǔshíbā yuán', '(poster) Leaving tomorrow · Mount Emei day trip · ¥98',
  toks('明日|míngrì|tomorrow ; 发车|fāchē|(the bus) departs ; 　 ; 峨眉山|Éméi Shān|Mount Emei ; 一日游|yí rì yóu|one-day tour ; 　 ; ¥98'), BA0 + 0.15, BB0 - 0.05, False),
 ('牌子', '小心猴子。请看好您的：食物、手机、眼镜。', 'Xiǎoxīn hóuzi. Qǐng kānhǎo nín de: shíwù, shǒujī, yǎnjìng.', '(sign) Beware of monkeys. Please keep hold of your: food, phone, glasses.',
  toks('小心|xiǎoxīn|beware of ; 猴子|hóuzi|monkeys ; 。 ; 请|qǐng|please ; 看好|kānhǎo|keep an eye on ; 您的|nín de|your (polite) ; ： ; 食物|shíwù|food ; 、 ; 手机|shǒujī|phone ; 、 ; 眼镜|yǎnjìng|glasses ; 。'),
  BB0 + 0.15, SB0 - 0.1, False),
 (SI, '猴子！素材！', 'Hóuzi! Sùcái!', 'Monkeys! CONTENT!', toks('猴子|hóuzi|monkeys ; ！ ; 素材|sùcái|footage, content ; ！'), L['20'], end_('20', 0.4), False),
 (AN, '……我恨素材。', '…Wǒ hèn sùcái.', '"…I hate content."', toks('…… ; 我|wǒ|I ; 恨|hèn|hate ; 素材|sùcái|footage, content ; 。'), L['21'], end_('21', 0.9), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep05-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第5集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
