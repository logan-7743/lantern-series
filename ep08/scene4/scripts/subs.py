# Caption cues for Ep08 scene 4 (假, script rows 1-16).   usage: subs.py OUT.json [--bili]     --bili: 鹰哥 wherever the full cut has 硬哥
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from times import *  # noqa
BILI = '--bili' in sys.argv; YG, YGP, YGE = ('鹰哥', 'Yīng gē', 'Eagle Bro') if BILI else ('硬哥', 'Yìng gē', 'Hard Bro')
TARGET = {'假', '放假', '真的', '一起', '粉丝', '证据', '赔', '介意'}
AN, SI, BAI, LY, RX, MG = '安守仁', '刘丝雨', '白师父', '陆野', 'Rex Calloway', '品牌经理'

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
 ('热搜', f'【{YG}踢馆是假赛】', f'{YGP} tīguǎn shì jiǎsài', f'(headline) "{YGE.upper()}\'S CHALLENGE FIGHT WAS FIXED"',
  toks(f'【 ; {YG}|{YGP}|{YGE} ; 踢馆|tīguǎn|to challenge a gym ; 是|shì|is ; 假赛|jiǎsài|a fixed match ; 】'), HEAD + .15, READ - .02),
 (AN, f'“{YG}……假……”', f'"{YGP}… jià…"', f'"{YGE}… jià…"', toks(f'“ ; {YG}|{YGP}|{YGE} ; …… ; 假|jià|holiday (his reading) ; ……”'), L['02'], at('02', 3)),
 (AN, '放假的假！我们放假了！！', 'Fàngjià de jià! Wǒmen fàngjià le!!', "Jià like HOLIDAY! We got a HOLIDAY!!",
  toks('放假|fàngjià|to have a holiday ; 的|de|(of) ; 假|jià|holiday ; ！ ; 我们|wǒmen|we ; 放假|fàngjià|to have a holiday ; 了|le|(now) ; ！！'), at('02', 3), end_('02', .5)),
 (SI, '是“假”。假的。', 'Shì "jiǎ". Jiǎ de.', 'It\'s "jiǎ". FAKE.', toks('是|shì|is ; “ ; 假|jiǎ|fake ; ”。 ; 假|jiǎ|fake ; 的|de|(one) ; 。'), L['03'], at('03', 4)),
 (SI, '他们说，我们打的是假赛。', 'Tāmen shuō, wǒmen dǎ de shì jiǎsài.', "They're saying we fixed the fight.",
  toks('他们|tāmen|they ; 说|shuō|to say ; ， ; 我们|wǒmen|we ; 打|dǎ|to fight ; 的|de|(what we) ; 是|shì|is ; 假赛|jiǎsài|a fixed match ; 。'), at('03', 4), V1 - .02),
 (SI, '打赏，一人一半。', 'Dǎshǎng, yì rén yíbàn.', '(from the video) "And we split the tips."', toks('打赏|dǎshǎng|tips (on a live stream) ; ， ; 一|yī|one ; 人|rén|person ; 一半|yíbàn|half ; 。'), V1A, V2 - .02),
 (AN, '朋友嘛。', 'Péngyou ma.', '(from the video) "We\'re friends."', toks('朋友|péngyou|friend ; 嘛|ma|(of course) ; 。'), V2A - .05, V3 - .02),
 ('视频', '他们是朋友。他们分钱。', 'Tāmen shì péngyou. Tāmen fēn qián.', "(red text) They're friends. They split the money.",
  toks('他们|tāmen|they ; 是|shì|are ; 朋友|péngyou|friends ; 。 ; 他们|tāmen|they ; 分|fēn|to split ; 钱|qián|money ; 。'), V3 + .05, LG5 - .05),
 (AN, '可是这些……都是真的啊。', 'Kěshì zhèxiē… dōu shì zhēn de a.', '"But all of that… HAPPENED."',
  toks('可是|kěshì|but ; 这些|zhèxiē|these ; …… ; 都|dōu|all ; 是|shì|are ; 真的|zhēn de|real, true ; 啊|a|(!) ; 。'), L['05'], end_('05', .4), True),
 (SI, '每一句都是真的。', 'Měi yí jù dōu shì zhēn de.', 'Every line of it is true.', toks('每|měi|every ; 一|yí|one ; 句|jù|(line, sentence) ; 都|dōu|all ; 是|shì|is ; 真的|zhēn de|true ; 。'), L['06'], at('06', 4, -.2)),
 (SI, '放在一起，就是假的。', 'Fàng zài yìqǐ, jiù shì jiǎ de.', "Put together, it's a lie.", toks('放|fàng|to put ; 在|zài|at ; 一起|yìqǐ|together ; ， ; 就|jiù|then ; 是|shì|is ; 假|jiǎ|fake ; 的|de|(one) ; 。'), at('06', 4, -.2), end_('06', .8)),
 (RX, '我的心都碎了。', 'Wǒ de xīn dōu suì le.', '"It breaks my heart."', toks('我的|wǒ de|my ; 心|xīn|heart ; 都|dōu|(even) ; 碎|suì|to shatter ; 了|le|(done) ; 。'), L['07'], at('07', 4), True),
 (RX, '假赛？在我的运动里？', 'Jiǎsài? Zài wǒ de yùndòng lǐ?', '"A fixed fight? In MY sport?"', toks('假赛|jiǎsài|a fixed match ; ？ ; 在|zài|in ; 我的|wǒ de|my ; 运动|yùndòng|sport ; 里|lǐ|inside ; ？'), at('07', 4), end_('07', .35), True),
 ('雷总', '先暂停。对不起，兄弟。', 'Xiān zàntíng. Duìbuqǐ, xiōngdi.', '(text message) "On hold for now. Sorry, brother."', toks('先|xiān|first, for now ; 暂停|zàntíng|to pause ; 。 ; 对不起|duìbuqǐ|sorry ; ， ; 兄弟|xiōngdi|brother ; 。'), NOTE + .1, DOOR - .05),
 (LY, '我的粉丝说我收了钱。', 'Wǒ de fěnsī shuō wǒ shōu le qián.', 'My fans say I got paid.', toks('我的|wǒ de|my ; 粉丝|fěnsī|fans ; 说|shuō|to say ; 我|wǒ|I ; 收|shōu|to take, receive ; 了|le|(done) ; 钱|qián|money ; 。'), L['09'], at('09', 7, -.3)),
 (LY, '……我真希望我收了。', '…Wǒ zhēn xīwàng wǒ shōu le.', '…I wish I HAD.', toks('…… ; 我|wǒ|I ; 真|zhēn|really ; 希望|xīwàng|to wish ; 我|wǒ|I ; 收|shōu|to take, receive ; 了|le|(done) ; 。'), at('09', 7), end_('09', .35)),
 ('Rex', '打断点什么。直播。', 'Dǎduàn diǎn shénme. Zhíbō.', '(message, before the fight) "BREAK something. Live."', toks('打断|dǎduàn|to break ; 点|diǎn|a bit ; 什么|shénme|something ; 。 ; 直播|zhíbō|live stream ; 。'), EV + .1, SI11 - .05),
 (SI, '发出去，我们就赢了。', 'Fā chūqu, wǒmen jiù yíng le.', 'Post this and we win.', toks('发|fā|to post, send ; 出去|chūqu|out ; ， ; 我们|wǒmen|we ; 就|jiù|then ; 赢|yíng|to win ; 了|le|(done) ; 。'), L['11'], end_('11', .6)),
 (LY, '发出去，我要赔五年的钱。', 'Fā chūqu, wǒ yào péi wǔ nián de qián.', 'Post it and I owe him five YEARS of pay.', toks('发|fā|to post, send ; 出去|chūqu|out ; ， ; 我|wǒ|I ; 要|yào|have to ; 赔|péi|to pay back damages ; 五|wǔ|five ; 年|nián|years ; 的|de|(of) ; 钱|qián|money ; 。'), L['12'], L['12'] + wi('12', 7) + 1.0),
 (LY, '……发吧。', '…Fā ba.', '…Go ahead.', toks('…… ; 发|fā|to post, send ; 吧|ba|(go on) ; 。'), at('12', 8), end_('12', .3)),
 (AN, '不发。你没踢。我也不踢。', 'Bù fā. Nǐ méi tī. Wǒ yě bù tī.', "No. You didn't kick. I won't either.", toks('不|bù|not ; 发|fā|to post, send ; 。 ; 你|nǐ|you ; 没|méi|did not ; 踢|tī|to kick ; 。 ; 我|wǒ|I ; 也|yě|also ; 不|bù|not ; 踢|tī|to kick ; 。'), L['13'], end_('13', .4)),
 (MG, f'{YG}！我们不介意！假的也行！', f'{YGP}! Wǒmen bú jièyì! Jiǎ de yě xíng!', f"{YGE}! We don't mind! Fake is fine!", toks(f'{YG}|{YGP}|{YGE} ; ！ ; 我们|wǒmen|we ; 不|bú|not ; 介意|jièyì|to mind ; ！ ; 假|jiǎ|fake ; 的|de|(one) ; 也|yě|also ; 行|xíng|OK ; ！'), L['14'], at('14', 9)),
 (MG, '我们的也是假的！', 'Wǒmen de yě shì jiǎ de!', 'OURS is fake too!', toks('我们的|wǒmen de|ours ; 也|yě|also ; 是|shì|is ; 假|jiǎ|fake ; 的|de|(one) ; ！'), at('14', 9), end_('14', .3)),
 (AN, '不用了。我的是真的。', 'Búyòng le. Wǒ de shì zhēn de.', 'No thank you. Mine is REAL.', toks('不用|búyòng|no need ; 了|le|(now) ; 。 ; 我的|wǒ de|mine ; 是|shì|is ; 真的|zhēn de|real ; 。'), L['15'], WIDE + .55),
 (BAI, '真的，就叫他们上来看。', 'Zhēn de, jiù jiào tāmen shànglai kàn.', "If it's real, tell them to come up and look.", toks('真的|zhēn de|real ; ， ; 就|jiù|then ; 叫|jiào|to tell (someone to) ; 他们|tāmen|them ; 上来|shànglai|to come up ; 看|kàn|to look ; 。'), L['16'], min(end_('16', .7), shot_start('doorway') - .03)),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
for c in cues: assert ''.join(k['t'] for k in c['tokens']) == c['zh'], (c['zh'], ''.join(k['t'] for k in c['tokens']))
json.dump({'id': 'ep08-scene4' + ('-bili' if BILI else ''), 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
