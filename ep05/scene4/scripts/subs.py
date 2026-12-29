# Caption cues for ep05 scene 4 (拉: the run to the toilet, script rows 1-20).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'拉肚子', '辣', '厕所', '借过', '跑', '躲', '不敢', '快'}
AN, SI, KP, LY = '安守仁', '刘丝雨', '饲养员', '陆野'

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
 (AN, '丝雨……我要拉。', 'Sīyǔ… wǒ yào lā.', 'Siyu… I need to go.', toks('丝雨|Sīyǔ|Siyu ; …… ; 我|wǒ|I ; 要|yào|need to ; 拉|lā|go (number two): 1st tone ; 。'), L['01'], end_('01', 0.3), False),
 (SI, '还要辣？你疯了吗？', 'Hái yào là? Nǐ fēng le ma?', 'You want MORE spicy? Are you insane?',
  toks('还|hái|still, more ; 要|yào|want ; 辣|là|spicy (4th tone) ; ？ ; 你|nǐ|you ; 疯|fēng|crazy ; 了|le|(gone) ; 吗|ma|(question) ; ？'), L['02'], end_('02', 0.3), False),
 (AN, '不是“辣”！是“拉”！一声！', 'Bú shì "là"! Shì "lā"! Yī shēng!', 'Not "là"! "Lā"! First tone!',
  toks('不是|bú shì|not ; “ ; 辣|là|spicy (4th tone) ; ” ; ！ ; 是|shì|it is ; “ ; 拉|lā|lā (1st tone) ; ” ; ！ ; 一声|yī shēng|first tone ; ！'), L['03'], at('03', 6, -0.1), False),
 (AN, '拉肚子的拉！', 'Lā dùzi de lā!', '"Lā" as in the runs!', toks('拉肚子|lā dùzi|to have diarrhoea ; 的|de|(as in) ; 拉|lā|lā ; ！'), at('03', 6, -0.06), end_('03', 0.35), False),
 (SI, '……这次你说对了。', '…Zhè cì nǐ shuō duì le.', '…You got it right this time.',
  toks('…… ; 这次|zhè cì|this time ; 你|nǐ|you ; 说|shuō|said ; 对|duì|right ; 了|le|(done) ; 。'), L['04'], end_('04', 0.5), False),
 (AN, '借过！借过！对不起！', 'Jièguò! Jièguò! Duìbuqǐ!', 'Coming through! Coming through! Sorry!',
  toks('借过|jièguò|excuse me, coming through ; ！ ; 借过|jièguò|coming through ; ！ ; 对不起|duìbuqǐ|sorry ; ！'), L['07'], end_('07', 0.15), False),
 (KP, '基地里不准跑！', 'Jīdì li bù zhǔn pǎo!', 'No running in the base!',
  toks('基地|jīdì|the base ; 里|li|inside ; 不准|bù zhǔn|not allowed ; 跑|pǎo|to run ; ！'), L['09'], end_('09', 0.15), False),
 (AN, '啥子？！', 'Sházi?!', 'WHAT?!', toks('啥子|sházi|what (Sichuan dialect) ; ？！'), L['10'], end_('10', 0.45), False),
 (LY, '家人们！今天，我跟熊猫比速度——', 'Jiārenmen! Jīntiān, wǒ gēn xióngmāo bǐ sùdù——', 'Fam! Today I race a panda for speed—',
  toks('家人们|jiārenmen|fam (streamer greeting) ; ！ ; 今天|jīntiān|today ; ， ; 我|wǒ|I ; 跟|gēn|with ; 熊猫|xióngmāo|panda ; 比|bǐ|compete at ; 速度|sùdù|speed ; ——'), L['12'], end_('12', 0.1), False),
 (LY, '……你没躲。', '…Nǐ méi duǒ.', "…You didn't flinch.", toks('…… ; 你|nǐ|you ; 没|méi|did not ; 躲|duǒ|dodge ; 。'), L['16'], end_('16', 0.9), False),
 (AN, '我不敢动。', 'Wǒ bù gǎn dòng.', "I don't dare move.", toks('我|wǒ|I ; 不敢|bù gǎn|do not dare ; 动|dòng|move ; 。'), L['17'], at('17', 3, -0.2), False),
 (AN, '一动……就出来了。', 'Yí dòng… jiù chūlái le.', 'If I move… it comes out.',
  toks('一|yí|as soon as ; 动|dòng|move ; …… ; 就|jiù|then ; 出来|chūlái|come out ; 了|le|(done) ; 。'), at('17', 3, -0.1), end_('17', 0.5), False),
 (LY, '……厕所在那边。快滚。', '…Cèsuǒ zài nàbiān. Kuài gǔn.', '…Toilets are that way. Get lost. Fast.',
  toks('…… ; 厕所|cèsuǒ|toilet ; 在|zài|is at ; 那边|nàbiān|over there ; 。 ; 快|kuài|quick ; 滚|gǔn|get lost ; 。'), L['18'], end_('18', 0.25), False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!', toks('听懂|tīng dǒng|understood (by ear) ; 了|le|(done) ; ！'), L['19'], end_('19', 0.6), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep05-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第5集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
