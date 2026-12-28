# Caption cues for ep01 scene 3 v3 (beats 28-45a) (same JSON shape as anime-ep subs).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'投资'}
AN, SI, LEI, REX, PANG, SHOU = '安守仁', '刘丝雨', '雷总', '神秘老板', '胖哥', '瘦哥'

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
 (REX, '我才不管那个美国人。我要那个模型。把它的weights给我弄来。', 'Wǒ cái bù guǎn nàge Měiguó rén. Wǒ yào nàge móxíng. Bǎ tā de weights gěi wǒ nòng lái.', '"I don\'t give a damn about the American. I want the MODEL. Get me its weights."',
  toks('我|wǒ|I ; 才不管|cái bù guǎn|don\'t give a damn about ; 那个|nàge|that ; 美国人|Měiguó rén|American ; 。 ; 我|wǒ|I ; 要|yào|want ; 那个|nàge|that ; 模型|móxíng|model ; 。 ; 把|bǎ|(take) ; 它的|tā de|its ; weights|权重|model weights ; 给我|gěi wǒ|for me ; 弄来|nòng lái|get ; 。'), L['031'], end_('031'), True),   # v4
 (PANG, '……weights？权重？还是……体重？', '…Weights? Quánzhòng? Háishi… tǐzhòng?', '…Weights? Model weights? Or… body weight?',
  toks('…… ; weights ; ？ ; 权重|quánzhòng|model weights ; ？ ; 还是|háishi|or ; …… ; 体重|tǐzhòng|body weight ; ？'), L['031a'], end_('031a', 0.4), False),
 (SHOU, '体重吧。我看……八十公斤左右。', 'Tǐzhòng ba. Wǒ kàn… bāshí gōngjīn zuǒyòu.', 'Body weight, probably. I\'d say… about eighty kilos.',
  toks('体重|tǐzhòng|body weight ; 吧|ba|probably ; 。 ; 我看|wǒ kàn|I\'d say ; …… ; 八十|bāshí|eighty ; 公斤|gōngjīn|kilograms ; 左右|zuǒyòu|about ; 。'), L['031b'], end_('031b', 0.5), False),
 (REX, '我身边全是他妈的白痴。', 'Wǒ shēnbiān quán shì tā mā de báichī.', '"I am surrounded by goddamn idiots."',
  toks('我|wǒ|I ; 身边|shēnbiān|around me ; 全是|quán shì|are all ; 他妈的|tā mā de|goddamn (rude) ; 白痴|báichī|idiots ; 。'), L['031c'], end_('031c', 0.35), True),   # v4 new row 31c
 (SI, '雷总很难约。我找了他三个月，今天只有五分钟。', 'Léi zǒng hěn nán yuē. Wǒ zhǎo le tā sān ge yuè, jīntiān zhǐ yǒu wǔ fēnzhōng.', 'Boss Lei is impossible to book. I chased him for three months, and we get five minutes.',
  toks('雷总|Léi zǒng|Boss Lei ; 很|hěn|very ; 难|nán|hard ; 约|yuē|to book ; 。 ; 我|wǒ|I ; 找了|zhǎo le|chased ; 他|tā|him ; 三个月|sān ge yuè|three months ; ， ; 今天|jīntiān|today ; 只有|zhǐ yǒu|only have ; 五分钟|wǔ fēnzhōng|five minutes ; 。'), L['032a'], end_('032a'), False),
 (SI, '慢慢说。别说错话。', 'Mànmàn shuō. Bié shuō cuò huà.', 'Speak slowly. Don\'t say the wrong thing.',
  toks('慢慢|mànmàn|slowly ; 说|shuō|speak ; 。 ; 别|bié|don\'t ; 说错话|shuō cuò huà|say the wrong thing ; 。'), L['032b'], end_('032b'), False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!', toks('听懂了|tīng dǒng le|got it (understood) ; ！'), L['032c'], end_('032c', 0.5), False),
 (LEI, '坐。你们有五分钟。', 'Zuò. Nǐmen yǒu wǔ fēnzhōng.', 'Sit. You\'ve got five minutes.',
  toks('坐|zuò|sit ; 。 ; 你们|nǐmen|you (all) ; 有|yǒu|have ; 五分钟|wǔ fēnzhōng|five minutes ; 。'), L['033'], end_('033'), False),
 (AN, '好，我们开始吧。', 'Hǎo, wǒmen kāishǐ ba.', 'Okay, let\'s begin.',
  toks('好|hǎo|okay ; ， ; 我们|wǒmen|we ; 开始|kāishǐ|begin ; 吧|ba|let\'s ; 。'), L['033a'], end_('033a'), False),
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
 (LEI, '我没时间听蛋糕。给我看。', 'Wǒ méi shíjiān tīng dàngāo. Gěi wǒ kàn.', 'I don\'t have time for cake. Show me.',
  toks('我|wǒ|I ; 没时间|méi shíjiān|have no time ; 听|tīng|to listen to ; 蛋糕|dàngāo|cake ; 。 ; 给我看|gěi wǒ kàn|show me ; 。'), L['042'], end_('042'), False),
 (AN, '好！灯，看看您的助理。', 'Hǎo! Dēng, kànkan nín de zhùlǐ.', 'Okay! Lantern, look at your assistant.',
  toks('好|hǎo|okay ; ！ ; 灯|Dēng|Lantern ; ， ; 看看|kànkan|take a look at ; 您的|nín de|your (polite) ; 助理|zhùlǐ|assistant ; 。'), L['043'], end_('043'), False),
 (LEI, '……这是什么意思？', '…Zhè shì shénme yìsi?', '…What does that mean?',
  toks('…… ; 这|zhè|this ; 是|shì|is ; 什么|shénme|what ; 意思|yìsi|meaning ; ？'), L['044a'], end_('044a', 0.45), False),
 (AN, '等一下……', 'Děng yíxià…', 'Wait for it…', toks('等一下|děng yíxià|wait a moment ; ……'), L['044b'], end_('044b', 0.45), False),
 (LEI, '卧槽。', 'Wòcào.', 'Holy sh—.', toks('卧槽|wòcào|holy sh— (rude) ; 。'), L['045c'], L['045c'] + 1.6, False),   # v4 new row 45c (the cue stays up 1.6 s: the word is 0.45 s)
 (SI, '家人们……他好像有兴趣了。', 'Jiārénmen… tā hǎoxiàng yǒu xìngqù le.', '(whispering) Fam… I think he\'s interested.',
  toks('家人们|jiārénmen|fam (hi everyone) ; …… ; 他|tā|he ; 好像|hǎoxiàng|seems ; 有兴趣了|yǒu xìngqù le|interested now ; 。'), L['045a'], end_('045a'), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第三场 (scene 3, v4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
