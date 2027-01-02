# Caption cues for Ep09 scene 4 (停 / 疼, script rows 1-16).   usage: subs.py OUT.json     (nothing in these captions changes for Bilibili)
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'公斤', '受伤', '刚好', '抱住', '疼', '停', '松手', '摔倒'}
AN, SI, TL = '安守仁', '刘丝雨', '铁兰'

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
 (AN, '我七十八公斤。你五十二。', "Wǒ qīshíbā gōngjīn. Nǐ wǔshí'èr.", "I'm seventy-eight kilos. You're fifty-two.", toks("我|wǒ|I ; 七十八|qīshíbā|seventy-eight ; 公斤|gōngjīn|kilo ; 。 ; 你|nǐ|you ; 五十二|wǔshí'èr|fifty-two ; 。"), L['01'], end_('01', 0.16), False),
 (TL, '你受伤了。刚好。', 'Nǐ shòushāng le. Gānghǎo.', "You're injured. So it's even.", toks('你|nǐ|you ; 受伤|shòushāng|to be injured ; 了|le|(done) ; 。 ; 刚好|gānghǎo|just right ; 。'), L['02'], end_('02', 0.7), False),
 (AN, '再来！', 'Zài lái!', 'Again!', toks('再|zài|again ; 来|lái|come ; ！'), L['05'], end_('05', 0.35), False),
 (SI, '抱住了！他抱住冠军了！', 'Bàozhù le! Tā bàozhù guànjūn le!', "He's got her! He's got the CHAMPION!", toks('抱住|bàozhù|to get hold of ; 了|le|(done) ; ！ ; 他|tā|he ; 抱住|bàozhù|to get hold of ; 冠军|guànjūn|champion ; 了|le|(done) ; ！'), L['07'], end_('07', 0.6), False),
 (TL, '说话。', 'Shuō huà.', 'Talk.', toks('说话|shuō huà|to talk ; 。'), L['09'], end_('09', 0.25), False),
 (AN, '疼！……停！……疼！', 'Téng! …Tíng! …Téng!', 'It hurts! …Stop! …It HURTS!', toks('疼|téng|it hurts ; ！ ; …… ; 停|tíng|stop ; ！ ; …… ; 疼|téng|it hurts ; ！'), L['10'], end_('10', 0.1), False),
 (TL, '疼，还是停？', 'Téng, háishi tíng?', 'Hurts, or stop?', toks('疼|téng|it hurts ; ， ; 还是|háishi|or ; 停|tíng|stop ; ？'), L['11'], end_('11', 0.2), False),
 (AN, '都是！！', 'Dōu shì!!', 'BOTH!!', toks('都|dōu|both ; 是|shì|are ; ！ ; ！'), L['12'], end_('12', 0.5), False),
 (AN, '凯西不会松手。', 'Kǎixī bú huì sōngshǒu.', '"Casey wouldn\'t have let go."', toks('凯西|Kǎixī|Casey ; 不会|bú huì|would not ; 松手|sōngshǒu|to let go ; 。'), L['14'], end_('14', 0.5), True),
 (TL, '她会摔倒我？', 'Tā huì shuāidǎo wǒ?', "She'd have put me down?", toks('她|tā|she ; 会|huì|would ; 摔倒|shuāidǎo|to throw down ; 我|wǒ|me ; ？'), L['15'], end_('15', 0.5), False),
 (AN, '……会。', '…Huì.', '…Yes.', toks('…… ; 会|huì|she would: yes ; 。'), L['16'] - 0.1, end_('16', 0.8), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
