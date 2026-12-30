# Caption cues for ep06 scene 6 (筷子, script rows 1-23).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'筷子', '师傅', '坐', '腰', '姿势', '替', '活着', '没听懂'}
AN, SI, TI, BA, SH, PA = '安守仁', '刘丝雨', '铁兰', '白师父', '瘦哥', '胖哥'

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
 (BA, '眼镜。', 'Yǎnjìng.', 'Glasses.', toks('眼镜|yǎnjìng|glasses ; 。'), L['01'], BAI1, False),
 (BA, '也是你的？', 'Yě shì nǐ de?', 'Yours as well?', toks('也|yě|also ; 是|shì|is ; 你的|nǐ de|yours ; ？'), BAI1, end_('01', 0.4), False),
 (AN, '是我的！谢谢师傅！', 'Shì wǒ de! Xièxie shīfu!', 'Mine! Thank you, shīfu!', toks('是|shì|is ; 我的|wǒ de|mine ; ！ ; 谢谢|xièxie|thank you ; 师傅|shīfu|shīfu (polite address for a skilled worker) ; ！'), L['02'], end_('02', 0.35), False),
 (BA, '老六。', 'Lǎo Liù.', 'Number Six.', toks('老六|Lǎo Liù|Number Six (a nickname) ; 。'), L['04a'], L['04b'] - 0.05, False),
 (BA, '坐。', 'Zuò.', 'Sit.', toks('坐|zuò|to sit ; 。'), L['04b'], end_('04b', 0.95), False),
 (BA, '管猴的没教你？', 'Guǎn hóu de méi jiāo nǐ?', "Didn't the warden teach you?", toks('管猴的|guǎn hóu de|the monkey warden ; 没|méi|did not ; 教|jiāo|to teach ; 你|nǐ|you ; ？'), L['06'], wa('06', '拿'), False),
 (BA, '拿吃的换。', 'Ná chī de huàn.', 'You TRADE them food.', toks('拿|ná|with, to take ; 吃的|chī de|food ; 换|huàn|to trade ; 。'), wa('06', '拿'), end_('06', 0.4), False),
 (AN, '他教了。', 'Tā jiāo le.', 'He did.', toks('他|tā|he ; 教|jiāo|to teach ; 了|le|(done) ; 。'), L['07'], wa('07', '我'), False),
 (AN, '我……没听懂。', 'Wǒ… méi tīng dǒng.', "I… didn't understand him.", toks('我|wǒ|I ; …… ; 没听懂|méi tīng dǒng|didn\'t understand (by listening) ; 。'), wa('07', '我'), end_('07', 0.95), False),
 (SH, '老人家，那个眼镜是我们的。', 'Lǎorénjia, nàge yǎnjìng shì wǒmen de.', 'Sir. Those glasses are ours.', toks('老人家|lǎorénjia|sir (polite, to an old person) ; ， ; 那个|nàge|that ; 眼镜|yǎnjìng|glasses ; 是|shì|are ; 我们的|wǒmen de|ours ; 。'), L['08'], SWEEP0, False),
 (PA, '……告诉老板。', '…Gàosu lǎobǎn.', '…Tell the boss.', toks('…… ; 告诉|gàosu|to tell ; 老板|lǎobǎn|boss ; 。'), L['10'], wa('10', '胸毛'), False),
 (PA, '胸毛，找到了。', 'Xiōngmáo, zhǎodào le.', 'We found the chest hair.', toks('胸毛|xiōngmáo|chest hair ; ， ; 找到|zhǎodào|to find ; 了|le|(done) ; 。'), wa('10', '胸毛'), end_('10', 0.4), False),
 (SH, '我们是游客。', 'Wǒmen shì yóukè.', 'We are tourists.', toks('我们|wǒmen|we ; 是|shì|are ; 游客|yóukè|tourists ; 。'), L['11'], end_('11', 0.5), False),
 (BA, '哎哟……我的腰。', 'Āiyō… wǒ de yāo.', 'Aiyo… my back.', toks('哎哟|āiyō|ouch ; …… ; 我的|wǒ de|my ; 腰|yāo|lower back ; 。'), L['12'], end_('12', 0.7), False),
 (TI, '师父。', 'Shīfu.', 'Master.', toks('师父|shīfu|master (one\'s own teacher) ; 。'), L['13'], wa('13', '说'), False),
 (TI, '说了多少次，别摆姿势。', 'Shuō le duōshao cì, bié bǎi zīshì.', 'How many times have I told you: stop POSING.', toks('说|shuō|to say ; 了|le|(done) ; 多少|duōshao|how many ; 次|cì|times ; ， ; 别|bié|don\'t ; 摆|bǎi|to strike (a pose) ; 姿势|zīshì|pose ; 。'), wa('13', '说'), end_('13', 0.35), False),
 (SI, '……谁？', '…Shéi?', '…Who?', toks('…… ; 谁|shéi|who ; ？'), L['14'], end_('14', 0.4), False),
 (BA, '“他还活着”？', '"Tā hái huózhe"?', '"He\'s still ALIVE"?', toks('“ ; 他|tā|he ; 还|hái|still ; 活着|huózhe|alive ; ” ; ？'), L['15'], wa('15', '龟'), False),
 (BA, '龟儿子。', 'Guī érzi.', 'Little bastards.', toks('龟儿子|guī érzi|son of a bitch (Sichuan, rude) ; 。'), wa('15', '龟'), end_('15', 0.8), False),
 (AN, '……猴子有百分之九十六？', '…Hóuzi yǒu bǎi fēn zhī jiǔshíliù?', '…The MONKEY got ninety-six?', toks('…… ; 猴子|hóuzi|monkey ; 有|yǒu|to have ; 百分之九十六|bǎi fēn zhī jiǔshíliù|96 percent ; ？'), L['17'], end_('17', 0.3), True),
 (BA, '我喊了两次“低头”。', 'Wǒ hǎn le liǎng cì "dī tóu".', 'I shouted "duck" twice.', toks('我|wǒ|I ; 喊|hǎn|to shout ; 了|le|(done) ; 两次|liǎng cì|twice ; “ ; 低头|dī tóu|to lower the head, to duck ; ” ; 。'), L['18'], wa('18', '第一次'), False),
 (BA, '第一次，你说“地图”。', 'Dì yī cì, nǐ shuō "dìtú".', 'The first time, you said "map".', toks('第一次|dì yī cì|the first time ; ， ; 你|nǐ|you ; 说|shuō|to say ; “ ; 地图|dìtú|map ; ” ; 。'), wa('18', '第一次'), end_('18', 0.3), False),
 (BA, '第二次，你听懂了。', 'Dì èr cì, nǐ tīng dǒng le.', 'The second time, you UNDERSTOOD.', toks('第二次|dì èr cì|the second time ; ， ; 你|nǐ|you ; 听懂|tīng dǒng|to understand (by listening) ; 了|le|(done) ; 。'), L['19a'], TAPG - 0.03, False),
 (BA, '没戴眼镜。', 'Méi dài yǎnjìng.', 'With no glasses on.', toks('没|méi|not ; 戴|dài|to wear ; 眼镜|yǎnjìng|glasses ; 。'), L['19b'], end_('19b', 0.5), False),
 (BA, '眼镜替你听。', 'Yǎnjìng tì nǐ tīng.', 'The glasses listen FOR you.', toks('眼镜|yǎnjìng|glasses ; 替|tì|in place of, for ; 你|nǐ|you ; 听|tīng|to listen ; 。'), L['20'], wa('20', '你', 1), False),
 (BA, '你自己，不听。', 'Nǐ zìjǐ, bù tīng.', "So you don't.", toks('你自己|nǐ zìjǐ|you yourself ; ， ; 不|bù|not ; 听|tīng|to listen ; 。'), wa('20', '你', 1), end_('20', 1.0), False),
 (BA, '手机。', 'Shǒujī.', 'Your phone.', toks('手机|shǒujī|mobile phone ; 。'), L['21'], wa('21', '牛肉'), False),
 (BA, '牛肉面味的。', 'Niúròu miàn wèi de.', 'Beef-noodle flavour.', toks('牛肉面|niúròu miàn|beef noodles ; 味的|wèi de|-flavoured ; 。'), wa('21', '牛肉'), SCR22 - 0.02, False),
 (BA, '……你要走？', '…Nǐ yào zǒu?', "…You're leaving?", toks('…… ; 你|nǐ|you ; 要|yào|to be about to, to want ; 走|zǒu|to leave ; ？'), L['22'], end_('22', 0.55), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene6', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第六场 (scene 6)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
