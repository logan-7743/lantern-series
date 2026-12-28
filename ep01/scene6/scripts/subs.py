# Caption cues for ep01 scene 6 (beats 90-99d: aftermath, pharmacy, van + Rex cliffhanger).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'合同', '冰'}
AN, SI, LEI, REX, PANG, SHOU, AYI = '安守仁', '刘丝雨', '雷总', 'Rex Calloway', '胖哥', '瘦哥', '药店阿姨'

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

C = [
 (LEI, '哈哈哈哈！这个美国人，有种！', 'Hāhāhāhā! Zhège Měiguó rén, yǒuzhǒng!', 'HAHAHA! This American has balls!',
  toks('哈哈哈哈|hāhāhāhā|hahaha ; ！ ; 这个|zhège|this ; 美国人|Měiguó rén|American ; ， ; 有种|yǒuzhǒng|has guts ("balls") ; ！'), HA0, end_('090'), False),
 (LEI, '合同，我签。先在十家店试试你的AI。', 'Hétong, wǒ qiān. Xiān zài shí jiā diàn shìshi nǐ de AI.', 'The contract, I\'ll sign. We\'ll try your AI in ten gyms first.',
  toks('合同|hétong|contract ; ， ; 我|wǒ|I ; 签|qiān|sign ; 。 ; 先|xiān|first ; 在|zài|in ; 十家店|shí jiā diàn|ten gyms ; 试试|shìshi|try out ; 你的|nǐ de|your ; AI ; 。'), L['091'], end_('091'), False),
 (AN, '雷总，谢谢！我……我爱你！', 'Léi zǒng, xièxie! Wǒ… wǒ ài nǐ!', 'Boss Lei, thank you! I… I love you!',
  toks('雷总|Léi zǒng|Boss Lei ; ， ; 谢谢|xièxie|thank you ; ！ ; 我|wǒ|I ; …… ; 我|wǒ|I ; 爱|ài|love ; 你|nǐ|you ; ！'), L['091a'], end_('091a', 0.4), False),
 (SI, '他的意思是"非常感谢您"。美国人比较热情。', 'Tā de yìsi shì "fēicháng gǎnxiè nín". Měiguó rén bǐjiào rèqíng.', 'He means "thank you very much." Americans are… warm.',
  toks('他的|tā de|his ; 意思|yìsi|meaning ; 是|shì|is ; " ; 非常|fēicháng|very much ; 感谢|gǎnxiè|thank ; 您|nín|you (polite) ; 。" ; 美国人|Měiguó rén|Americans ; 比较|bǐjiào|rather ; 热情|rèqíng|warm, enthusiastic ; 。'), L['091c'], end_('091c'), False),
 (AN, '丝雨……我们拿到客户了？', 'Sīyǔ… wǒmen ná dào kèhù le?', 'Siyu… did we land a client?',
  toks('丝雨|Sīyǔ|Siyu ; …… ; 我们|wǒmen|we ; 拿到|ná dào|got ; 客户|kèhù|client ; 了|le|(done) ; ？'), L['093'], end_('093'), False),
 (SI, '拿到了。十家店。还有你的视频。', 'Ná dào le. Shí jiā diàn. Hái yǒu nǐ de shìpín.', 'We did. Ten gyms. And your video.',
  toks('拿到了|ná dào le|got it ; 。 ; 十家店|shí jiā diàn|ten gyms ; 。 ; 还有|hái yǒu|and also ; 你的|nǐ de|your ; 视频|shìpín|video ; 。'), L['094'], end_('094'), False),
 (SI, '营销部门，很满意。', 'Yíngxiāo bùmén, hěn mǎnyì.', 'The marketing department is very satisfied.',
  toks('营销|yíngxiāo|marketing ; 部门|bùmén|department ; ， ; 很|hěn|very ; 满意|mǎnyì|satisfied ; 。'), L['095'], end_('095', 0.4), False),
 (AN, '你好！我要病！很多很多病！', 'Nǐ hǎo! Wǒ yào bìng! Hěn duō hěn duō bìng!', 'Hello! I want illness! Lots and lots of illness!',
  toks('你好|nǐ hǎo|hello ; ！ ; 我|wǒ|I ; 要|yào|want ; 病|bìng|illness (4th tone) ; ！ ; 很多|hěn duō|lots ; 很多|hěn duō|lots ; 病|bìng|illness ; ！'), L['100'], end_('100'), False),
 (AYI, '你要冰吧？冰，一声。', 'Nǐ yào bīng ba? Bīng, yī shēng.', 'You want ICE, right? Bīng. First tone.',
  toks('你|nǐ|you ; 要|yào|want ; 冰|bīng|ice (1st tone) ; 吧|ba|right? ; ？ ; 冰|bīng|ice ; ， ; 一声|yī shēng|first tone ; 。'), L['101'], end_('101'), False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!', toks('听懂了|tīng dǒng le|got it (understood) ; ！'), L['102'], end_('102', 0.5), False),
 (PANG, '弱点一：小腿。弱点二：中文。', 'Ruòdiǎn yī: xiǎotuǐ. Ruòdiǎn èr: Zhōngwén.', 'Weakness one: his calf. Weakness two: Chinese.',
  toks('弱点|ruòdiǎn|weakness ; 一|yī|one ; ： ; 小腿|xiǎotuǐ|calf ; 。 ; 弱点|ruòdiǎn|weakness ; 二|èr|two ; ： ; 中文|Zhōngwén|Chinese ; 。'), L['097'], L['097'] + wt('097', '弱点', 2) - 0.1, False),
 (PANG, '弱点三：脑子。', 'Ruòdiǎn sān: nǎozi.', 'Weakness three: his brain.',
  toks('弱点|ruòdiǎn|weakness ; 三|sān|three ; ： ; 脑子|nǎozi|brain ; 。'), L['097'] + wt('097', '弱点', 2) - 0.05, end_('097'), False),
 (SHOU, '老板要的weights呢？', 'Lǎobǎn yào de weights ne?', 'And the weights the boss wanted?',
  toks('老板|lǎobǎn|the boss ; 要的|yào de|wanted ; weights|权重|model weights ; 呢|ne|(and…?) ; ？'), L['098'], end_('098'), False),
 (PANG, '记好了：七十八公斤。今天打完瘦了两公斤。', 'Jì hǎo le: qīshíbā gōngjīn. Jīntiān dǎ wán shòu le liǎng gōngjīn.', 'Got it: seventy-eight kilos. Dropped two kilos in today\'s fight.',
  toks('记好了|jì hǎo le|noted ; ： ; 七十八|qīshíbā|seventy-eight ; 公斤|gōngjīn|kilograms ; 。 ; 今天|jīntiān|today ; 打完|dǎ wán|after fighting ; 瘦了|shòu le|got thinner ; 两|liǎng|two ; 公斤|gōngjīn|kilograms ; 。'), L['099'], end_('099', 0.4), False),
 (REX, '能预测格斗的AI……把他的地址给我。', 'Néng yùcè gédòu de AI… bǎ tā de dìzhǐ gěi wǒ.', '"An AI that predicts fights… Get me his address."',
  toks('能|néng|can ; 预测|yùcè|predict ; 格斗|gédòu|fights ; 的|de|(that) ; AI ; …… ; 把|bǎ|(take) ; 他的|tā de|his ; 地址|dìzhǐ|address ; 给我|gěi wǒ|give me ; 。'), L['099b'], L['099b'] + wt('099b', 'And') - 0.1, True),
 (REX, '再送他一顶帽子。', 'Zài sòng tā yì dǐng màozi.', '"And send him a hat."',
  toks('再|zài|and also ; 送|sòng|send (as a gift) ; 他|tā|him ; 一顶|yì dǐng|one (measure word for hats) ; 帽子|màozi|hat ; 。'), L['099b'] + wt('099b', 'And') - 0.05, L['099b'] + wt('099b', 'People') - 0.1, True),
 (REX, '只要是免费的，人什么都收。', 'Zhǐyào shì miǎnfèi de, rén shénme dōu shōu.', '"People will take anything if it\'s free."',
  toks('只要|zhǐyào|as long as ; 是|shì|is ; 免费的|miǎnfèi de|free (no charge) ; ， ; 人|rén|people ; 什么|shénme|anything ; 都|dōu|all ; 收|shōu|accept, take ; 。'), L['099b'] + wt('099b', 'People') - 0.05, end_('099b', 0.5), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene6', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第六场 (scene 6)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
