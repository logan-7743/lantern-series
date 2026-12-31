# Caption cues for Ep08 scene 2 (红了, script rows 1-18).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'会员', '重新', '后天', '红', '代言', '太阳', '防晒', '防晒霜', '涂'}
AN, SI, LEI, MGR, XG = '安守仁', '刘丝雨', '雷总', '品牌经理', '星光传媒（短信）'
BILI = '--bili' in sys.argv      # caption strings of the milder version (its own voice timings are needed as well: audio/bili/)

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

X3, X7, X8, X10, X12, X14, X16, X16B = at('03', 6), at('07', 2), at('08', 3), at('10b', 3), at('12', 2), at('14', 4), at('16', 1), at('16', 5)
C = [
 (LEI, '兄弟！！我爱你！！', 'Xiōngdi!! Wǒ ài nǐ!!', 'BROTHER!! I LOVE YOU!!', toks('兄弟|xiōngdi|brother ; ！！ ; 我|wǒ|I ; 爱|ài|to love ; 你|nǐ|you ; ！！'), L['01'], end_('01', 0.3)),
 (SI, '上次你说“先暂停”。', 'Shàng cì nǐ shuō "xiān zàntíng".', 'Last time you said "on hold".', toks('上次|shàng cì|last time ; 你|nǐ|you ; 说|shuō|to say ; “ ; 先|xiān|first, for now ; 暂停|zàntíng|to pause ; ” ; 。'), L['02'], end_('02', 0.3)),
 (LEI, '会员天天问我：灯呢？', 'Huìyuán tiāntiān wèn wǒ: Dēng ne?', "My members ask me every day: where's Lantern?", toks("会员|huìyuán|member (of a gym) ; 天天|tiāntiān|every day ; 问|wèn|to ask ; 我|wǒ|me ; ： ; 灯|dēng|Lantern (the lamp) ; 呢|ne|and … ? ; ？"), L['03'], X3),
 (LEI, '十家店，重新签！', 'Shí jiā diàn, chóngxīn qiān!', 'Ten gyms, we sign again!', toks('十|shí|ten ; 家|jiā|(for shops) ; 店|diàn|shop, branch ; ， ; 重新|chóngxīn|again, from the start ; 签|qiān|to sign ; ！'), X3, end_('03', 0.25)),
 (SI, '钱呢？', 'Qián ne?', 'And the money?', toks('钱|qián|money ; 呢|ne|and … ? ; ？'), L['04'], end_('04', 0.3)),
 (LEI, '……后天。', '…Hòutiān.', '…The day after tomorrow.', toks('…… ; 后天|hòutiān|the day after tomorrow ; 。'), L['05'], end_('05', 1.2)),
 (SI, '十二个客户！', "Shí'èr ge kèhù!", 'Twelve clients!', toks('十二|shí\'èr|twelve ; 个|ge|(measure word) ; 客户|kèhù|client ; ！'), L['07'], X7),
 (SI, '守仁，你红了！', 'Shǒurén, nǐ hóng le!', "Shouren, you've gone RED!", toks("守仁|Shǒurén|Logan's Chinese name ; ， ; 你|nǐ|you ; 红|hóng|red; famous ; 了|le|(a change) ; ！"), X7, end_('07', 0.35)),
 (AN, '我红了？', 'Wǒ hóng le?', "I'm red?", toks('我|wǒ|I ; 红|hóng|red; famous ; 了|le|(a change) ; ？'), L['08'], X8),
 (AN, '……对。太阳。', '…Duì. Tàiyáng.', '…Yeah. The sun.', toks('…… ; 对|duì|right ; 。 ; 太阳|tàiyáng|the sun ; 。'), X8, end_('08', 0.25)),
 (MGR, '鹰哥！！我们想请您代言！' if BILI else '硬哥！！我们想请您代言！', ('Yīng gē' if BILI else 'Yìng gē') + '!! Wǒmen xiǎng qǐng nín dàiyán!', ('EAGLE BRO' if BILI else 'HARD BRO') + '!! We want you as our spokesman!',
  toks(('鹰哥|yīng gē|"Eagle Bro"' if BILI else '硬哥|yìng gē|"Hard Bro"') + ' ; ！！ ; 我们|wǒmen|we ; 想|xiǎng|would like to ; 请|qǐng|to invite ; 您|nín|you (polite) ; 代言|dàiyán|to endorse, to be the face of ; ！'), L['09'], end_('09', 0.8)),
 (AN, '“生……发……霜。”' if BILI else '“壮……阳……霜。”', '"Shēng… fà… shuāng."' if BILI else '"Zhuàng… yáng… shuāng."', '"Shēng… fà… cream."' if BILI else '"Zhuàng… yáng… cream."',
  toks('“ ; 生|shēng|to grow ; …… ; 发|fà|hair ; …… ; 霜|shuāng|cream ; 。 ; ”' if BILI else '“ ; 壮|zhuàng|strong ; …… ; 阳|yáng|sun; male ; …… ; 霜|shuāng|cream ; 。 ; ”'), L['10a'], end_('10a', 0.35)),
 (AN, '“发”是头发？' if BILI else '“阳”是太阳。', '"Fà" shì tóufa?' if BILI else '"Yáng" shì tàiyáng.', '"Fà" is… hair?' if BILI else 'Yáng is the SUN.', toks('“ ; 发|fà|hair ; ” ; 是|shì|is ; 头发|tóufa|hair ; ？' if BILI else '“ ; 阳|yáng|sun ; ” ; 是|shì|is ; 太阳|tàiyáng|the sun ; 。'), L['10b'], X10),
 (AN, '防晒霜！！', 'Fángshàishuāng!!', "It's SUNSCREEN!!", toks('防晒霜|fángshàishuāng|sunscreen ; ！！'), X10, end_('10b', 0.35)),
 (AN, '很好！我每天都用！', 'Hěn hǎo! Wǒ měi tiān dōu yòng!', 'Great! I use it every day!', toks('很好|hěn hǎo|very good ; ！ ; 我|wǒ|I ; 每天|měi tiān|every day ; 都|dōu|(all, always) ; 用|yòng|to use ; ！'), L['12'], end_('12', 0.3)),
 (MGR, '每……每天？！', 'Měi… měi tiān?!', 'Every… every DAY?!', toks('每|měi|every ; …… ; 每天|měi tiān|every day ; ？！'), L['13'], end_('13', 0.55)),
 (AN, '我师父也要！', 'Wǒ shīfu yě yào!', 'My master needs some too!', toks('我|wǒ|my ; 师父|shīfu|master ; 也|yě|too ; 要|yào|to want, to need ; ！'), L['14'], X14),
 (AN, '他老了，要多涂一点！', 'Tā lǎo le, yào duō tú yìdiǎn!', "He's old, he needs EXTRA!", toks('他|tā|he ; 老|lǎo|old ; 了|le|(a change) ; ， ; 要|yào|to need ; 多|duō|more ; 涂|tú|to put on (cream) ; 一点|yìdiǎn|a bit ; ！'), X14, end_('14', 0.25)),
 (AN, '……有点热。', '…Yǒudiǎn rè.', "…It's a bit warm.", toks('…… ; 有点|yǒudiǎn|a bit ; 热|rè|hot, warm ; 。'), L['15'], end_('15', 0.6)),
 (SI, '守仁。', 'Shǒurén.', 'Shouren.', toks("守仁|Shǒurén|Logan's Chinese name ; 。"), L['16'], X16),
 (SI, '那不是防晒的。', 'Nà bú shì fángshài de.', "It's not for the sun.", toks('那|nà|that ; 不是|bú shì|is not ; 防晒|fángshài|sun protection ; 的|de|(the kind that) ; 。'), X16, X16B),
 (SI, '是长头发的。' if BILI else '是……让你“硬”的。', 'Shì zhǎng tóufa de.' if BILI else 'Shì… ràng nǐ "yìng" de.', "It's for growing HAIR." if BILI else "It's… for making you HARD.",
  toks('是|shì|is ; 长|zhǎng|to grow ; 头发|tóufa|hair ; 的|de|(the kind that) ; 。' if BILI else '是|shì|is ; …… ; 让|ràng|to make, to let ; 你|nǐ|you ; “ ; 硬|yìng|hard ; ” ; 的|de|(the kind that) ; 。'), X16B, end_('16', 0.9)),
 (XG, '刘小姐，我们想签您。', 'Liú xiǎojie, wǒmen xiǎng qiān nín.', 'Miss Liu, we would like to sign you.', toks('刘|Liú|Liu (her surname) ; 小姐|xiǎojie|Miss ; ， ; 我们|wǒmen|we ; 想|xiǎng|would like to ; 签|qiān|to sign ; 您|nín|you (polite) ; 。'), MSG18 + 0.05, MSG18 + 1.55),
 (XG, '只签您一个人。', 'Zhǐ qiān nín yí ge rén.', 'Only you. Nobody else.', toks('只|zhǐ|only ; 签|qiān|to sign ; 您|nín|you (polite) ; 一个人|yí ge rén|one person, alone ; 。'), MSG18 + 1.6, READ18 - 0.02),
 (XG, '只签您一个人。', 'Zhǐ qiān nín yí ge rén.', 'Only you. Nobody else.', toks('只|zhǐ|only ; 签|qiān|to sign ; 您|nín|you (polite) ; 一个人|yí ge rén|one person, alone ; 。'), MSG18B + 0.05, DOWN18 - 0.02),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
