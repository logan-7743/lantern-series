# Caption cues for ep07 scene 5 (地图, script rows 1-21).   usage: subs.py OUT.json [--bili]
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'地图', '面', '胸毛', '打断', '退'}
AN, SI, LU = '安守仁', '刘丝雨', '陆野'
BILI = '--bili' in sys.argv      # row 14 only: 哦，不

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
 (SI, '对的，他都听得懂。', 'Duì de, tā dōu tīng de dǒng.', 'He understands all the right ones.', toks('对的|duì de|the right (words) ; ， ; 他|tā|he ; 都|dōu|all ; 听得懂|tīng de dǒng|can understand ; 。'), L['01'], end_('01', 0.3), False),
 (SI, '……那我喊错的。', '…Nà wǒ hǎn cuò de.', "…So I'll shout the WRONG ones.", toks('…… ; 那|nà|in that case ; 我|wǒ|I ; 喊|hǎn|shout ; 错的|cuò de|the wrong ones ; 。'), L['02'], end_('02', 0.5), False),
 (SI, '地图！', 'Dìtú!', 'MAP!', toks('地图|dìtú|map (his old mishearing of 低头 dī tóu, duck) ; ！'), L['03'], end_('03', 0.35), False),
 (LU, '什么地图？！', 'Shénme dìtú?!', 'What MAP?!', toks('什么|shénme|what ; 地图|dìtú|map ; ？ ; ！'), L['05'], end_('05', 0.3), False),
 (SI, '面！面！', 'Miàn! Miàn!', 'NOODLES! NOODLES!', toks('面|miàn|noodles (his old mishearing of 上面 shàngmian, above) ; ！ ; 面|miàn|noodles ; ！'), L['06'], end_('06', 0.3), False),
 (LU, '说人话！！', 'Shuō rén huà!!', 'SPEAK HUMAN!!', toks('说|shuō|speak ; 人话|rén huà|human language ; ！ ; ！'), L['08'], end_('08', 0.3), False),
 (SI, '胸毛！！', 'Xiōngmáo!!', 'CHEST HAIR!!', toks('胸毛|xiōngmáo|chest hair ; ！ ; ！'), L['09'], end_('09', 0.75), False),
 (LU, '……对不起。他要我，打断你的胳膊。', '…Duìbuqǐ. Tā yào wǒ, dǎduàn nǐ de gēbo.', "…I'm sorry. He wants me to BREAK your arm.", toks("…… ; 对不起|duìbuqǐ|I'm sorry ; 。 ; 他|tā|he ; 要|yào|wants ; 我|wǒ|me (to) ; ， ; 打断|dǎduàn|break (a bone) ; 你的|nǐ de|your ; 胳膊|gēbo|arm ; 。"), L['12'], end_('12', 0.35), False),
 (AN, '打断……我的胳膊？', 'Dǎduàn… wǒ de gēbo?', '"INTERRUPT… my ARM?"', toks('打断|dǎduàn|interrupt (he thinks) ; …… ; 我的|wǒ de|my ; 胳膊|gēbo|arm ; ？'), L['13'], end_('13', 0.45), True),
 (AN, '……哦，不。是那个打断。', '…Ò, bù. Shì nàge dǎduàn.', '"…Oh, no. THAT dǎduàn."', toks('…… ; 哦|ò|oh ; ， ; 不|bù|no ; 。 ; 是|shì|it is ; 那个|nàge|that ; 打断|dǎduàn|break ; 。'), L['14'], CRY - 0.3, True) if BILI else
 (AN, '……哦，靠。是那个打断。', '…Ò, kào. Shì nàge dǎduàn.', '"…Oh, shit. THAT dǎduàn."', toks('…… ; 哦|ò|oh ; ， ; 靠|kào|damn, shit ; 。 ; 是|shì|it is ; 那个|nàge|that ; 打断|dǎduàn|break ; 。'), L['14'], CRY - 0.3, True),
 (LU, '你说可以的！', 'Nǐ shuō kěyǐ de!', 'You said it was OKAY!', toks('你|nǐ|you ; 说|shuō|said ; 可以|kěyǐ|okay, allowed ; 的|de|(it was) ; ！'), L['15'], end_('15', 0.1), False),
 (AN, '不可以！！', 'Bù kěyǐ!!', 'It is NOT okay!!', toks('不|bù|not ; 可以|kěyǐ|okay, allowed ; ！ ; ！'), L['16'], end_('16', 0.3), False),
 (SI, '退！退！', 'Tuì! Tuì!', 'RETREAT! RETREAT!', toks('退|tuì|retreat (his old mishearing of 抱腿 bào tuǐ, grab the leg) ; ！ ; 退|tuì|retreat ; ！'), L['17'], end_('17', 0.7), False),
 (LU, '他要退——', 'Tā yào tuì——', "He's backing u—", toks("他|tā|he ; 要|yào|is going to ; 退|tuì|retreat ; ——"), L['18'], SINGLE - 0.05, False),
 (LU, '你不是要退吗？！', 'Nǐ bú shì yào tuì ma?!', 'I thought you were RETREATING?!', toks("你|nǐ|you ; 不是|bú shì|weren't ; 要|yào|going to ; 退|tuì|retreat ; 吗|ma|(question) ; ？ ; ！"), L['20'], end_('20', 0.4), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
