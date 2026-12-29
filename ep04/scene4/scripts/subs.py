# Caption cues for ep04 scene 4 (妈妈, script rows 1-21).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'眼镜', '客户', '单程', '坏了', '修', '修好了', '活了', '签证'}
AN, MUM, PC, DENG = '安守仁', '妈妈', '电脑', '灯'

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
 (PC, '提醒：签证到期，还有47天', 'Tíxǐng: qiānzhèng dàoqī, hái yǒu 47 tiān', '(reminder) Visa expires in 47 days',
  toks('提醒|tíxǐng|reminder ; ： ; 签证|qiānzhèng|visa ; 到期|dàoqī|expires ; ， ; 还有|hái yǒu|still have ; 47|sìshíqī|47 ; 天|tiān|days'), REM + 0.25, RING0 - 0.1, False),
 (PC, '来电：妈妈，视频通话', 'Láidiàn: Māma, shìpín tōnghuà', '(incoming video call) Mom',
  toks('来电|láidiàn|incoming call ; ： ; 妈妈|māma|Mom ; ， ; 视频|shìpín|video ; 通话|tōnghuà|call'), RING0 + 0.3, CALL0 - 0.1, False),
 (MUM, '洛根？宝贝，我只看得见你的额头。', 'Luògēn? Bǎobèi, wǒ zhǐ kàn de jiàn nǐ de étóu.', '"Logan? Honey, all I can see is your forehead."',
  toks('洛根|Luògēn|Logan ; ？ ; 宝贝|bǎobèi|honey ; ， ; 我|wǒ|I ; 只|zhǐ|only ; 看得见|kàn de jiàn|can see ; 你的|nǐ de|your ; 额头|étóu|forehead ; 。'), L['03'], end_('03', 0.4), True),
 (AN, '这是……礼貌。这边都这样。', 'Zhè shì… lǐmào. Zhèbiān dōu zhèyàng.', '"It\'s a… respect thing. Over here."',
  toks('这|zhè|this ; 是|shì|is ; …… ; 礼貌|lǐmào|politeness, manners ; 。 ; 这边|zhèbiān|over here ; 都|dōu|all ; 这样|zhèyàng|like this ; 。'), L['04'], end_('04', 0.4), True),
 (MUM, '你叔叔问你好。', 'Nǐ shūshu wèn nǐ hǎo.', '"Your uncle says hi."',
  toks('你|nǐ|your ; 叔叔|shūshu|uncle ; 问|wèn|ask ; 你|nǐ|you ; 好|hǎo|well (问…好 = say hi to) ; 。'), L['05'], at('05', 'So', -0.2), True),
 (MUM, '那头牛也是。', 'Nà tóu niú yě shì.', '"So does the cow."',
  toks('那|nà|that ; 头|tóu|(measure word for cattle) ; 牛|niú|cow ; 也|yě|also ; 是|shì|does ; 。'), at('05', 'So', -0.1), end_('05', 0.7), True),
 (AN, '妈，我不是在那个农场长大的。', 'Mā, wǒ bú shì zài nàge nóngchǎng zhǎng dà de.', '"Mom. I did NOT grow up on that farm."',
  toks('妈|mā|Mom ; ， ; 我|wǒ|I ; 不是|bú shì|did not ; 在|zài|on, at ; 那个|nàge|that ; 农场|nóngchǎng|farm ; 长大|zhǎng dà|grow up ; 的|de|(emphasis) ; 。'), L['06'], end_('06', 0.4), True),
 (MUM, '没人说你是，宝贝。', 'Méi rén shuō nǐ shì, bǎobèi.', '"Nobody said you did, sweetie."',
  toks('没人|méi rén|nobody ; 说|shuō|said ; 你|nǐ|you ; 是|shì|did ; ， ; 宝贝|bǎobèi|sweetie ; 。'), L['07'], at('07', "How's", -0.2), True),
 (MUM, '公司怎么样？', 'Gōngsī zěnmeyàng?', '"How\'s the company?"',
  toks('公司|gōngsī|company ; 怎么样|zěnmeyàng|how is it ; ？'), at('07', "How's", -0.1), L['07'] + wt('07', "How's", 1) - 0.2, True),
 (MUM, '那个女孩呢……“西有”？', 'Nàge nǚhái ne… "Xī yǒu"?', '"How\'s that girl… See-you?"',
  toks('那个|nàge|that ; 女孩|nǚhái|girl ; 呢|ne|(and what about) ; …… ; “ ; 西有|Xī yǒu|"See-you" (her try at 丝雨) ; ” ; ？'), L['07'] + wt('07', "How's", 1) - 0.1, end_('07', 0.3), True),
 (AN, '是“丝雨”。一声，三声。', 'Shì "Sīyǔ". Yī shēng, sān shēng.', 'It\'s "Sīyǔ". First tone, third tone.',
  toks('是|shì|it is ; “ ; 丝雨|Sīyǔ|Siyu ; ” ; 。 ; 一声|yī shēng|first tone ; ， ; 三声|sān shēng|third tone ; 。'), L['08'], end_('08', 0.5), False),
 (AN, '公司很好。我们……在两个客户之间。', 'Gōngsī hěn hǎo. Wǒmen… zài liǎng ge kèhù zhījiān.', '"Company\'s great. We\'re… between clients."',
  toks('公司|gōngsī|company ; 很好|hěn hǎo|great ; 。 ; 我们|wǒmen|we ; …… ; 在|zài|are ; 两个|liǎng ge|two ; 客户|kèhù|client ; 之间|zhījiān|between ; 。'), L['09'], end_('09', 0.4), True),
 (MUM, '你爸找到一张机票。', 'Nǐ bà zhǎodào yì zhāng jīpiào.', '"Your dad found a flight."',
  toks('你|nǐ|your ; 爸|bà|dad ; 找到|zhǎodào|found ; 一张|yì zhāng|one (flat thing) ; 机票|jīpiào|plane ticket ; 。'), L['10'], at('10', 'One', -0.2), True),
 (MUM, '单程，九百美元。', 'Dānchéng, jiǔbǎi měiyuán.', '"One way. Nine hundred dollars."',
  toks('单程|dānchéng|one way ; ， ; 九百|jiǔbǎi|nine hundred ; 美元|měiyuán|US dollars ; 。'), at('10', 'One', -0.1), at('10', "We'd", -0.2), True),
 (MUM, '我们出钱。你说一声就行。', 'Wǒmen chū qián. Nǐ shuō yì shēng jiù xíng.', '"We\'d pay, honey. Just say the word."',
  toks('我们|wǒmen|we ; 出钱|chū qián|pay ; 。 ; 你|nǐ|you ; 说一声|shuō yì shēng|say the word ; 就|jiù|then ; 行|xíng|fine ; 。'), at('10', "We'd", -0.1), end_('10', 0.4), True),
 (AN, '……我很好，妈。我得挂了。爱你。', '…Wǒ hěn hǎo, mā. Wǒ děi guà le. Ài nǐ.', '"…I\'m good, Mom. I gotta go. Love you."',
  toks('…… ; 我|wǒ|I ; 很好|hěn hǎo|am good ; ， ; 妈|mā|Mom ; 。 ; 我|wǒ|I ; 得|děi|have to ; 挂|guà|hang up ; 了|le|(now) ; 。 ; 爱|ài|love ; 你|nǐ|you ; 。'), L['11'], end_('11', 0.35), True),
 (MUM, '爱你。替我问“西有”好。', 'Ài nǐ. Tì wǒ wèn "Xī yǒu" hǎo.', '"Love you. Say hi to See-you."',
  toks('爱|ài|love ; 你|nǐ|you ; 。 ; 替|tì|for, on behalf of ; 我|wǒ|me ; 问|wèn|ask ; “ ; 西有|Xī yǒu|"See-you" ; ” ; 好|hǎo|well (say hi) ; 。'), L['12'], at('12', 'And', -0.2), True),
 (MUM, '记得戴眼镜，你老眯眼。', 'Jìde dài yǎnjìng, nǐ lǎo mī yǎn.', '"And wear your glasses, you squint."',
  toks('记得|jìde|remember to ; 戴|dài|wear (glasses, hats) ; 眼镜|yǎnjìng|glasses ; ， ; 你|nǐ|you ; 老|lǎo|always ; 眯眼|mī yǎn|squint ; 。'), at('12', 'And', -0.1), end_('12', 0.4), True),
 (AN, '灯死了。', 'Dēng sǐ le.', '(thinking) "Lantern\'s dead."',
  toks('灯|Dēng|Lantern (the lamp) ; 死了|sǐ le|dead ; 。'), L['14a'], end_('14a', 0.35), True),
 (AN, '……不对。东西不说“死了”。', '…Bú duì. Dōngxi bù shuō "sǐ le".', '(thinking) "…No. Things don\'t die."',
  toks('…… ; 不对|bú duì|no, wrong ; 。 ; 东西|dōngxi|things ; 不|bù|not ; 说|shuō|say ; “ ; 死了|sǐ le|dead ; ” ; 。'), L['14b'], end_('14b', 0.3), True),
 (AN, '灯坏了。', 'Dēng huài le.', '(thinking) "Lantern\'s BROKEN."',
  toks('灯|Dēng|Lantern ; 坏了|huài le|broken ; 。'), L['14c'], at('14c', 'And', -0.15), True),
 (AN, '坏了，就能修。', 'Huài le, jiù néng xiū.', '(thinking) "And broken, I can fix."',
  toks('坏了|huài le|broken ; ， ; 就|jiù|then ; 能|néng|can ; 修|xiū|repair, fix ; 。'), at('14c', 'And', -0.05), end_('14c', 0.7), True),
 (DENG, '你好，守仁。', 'Nǐ hǎo, Shǒurén.', '(HUD text) Hello, Shouren.',
  toks('你好|nǐ hǎo|hello ; ， ; 守仁|Shǒurén|Shouren (Logan\'s Chinese name) ; 。'), HELLO + 0.2, ALIVE0 - 0.08, False),
 (AN, '灯！你活了！', 'Dēng! Nǐ huó le!', "Lantern! You're alive!",
  toks('灯|Dēng|Lantern ; ！ ; 你|nǐ|you ; 活了|huó le|came to life ; ！'), L['18'], end_('18', 0.5), False),
 (DENG, '东西不说“活了”。说“修好了”。', 'Dōngxi bù shuō "huó le". Shuō "xiū hǎo le".', '(HUD text) Things don\'t "come alive". Say "fixed".',
  toks('东西|dōngxi|things ; 不|bù|not ; 说|shuō|say ; “ ; 活了|huó le|came to life ; ” ; 。 ; 说|shuō|say ; “ ; 修好了|xiū hǎo le|fixed, repaired ; ” ; 。'), TYPE19 + 0.4, L20_0 - 0.1, False),
 (AN, '……是她教你的。', '…Shì tā jiāo nǐ de.', '"…She\'s been training you."',
  toks('…… ; 是|shì|it was ; 她|tā|she ; 教|jiāo|taught ; 你|nǐ|you ; 的|de|(emphasis) ; 。'), L['20'], end_('20', 0.5), True),
 (DENG, '椅子，预测：会响，99%', 'Yǐzi, yùcè: huì xiǎng, 99%', '(HUD text) Chair. Prediction: it will squeak. 99%',
  toks('椅子|yǐzi|chair ; ， ; 预测|yùcè|prediction ; ： ; 会|huì|will ; 响|xiǎng|make a noise ; ， ; 99%'), TAG21 + 0.25, STAT0 - 0.05, False),
 (AN, '……谢谢提醒。', '…Xièxie tíxǐng.', '"…Thanks for the reminder."',
  toks('…… ; 谢谢|xièxie|thanks ; 提醒|tíxǐng|reminder, to remind ; 。'), L['21'], end_('21', 0.4), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep04-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第4集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
