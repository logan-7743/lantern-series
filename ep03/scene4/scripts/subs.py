# Caption cues for ep03 scene 4 (Just wrestling, script rows 1-10).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'眼镜', '摔跤', '拿背', '裸绞', '认输', '听懂'}
AN, DS = '安守仁', '大山'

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
 (AN, '没有灯。没有丝雨。没有眼镜。', 'Méiyǒu dēng. Méiyǒu Sīyǔ. Méiyǒu yǎnjìng.', '(thinking) "No lamp. No Siyu. No glasses."',
  toks('没有|méiyǒu|there is no ; 灯|dēng|lamp ; 。 ; 没有|méiyǒu|there is no ; 丝雨|Sīyǔ|Siyu ; 。 ; 没有|méiyǒu|there is no ; 眼镜|yǎnjìng|glasses ; 。'),
  L['01'], at('01', 'Okay', -0.35), True),
 (AN, '……行。那就只剩摔跤了。', '…Xíng. Nà jiù zhǐ shèng shuāijiāo le.', '(thinking) "…Okay. Just wrestling, then."',
  toks('…… ; 行|xíng|okay ; 。 ; 那|nà|then ; 就|jiù|just ; 只|zhǐ|only ; 剩|shèng|be left ; 摔跤|shuāijiāo|wrestling ; 了|le|(now) ; 。'),
  at('01', 'Okay', -0.15), end_('01', 0.6), True),
 (DS, '我……不……认……', 'Wǒ… bú… rèn…', 'I… don\'t… ta—',
  toks('我|wǒ|I ; …… ; 不|bú|not ; …… ; 认|rèn|(the start of 认输 rènshū, to tap out) ; ……'), L['07'], end_('07', 0.45), False),
 (AN, '认输？这次我听懂了。', 'Rènshū? Zhè cì wǒ tīng dǒng le.', 'Tap out? This time I actually got it.',
  toks('认输|rènshū|to tap out, admit defeat ; ？ ; 这次|zhè cì|this time ; 我|wǒ|I ; 听懂|tīng dǒng|understand (by hearing) ; 了|le|(done) ; 。'), L['08'], end_('08', 1.0), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep03-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第3集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
