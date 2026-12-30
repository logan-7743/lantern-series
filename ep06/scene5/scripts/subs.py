# Caption cues for ep06 scene 5 (反应, script rows 1-23).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'高原反应', '台阶', '级', '趟', '冠军', '训练', '牙套', '按'}
AN, SI, TI, BA = '安守仁', '刘丝雨', '铁兰', '白师父'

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

def wa(lid, w, nth=0, d=-0.06): return L[lid] + wt(lid, w, nth) + d
C = [
 (TI, '让一下。第六趟。', 'Ràng yíxià. Dì liù tàng.', 'Coming through. Lap six.',
  toks('让一下|ràng yíxià|make way, excuse me ; 。 ; 第六|dì liù|sixth ; 趟|tàng|(measure word for trips) ; 。'), L['03'], end_('03', 0.6), False),
 (AN, '你好……我……Ummm……', 'Nǐ hǎo… wǒ… ummm…', 'Hi… I… ummm…',
  toks('你好|nǐ hǎo|hello ; …… ; 我|wǒ|I ; …… ; Ummm ; ……'), L['05'], FAN0, False),
 (AN, '我有反应了。', 'Wǒ yǒu fǎnyìng le.', "I'm getting AROUSED.",
  toks('我|wǒ|I ; 有反应|yǒu fǎnyìng|to get aroused (slang); to react ; 了|le|(change of state) ; 。'), FAN0, end_('05', 0.9), False),
 (TI, '……离我远一点。', '…Lí wǒ yuǎn yìdiǎn.', '…Get away from me.',
  toks('…… ; 离|lí|away from ; 我|wǒ|me ; 远|yuǎn|far ; 一点|yìdiǎn|a bit ; 。'), L['06'], end_('06', 0.7), False),
 (SI, '是“高原反应”！四个字都要说！', 'Shì "gāoyuán fǎnyìng"! Sì ge zì dōu yào shuō!', 'It\'s "gāoyuán fǎnyìng"! You have to say all FOUR characters!',
  toks('是|shì|it is ; “ ; 高原反应|gāoyuán fǎnyìng|altitude sickness ; ” ; ！ ; 四个|sì ge|four ; 字|zì|characters ; 都|dōu|all ; 要|yào|must ; 说|shuō|to say ; ！'), L['07'], end_('07', 0.4), False),
 (AN, '高原反应！高原！', 'Gāoyuán fǎnyìng! Gāoyuán!', 'ALTITUDE sickness! Altitude!',
  toks('高原反应|gāoyuán fǎnyìng|altitude sickness ; ！ ; 高原|gāoyuán|high plateau, altitude ; ！'), L['08'], PALMS1, False),
 (AN, '我对你没有反应！', 'Wǒ duì nǐ méiyǒu fǎnyìng!', 'I have NO reaction to you!',
  toks('我|wǒ|I ; 对|duì|toward ; 你|nǐ|you ; 没有|méiyǒu|do not have ; 反应|fǎnyìng|reaction ; ！'), PALMS1, end_('08', 0.35), False),
 (TI, '……这个也不用说。', '…Zhège yě búyòng shuō.', "…You didn't have to say that either.",
  toks('…… ; 这个|zhège|this ; 也|yě|also ; 不用|búyòng|no need to ; 说|shuō|to say ; 。'), L['09'], end_('09', 0.4), False),
 (SI, '铁兰？！GFC的冠军？！家人们——', 'Tiě Lán?! GFC de guànjūn?! Jiārenmen——', 'Tie Lan?! The GFC CHAMPION?! Fam—',
  toks('铁兰|Tiě Lán|Tie Lan ; ？！ ; GFC ; 的|de|(of) ; 冠军|guànjūn|champion ; ？！ ; 家人们|jiārenmen|fam (to one\'s viewers) ; ——'), L['10'], LENS0 + 0.1, False),
 (TI, '不拍。', 'Bù pāi.', 'No filming.', toks('不|bù|not ; 拍|pāi|to film ; 。'), L['11'], CHAT0, False),
 (TI, '我在训练。', 'Wǒ zài xùnliàn.', "I'm training.", toks('我|wǒ|I ; 在|zài|(in the middle of) ; 训练|xùnliàn|to train ; 。'), CHAT0, end_('11', 0.9), False),
 (AN, '我的眼镜在上面！', 'Wǒ de yǎnjìng zài shàngmian!', 'My glasses are up there!',
  toks('我的|wǒ de|my ; 眼镜|yǎnjìng|glasses ; 在|zài|to be at ; 上面|shàngmian|up there ; ！'), L['12'], POV12, False),
 (AN, '那是我的公司！', 'Nà shì wǒ de gōngsī!', "That's my COMPANY!", toks('那|nà|that ; 是|shì|is ; 我的|wǒ de|my ; 公司|gōngsī|company ; ！'), POV12, end_('12', 0.3), False),
 (TI, '老六。', 'Lǎo Liù.', 'Number Six.', toks('老六|Lǎo Liù|Number Six (a nickname) ; 。'), L['13'], EAVE0, False),
 (TI, '上个星期，它抢了我的牙套。', 'Shàng ge xīngqī, tā qiǎng le wǒ de yátào.', 'Last week he took my mouthguard.',
  toks('上个|shàng ge|last ; 星期|xīngqī|week ; ， ; 它|tā|it ; 抢|qiǎng|to snatch ; 了|le|(done) ; 我的|wǒ de|my ; 牙套|yátào|mouthguard ; 。'), EAVE0, wa('13', '追'), False),
 (TI, '追不上。', 'Zhuī bu shàng.', "You can't catch him.", toks('追不上|zhuī bu shàng|cannot catch up ; 。'), wa('13', '追'), SIYU14 - 0.02, False),
 (SI, '拿吃的换！', 'Ná chī de huàn!', 'Trade him FOOD!', toks('拿|ná|with, to take ; 吃的|chī de|food ; 换|huàn|to trade ; ！'), L['14'], THREE0, False),
 (SI, '管猴的说了，拿吃的换！', 'Guǎn hóu de shuō le, ná chī de huàn!', 'The warden said, trade him food!',
  toks('管猴的|guǎn hóu de|the monkey warden ; 说|shuō|to say ; 了|le|(done) ; ， ; 拿|ná|with, to take ; 吃的|chī de|food ; 换|huàn|to trade ; ！'), THREE0, end_('14', 0.35), False),
 (AN, '换这个！', 'Huàn zhège!', 'Trade for THIS!', toks('换|huàn|to trade ; 这个|zhège|this ; ！'), L['16'], end_('16', 0.5), False),
 (AN, '别按！', 'Bié àn!', "Don't PRESS it!", toks('别|bié|don\'t ; 按|àn|to press ; ！'), L['18'], PASSP0, False),
 (AN, '在哪儿？', 'Zài nǎr?', 'Where?!', toks('在|zài|to be at ; 哪儿|nǎr|where ; ？'), L['20'], POV20, False),
 (AN, '我看不见！', 'Wǒ kàn bu jiàn!', "I can't SEE!", toks('我|wǒ|I ; 看不见|kàn bu jiàn|cannot see ; ！'), POV20, end_('20', 0.3), False),
 (BA, '……谁的手机，掉在我的面里了？', '…Shéi de shǒujī, diào zài wǒ de miàn li le?', '…Whose phone has just landed in my noodles?',
  toks('…… ; 谁的|shéi de|whose ; 手机|shǒujī|mobile phone ; ， ; 掉|diào|to fall ; 在|zài|at ; 我的|wǒ de|my ; 面|miàn|noodles ; 里|li|in ; 了|le|(done) ; ？'), L['23'], end_('23', 1.0), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
