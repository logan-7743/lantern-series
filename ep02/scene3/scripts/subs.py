# Caption cues for ep02 scene 3 (Rex at the door, script lines 1-25).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'帽子', '信封', '八千八', '吉利', '买', '卖', '麻烦', '完蛋'}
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

C = [
 (REX, '洛根！我是你的粉丝。大粉丝。', 'Luògēn! Wǒ shì nǐ de fěnsī. Dà fěnsī.', '"Logan! Big fan. BIG fan."',
  toks('洛根|Luògēn|Logan ; ！ ; 我|wǒ|I ; 是|shì|am ; 你的|nǐ de|your ; 粉丝|fěnsī|fan ; 。 ; 大|dà|big ; 粉丝|fěnsī|fan ; 。'), L['03'], end_('03', 0.7), True),
 (AN, '……你怎么进我的楼的？', '…Nǐ zěnme jìn wǒ de lóu de?', '"…How the hell did you get in my building?"',
  toks('…… ; 你|nǐ|you ; 怎么|zěnme|how (the hell) ; 进|jìn|enter ; 我的|wǒ de|my ; 楼|lóu|building ; 的|de|(how it happened) ; ？'), L['04'], end_('04'), True),
 (REX, '这栋楼是我的。今天早上买的。', 'Zhè dòng lóu shì wǒ de. Jīntiān zǎoshang mǎi de.', '"I own the building. Bought it this morning."',
  toks('这|zhè|this ; 栋|dòng|(measure word for buildings) ; 楼|lóu|building ; 是|shì|is ; 我的|wǒ de|mine ; 。 ; 今天|jīntiān|today ; 早上|zǎoshang|morning ; 买|mǎi|buy ; 的|de|(it was) ; 。'), L['05'], at('05', 'Your', -0.2), True),
 (REX, '你房东哭了。我挺喜欢的。', 'Nǐ fángdōng kū le. Wǒ tǐng xǐhuan de.', '"Your landlord cried. I liked that."',
  toks('你|nǐ|your ; 房东|fángdōng|landlord ; 哭|kū|cry ; 了|le|(did) ; 。 ; 我|wǒ|I ; 挺|tǐng|quite ; 喜欢|xǐhuan|like ; 的|de|(really) ; 。'), at('05', 'Your', -0.1), end_('05', 0.6), True),
 (REX, '那顶帽子？', 'Nà dǐng màozi?', '"That hat?"',
  toks('那|nà|that ; 顶|dǐng|(measure word for hats) ; 帽子|màozi|hat ; ？'), L['06'], L['06'] + wt('06', 'hat') + 1.1, True),
 (REX, '是我跟信封一起放在你门口的。', 'Shì wǒ gēn xìnfēng yìqǐ fàng zài nǐ ménkǒu de.', '"I left it on your doormat. With the envelope."',
  toks('是|shì|(it was) ; 我|wǒ|I ; 跟|gēn|together with ; 信封|xìnfēng|envelope ; 一起|yìqǐ|together ; 放|fàng|put ; 在|zài|at ; 你|nǐ|your ; 门口|ménkǒu|doorway ; 的|de|(who did it) ; 。'), L['06'] + wt('06', 'I') - 0.05, L['06'] + wt('06', 'You', 1) - 0.2, True),
 (REX, '免费的帽子你戴了，信你不看。', 'Miǎnfèi de màozi nǐ dài le, xìn nǐ bú kàn.', '"You wore the free hat and skipped the letter."',
  toks('免费|miǎnfèi|free (no charge) ; 的|de|(describing) ; 帽子|màozi|hat ; 你|nǐ|you ; 戴|dài|wear ; 了|le|(did) ; ， ; 信|xìn|letter ; 你|nǐ|you ; 不|bú|not ; 看|kàn|read ; 。'), L['06'] + wt('06', 'You', 1) - 0.1, end_('06', 0.3), True),
 (AN, '……我以为是送的。', '…Wǒ yǐwéi shì sòng de.', '"…I thought it was a free hat."',
  toks('…… ; 我|wǒ|I ; 以为|yǐwéi|thought (wrongly) ; 是|shì|it was ; 送|sòng|give for free ; 的|de|(one that is) ; 。'), L['07'], end_('07', 0.35), True),
 (REX, '小子，世上没有免费的帽子。', 'Xiǎozi, shìshàng méiyǒu miǎnfèi de màozi.', '"Kid. There\'s no such thing as a free hat."',
  toks('小子|xiǎozi|kid ; ， ; 世上|shìshàng|in this world ; 没有|méiyǒu|there is no ; 免费|miǎnfèi|free (no charge) ; 的|de|(describing) ; 帽子|màozi|hat ; 。'), L['07a'], end_('07a', 0.6), True),
 (REX, '我来告诉你，我要为你做什么。', 'Wǒ lái gàosu nǐ, wǒ yào wèi nǐ zuò shénme.', '"Here\'s what I\'m gonna do for you."',
  toks('我|wǒ|I ; 来|lái|(let me) ; 告诉|gàosu|tell ; 你|nǐ|you ; ， ; 我|wǒ|I ; 要|yào|am going to ; 为|wèi|for ; 你|nǐ|you ; 做|zuò|do ; 什么|shénme|what ; 。'), L['09'], end_('09', 0.5), True),
 (REX, '我买下灯笼。全部。', 'Wǒ mǎi xià Dēnglong. Quánbù.', '"I buy Lantern. All of it."',
  toks('我|wǒ|I ; 买|mǎi|buy ; 下|xià|(up, outright) ; 灯笼|Dēnglong|Lantern ; 。 ; 全部|quánbù|all of it ; 。'), L['10'], at('10', 'The'), True),
 (REX, '模型、权重、还有这个小灯。', 'Móxíng, quánzhòng, hái yǒu zhège xiǎo dēng.', '"The model, the weights, the little lamp."',
  toks('模型|móxíng|model ; 、 ; 权重|quánzhòng|weights ; 、 ; 还有|hái yǒu|and also ; 这个|zhège|this ; 小|xiǎo|little ; 灯|dēng|lamp ; 。'), at('10', 'The', -0.05), end_('10', 0.4), True),
 (REX, 'Bah chee-en bah！很……吉利！', '(bā qiān bā?)  Hěn… jílì!', '"Eight thousand eight hundred eighty-eight! Very… lucky!"',
  toks('Bah chee-en bah ; ！ ; 很|hěn|very ; …… ; 吉利|jílì|lucky, auspicious ; ！'), L['12'], end_('12', 0.4), False),
 (AN, '是“八千八”。bā qiān bā。', 'Shì "bā qiān bā".', 'It\'s "bā qiān bā".',
  toks('是|shì|it is ; “ ; 八千八|bā qiān bā|eight thousand eight (hundred) ; ” ; 。 ; bā qiān bā ; 。'), L['13'], end_('13b', 0.6), False),
 (AN, '八千八……才一千两百美元。', 'Bā qiān bā… cái yì qiān liǎng bǎi měiyuán.', '"Eight thousand eight… that\'s twelve hundred bucks."',
  toks('八千八|bā qiān bā|eight thousand eight (hundred) ; …… ; 才|cái|only ; 一千两百|yì qiān liǎng bǎi|twelve hundred ; 美元|měiyuán|US dollars ; 。'), L['14'], at('14', 'My', -0.2), True),
 (AN, '我的电脑都比这贵。', 'Wǒ de diànnǎo dōu bǐ zhè guì.', '"My laptop cost more than that."',
  toks('我的|wǒ de|my ; 电脑|diànnǎo|computer, laptop ; 都|dōu|even ; 比|bǐ|than ; 这|zhè|this ; 贵|guì|expensive ; 。'), at('14', 'My', -0.1), end_('14', 0.35), True),
 (REX, '还有一顶帽子。', 'Hái yǒu yì dǐng màozi.', '"AND a hat."',
  toks('还有|hái yǒu|and also ; 一|yì|one ; 顶|dǐng|(measure word for hats) ; 帽子|màozi|hat ; 。'), L['15'], end_('15', 0.7), True),
 (REX, '小子，你在一个脚臭味的拳馆里赢了一个叫阿彪的。', 'Xiǎozi, nǐ zài yí ge jiǎochòu wèi de quánguǎn lǐ yíng le yí ge jiào Ā-Biāo de.', '"Kid, you beat a guy named A-Biao in a gym that smells like feet."',
  toks('小子|xiǎozi|kid ; ， ; 你|nǐ|you ; 在|zài|in ; 一个|yí ge|a ; 脚臭味|jiǎochòu wèi|smell of stinky feet ; 的|de|(that has) ; 拳馆|quánguǎn|fight gym ; 里|lǐ|inside ; 赢了|yíng le|beat ; 一个|yí ge|a ; 叫|jiào|named ; 阿彪|Ā-Biāo|A-Biao ; 的|de|(guy) ; 。'), L['15a'], at('15a', 'Twelve', -0.35), True),
 (REX, '一千两百块，比你现在值的多。', 'Yì qiān liǎng bǎi kuài, bǐ nǐ xiànzài zhí de duō.', '"Twelve hundred bucks is more than your ass is worth."',
  toks('一千两百|yì qiān liǎng bǎi|twelve hundred ; 块|kuài|bucks ; ， ; 比|bǐ|than ; 你|nǐ|you ; 现在|xiànzài|right now ; 值|zhí|are worth ; 的|de|(what) ; 多|duō|more ; 。'), at('15a', 'Twelve', -0.1), end_('15a', 0.5), True),
 (AN, '不卖。', 'Bú mài.', '"It\'s not for sale."', toks('不|bú|not ; 卖|mài|sell ; 。'), L['17'], end_('17', 0.6), True),
 (REX, '每个人都会卖的，小子。', 'Měi ge rén dōu huì mài de, xiǎozi.', '"Everybody sells, kid."',
  toks('每个人|měi ge rén|everybody ; 都|dōu|all ; 会|huì|will ; 卖|mài|sell ; 的|de|(for sure) ; ， ; 小子|xiǎozi|kid ; 。'), L['22'], at('22', 'The', -0.25), True),
 (REX, '聪明人趁十根手指都还在的时候卖。', 'Cōngmíng rén chèn shí gēn shǒuzhǐ dōu hái zài de shíhou mài.', '"The smart ones do it while they\'ve still got all ten fingers."',
  toks('聪明人|cōngmíng rén|smart people ; 趁|chèn|while (taking the chance) ; 十|shí|ten ; 根|gēn|(measure word for fingers) ; 手指|shǒuzhǐ|fingers ; 都|dōu|all ; 还|hái|still ; 在|zài|there ; 的时候|de shíhou|when ; 卖|mài|sell ; 。'), at('22', 'The', -0.1), at('22', "You've", -0.25), True),
 (REX, '你有时间，到星期五。', 'Nǐ yǒu shíjiān, dào xīngqīwǔ.', '"You\'ve got till Friday."',
  toks('你|nǐ|you ; 有|yǒu|have ; 时间|shíjiān|time ; ， ; 到|dào|until ; 星期五|xīngqīwǔ|Friday ; 。'), at('22', "You've", -0.1), end_('22', 0.5), True),
 (REX, '帽子你留着。', 'Màozi nǐ liúzhe.', '"Keep the hat."',
  toks('帽子|màozi|hat ; 你|nǐ|you ; 留着|liúzhe|keep ; 。'), L['23'], end_('23', 0.9), True),
 (SI, '你打开了吗？里面是什么？', 'Nǐ dǎkāi le ma? Lǐmiàn shì shénme?', "Did you open it? What's inside?",
  toks('你|nǐ|you ; 打开|dǎkāi|open ; 了|le|(done) ; 吗|ma|(question) ; ？ ; 里面|lǐmiàn|inside ; 是|shì|is ; 什么|shénme|what ; ？'), L['18'], end_('18', 0.15), False),
 (AN, 'Rex Calloway刚才在我家。', 'Rex Calloway gāngcái zài wǒ jiā.', 'Rex Calloway was just in my apartment.',
  toks('Rex Calloway ; 刚才|gāngcái|just now ; 在|zài|was at ; 我|wǒ|my ; 家|jiā|home ; 。'), L['19a'], end_('19a', 0.1), False),
 (AN, '他想买我们的公司。', 'Tā xiǎng mǎi wǒmen de gōngsī.', 'He wants to buy our company.',
  toks('他|tā|he ; 想|xiǎng|wants to ; 买|mǎi|buy ; 我们的|wǒmen de|our ; 公司|gōngsī|company ; 。'), L['19'], end_('19', 0.15), False),
 (AN, '我说：我不买！', 'Wǒ shuō: wǒ bù mǎi!', "I said: I'm not BUYING!",
  toks('我|wǒ|I ; 说|shuō|said ; ： ; 我|wǒ|I ; 不|bù|not ; 买|mǎi|buy (wrong tone!) ; ！'), L['19b'], end_('19b', 0.25), False),
 (SI, '是“不卖”！四声！', 'Shì "bú mài"! Sì shēng!', 'It\'s "bú MÀI"! Fourth tone!',
  toks('是|shì|it is ; “ ; 不|bú|not ; 卖|mài|sell ; ” ; ！ ; 四声|sì shēng|fourth tone ; ！'), L['20'], end_('20', 0.6), False),
 (AN, '不卖！', 'Bú mài!', 'Not for sale!', toks('不|bú|not ; 卖|mài|sell ; ！'), L['21'], end_('21', 0.6), False),
 (AN, '……没事，我跟他说的是英文。', '…Méi shì, wǒ gēn tā shuō de shì Yīngwén.', "…It's fine, I said it to him in English.",
  toks('…… ; 没事|méi shì|it\'s fine ; ， ; 我|wǒ|I ; 跟|gēn|to ; 他|tā|him ; 说|shuō|said ; 的|de|(what I) ; 是|shì|was ; 英文|Yīngwén|English ; 。'), L['21b'], end_('21b', 0.35), False),
 (SI, '等一下。Rex Calloway去你家了？！', 'Děng yíxià. Rex Calloway qù nǐ jiā le?!', 'Wait. Rex Calloway came to your APARTMENT?!',
  toks('等一下|děng yíxià|wait a moment ; 。 ; Rex Calloway ; 去|qù|went to ; 你|nǐ|your ; 家|jiā|home ; 了|le|(did) ; ？！'), L['24'], end_('24', 0.4), False),
 (AN, '丝雨……我觉得……我们有麻烦了。', 'Sīyǔ… wǒ juéde… wǒmen yǒu máfan le.', "Siyu… I think… we're in trouble.",
  toks('丝雨|Sīyǔ|Siyu ; …… ; 我|wǒ|I ; 觉得|juéde|think ; …… ; 我们|wǒmen|we ; 有|yǒu|have ; 麻烦|máfan|trouble ; 了|le|(now) ; 。'), L['25'], end_('25', 0.7), False),
 (SI, '那不叫麻烦。那叫完蛋了。', 'Nà bú jiào máfan. Nà jiào wándàn le.', 'That\'s not "trouble". That\'s "screwed".',
  toks('那|nà|that ; 不|bú|not ; 叫|jiào|is called ; 麻烦|máfan|trouble ; 。 ; 那|nà|that ; 叫|jiào|is called ; 完蛋|wándàn|done for, screwed ; 了|le|(now) ; 。'), L['25a'], end_('25a', 1.2), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep02-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第2集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
