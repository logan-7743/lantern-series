# Caption cues for ep01 scene 3 (same JSON shape as anime-ep subs).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'投资'}
AN, SI, LEI, ZHOU, PANG, SHOU = '安守仁', '刘丝雨', '雷总', '周子豪', '胖哥', '瘦哥'

def toks(spec):
    """'词|pinyin|gloss ; ，' -> token list (punctuation tokens have no pinyin)"""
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
def at(lid, word, nth=0): return L[lid] + wt(lid, word, nth)

C = [
 (SHOU, '目标说："它能看见未来。"', 'Mùbiāo shuō: "tā néng kànjiàn wèilái."', 'Target says: "It can see the future."',
  toks('目标|mùbiāo|target ; 说|shuō|says ; ：" ; 它|tā|it ; 能|néng|can ; 看见|kànjiàn|see ; 未来|wèilái|the future ; 。"'), L['029'], end_('029'), False),
 (PANG, '记下来：美国人能看见未来。很危险。', 'Jì xiàlái: Měiguó rén néng kànjiàn wèilái. Hěn wēixiǎn.', 'Write it down: the American can see the future. Very dangerous.',
  toks('记下来|jì xiàlái|write it down ; ： ; 美国人|Měiguó rén|American ; 能|néng|can ; 看见|kànjiàn|see ; 未来|wèilái|the future ; 。 ; 很|hěn|very ; 危险|wēixiǎn|dangerous ; 。'), L['030'], end_('030'), False),
 (ZHOU, '不是美国人，是模型！去偷他们的模型权重！', 'Bú shì Měiguó rén, shì móxíng! Qù tōu tāmen de móxíng quánzhòng!', 'Not the American, the MODEL! Go steal their model weights!',
  toks('不是|bú shì|not ; 美国人|Měiguó rén|American ; ， ; 是|shì|it\'s ; 模型|móxíng|the model ; ！ ; 去|qù|go ; 偷|tōu|steal ; 他们的|tāmen de|their ; 模型|móxíng|model ; 权重|quánzhòng|weights ; ！'), L['031'], end_('031'), False),
 (PANG, '……权重？', '…Quánzhòng?', '…Weights?', toks('…… ; 权重|quánzhòng|weights ; ？'), L['031a'], end_('031a', 0.5), False),
 (SHOU, '你是说他的体重？我看……八十公斤左右。', 'Nǐ shì shuō tā de tǐzhòng? Wǒ kàn… bāshí gōngjīn zuǒyòu.', 'You mean his body weight? I\'d say… about eighty kilos.',
  toks('你|nǐ|you ; 是说|shì shuō|mean ; 他的|tā de|his ; 体重|tǐzhòng|body weight ; ？ ; 我看|wǒ kàn|I\'d say ; …… ; 八十|bāshí|eighty ; 公斤|gōngjīn|kilograms ; 左右|zuǒyòu|about ; 。'), L['031b'], end_('031b', 0.5), False),
 (LEI, '坐。你们有五分钟。', 'Zuò. Nǐmen yǒu wǔ fēnzhōng.', 'Sit. You\'ve got five minutes.',
  toks('坐|zuò|sit ; 。 ; 你们|nǐmen|you (all) ; 有|yǒu|have ; 五分钟|wǔ fēnzhōng|five minutes ; 。'), L['033'], end_('033'), False),
 (ZHOU, '雷总，我们镜像科技也有AI，叫"灯灯Pro"。', 'Léi zǒng, wǒmen Jìngxiàng Kējì yě yǒu AI, jiào "Dēngdēng Pro".', 'Boss Lei, Mirror Tech also has an AI. It\'s called… "Dengdeng Pro."',
  toks('雷总|Léi zǒng|Boss Lei ; ， ; 我们|wǒmen|our ; 镜像科技|Jìngxiàng Kējì|Mirror Tech ; 也|yě|also ; 有|yǒu|has ; AI ; ， ; 叫|jiào|called ; " ; 灯灯Pro|Dēngdēng Pro|"Lamp-lamp Pro" ; "。'), L['034'], end_('034'), False),
 (AN, '他连名字都抄？！', 'Tā lián míngzi dōu chāo?!', '"He copied the NAME?!"',
  toks('他|tā|he ; 连|lián|even ; 名字|míngzi|the name ; 都|dōu|(even) ; 抄|chāo|copied ; ？！'), L['035'], end_('035'), True),
 (SI, '别管他。讲。', 'Bié guǎn tā. Jiǎng.', 'Ignore him. Pitch.', toks('别管|bié guǎn|ignore ; 他|tā|him ; 。 ; 讲|jiǎng|speak ; 。'), L['036'], end_('036'), False),
 (AN, 'Ummm……雷总您好，我们是灯笼AI。', 'Ummm… Léi zǒng nín hǎo, wǒmen shì Dēnglong AI.', 'Ummm… Hello Boss Lei, we\'re Lantern AI.',
  toks('Ummm…… ; 雷总|Léi zǒng|Boss Lei ; 您好|nín hǎo|hello (polite) ; ， ; 我们|wǒmen|we ; 是|shì|are ; 灯笼|Dēnglong|Lantern ; AI ; 。'), L['037'], at('037', '我们需要') - 0.05, False),
 (AN, '我们……需要头子！', 'Wǒmen… xūyào tóuzi!', 'We… need a gang boss!',
  toks('我们|wǒmen|we ; …… ; 需要|xūyào|need ; 头子|tóuzi|gang boss ✗ ; ！'), at('037', '我们需要'), end_('037', 0.4), False),
 (LEI, '……你需要什么？', '…Nǐ xūyào shénme?', '…You need a WHAT?', toks('…… ; 你|nǐ|you ; 需要|xūyào|need ; 什么|shénme|what ; ？'), L['039'], end_('039', 0.4), False),
 (AN, '头子！很多很多头子！您可以当我们的头子吗？', 'Tóuzi! Hěn duō hěn duō tóuzi! Nín kěyǐ dāng wǒmen de tóuzi ma?', 'Gang bosses! Lots and lots of gang bosses! Will you be our gang boss?',
  toks('头子|tóuzi|gang boss ; ！ ; 很多很多|hěn duō hěn duō|lots and lots ; 头子|tóuzi|gang bosses ; ！ ; 您|nín|you ; 可以|kěyǐ|can ; 当|dāng|be ; 我们的|wǒmen de|our ; 头子|tóuzi|gang boss ; 吗|ma|? ; ？'), L['040'], end_('040'), False),
 (SI, '他想说"投资"，tóuzī。不是"头子"。', 'Tā xiǎng shuō "tóuzī", tóuzī. Bú shì "tóuzi".', 'He means "investment", tóuzī. Not "tóuzi", gang boss.',
  toks('他|tā|he ; 想|xiǎng|wants ; 说|shuō|to say ; " ; 投资|tóuzī|investment ; "， ; 投资|tóuzī|investment ; 。 ; 不是|bú shì|not ; " ; 头子|tóuzi|gang boss ; "。'), L['041'], end_('041'), False),
 (AN, '对对对！投资！我们的技术……是一块蛋糕！', 'Duì duì duì! Tóuzī! Wǒmen de jìshù… shì yí kuài dàngāo!', 'Right right right! Investment! Our technology… is a piece of cake!',
  toks('对对对|duì duì duì|right right right ; ！ ; 投资|tóuzī|investment ; ！ ; 我们的|wǒmen de|our ; 技术|jìshù|technology ; …… ; 是|shì|is ; 一块|yí kuài|a piece of ; 蛋糕|dàngāo|cake ✗ ; ！'), L['041a'], end_('041a'), False),
 (LEI, '……蛋糕？', '…Dàngāo?', '…Cake?', toks('…… ; 蛋糕|dàngāo|cake ; ？'), L['041b'], end_('041b', 0.6), False),
 (SI, '他的意思是，这个技术对我们来说，小菜一碟。', 'Tā de yìsi shì, zhège jìshù duì wǒmen lái shuō, xiǎocài yì dié.', 'What he means is, for us this technology is a small side dish. (Easy.)',
  toks('他的|tā de|his ; 意思|yìsi|meaning ; 是|shì|is ; ， ; 这个|zhège|this ; 技术|jìshù|technology ; 对我们来说|duì wǒmen lái shuō|for us ; ， ; 小菜一碟|xiǎocài yì dié|a small side dish = easy ✓ ; 。'), L['041c'], end_('041c'), False),
 (ZHOU, '哈哈哈！雷总，我们不要头子，我们只要您的合同。', 'Hāhāhā! Léi zǒng, wǒmen bú yào tóuzi, wǒmen zhǐ yào nín de hétong.', 'Hahaha! Boss Lei, WE don\'t need a gang boss. We just want your contract.',
  toks('哈哈哈|hāhāhā|hahaha ; ！ ; 雷总|Léi zǒng|Boss Lei ; ， ; 我们|wǒmen|we ; 不要|bú yào|don\'t want ; 头子|tóuzi|gang boss ; ， ; 我们|wǒmen|we ; 只要|zhǐ yào|only want ; 您的|nín de|your ; 合同|hétong|contract ; 。'), L['042'], end_('042'), False),
 (AN, 'Ummm……我们的demo更好。灯，看看雷总。', 'Ummm… wǒmen de demo gèng hǎo. Dēng, kànkan Léi zǒng.', 'Ummm… our demo\'s better. Lantern, look at Boss Lei.',
  toks('Ummm…… ; 我们的|wǒmen de|our ; demo ; 更|gèng|more ; 好|hǎo|good ; 。 ; 灯|Dēng|Lantern ; ， ; 看看|kànkan|take a look at ; 雷总|Léi zǒng|Boss Lei ; 。'), L['043'], end_('043'), False),
 (LEI, '……再来。', '…Zài lái.', '…Again.', toks('…… ; 再来|zài lái|again ; 。'), L['045'], end_('045', 0.5), False),
 (ZHOU, '我们也有！灯灯Pro，看看雷总！', 'Wǒmen yě yǒu! Dēngdēng Pro, kànkan Léi zǒng!', 'We have that too! Dengdeng Pro, look at Boss Lei!',
  toks('我们|wǒmen|we ; 也有|yě yǒu|have it too ; ！ ; 灯灯Pro|Dēngdēng Pro|Dengdeng Pro ; ， ; 看看|kànkan|look at ; 雷总|Léi zǒng|Boss Lei ; ！'), L['046'], end_('046'), False),
 (ZHOU, '这……这是光线不好！', 'Zhè… zhè shì guāngxiàn bù hǎo!', 'This… the lighting\'s bad!',
  toks('这|zhè|this ; …… ; 这|zhè|this ; 是|shì|is ; 光线|guāngxiàn|the lighting ; 不好|bù hǎo|bad ; ！'), L['047'], end_('047', 0.6), False),
]
cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
