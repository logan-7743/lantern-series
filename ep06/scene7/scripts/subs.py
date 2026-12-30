# Caption cues for ep06 scene 7 (踢馆, script rows 1-22).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'踢馆', '打赌', '挨打', '师父', '师傅', '回合', '试用', '免费'}
AN, SI, BAI, TL, LY = '安守仁', '刘丝雨', '白师父', '铁兰', '陆野'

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

X2, X4, X5, X6, X7, X8, X9, X12, X13, X13B, X14, X15, X19, X20, X21 = (at('02', 6), at('04', 4), at('05', 5), at('06', 3), at('07', 4), at('08', 6), at('09', 7), at('12', 7), at('13', 9), at('13', 11), at('14', 7), at('15', 5), at('19', 3), at('20', 7), at('21', 3))
X3A, X3B = at('03', 5), at('03', 10)
C = [
 (SI, '师父，跟我们合作吧。包吃包住！', 'Shīfu, gēn wǒmen hézuò ba. Bāo chī bāo zhù!', 'Master, come and work with us. Food and a bed included!',
  toks("师父|shīfu|master, teacher ; ， ; 跟|gēn|with ; 我们|wǒmen|us ; 合作|hézuò|to work together ; 吧|ba|(suggestion) ; 。 ; 包|bāo|to include ; 吃|chī|food ; 包|bāo|to include ; 住|zhù|lodging ; ！"), L['01'], end_('01', 0.4)),
 (AN, '没人敢跟我们合作。', 'Méi rén gǎn gēn wǒmen hézuò.', 'Nobody dares work with us.',
  toks('没人|méi rén|nobody ; 敢|gǎn|to dare ; 跟|gēn|with ; 我们|wǒmen|us ; 合作|hézuò|to work together ; 。'), L['02'], X2),
 (AN, 'Rex有黑名单。', 'Rex yǒu hēimíngdān.', 'Rex has a blacklist.',
  toks('Rex|Rex|the owner of the GFC ; 有|yǒu|to have ; 黑名单|hēimíngdān|blacklist ; 。'), X2, end_('02', 0.4)),
 (TL, '那个名单我看过。', 'Nàge míngdān wǒ kànguo.', "I've read that list.",
  toks('那个|nàge|that ; 名单|míngdān|list of names ; 我|wǒ|I ; 看过|kànguo|have seen ; 。'), L['03'], X3A),
 (TL, '写的是“不准合作”。', 'Xiě de shì, bù zhǔn hézuò.', 'It says "no working with him".',
  toks('写的|xiě de|what is written ; 是|shì|is ; “ ; 不准|bù zhǔn|not allowed ; 合作|hézuò|to work together ; ” ; 。'), X3A, X3B),
 (TL, '没写“不准打他”。', 'Méi xiě, bù zhǔn dǎ tā.', 'It doesn\'t say "no hitting him".',
  toks('没写|méi xiě|did not write ; “ ; 不准|bù zhǔn|not allowed ; 打|dǎ|to hit ; 他|tā|him ; ” ; 。'), X3B, end_('03', 0.35)),
 (BAI, '打上门，不叫合作。', 'Dǎ shàng mén, bú jiào hézuò.', "Walking in to fight isn't working together.",
  toks('打上门|dǎ shàng mén|to come to the door for a fight ; ， ; 不叫|bú jiào|is not called ; 合作|hézuò|to work together ; 。'), L['04'], X4),
 (BAI, '叫，踢馆！', 'Jiào, tīguǎn!', "It's called tīguǎn!",
  toks('叫|jiào|to be called ; ， ; 踢馆|tīguǎn|to challenge another school ; ！'), X4, end_('04', 0.8)),
 (AN, '踢……馆？踢房子？', 'Tī, guǎn? Tī fángzi?', 'Kick… the gym? Kick a BUILDING?',
  toks('踢|tī|to kick ; …… ; 馆|guǎn|a hall, a building ; ？ ; 踢|tī|to kick ; 房子|fángzi|house ; ？'), L['05'], X5),
 (AN, '我的脚会疼。', 'Wǒ de jiǎo huì téng.', "That's going to hurt my foot.",
  toks('我的|wǒ de|my ; 脚|jiǎo|foot ; 会|huì|will ; 疼|téng|to hurt ; 。'), X5, end_('05', 0.3)),
 (BAI, '规矩。一个回合。', 'Guīju. Yí ge huíhé.', 'The rules: one round.',
  toks('规矩|guīju|the rules, the custom ; 。 ; 一个|yí ge|one ; 回合|huíhé|a round ; 。'), L['06'], X6),
 (BAI, '你还站着，他们就试用你的灯。一个月。', 'Nǐ hái zhànzhe, tāmen jiù shìyòng nǐ de dēng. Yí ge yuè.', "If you're still standing, they try your Lantern. For a month.",
  toks('你|nǐ|you ; 还|hái|still ; 站着|zhànzhe|standing ; ， ; 他们|tāmen|they ; 就|jiù|then ; 试用|shìyòng|to try out ; 你的|nǐ de|your ; 灯|dēng|lamp (Lantern) ; 。 ; 一个月|yí ge yuè|one month ; 。'), X6, end_('06', 0.4)),
 (SI, '不是合同，是打赌。', 'Bú shì hétong, shì dǎdǔ.', 'Not a contract. A bet.',
  toks('不是|bú shì|is not ; 合同|hétong|contract ; ， ; 是|shì|is ; 打赌|dǎdǔ|to bet ; 。'), L['07'], X7),
 (SI, '愿赌服输，Rex管不了。', 'Yuàn dǔ fú shū, Rex guǎn bu liǎo.', "And a bet's a bet: Rex can't touch it.",
  toks("愿赌服输|yuàn dǔ fú shū|you lose the bet, you pay up ; ， ; Rex|Rex|the owner of the GFC ; 管不了|guǎn bu liǎo|has no say over it ; 。"), X7, end_('07', 0.7)),
 (TL, '而且，Rex喜欢看你挨打。', 'Érqiě, Rex xǐhuan kàn nǐ ái dǎ.', 'Besides, Rex likes watching you get hit.',
  toks('而且|érqiě|besides ; ， ; Rex|Rex|the owner of the GFC ; 喜欢|xǐhuan|to like ; 看|kàn|to watch ; 你|nǐ|you ; 挨打|ái dǎ|to take a beating ; 。'), L['08'], X8),
 (TL, '他不会拦。', 'Tā bú huì lán.', "He won't stop it.",
  toks('他|tā|he ; 不会|bú huì|will not ; 拦|lán|to stop, to block ; 。'), X8, end_('08', 0.35)),
 (BAI, '可是，踢馆要报师父的名字。', 'Kěshì, tīguǎn yào bào shīfu de míngzi.', "But when you tīguǎn you give your master's name at the door.",
  toks('可是|kěshì|but ; ， ; 踢馆|tīguǎn|to challenge another school ; 要|yào|must ; 报|bào|to announce ; 师父|shīfu|master, teacher ; 的|de|(possessive) ; 名字|míngzi|name ; 。'), L['09'], X9),
 (BAI, '你师父，是谁？', 'Nǐ shīfu, shì shéi?', "Who's your master?",
  toks('你|nǐ|you(r) ; 师父|shīfu|master, teacher ; ， ; 是|shì|is ; 谁|shéi|who ; ？'), X9, end_('09', 0.5)),
 (AN, '那，你当我的师父，好吗？', 'Nà, nǐ dāng wǒ de shīfu, hǎo ma?', 'Then… would you be my master?',
  toks('那|nà|then ; ， ; 你|nǐ|you ; 当|dāng|to act as, to be ; 我的|wǒ de|my ; 师父|shīfu|master, teacher ; ， ; 好吗|hǎo ma|all right? ; ？'), L['10'], end_('10', 0.4)),
 (BAI, '不当。我退休了。', 'Bù dāng. Wǒ tuìxiū le.', "No. I'm retired.",
  toks('不|bù|not ; 当|dāng|to act as, to be ; 。 ; 我|wǒ|I ; 退休|tuìxiū|to retire ; 了|le|(done) ; 。'), L['11'], end_('11', 0.8)),
 (TL, '师父。Rex在电视上说过，', 'Shīfu. Rex zài diànshì shang shuōguo,', 'Master. Rex said on television',
  toks('师父|shīfu|master, teacher ; 。 ; Rex|Rex|the owner of the GFC ; 在|zài|on ; 电视上|diànshì shang|on television ; 说过|shuōguo|once said ; ，'), L['12'], X12),
 (TL, '功夫，是跳舞。', 'Gōngfu, shì tiàowǔ.', 'that kung fu is dancing.',
  toks('功夫|gōngfu|kung fu ; ， ; 是|shì|is ; 跳舞|tiàowǔ|to dance ; 。'), X12, end_('12', 0.6)),
 (BAI, '……会打的人很多。会摔的，很少。', 'Huì dǎ de rén, hěn duō. Huì shuāi de, hěn shǎo.', 'Plenty of people can hit. Very few can fall.',
  toks('…… ; 会|huì|can, to know how ; 打|dǎ|to hit ; 的|de|(who) ; 人|rén|people ; 很多|hěn duō|many ; 。 ; 会|huì|can, to know how ; 摔|shuāi|to take a fall ; 的|de|(who) ; ， ; 很少|hěn shǎo|few ; 。'), L['13'], X13),
 (BAI, '十二级台阶，他自己站起来了。', "Shí'èr jí táijiē, tā zìjǐ zhàn qǐlai le.", 'Twelve steps, and he got up on his own.',
  toks("十二|shí'èr|twelve ; 级|jí|(for steps) ; 台阶|táijiē|stairs ; ， ; 他|tā|he ; 自己|zìjǐ|by himself ; 站起来|zhàn qǐlai|to stand up ; 了|le|(done) ; 。"), X13, end_('13', 0.5)),
 (BAI, '好。我教。包吃包住。', 'Hǎo. Wǒ jiāo. Bāo chī bāo zhù.', "Fine. I'll teach. Food and a bed.",
  toks('好|hǎo|fine ; 。 ; 我|wǒ|I ; 教|jiāo|to teach ; 。 ; 包|bāo|to include ; 吃|chī|food ; 包|bāo|to include ; 住|zhù|lodging ; 。'), L['14'], X14),
 (BAI, '还有，叫我师父。', 'Hái yǒu, jiào wǒ shīfu.', 'And you call me shīfu.',
  toks('还有|hái yǒu|also ; ， ; 叫|jiào|to call ; 我|wǒ|me ; 师父|shīfu|master, teacher ; 。'), X14, end_('14', 0.25)),
 (BAI, '这是修水管的，师傅。', 'Zhè shì xiū shuǐguǎn de, shīfu.', "That's shīfu the plumber.",
  toks('这是|zhè shì|this is ; 修|xiū|to repair ; 水管|shuǐguǎn|water pipe ; 的|de|(one who) ; ， ; 师傅|shīfu|"boss": a skilled worker ; 。'), L['15'], X15),
 (BAI, '我是，师父。父亲的，父。', 'Wǒ shì, shīfu. Fùqīn de, fù.', 'I am shīfu the master. Fù as in father.',
  toks('我|wǒ|I ; 是|shì|am ; ， ; 师父|shīfu|master, teacher ; 。 ; 父亲|fùqīn|father ; 的|de|(possessive) ; ， ; 父|fù|father ; 。'), X15, end_('15', 0.4)),
 (AN, '……所以我叫你“爸爸”？', '…Suǒyǐ wǒ jiào nǐ "bàba"?', '…So I call you DADDY?',
  toks('…… ; 所以|suǒyǐ|so ; 我|wǒ|I ; 叫|jiào|to call ; 你|nǐ|you ; “ ; 爸爸|bàba|daddy ; ” ; ？'), L['16'], end_('16', 0.6), True),
 (BAI, '一日为师，终身为父。', 'Yí rì wéi shī, zhōngshēn wéi fù.', 'A teacher for one day is a father for life.',
  toks('一日为师|yí rì wéi shī|a teacher for one day ; ， ; 终身为父|zhōngshēn wéi fù|a father for life ; 。'), L['17'], end_('17', 0.6)),
 (SI, '（别叫。）', '(Bié jiào.)', "(silently) Don't.",
  toks("（ ; 别|bié|don't ; 叫|jiào|to call (him that) ; 。 ; ）"), MOU17 - 0.1, MOU17 + 1.1),
 (BAI, '第一课。免费。', 'Dì yī kè. Miǎnfèi.', 'Lesson one. Free.',
  toks('第一|dì yī|first ; 课|kè|lesson ; 。 ; 免费|miǎnfèi|free of charge ; 。'), L['18'], WHITE - 0.02),
 (LY, '耳光哥！一万三千六！', 'Ěrguāng gē! Yí wàn sānqiān liù!', 'SLAP BRO! Thirteen thousand six!',
  toks('耳光|ěrguāng|a slap in the face ; 哥|gē|brother ; ！ ; 一万三千六|yí wàn sānqiān liù|13,600 ; ！'), L['19'], X19),
 (LY, '等一下。你是我爷爷的偶像！', 'Děng yíxià. Nǐ shì wǒ yéye de ǒuxiàng!', "…Hang on. You're my GRANDPA's idol!",
  toks('等一下|děng yíxià|wait a moment ; 。 ; 你|nǐ|you ; 是|shì|are ; 我|wǒ|my ; 爷爷|yéye|grandfather (dad\'s side) ; 的|de|(possessive) ; 偶像|ǒuxiàng|idol ; ！'), X19, end_('19', 0.5)),
 (BAI, '下个星期，他去踢你的馆。', 'Xià ge xīngqī, tā qù tī nǐ de guǎn.', 'Next week he comes to kick your gym.',
  toks('下个|xià ge|next ; 星期|xīngqī|week ; ， ; 他|tā|he ; 去|qù|to go ; 踢|tī|to kick, to challenge ; 你的|nǐ de|your ; 馆|guǎn|gym, school ; 。'), L['20'], X20),
 (BAI, '我也去。', 'Wǒ yě qù.', "And I'm coming with him.",
  toks('我|wǒ|I ; 也|yě|also ; 去|qù|to go ; 。'), X20, end_('20', 0.5)),
 (TL, '一家一家踢。', 'Yì jiā yì jiā tī.', 'Gym by gym.',
  toks('一家一家|yì jiā yì jiā|one place after another ; 踢|tī|to kick, to challenge ; 。'), L['21'], X21),
 (TL, '踢到我那儿，我亲自打你。', 'Tī dào wǒ nàr, wǒ qīnzì dǎ nǐ.', "And when you get to mine, I'll hit you myself.",
  toks('踢|tī|to kick, to challenge ; 到|dào|until, as far as ; 我那儿|wǒ nàr|my place ; ， ; 我|wǒ|I ; 亲自|qīnzì|personally ; 打|dǎ|to hit ; 你|nǐ|you ; 。'), X21, end_('21', 0.6)),
 (AN, '……听懂了。', '…Tīng dǒng le.', '…Got it.',
  toks('…… ; 听懂|tīng dǒng|to hear and understand ; 了|le|(done) ; 。'), L['22'], end_('22', 1.0)),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene7', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第七场 (scene 7)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
