# Caption cues for ep07 scene 1 (起床, script rows 1-15).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'起床', '醒', '收', '摘', '赢', '硬', '站', '战', '鹰'}
AN, SI, BAI, ATT = '安守仁', '刘丝雨', '白师父', '乘务员'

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
 (BAI, '我醒了。', 'Wǒ xǐng le.', "I'm awake.", toks('我|wǒ|I ; 醒|xǐng|to wake up ; 了|le|(done) ; 。'), 0.0, at('01', 3, -0.04), False),
 (BAI, '腿没醒。', 'Tuǐ méi xǐng.', "My legs aren't.", toks('腿|tuǐ|leg ; 没|méi|have not ; 醒|xǐng|to wake up ; 。'), at('01', 3, -0.04), WIDE0 - 0.04, False),
 (SI, '家人们，八十年代的功夫明星，', 'Jiārenmen, bāshí niándài de gōngfu míngxīng,', 'Fam: an eighties kung fu star,',
  toks('家人们|jiārenmen|fam (viewers) ; ， ; 八十年代|bāshí niándài|the eighties ; 的|de|(of) ; 功夫|gōngfu|kung fu ; 明星|míngxīng|star ; ，'), L['02'], FILM0, False),
 (SI, '起床了。', 'qǐchuáng le.', 'getting out of bed.', toks('起床|qǐchuáng|to get out of bed ; 了|le|(now) ; 。'), FILM0, TROL0 - 0.04, False),
 (ATT, '腿收一下。', 'Tuǐ shōu yíxià.', 'Mind your legs.', toks('腿|tuǐ|leg ; 收|shōu|to pull in ; 一下|yíxià|a moment ; 。'), L['03'], end_('03', 0.3), False),
 (BAI, '收不了。', 'Shōu bu liǎo.', "I can't.", toks('收|shōu|to pull in ; 不了|bu liǎo|cannot ; 。'), L['04'], end_('04', 1.2), False),
 (ATT, '啤酒饮料矿泉水，花生瓜子……', 'Píjiǔ yǐnliào kuàngquánshuǐ, huāshēng guāzǐ…', 'Beer, soft drinks, mineral water! Peanuts, melon seeds…',
  toks('啤酒|píjiǔ|beer ; 饮料|yǐnliào|soft drinks ; 矿泉水|kuàngquánshuǐ|mineral water ; ， ; 花生|huāshēng|peanuts ; 瓜子|guāzǐ|melon seeds ; ……'), L['05'], POV5, False),
 (ATT, '老师父！', 'Lǎo shīfu!', '…one old master!', toks('老|lǎo|old ; 师父|shīfu|master ; ！'), POV5, end_('05', 1.2), False),
 (SI, '这个会火。', 'Zhège huì huǒ.', "This one's going viral.", toks('这个|zhège|this one ; 会|huì|will ; 火|huǒ|to go viral ; 。'), L['06'], END0 - 0.04, False),
 (BAI, '第二课。眼镜摘了。', 'Dì èr kè. Yǎnjìng zhāi le.', 'Lesson two. Glasses off.', toks('第二|dì èr|second ; 课|kè|lesson ; 。 ; 眼镜|yǎnjìng|glasses ; 摘|zhāi|to take off ; 了|le|(done) ; 。'), L['07'], HAND0 - 0.04, False),
 (BAI, '低头！', 'Dī tóu!', 'Duck!', toks('低头|dī tóu|duck! (lower your head) ; ！'), L['09'], WHACK0 + 0.35, False),
 (AN, '我先想到“地图”，再想到“低头”。', 'Wǒ xiān xiǎngdào "dìtú", zài xiǎngdào "dī tóu".', 'First I think "map". THEN I think "duck".',
  toks('我|wǒ|I ; 先|xiān|first ; 想到|xiǎngdào|to think of ; “ ; 地图|dìtú|map ; ”， ; 再|zài|then ; 想到|xiǎngdào|to think of ; “ ; 低头|dī tóu|to lower your head ; ”。'), L['11'], EDIT0 - 0.04, False),
 (SI, '错的，你记得比对的快。', 'Cuò de, nǐ jìde bǐ duì de kuài.', 'You remember the wrong ones faster than the right ones.',
  toks('错的|cuò de|the wrong ones ; ， ; 你|nǐ|you ; 记得|jìde|to remember ; 比|bǐ|compared with ; 对的|duì de|the right ones ; 快|kuài|fast ; 。'), L['12'], end_('12', 0.4), False),
 (AN, '师父，教我打吧。我想硬！', 'Shīfu, jiāo wǒ dǎ ba. Wǒ xiǎng yìng!', 'Master, teach me to fight. I want to get HARD!',
  toks('师父|shīfu|master ; ， ; 教|jiāo|to teach ; 我|wǒ|me ; 打|dǎ|to fight ; 吧|ba|(please) ; 。 ; 我|wǒ|I ; 想|xiǎng|to want ; 硬|yìng|hard ; ！'), L['13'], HEADS0 + 0.9, False),
 (BAI, '……这个，我教不了。', '…Zhège, wǒ jiāo bu liǎo.', "…That, I can't teach.", toks('…… ; 这个|zhège|this ; ， ; 我|wǒ|I ; 教不了|jiāo bu liǎo|cannot teach ; 。'), L['14'], end_('14', 1.2), False),
 (BAI, '也不用赢。', 'Yě búyòng yíng.', "You don't need to win, either.", toks('也|yě|also ; 不用|búyòng|no need to ; 赢|yíng|to win ; 。'), L['15'], FEET0, False),
 (BAI, '站，就是战。', 'Zhàn, jiù shì zhàn.', 'To stand is to fight.', toks('站|zhàn|to stand ; ， ; 就是|jiù shì|is exactly ; 战|zhàn|to fight ; 。'), FEET0, HIT0, False),
 (BAI, '他打。你站。', 'Tā dǎ. Nǐ zhàn.', 'He hits. You stand.', toks('他|tā|he ; 打|dǎ|to hit ; 。 ; 你|nǐ|you ; 站|zhàn|to stand ; 。'), HIT0 + 0.02, end_('15', 0.35), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
cues[0]['big'] = 1; cues[1]['big'] = 2                                   # the opening: huge words beside his face (captions.py)
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
