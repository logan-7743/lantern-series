# Caption cues for Ep09 scene 1 (豆腐, script rows 1-14).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'挨打', '豆腐', '冠军', '磨', '便宜', '亏', '规矩', '声调'}
AN, SI, MA, LAN = '安守仁', '刘丝雨', '铁妈', '铁兰'
BILI = bool(os.environ.get('BILI'))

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
 (AN, '你好！我来挨打！', 'Nǐ hǎo! Wǒ lái ái dǎ!', "Hello! I'm here to get BEATEN!", toks('你好|nǐ hǎo|hello ; ！ ; 我|wǒ|I ; 来|lái|to come ; 挨打|ái dǎ|to get hit ; ！'), 0.0, MA0, False),
 (MA, '……吃了吗？', '…Chī le ma?', '…Have you eaten?', toks('…… ; 吃|chī|to eat ; 了|le|(done) ; 吗|ma|(question) ; ？'), L['02'] - 0.05, WIDE0 - 0.04, False),
 (AN, '冠军……住在豆腐店？', 'Guànjūn… zhù zài dòufu diàn?', 'The champion… lives in a tofu shop?', toks('冠军|guànjūn|a champion ; …… ; 住|zhù|to live ; 在|zài|at ; 豆腐|dòufu|tofu ; 店|diàn|shop ; ？'), L['04'], BELT0 - 0.02, False),
 (MA, '冠军也要三点起床，磨豆子。', 'Guànjūn yě yào sān diǎn qǐchuáng, mò dòuzi.', 'Champions get up at three and grind beans too.', toks('冠军|guànjūn|a champion ; 也|yě|also ; 要|yào|have to ; 三点|sān diǎn|three o\'clock ; 起床|qǐchuáng|to get up ; ， ; 磨|mò|to grind in a mill ; 豆子|dòuzi|beans ; 。'), L['05'], POLI0 - 0.04, False),
 (AN, '太好了！我最爱吃铁兰的豆腐！', 'Tài hǎo le! Wǒ zuì ài chī Tiě Lán de dòufu!', "Great! I LOVE eating Tie Lan's tofu!", toks('太好了|tài hǎo le|great ; ！ ; 我|wǒ|I ; 最|zuì|most ; 爱|ài|to love ; 吃|chī|to eat ; 铁兰|Tiě Lán|Tie Lan ; 的|de|\'s ; 豆腐|dòufu|tofu ; ！'), L['06'], STOP0 - 0.04, False),
 (SI, '“吃她的豆腐”……是占她便宜的意思。' if BILI else '“吃她的豆腐”……是占她便宜。', '“Chī tā de dòufu”… shì zhàn tā piányi' + (' de yìsi.' if BILI else '.'), '“Eating her tofu” means… taking advantage of her.' if BILI else '“Eating her tofu” means… copping a feel.',
  toks('“ ; 吃|chī|to eat ; 她的|tā de|her ; 豆腐|dòufu|tofu ; ”…… ; 是|shì|is ; 占|zhàn|to take ; 她|tā|her ; 便宜|piányi|an advantage ; ' + ('的意思|de yìsi|means ; ' if BILI else '') + '。'), L['08'], HORR0 if BILI else L['08'] + wt('08', '用') - 0.06, False),
] + ([] if BILI else [(SI, '用手。', 'Yòng shǒu.', 'With your HANDS.', toks('用|yòng|to use ; 手|shǒu|hand ; 。'), L['08'] + wt('08', '用') - 0.05, HORR0 + 0.5, False)]) + [
 (AN, '我没吃过！一口都没吃过！', 'Wǒ méi chīguo! Yì kǒu dōu méi chīguo!', "I've never had any! Not ONE bite!", toks('我|wǒ|I ; 没|méi|not ; 吃|chī|to eat ; 过|guo|(ever) ; ！ ; 一口|yì kǒu|one bite ; 都|dōu|even ; 没|méi|not ; 吃|chī|to eat ; 过|guo|(ever) ; ！'), L['09'], BOWL0 + 0.2, False),
 (MA, '……那你亏了。', '…Nà nǐ kuī le.', '…Your loss.', toks('…… ; 那|nà|then ; 你|nǐ|you ; 亏|kuī|to lose out ; 了|le|(now) ; 。'), L['10'] - 0.05, SACK0 - 0.5, False),
 (LAN, '床。', 'Chuáng.', 'Bed.', toks('床|chuáng|bed ; 。'), L['11'] - 0.03, L['11'] + 1.7, False),
 (LAN, '规矩：我打，你说。', 'Guīju: wǒ dǎ, nǐ shuō.', 'The rule: I hit. You talk.', toks('规矩|guīju|a rule ; ： ; 我|wǒ|I ; 打|dǎ|to hit ; ， ; 你|nǐ|you ; 说|shuō|to speak ; 。'), L['12'], FIST0 - 0.03, False),
 (LAN, '说错一个声调，挨一下。', 'Shuō cuò yí ge shēngdiào, ái yí xià.', 'One wrong tone, one punch.', toks('说错|shuō cuò|to say wrong ; 一个|yí ge|one ; 声调|shēngdiào|a tone ; ， ; 挨|ái|to get, to suffer ; 一下|yí xià|one time ; 。'), L['13'], MUTT0 - 0.45, False),
 (AN, '……我会死在豆腐店里。', '…Wǒ huì sǐ zài dòufu diàn li.', "…I'm gonna die in a tofu shop.", toks('…… ; 我|wǒ|I ; 会|huì|will ; 死|sǐ|to die ; 在|zài|at ; 豆腐店|dòufu diàn|tofu shop ; 里|li|in ; 。'), L['14'] - 0.04, TAST0 - 0.1, True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
cues[0]['big'] = 1                                   # the opening: huge words beside her face (captions.py)
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
