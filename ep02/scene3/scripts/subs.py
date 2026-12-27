# Caption cues for ep02 scene 3 (Rex at the door, script lines 1-25).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'帽子', '信封', '八千八', '吉利', '买', '卖', '麻烦'}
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
 (AN, '……你怎么进我的楼的？', '…Nǐ zěnme jìn wǒ de lóu de?', '"…How did you get in my building?"',
  toks('…… ; 你|nǐ|you ; 怎么|zěnme|how ; 进|jìn|enter ; 我的|wǒ de|my ; 楼|lóu|building ; 的|de|(how it happened) ; ？'), L['04'], end_('04'), True),
 (REX, '这栋楼是我的。今天早上买的。', 'Zhè dòng lóu shì wǒ de. Jīntiān zǎoshang mǎi de.', '"I own the building. Bought it this morning."',
  toks('这|zhè|this ; 栋|dòng|(measure word for buildings) ; 楼|lóu|building ; 是|shì|is ; 我的|wǒ de|mine ; 。 ; 今天|jīntiān|today ; 早上|zǎoshang|morning ; 买|mǎi|buy ; 的|de|(it was) ; 。'), L['05'], end_('05', 0.5), True),
 (REX, '你戴着我的帽子，', 'Nǐ dàizhe wǒ de màozi,', '"You\'re wearing my hat."',
  toks('你|nǐ|you ; 戴着|dàizhe|are wearing ; 我的|wǒ de|my ; 帽子|màozi|hat ; ，'), L['06'], at('06', 'But'), True),
 (REX, '却没打开我的信封。', 'què méi dǎkāi wǒ de xìnfēng.', '"But you didn\'t open my envelope."',
  toks('却|què|but, yet ; 没|méi|did not ; 打开|dǎkāi|open ; 我的|wǒ de|my ; 信封|xìnfēng|envelope ; 。'), at('06', 'But', -0.05), end_('06', 0.35), True),
 (AN, '……这是你的帽子？', '…Zhè shì nǐ de màozi?', '"…This is YOUR hat?"',
  toks('…… ; 这|zhè|this ; 是|shì|is ; 你的|nǐ de|your ; 帽子|màozi|hat ; ？'), L['07'], end_('07', 0.6), True),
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
 (AN, '八千八……才一千两百美元。', 'Bā qiān bā… cái yì qiān liǎng bǎi měiyuán.', '"Eight thousand eight… that\'s like twelve hundred dollars."',
  toks('八千八|bā qiān bā|eight thousand eight (hundred) ; …… ; 才|cái|only ; 一千两百|yì qiān liǎng bǎi|twelve hundred ; 美元|měiyuán|US dollars ; 。'), L['14'], end_('14', 0.35), True),
 (REX, '还有一顶帽子。', 'Hái yǒu yì dǐng màozi.', '"AND a hat."',
  toks('还有|hái yǒu|and also ; 一|yì|one ; 顶|dǐng|(measure word for hats) ; 帽子|màozi|hat ; 。'), L['15'], end_('15', 0.7), True),
 (SI, '你打开了吗？里面是什么？', 'Nǐ dǎkāi le ma? Lǐmiàn shì shénme?', "Did you open it? What's inside?",
  toks('你|nǐ|you ; 打开|dǎkāi|open ; 了|le|(done) ; 吗|ma|(question) ; ？ ; 里面|lǐmiàn|inside ; 是|shì|is ; 什么|shénme|what ; ？'), L['18'], end_('18'), False),
 (AN, '他想买我们的公司。', 'Tā xiǎng mǎi wǒmen de gōngsī.', 'He wants to buy our company.',
  toks('他|tā|he ; 想|xiǎng|wants to ; 买|mǎi|buy ; 我们的|wǒmen de|our ; 公司|gōngsī|company ; 。'), L['19'], end_('19', 0.15), False),
 (AN, '我……我不买！', 'Wǒ… wǒ bù mǎi!', "I… I'm not BUYING!",
  toks('我|wǒ|I ; …… ; 我|wǒ|I ; 不|bù|not ; 买|mǎi|buy (wrong tone!) ; ！'), L['19b'], end_('19b', 0.25), False),
 (SI, '是“不卖”！四声！', 'Shì "bú mài"! Sì shēng!', 'It\'s "bú MÀI"! Fourth tone!',
  toks('是|shì|it is ; “ ; 不|bú|not ; 卖|mài|sell ; ” ; ！ ; 四声|sì shēng|fourth tone ; ！'), L['20'], end_('20', 0.6), False),
 (AN, '不卖！', 'Bú mài!', 'Not for sale!', toks('不|bú|not ; 卖|mài|sell ; ！'), L['21'], end_('21', 0.8), False),
 (REX, '每个人都会卖的，小子。', 'Měi ge rén dōu huì mài de, xiǎozi.', '"Everybody sells, kid."',
  toks('每个人|měi ge rén|everybody ; 都|dōu|all ; 会|huì|will ; 卖|mài|sell ; 的|de|(for sure) ; ， ; 小子|xiǎozi|kid ; 。'), L['22'], at('22', "You've", -0.2), True),
 (REX, '你有时间，到星期五。', 'Nǐ yǒu shíjiān, dào xīngqīwǔ.', '"You\'ve got till Friday."',
  toks('你|nǐ|you ; 有|yǒu|have ; 时间|shíjiān|time ; ， ; 到|dào|until ; 星期五|xīngqīwǔ|Friday ; 。'), at('22', "You've", -0.1), end_('22', 0.5), True),
 (REX, '帽子你留着。', 'Màozi nǐ liúzhe.', '"Keep the hat."',
  toks('帽子|màozi|hat ; 你|nǐ|you ; 留着|liúzhe|keep ; 。'), L['23'], end_('23', 0.9), True),
 (SI, '守仁？谁在你家？！', 'Shǒurén? Shéi zài nǐ jiā?!', "Shouren? Who's in your apartment?!",
  toks('守仁|Shǒurén|Shouren ; ？ ; 谁|shéi|who ; 在|zài|is at ; 你|nǐ|your ; 家|jiā|home ; ？！'), L['24'], end_('24', 0.4), False),
 (AN, '丝雨……我觉得……我们有麻烦了。', 'Sīyǔ… wǒ juéde… wǒmen yǒu máfan le.', "Siyu… I think… we're in trouble.",
  toks('丝雨|Sīyǔ|Siyu ; …… ; 我|wǒ|I ; 觉得|juéde|think ; …… ; 我们|wǒmen|we ; 有|yǒu|have ; 麻烦|máfan|trouble ; 了|le|(now) ; 。'), L['25'], end_('25', 0.7), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep02-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第2集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
