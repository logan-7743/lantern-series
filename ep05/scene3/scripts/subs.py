# Caption cues for ep05 scene 3 (滚滚, script rows 1-21).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'熊猫', '胸毛', '一只', '一头', '摸', '滚滚', '有用', '没意思'}
AN, SI, KP, KID, MUM = '安守仁', '刘丝雨', '饲养员', '小孩', '妈妈'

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
 (SI, '来，跟熊猫打个招呼。', 'Lái, gēn xióngmāo dǎ ge zhāohu.', 'Go on. Say hello to the panda.',
  toks('来|lái|come on ; ， ; 跟|gēn|with, to ; 熊猫|xióngmāo|panda ; 打个招呼|dǎ ge zhāohu|say hello ; 。'), L['03'], end_('03', 0.3), False),
 (AN, '我练了一个星期。熊猫。熊，猫！', 'Wǒ liàn le yí ge xīngqī. Xióngmāo. Xióng, māo!', 'I practised for a week. Panda. PAN, DA!',
  toks('我|wǒ|I ; 练了|liàn le|practised ; 一个星期|yí ge xīngqī|one week ; 。 ; 熊猫|xióngmāo|panda ; 。 ; 熊|xióng|bear (2nd tone) ; ， ; 猫|māo|cat (1st tone) ; ！'),
  L['04'], end_('04', 0.45), False),
 (SI, '……说对了。没意思。', '…Shuō duì le. Méi yìsi.', '…Correct. How boring.',
  toks('…… ; 说|shuō|said ; 对了|duì le|correctly ; 。 ; 没意思|méi yìsi|boring, no fun ; 。'), L['05'], end_('05', 0.5), False),
 (KP, '往后退！不准喂！不准叫它“宝宝”！', 'Wǎng hòu tuì! Bù zhǔn wèi! Bù zhǔn jiào tā "bǎobao"!', 'Get back! No feeding! And nobody calls it "baby"!',
  toks('往后|wǎng hòu|backwards ; 退|tuì|step back ; ！ ; 不准|bù zhǔn|not allowed ; 喂|wèi|to feed ; ！ ; 不准|bù zhǔn|not allowed ; 叫|jiào|to call ; 它|tā|it ; “ ; 宝宝|bǎobao|baby ; ” ; ！'),
  L['06'], end_('06', 0.4), False),
 (AN, '你好！我想摸你的胸毛！', 'Nǐ hǎo! Wǒ xiǎng mō nǐ de xiōngmáo!', "Hi! I'd like to stroke your CHEST HAIR!",
  toks('你好|nǐ hǎo|hello ; ！ ; 我|wǒ|I ; 想|xiǎng|would like to ; 摸|mō|to stroke, touch ; 你的|nǐ de|your ; 胸毛|xiōngmáo|chest hair (he means 熊猫 xióngmāo) ; ！'),
  L['07'], end_('07', 0.5), False),
 (KP, '那个要摸胸毛的老外，退后三米！', 'Nàge yào mō xiōngmáo de lǎowài, tuì hòu sān mǐ!', 'The foreigner who wants to stroke chest hair: three metres back!',
  toks('那个|nàge|that ; 要|yào|wants to ; 摸|mō|stroke ; 胸毛|xiōngmáo|chest hair ; 的|de|(who) ; 老外|lǎowài|foreigner ; ， ; 退后|tuì hòu|step back ; 三米|sān mǐ|three metres ; ！'),
  L['09'], end_('09', 0.7), False),
 (KID, '妈妈！是胸毛叔叔！', 'Māma! Shì xiōngmáo shūshu!', "Mummy! It's Uncle Chest Hair!",
  toks('妈妈|māma|mummy ; ！ ; 是|shì|it is ; 胸毛|xiōngmáo|chest hair ; 叔叔|shūshu|uncle (any grown man) ; ！'), L['10'], end_('10', 0.3), False),
 (MUM, '怎么又是这个变态！我们都到四川了！', 'Zěnme yòu shì zhège biàntài! Wǒmen dōu dào Sìchuān le!', 'THIS pervert again?! We came all the way to Sichuan!',
  toks('怎么|zěnme|how come ; 又是|yòu shì|it is again ; 这个|zhège|this ; 变态|biàntài|pervert ; ！ ; 我们|wǒmen|we ; 都|dōu|even, already ; 到|dào|got to ; 四川|Sìchuān|Sichuan ; 了|le|(done) ; ！'),
  L['11'], end_('11', 0.35), False),
 (AN, '不是！我说的是它！', 'Bú shì! Wǒ shuō de shì tā!', 'No! I meant THAT!',
  toks('不是|bú shì|no, it is not ; ！ ; 我|wǒ|I ; 说的|shuō de|what (I) said ; 是|shì|was ; 它|tā|it ; ！'), L['12'], L['12'] + wt('12', '那') - 0.12, False),
 (AN, '那……Ummm……头熊猫！', 'Nà… Ummm… tóu xióngmāo!', 'That… ummm… head of panda!',
  toks('那|nà|that ; …… ; Ummm ; …… ; 头|tóu|"head of": the measure word for cattle ; 熊猫|xióngmāo|panda ; ！'), L['12'] + wt('12', '那') - 0.06, end_('12', 0.4), False),
 (KID, '是“一只”熊猫！“一头”是牛！', 'Shì "yì zhī" xióngmāo! "Yì tóu" shì niú!', 'It\'s "yì zhī" panda! "Yì tóu" is for COWS!',
  toks('是|shì|it is ; “ ; 一只|yì zhī|one (most animals) ; ” ; 熊猫|xióngmāo|panda ; ！ ; “ ; 一头|yì tóu|one head of (cattle, pigs) ; ” ; 是|shì|is ; 牛|niú|cow ; ！'),
  L['13'], end_('13', 0.5), False),
 (AN, '我叔叔有农场。牛，我会说。', 'Wǒ shūshu yǒu nóngchǎng. Niú, wǒ huì shuō.', 'My uncle has a farm. Cows, I can do.',
  toks('我|wǒ|my ; 叔叔|shūshu|uncle ; 有|yǒu|has ; 农场|nóngchǎng|farm ; 。 ; 牛|niú|cow ; ， ; 我|wǒ|I ; 会|huì|know how to ; 说|shuō|say ; 。'), L['14'], end_('14', 0.4), False),
 (KP, '它叫滚滚。别吵，它在上班。', "Tā jiào Gǔngun. Bié chǎo, tā zài shàngbān.", "Its name is Gungun. Keep it down, it's at work.",
  toks('它|tā|it ; 叫|jiào|is called ; 滚滚|Gǔngun|Gungun, "Rolly" ; 。 ; 别|bié|do not ; 吵|chǎo|make noise ; ， ; 它|tā|it ; 在|zài|(is in the middle of) ; 上班|shàngbān|working, at work ; 。'),
  L['15'], end_('15', 0.6), False),
 (AN, '滚？她又叫我滚？', 'Gǔn? Tā yòu jiào wǒ gǔn?', "Gǔn? She's telling me to get lost, too?",
  toks('滚|gǔn|get lost ; ？ ; 她|tā|she ; 又|yòu|again ; 叫|jiào|tells ; 我|wǒ|me ; 滚|gǔn|to get lost ; ？'), L['16'], end_('16', 0.3), False),
 (SI, '那是它的名字。滚滚。', 'Nà shì tā de míngzi. Gǔngun.', "That's its NAME. Gungun.",
  toks('那|nà|that ; 是|shì|is ; 它的|tā de|its ; 名字|míngzi|name ; 。 ; 滚滚|Gǔngun|Gungun, "Rolly" ; 。'), L['17'], end_('17', 0.6), False),
 (KP, '它一天吃十四个小时，拉四十次。', 'Tā yì tiān chī shísì ge xiǎoshí, lā sìshí cì.', 'It eats fourteen hours a day and craps forty times.',
  toks('它|tā|it ; 一天|yì tiān|in one day ; 吃|chī|eats ; 十四|shísì|14 ; 个 ; 小时|xiǎoshí|hours ; ， ; 拉|lā|to poop (first tone) ; 四十|sìshí|40 ; 次|cì|times ; 。'),
  L['19'], L['19'] + wt('19', '比') - 0.12, False),
 (KP, '比你有用。', 'Bǐ nǐ yǒuyòng.', "It's more use than you are.",
  toks('比|bǐ|compared with ; 你|nǐ|you ; 有用|yǒuyòng|useful ; 。'), L['19'] + wt('19', '比') - 0.06, end_('19', 0.5), False),
 (SI, '吃了睡，睡了拉，两千万粉丝。', 'Chī le shuì, shuì le lā, liǎng qiān wàn fěnsī.', 'Eat, sleep, crap. Twenty million followers.',
  toks('吃了|chī le|having eaten ; 睡|shuì|sleep ; ， ; 睡了|shuì le|having slept ; 拉|lā|poop ; ， ; 两千万|liǎng qiān wàn|20 million ; 粉丝|fěnsī|followers ; 。'),
  L['20'], L['20'] + wt('20', '我') - 0.15, False),
 (SI, '我也想当熊猫。', 'Wǒ yě xiǎng dāng xióngmāo.', 'I want to be a panda.',
  toks('我|wǒ|I ; 也|yě|too ; 想|xiǎng|want to ; 当|dāng|be, work as ; 熊猫|xióngmāo|panda ; 。'), L['20'] + wt('20', '我') - 0.08, end_('20', 0.5), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep05-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第5集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
