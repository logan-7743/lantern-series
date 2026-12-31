# Caption cues for ep07 scene 6 (站, script rows 1-19).   usage: subs.py OUT.json [--bili]
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
BILI = '--bili' in sys.argv
TARGET = {'上面', '算', '才', '站', '又', '也', '躲'}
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

C = [
 (AN, '我在上面！', 'Wǒ zài shàngmian!', "I'm on TOP!", toks('我|wǒ|I ; 在|zài|to be at ; 上面|shàngmian|on top ; ！'), L['01'], end_('01', 0.7), False),
 (AN, '打断？', 'Dǎduàn?', 'Break it?', toks('打断|dǎduàn|to break ; ？'), L['03'], end_('03', 1.1), False),
 (AN, '……不打断。', '…Bù dǎduàn.', '…No. Not breaking it.', toks('…… ; 不|bù|not ; 打断|dǎduàn|to break ; 。'), L['04'], end_('04', 0.6), False),
 (SI, '上面不算！站着才算！站！', 'Shàngmian bú suàn! Zhànzhe cái suàn! Zhàn!', "On top doesn't COUNT! Standing counts! STAND!", toks("上面|shàngmian|on top ; 不|bú|does not ; 算|suàn|to count ; ！ ; 站|zhàn|to stand ; 着|zhe|(being) ; 才|cái|only then ; 算|suàn|to count ; ！ ; 站|zhàn|stand ; ！"), L['05'], end_('05', 0.5), False),
 (BAI, '站。', 'Zhàn.', 'Stand.', toks('站|zhàn|stand ; 。'), L['08'], end_('08', 0.75), False),
 (SI, '守仁！！', 'Shǒurén!!', 'SHOUREN!!', toks('守仁|Shǒurén|Shouren (his name) ; ！！'), L['10'], FREEZE - 0.05, False),
 (LU, '……你又没躲。', '…Nǐ yòu méi duǒ.', "…You didn't flinch. Again.", toks("…… ; 你|nǐ|you ; 又|yòu|again ; 没|méi|did not ; 躲|duǒ|to dodge ; 。"), L['15'], end_('15', 0.45), False),
 (AN, '你也没踢。', 'Nǐ yě méi tī.', "You didn't kick.", toks("你|nǐ|you ; 也|yě|too, either ; 没|méi|did not ; 踢|tī|to kick ; 。"), L['16'], end_('16', 0.5), False),
 (AN, '我……鹰了！！', 'Wǒ… yīng le!!', 'I… EAGLED!!', toks('我|wǒ|I ; …… ; 鹰|yīng|eagle ; 了|le|(now) ; ！！'), L['17'], end_('17', 0.8), True) if BILI else
 (AN, '我……硬了！！', 'Wǒ… yìng le!!', 'I… got HARD!!', toks('我|wǒ|I ; …… ; 硬|yìng|hard ; 了|le|(now) ; ！！'), L['17'], end_('17', 0.8), False),
 (LU, '……飞远一点。', '…Fēi yuǎn yìdiǎn.', '…Fly further away.', toks('…… ; 飞|fēi|to fly ; 远|yuǎn|far ; 一点|yìdiǎn|a bit ; 。'), L['19'], end_('19', 0.6), False) if BILI else
 (LU, '……离我远一点。', '…Lí wǒ yuǎn yìdiǎn.', '…Get away from me.', toks("…… ; 离|lí|away from ; 我|wǒ|me ; 远|yuǎn|far ; 一点|yìdiǎn|a bit ; 。"), L['19'], end_('19', 0.6), False),
]
C = [c[:7] + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene6', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第六场 站 (scene 6)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
