# Caption cues for ep07 scene 4 (听得懂, script rows 1-20).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'左腿', '听懂', '左边', '右边', '上面', '肋骨', '毛巾', '扔'}
AN, SI, BAI, LU = '安守仁', '刘丝雨', '白师父', '陆野'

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
 (SI, '左腿！他踢左腿！', 'Zuǒ tuǐ! Tā tī zuǒ tuǐ!', "Left leg! He's kicking your LEFT LEG!", toks("左腿|zuǒ tuǐ|left leg ; ！ ; 他|tā|he ; 踢|tī|to kick ; 左腿|zuǒ tuǐ|left leg ; ！"), L['04'], CHECK, False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'GOT it!', toks('听懂|tīng dǒng|to hear and understand ; 了|le|(now) ; ！'), L['06'], end_('06', 0.9), False),
 (LU, '她说中文。我也说中文。', 'Tā shuō Zhōngwén. Wǒ yě shuō Zhōngwén.', 'She speaks Chinese. So do I.', toks('她|tā|she ; 说|shuō|to speak ; 中文|Zhōngwén|Chinese ; 。 ; 我|wǒ|I ; 也|yě|also ; 说|shuō|to speak ; 中文|Zhōngwén|Chinese ; 。'), L['07'], end_('07', 0.15), False),
 (SI, '左边！左边！', 'Zuǒbian! Zuǒbian!', 'Your left! LEFT!', toks('左边|zuǒbian|the left side ; ！ ; 左边|zuǒbian|the left side ; ！'), L['08'], CROSS, False),
 (SI, '右边！不对，左……不对！', 'Yòubian! Bú duì, zuǒ… bú duì!', 'Right! No, le— NO!', toks('右边|yòubian|the right side ; ！ ; 不对|bú duì|no, wrong ; ， ; 左|zuǒ|left ; …… ; 不对|bú duì|no, wrong ; ！'), L['09'], end_('09', 0.2), False),
 (BAI, '你喊什么，他就不打什么。', 'Nǐ hǎn shénme, tā jiù bù dǎ shénme.', 'Whatever you call, he throws something else.', toks("你|nǐ|you ; 喊|hǎn|to shout ; 什么|shénme|whatever ; ， ; 他|tā|he ; 就|jiù|then ; 不打|bù dǎ|does not throw ; 什么|shénme|that ; 。"), L['10'], WALL11 - 0.05, False),
 (SI, '上面！手抬高！上面！', 'Shàngmian! Shǒu tái gāo! Shàngmian!', 'ABOVE! Hands UP! Above!', toks('上面|shàngmian|above, up top ; ！ ; 手|shǒu|hands ; 抬高|tái gāo|to raise high ; ！ ; 上面|shàngmian|above, up top ; ！'), L['14'], end_('14', 0.3), False),
 (SI, '……毛巾。我扔了？', '…Máojīn. Wǒ rēng le?', '…The towel. Do I throw it?', toks('…… ; 毛巾|máojīn|towel ; 。 ; 我|wǒ|I ; 扔|rēng|to throw ; 了|le|(now) ; ？'), L['18'], end_('18', 0.15), False),
 (BAI, '问他。', 'Wèn tā.', 'Ask him.', toks('问|wèn|to ask ; 他|tā|him ; 。'), L['19'], KF1, False),
 (AN, '别扔。', 'Bié rēng.', "Don't throw it.", toks("别|bié|don't ; 扔|rēng|to throw ; 。"), L['20a'], end_('20a', 0.45), False),
 (AN, '……我站。', '…Wǒ zhàn.', "…I'm standing.", toks("…… ; 我|wǒ|I ; 站|zhàn|to stand ; 。"), L['20b'], end_('20b', 0.7), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第四场 听得懂 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
