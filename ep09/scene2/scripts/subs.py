# Caption cues for Ep09 scene 2 (四声, script rows 1-15).   usage: subs.py OUT.json [--bili]
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'拳', '平的', '往上', '往下', '睡觉', '水', '被子', '直接', '准备', '上场'}
BILI = '--bili' in sys.argv
AN, TL, TM, SI, FXN = '安守仁', '铁兰', '铁妈', '刘丝雨', '音效'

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

BED = (AN, '我要跟你上船！', 'Wǒ yào gēn nǐ shàngchuán!', 'I want to get on a BOAT with you!', toks('我|wǒ|I ; 要|yào|to want ; 跟|gēn|with ; 你|nǐ|you ; 上船|shàngchuán|to board a boat ; ！')) if BILI else \
      (AN, '我要跟你上床！', 'Wǒ yào gēn nǐ shàngchuáng!', 'I want to go to BED with you!', toks('我|wǒ|I ; 要|yào|to want ; 跟|gēn|with ; 你|nǐ|you ; 上床|shàngchuáng|to go to bed ; ！'))
C = [
 (FXN, '（石磨声）', '(shímò shēng)', '(a stone mill, turning)', toks('（ ; 石磨|shímò|stone mill ; 声|shēng|sound ; ）'), 0.3, HANG0 - 0.05, False),
 (TL, '四个声调，四个拳。', 'Sì ge shēngdiào, sì ge quán.', 'Four tones. Four punches.', toks('四个|sì ge|four ; 声调|shēngdiào|a tone ; ， ; 四个|sì ge|four ; 拳|quán|a punch ; 。'), L['02'], end_('02', 0.5), False),
 (TL, '一声，平的。', 'Yī shēng, píng de.', 'First tone: flat.', toks('一声|yī shēng|first tone ; ， ; 平的|píng de|flat ; 。'), L['03'], JAB - 0.02, False),
 (TL, '二声，往上。', 'Èr shēng, wǎng shàng.', 'Second tone: up.', toks('二声|èr shēng|second tone ; ， ; 往上|wǎng shàng|upward ; 。'), L['04'], UPP - 0.02, False),
 (TL, '三声，下去，再上来。', 'Sān shēng, xiàqu, zài shànglai.', 'Third tone: down, and back up.', toks('三声|sān shēng|third tone ; ， ; 下去|xiàqu|to go down ; ， ; 再|zài|then ; 上来|shànglai|to come up ; 。'), L['05'], DIP - 0.02, False),
 (TL, '四声，往下。', 'Sì shēng, wǎng xià.', 'Fourth tone: DOWN.', toks('四声|sì shēng|fourth tone ; ， ; 往下|wǎng xià|downward ; 。'), L['06'], OVR - 0.02, False),
 (TL, '右边，我不打。你说话。', 'Yòubian, wǒ bù dǎ. Nǐ shuō huà.', "I don't hit your right side. Now talk.", toks('右边|yòubian|the right side ; ， ; 我|wǒ|I ; 不|bù|not ; 打|dǎ|to hit ; 。 ; 你|nǐ|you ; 说话|shuō huà|to speak ; 。'), L['07'], end_('07', 0.3), False),
 (TL, '早饭，想吃什么？', 'Zǎofàn, xiǎng chī shénme?', 'What do you want for breakfast?', toks('早饭|zǎofàn|breakfast ; ， ; 想|xiǎng|to want ; 吃|chī|to eat ; 什么|shénme|what ; ？'), L['08'], end_('08', 0.5), False),
 (AN, '我想……睡觉！', 'Wǒ xiǎng… shuìjiào!', 'I want… to SLEEP!', toks('我|wǒ|I ; 想|xiǎng|to want ; …… ; 睡觉|shuìjiào|to sleep ; ！'), L['09'], BOP0 - 0.02, False),
 (AN, '水！给我一个被子！', 'Shuǐ! Gěi wǒ yí ge bèizi!', 'Water! Bring me a QUILT!', toks('水|shuǐ|water ; ！ ; 给|gěi|to give ; 我|wǒ|me ; 一个|yí ge|one ; 被子|bèizi|a quilt ; ！'), L['10'], SLAP0 - 0.02, False),
 (TM, '他很直接。', 'Tā hěn zhíjiē.', "He's very direct.", toks('他|tā|he ; 很|hěn|very ; 直接|zhíjiē|direct ; 。'), L['11'], end_('11', 0.9), False),
 (AN, '我准备好了！', 'Wǒ zhǔnbèi hǎo le!', "I'm READY!", toks('我|wǒ|I ; 准备|zhǔnbèi|to get ready ; 好|hǎo|(done) ; 了|le|(now) ; ！'), L['12'], WARB0 - 0.02, False),
 (*BED, WARB0, end_('12', 0.4), False),
 (SI, '上场！是上场！！', 'Shàngchǎng! Shì shàngchǎng!!', 'The RING! Get in the RING!!', toks('上场|shàngchǎng|to step into the ring ; ！ ; 是|shì|it is ; 上场|shàngchǎng|to step into the ring ; ！！'), L['13'], end_('13', 0.8), False),
 (FXN, '（一、三、四）', '(yī, sān, sì)', '(one, three, four)', toks('（ ; 一|yī|one ; 、 ; 三|sān|three ; 、 ; 四|sì|four ; ）'), DOWN0 + 0.2, TWO0 - 0.1, False),
 (TM, '这个，留下。', 'Zhège, liúxia.', "We're keeping this one.", toks('这个|zhège|this one ; ， ; 留下|liúxia|to keep, to stay ; 。'), L['15'], end_('15', 0.7), False),
]
cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
