# Caption cues for Ep08 scene 1 (火了, script rows 1-13).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'火', '手机', '录', '发', '进水', '门', '租', '收'}
AN, SI, BAI = '安守仁', '刘丝雨', '白师父'
YING = '鹰' if os.environ.get('BILI') else '硬'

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
 (SI, '你火了！！', 'Nǐ huǒ le!!', "You're on FIRE!!", toks('你|nǐ|you ; 火|huǒ|fire; to blow up online ; 了|le|(now) ; ！！'), 0.0, BOLT0, False),
 (AN, '火？！哪儿？！', 'Huǒ?! Nǎr?!', 'Fire?! WHERE?!', toks('火|huǒ|fire ; ？！ ; 哪儿|nǎr|where ; ？！'), L['02'], SEE0 + 0.45, False),
 (BAI, '……下雨了？', '…Xià yǔ le?', '…Is it raining?', toks('…… ; 下雨|xià yǔ|to rain ; 了|le|(now) ; ？'), L['04'] - 0.05, PHONE0 - 0.04, False),
 (SI, '……我说的是手机。', '…Wǒ shuō de shì shǒujī.', '…I meant on the PHONE.', toks('…… ; 我|wǒ|I ; 说|shuō|to say ; 的|de|(what) ; 是|shì|is ; 手机|shǒujī|phone ; 。'), L['05'], end_('05', 1.3), False),
 (SI, '昨天，眼镜录了我看见的。', 'Zuótiān, yǎnjìng lù le wǒ kànjian de.', 'Yesterday the glasses recorded what I saw.',
  toks('昨天|zuótiān|yesterday ; ， ; 眼镜|yǎnjìng|glasses ; 录|lù|to record ; 了|le|(done) ; 我|wǒ|I ; 看见|kànjian|to see ; 的|de|(what) ; 。'), L['06'], at('06', 7), False),
 (SI, '我发了。', 'Wǒ fā le.', 'I posted it.', toks('我|wǒ|I ; 发|fā|to post ; 了|le|(done) ; 。'), at('06', 7), COMM0 - 0.04, False),
 (AN, f'……{YING}哥是谁？', '…Yīng gē shì shéi?' if YING == '鹰' else '…Yìng gē shì shéi?', "…Who's Eagle Bro?" if YING == '鹰' else "…Who's Hard Bro?", toks('…… ; ' + ('鹰哥|yīng gē|"Eagle Bro"' if YING == '鹰' else '硬哥|yìng gē|"Hard Bro"') + ' ; 是|shì|is ; 谁|shéi|who ; ？'), L['08'], end_('08', 0.35), False),
 (SI, '……眼镜进水了。', '…Yǎnjìng jìn shuǐ le.', '…The glasses got wet.', toks('…… ; 眼镜|yǎnjìng|glasses ; 进水|jìn shuǐ|to get water inside ; 了|le|(now) ; 。'), L['09'], RICE0, False),
 (SI, '放米里。', 'Fàng mǐ lǐ.', 'Put them in rice.', toks('放|fàng|to put ; 米|mǐ|rice ; 里|lǐ|in ; 。'), RICE0, end_('09', 0.7), False),
 (AN, '师父，门呢？', 'Shīfu, mén ne?', "Master, where's the door?", toks('师父|shīfu|master ; ， ; 门|mén|door ; 呢|ne|where is …? ; ？'), L['10'], end_('10', 0.9), False),
 (BAI, '你在上面吃饭。', 'Nǐ zài shàngmian chī fàn.', "You're eating on it.", toks('你|nǐ|you ; 在|zài|at ; 上面|shàngmian|on top ; 吃饭|chī fàn|to eat ; 。'), L['11'], DOOR0 + 1.5, False),
 (BAI, '八六年，拍电影，租了三天。', 'Bā liù nián, pāi diànyǐng, zū le sān tiān.', 'Eighty-six. Rented it three days for a film.',
  toks('八六年|bā liù nián|1986 ; ， ; 拍|pāi|to shoot ; 电影|diànyǐng|film ; ， ; 租|zū|to rent ; 了|le|(done) ; 三天|sān tiān|three days ; 。'), L['12'], L['12'] + wt('12', '没') - 0.06, False),
 (BAI, '没人来收。', 'Méi rén lái shōu.', 'Nobody came to take it back.', toks('没人|méi rén|nobody ; 来|lái|to come ; 收|shōu|to collect ; 。'), L['12'] + wt('12', '没') - 0.06, WALK0 + 0.25, False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
cues[0]['big'] = 1                                   # the opening: huge words beside her face (captions.py)
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
for c in cues:      # no caption may still be up when the comments, the door with the marker and the phone, or the title come in
    for t_ in (COMM0, WALK0, TITLE0):
        if c['start'] < t_ < c['end']: c['end'] = round(t_ - 0.02, 3)
json.dump({'id': 'ep08-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
