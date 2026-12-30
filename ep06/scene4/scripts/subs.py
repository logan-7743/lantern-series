# Caption cues for ep06 scene 4 (缆车, script rows 1-18).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'缆车', '烂车', '师傅', '游客', '被', '熊猫', '摄像头', '快'}
AN, SH, PA, CC, MUM = '安守仁', '瘦哥', '胖哥', '缆车师傅', '妈妈'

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
 (AN, '你们好！你们也是游客吗？', 'Nǐmen hǎo! Nǐmen yě shì yóukè ma?', 'Hi there! Are you tourists as well?',
  toks('你们|nǐmen|you (plural) ; 好|hǎo|good, hello ; ！ ; 你们|nǐmen|you (plural) ; 也|yě|also ; 是|shì|to be ; 游客|yóukè|tourist ; 吗|ma|(question) ; ？'), L['02'], end_('02', 0.6), False),
 (SH, '……是。游客。我们喜欢熊猫。', '…Shì. Yóukè. Wǒmen xǐhuan xióngmāo.', '…Yes. Tourists. We like pandas.',
  toks('…… ; 是|shì|yes, to be ; 。 ; 游客|yóukè|tourist ; 。 ; 我们|wǒmen|we ; 喜欢|xǐhuan|to like ; 熊猫|xióngmāo|panda ; 。'), L['03'], end_('03', 0.5), False),
 (CC, '欢迎乘坐缆车。全程十二分钟。', "Huānyíng chéngzuò lǎnchē. Quánchéng shí'èr fēnzhōng.", 'Welcome aboard the cable car. The ride takes twelve minutes.',
  toks("欢迎|huānyíng|welcome ; 乘坐|chéngzuò|to ride (formal) ; 缆车|lǎnchē|cable car ; 。 ; 全程|quánchéng|the whole trip ; 十二|shí'èr|twelve ; 分钟|fēnzhōng|minutes ; 。"), L['04'], at('04', 5), False),
 (CC, '请不要喂猴子。', 'Qǐng búyào wèi hóuzi.', 'Please do not feed the monkeys.',
  toks('请|qǐng|please ; 不要|búyào|do not ; 喂|wèi|to feed ; 猴子|hóuzi|monkey ; 。'), at('04', 5), end_('04', 0.6), False),
 (AN, '师傅！这个烂车，能快一点吗？', 'Shīfu! Zhège làn chē, néng kuài yìdiǎn ma?', 'Driver! Can this piece-of-junk car go any faster?',
  toks('师傅|shīfu|driver, skilled worker (polite) ; ！ ; 这个|zhège|this ; 烂车|làn chē|piece-of-junk car ; ， ; 能|néng|can ; 快|kuài|fast ; 一点|yìdiǎn|a bit ; 吗|ma|(question) ; ？'), L['05'], end_('05', 0.25), False),
 (CC, '烂车？！去年才换的！', 'Làn chē?! Qùnián cái huàn de!', 'JUNK car?! It was replaced LAST YEAR!',
  toks('烂车|làn chē|piece-of-junk car ; ？！ ; 去年|qùnián|last year ; 才|cái|only just ; 换|huàn|to replace ; 的|de|(emphasis) ; ！'), L['06'], at('06', 6), False),
 (CC, '是缆车！三声！', 'Shì lǎnchē! Sān shēng!', "It's lǎn-chē! Third tone!",
  toks('是|shì|it is ; 缆车|lǎnchē|cable car ; ！ ; 三声|sān shēng|third tone ; ！'), at('06', 6), end_('06', 0.4), False),
 (CC, '再说一次，我就停在这儿。', 'Zài shuō yí cì, wǒ jiù tíng zài zhèr.', 'Say it once more and I stop it right here.',
  toks('再|zài|again ; 说|shuō|to say ; 一次|yí cì|one time ; ， ; 我|wǒ|I ; 就|jiù|then ; 停|tíng|to stop ; 在|zài|at ; 这儿|zhèr|here ; 。'), L['07'], end_('07', 0.7), False),
 (PA, '请问……你的胸毛，在哪里？', 'Qǐngwèn… nǐ de xiōngmáo, zài nǎlǐ?', 'Excuse me… your chest hair. Where is it?',
  toks('请问|qǐngwèn|excuse me, may I ask ; …… ; 你的|nǐ de|your ; 胸毛|xiōngmáo|chest hair ; ， ; 在|zài|to be at ; 哪里|nǎlǐ|where ; ？'), L['08'], end_('08', 0.6), False),
 (AN, '是“熊猫”。熊，二声。猫，一声。', 'Shì "xióngmāo". Xióng, èr shēng. Māo, yī shēng.', 'It\'s "xióngmāo". Xióng, second tone. Māo, first tone.',
  toks('是|shì|it is ; “ ; 熊猫|xióngmāo|panda ; ” ; 。 ; 熊|xióng|bear ; ， ; 二声|èr shēng|second tone ; 。 ; 猫|māo|cat ; ， ; 一声|yī shēng|first tone ; 。'), L['09'], at('09', 8, -0.1), False),
 (AN, '在成都。', 'Zài Chéngdū.', "They're in Chengdu.",
  toks('在|zài|to be at ; 成都|Chéngdū|Chengdu ; 。'), at('09', 8, -0.1), end_('09', 0.5), False),
 (SH, '你的眼镜呢？', 'Nǐ de yǎnjìng ne?', 'And your glasses?',
  toks('你的|nǐ de|your ; 眼镜|yǎnjìng|glasses ; 呢|ne|what about ; ？'), L['10'], end_('10', 0.5), False),
 (AN, '被猴子抢了。抢，三声。', 'Bèi hóuzi qiǎng le. Qiǎng, sān shēng.', 'Robbed. By a monkey. Qiǎng, third tone.',
  toks('被|bèi|by (something done to you) ; 猴子|hóuzi|monkey ; 抢|qiǎng|to rob, to snatch ; 了|le|(done) ; 。 ; 抢|qiǎng|to rob, to snatch ; ， ; 三声|sān shēng|third tone ; 。'), L['11'], end_('11', 0.5), False),
 (PA, '他看不见。现在打他？', 'Tā kàn bu jiàn. Xiànzài dǎ tā?', "He can't see. Do we hit him now?",
  toks('他|tā|he ; 看不见|kàn bu jiàn|cannot see ; 。 ; 现在|xiànzài|now ; 打|dǎ|to hit ; 他|tā|him ; ？'), L['13'], end_('13', 0.35), False),
 (SH, '有摄像头。', 'Yǒu shèxiàngtóu.', "There's a camera.",
  toks('有|yǒu|there is ; 摄像头|shèxiàngtóu|security camera ; 。'), L['14'], end_('14', 0.4), False),
 (CC, '我也听得见。', 'Wǒ yě tīng de jiàn.', 'I can hear you, too.',
  toks('我|wǒ|I ; 也|yě|also ; 听得见|tīng de jiàn|can hear ; 。'), L['15'], end_('15', 0.8), False),
 (MUM, '你爸说九百美元的机票，你那边今晚十二点截止。你说一声就行。', "Nǐ bà shuō jiǔbǎi měiyuán de jīpiào, nǐ nàbiān jīnwǎn shí'èr diǎn jiézhǐ. Nǐ shuō yì shēng jiù xíng.", '(text message) "Dad says the $900 fare ends at midnight your time. Just say the word."',
  toks("你爸|nǐ bà|your dad ; 说|shuō|to say ; 九百|jiǔbǎi|nine hundred ; 美元|měiyuán|US dollars ; 的 ; 机票|jīpiào|plane ticket ; ， ; 你那边|nǐ nàbiān|where you are ; 今晚|jīnwǎn|tonight ; 十二点|shí'èr diǎn|twelve o'clock ; 截止|jiézhǐ|to end, to close ; 。 ; 你|nǐ|you ; 说一声|shuō yì shēng|say the word ; 就行|jiù xíng|is enough ; 。"), MSG0 + 0.55, PAGE0 - 0.04, False),
 (AN, '……妈，我连山都看不见。', '…Mā, wǒ lián shān dōu kàn bu jiàn.', '"…Mom, I can\'t even see the mountain."',
  toks('…… ; 妈|mā|Mom ; ， ; 我|wǒ|I ; 连|lián|even ; 山|shān|mountain ; 都|dōu|(goes with 连) ; 看不见|kàn bu jiàn|cannot see ; 。'), L['17'], end_('17', 0.9), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
