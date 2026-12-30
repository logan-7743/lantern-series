# Caption cues for ep06 scene 2 (抢, script rows 1-23).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'抢', '枪', '墙', '看不清', '救命', '连', '都', '换', '追'}
AN, SI, ZH = '安守仁', '刘丝雨', '周师傅'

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
 (ZH, '莫怕！东西拿稳！', 'Mò pà! Dōngxi ná wěn!', "Don't be scared! Hold on to your things!",
  toks("莫|mò|don't (Sichuan for 别) ; 怕|pà|be afraid ; ！ ; 东西|dōngxi|things ; 拿|ná|hold ; 稳|wěn|steady ; ！"), L['02'], L['02'] + wt('02', '它们') - 0.1, False),
 (ZH, '它们只抢，不咬！', 'Tāmen zhǐ qiǎng, bù yǎo!', "They only rob, they don't bite!",
  toks("它们|tāmen|they (animals) ; 只|zhǐ|only ; 抢|qiǎng|to rob, to snatch ; ， ; 不|bù|not ; 咬|yǎo|bite ; ！"), L['02'] + wt('02', '它们') - 0.06, L['02'] + wt('02', '一般') - 0.12, False),
 (ZH, '……一般不咬。', '…Yìbān bù yǎo.', "…Mostly don't bite.", toks('…… ; 一般|yìbān|usually ; 不|bù|not ; 咬|yǎo|bite ; 。'), L['02'] + wt('02', '一般') - 0.08, end_('02', 0.5), False),
 (SI, '玉米举高一点。脸，笑。', 'Yùmǐ jǔ gāo yìdiǎn. Liǎn, xiào.', 'Corn higher. Face: smile.',
  toks('玉米|yùmǐ|corn ; 举高|jǔ gāo|raise ; 一点|yìdiǎn|a bit ; 。 ; 脸|liǎn|face ; ， ; 笑|xiào|smile ; 。'), L['03'], end_('03', 0.5), False),
 (AN, '你好……Ummm……一只猴子。给你。', 'Nǐ hǎo… ummm… yì zhī hóuzi. Gěi nǐ.', 'Hello… ummm… one (zhī) monkey. For you.',
  toks('你好|nǐ hǎo|hello ; …… ; Ummm ; …… ; 一只|yì zhī|one (the right measure word for most animals) ; 猴子|hóuzi|monkey ; 。 ; 给|gěi|to give, for ; 你|nǐ|you ; 。'), L['05'], end_('05', 0.25), False),
 (SI, '连猴子都知道你叫耳光哥。', 'Lián hóuzi dōu zhīdào nǐ jiào Ěrguāng gē.', "Even the monkeys know you're Slap Bro.",
  toks('连|lián|even… ; 猴子|hóuzi|monkeys ; 都|dōu|(goes with 连) ; 知道|zhīdào|know ; 你|nǐ|you ; 叫|jiào|are called ; 耳光哥|Ěrguāng gē|Slap Bro ; 。'), L['07'], end_('07', 0.5), False),
 (AN, '你这个小混蛋！', 'Nǐ zhège xiǎo húndàn!', 'You little SHIT!', toks('你|nǐ|you ; 这个|zhège|this ; 小|xiǎo|little ; 混蛋|húndàn|bastard, shit ; ！'), L['08'], end_('08', 0.55), True),
 (AN, '我的眼镜！丝雨，我看不清！', 'Wǒ de yǎnjìng! Sīyǔ, wǒ kàn bu qīng!', "My glasses! Siyu, I can't see!",
  toks("我的|wǒ de|my ; 眼镜|yǎnjìng|glasses ; ！ ; 丝雨|Sīyǔ|Siyu ; ， ; 我|wǒ|I ; 看不清|kàn bu qīng|can't see clearly ; ！"), L['12'], end_('12', 0.8), False),
 (SI, '别动。这个角度很好。', 'Bié dòng. Zhège jiǎodù hěn hǎo.', "Don't move. This is a great angle.",
  toks("别|bié|don't ; 动|dòng|move ; 。 ; 这个|zhège|this ; 角度|jiǎodù|angle ; 很好|hěn hǎo|very good ; 。"), L['13'], end_('13', 0.3), False),
 (AN, '救命！猴子有枪！', 'Jiùmìng! Hóuzi yǒu qiāng!', 'HELP! The monkey has a GUN!',
  toks('救命|jiùmìng|help! ; ！ ; 猴子|hóuzi|monkey ; 有|yǒu|has ; 枪|qiāng|a gun (he means 抢 qiǎng) ; ！'), L['14'], end_('14', 0.9), False),
 (ZH, '啥子？！枪？！哪只？！', 'Sházi?! Qiāng?! Nǎ zhī?!', 'WHAT?! A gun?! Which one?!',
  toks('啥子|sházi|what (Sichuan for 什么) ; ？！ ; 枪|qiāng|a gun ; ？！ ; 哪只|nǎ zhī|which one (animal) ; ？！'), L['15'], end_('15', 0.3), False),
 (AN, '不是！它……墙了我的眼镜！', 'Bú shì! Tā… qiáng le wǒ de yǎnjìng!', 'No! It… WALLED my glasses!',
  toks('不是|bú shì|no, it is not ; ！ ; 它|tā|it ; …… ; 墙|qiáng|a wall (he means 抢 qiǎng) ; 了|le|(done) ; 我的|wǒ de|my ; 眼镜|yǎnjìng|glasses ; ！'), L['16'], end_('16', 0.3), False),
 (ZH, '是“抢”！三声！', 'Shì "qiǎng"! Sān shēng!', 'It\'s "qiǎng"! Third tone!', toks('是|shì|it is ; “ ; 抢|qiǎng|to rob ; ” ; ！ ; 三声|sān shēng|third tone ; ！'), L['17'], L['17'] + wt('17', '枪') - 0.12, False),
 (ZH, '枪，它没得。墙，在那边。', 'Qiāng, tā méi dé. Qiáng, zài nàbiān.', "A gun, it hasn't got. The wall is over there.",
  toks('枪|qiāng|a gun ; ， ; 它|tā|it ; 没得|méi dé|does not have (Sichuan for 没有) ; 。 ; 墙|qiáng|a wall ; ， ; 在|zài|is at ; 那边|nàbiān|over there ; 。'), L['17'] + wt('17', '枪') - 0.08, end_('17', 0.9), False),
 (ZH, '那只叫老六。莫追，莫喊，', 'Nà zhī jiào Lǎo Liù. Mò zhuī, mò hǎn,', "That one's Number Six. Don't chase, don't shout,",
  toks("那只|nà zhī|that one ; 叫|jiào|is called ; 老六|Lǎo Liù|Number Six ; 。 ; 莫|mò|don't ; 追|zhuī|chase ; ， ; 莫|mò|don't ; 喊|hǎn|shout ; ，"), L['18'], L['18'] + wt('18', '拿') - 0.1, False),
 (ZH, '拿吃的跟它换。听懂没得？', 'ná chī de gēn tā huàn. Tīng dǒng méi dé?', 'trade him food for it. Got it?',
  toks('拿|ná|take ; 吃的|chī de|food ; 跟|gēn|with ; 它|tā|it ; 换|huàn|to swap, trade ; 。 ; 听懂|tīng dǒng|understand ; 没得|méi dé|or not (Sichuan) ; ？'), L['18'] + wt('18', '拿') - 0.06, end_('18', 0.7), False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!', toks('听懂|tīng dǒng|understood ; 了|le|(done) ; ！'), L['19'], end_('19', 1.0), False),
 (SI, '现在，猴子戴眼镜了。', 'Xiànzài, hóuzi dài yǎnjìng le.', 'Well. NOW a monkey wears glasses.',
  toks('现在|xiànzài|now ; ， ; 猴子|hóuzi|monkey ; 戴|dài|to wear ; 眼镜|yǎnjìng|glasses ; 了|le|(a change) ; 。'), L['21'], end_('21', 0.35), False),
 (AN, '站住！把眼镜还给我！', 'Zhànzhù! Bǎ yǎnjìng huán gěi wǒ!', 'STOP! Give me back my glasses!',
  toks('站住|zhànzhù|stop right there ; ！ ; 把|bǎ|(takes the object first) ; 眼镜|yǎnjìng|glasses ; 还给|huán gěi|give back to ; 我|wǒ|me ; ！'), L['22'], end_('22', 0.6), False),
 (SI, '开直播。素材！', 'Kāi zhíbō. Sùcái!', 'Going live. CONTENT!', toks('开|kāi|start ; 直播|zhíbō|live stream ; 。 ; 素材|sùcái|material, content ; ！'), L['23'], end_('23', 0.8), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
