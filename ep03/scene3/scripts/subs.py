# Caption cues for ep03 scene 3 (大山, script rows 1-20; copied from ep02/scene3/scripts/subs.py).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'流血', '耳光', '左', '右', '右边', '蛋', '坏了'}
AN, SI, PANG, DS = '安守仁', '刘丝雨', '胖哥', '大山'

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
 (SI, '守仁！！起来！你流血了！', 'Shǒurén!! Qǐlái! Nǐ liúxuè le!', "Shouren!! Get up! You're bleeding!",
  toks('守仁|Shǒurén|Shouren ; ！！ ; 起来|qǐlái|get up ; ！ ; 你|nǐ|you ; 流血|liúxuè|bleed ; 了|le|(now) ; ！'), L['03'], end_('03', 0.6), False),
 (AN, '他扇我耳光。谁打架扇耳光？', 'Tā shān wǒ ěrguāng. Shéi dǎjià shān ěrguāng?', '"He SLAPPED me. Who SLAPS?"',
  toks('他|tā|he ; 扇|shān|slap ; 我|wǒ|me ; 耳光|ěrguāng|a slap in the face ; 。 ; 谁|shéi|who ; 打架|dǎjià|in a fight ; 扇|shān|slap ; 耳光|ěrguāng|a slap in the face ; ？'), L['04'], end_('04', 0.4), True),
 (PANG, '他是冠军。扇耳光的冠军。', 'Tā shì guànjūn. Shān ěrguāng de guànjūn.', "He's a champion. Of slapping.",
  toks('他|tā|he ; 是|shì|is ; 冠军|guànjūn|champion ; 。 ; 扇|shān|slap ; 耳光|ěrguāng|a slap in the face ; 的|de|(of) ; 冠军|guànjūn|champion ; 。'), L['05'], end_('05', 0.7), False),
 (SI, '右边！右边！', 'Yòubian! Yòubian!', 'Right side! RIGHT!',
  toks('右边|yòubian|right side ; ！ ; 右边|yòubian|right side ; ！'), L['07'], end_('07', 0.3), False),
 (AN, '右……右是哪边？！', 'Yòu… yòu shì nǎ biān?!', 'Right… which one is right?!',
  toks('右|yòu|right ; …… ; 右|yòu|right ; 是|shì|is ; 哪|nǎ|which ; 边|biān|side ; ？！'), L['08'], end_('08', 0.7), False),
 (SI, '右边！是你另一边的右边！', 'Yòubian! Shì nǐ lìng yì biān de yòubian!', '"RIGHT! Your OTHER right!"',
  toks('右边|yòubian|right side ; ！ ; 是|shì|it is ; 你|nǐ|your ; 另|lìng|other ; 一边|yì biān|side ; 的|de|(of) ; 右边|yòubian|right side ; ！'), L['10'], end_('10', 0.35), True),
 (SI, '踢他下面！', 'Tī tā xiàmiàn!', 'Kick him down there!',
  toks('踢|tī|kick ; 他|tā|him ; 下面|xiàmiàn|down below ; ！'), L['11'], end_('11', 0.35), False),
 (AN, '下面？现在不是吃面的时候！', 'Xiàmiàn? Xiànzài bú shì chī miàn de shíhou!', 'Noodles? This is NOT the time for noodles!',
  toks('下面|xiàmiàn|(he hears: cook noodles) ; ？ ; 现在|xiànzài|now ; 不是|bú shì|is not ; 吃|chī|eat ; 面|miàn|noodles ; 的|de|(for) ; 时候|shíhou|time ; ！'), L['12'], end_('12', 0.3), False),
 (SI, '不是面！是蛋！踢他的蛋！', 'Bú shì miàn! Shì dàn! Tī tā de dàn!', 'Not noodles! BALLS! Kick him in the balls!',
  toks('不是|bú shì|not ; 面|miàn|noodles ; ！ ; 是|shì|it is ; 蛋|dàn|egg; slang: balls ; ！ ; 踢|tī|kick ; 他的|tā de|his ; 蛋|dàn|egg; slang: balls ; ！'), L['13'], end_('13', 0.8), False),
 (DS, '铁裆功。练了十年。', 'Tiědānggōng. Liàn le shí nián.', 'Iron Crotch kung fu. Ten years of training.',
  toks('铁裆功|tiědānggōng|"iron crotch" kung fu ; 。 ; 练|liàn|train ; 了|le|(for) ; 十|shí|ten ; 年|nián|years ; 。'), L['15'], end_('15', 0.9), False),
 (AN, '……当然了。', '…Dāngrán le.', '"…Of course you did."',
  toks('…… ; 当然|dāngrán|of course ; 了|le|(so it is) ; 。'), L['16'], end_('16', 0.8), True),
 (DS, '老板要这个灯。', 'Lǎobǎn yào zhège dēng.', 'The boss wants this lamp.',
  toks('老板|lǎobǎn|boss ; 要|yào|wants ; 这个|zhège|this ; 灯|dēng|lamp ; 。'), L['17'], end_('17', 0.7), False),
 (DS, '……坏了。', '…Huài le.', '…It broke.',
  toks('…… ; 坏了|huài le|broken ; 。'), L['19'], end_('19', 1.6), False),
 (PANG, '老板会杀了我们的。', 'Lǎobǎn huì shā le wǒmen de.', 'The boss is going to kill us.',
  toks('老板|lǎobǎn|boss ; 会|huì|will ; 杀|shā|kill ; 了|le|(dead) ; 我们|wǒmen|us ; 的|de|(for sure) ; 。'), L['20'], end_('20', 0.3), False),
 (SI, '守——', 'Shǒu—', 'Shou—',
  toks('守|Shǒu|Shou(ren) ; ——'), L['20b'], CRACK2, False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep03-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第3集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
