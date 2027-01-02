# Caption cues for Ep09 scene 7 (真可爱, script rows 1-17).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'耳朵', '拳头', '真', '可爱', '可怜', '可', '爱', '怜', '换', '看得见', '谢谢'}
AN, SI, BAI, TL = '安守仁', '刘丝雨', '白师父', '铁兰'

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
KA = "可爱|kě'ài|cute"
C = [
 (TL, '起来。用耳朵。', 'Qǐlai. Yòng ěrduo.', 'Get up. Use your ears.', toks('起来|qǐlai|get up ; 。 ; 用|yòng|to use ; 耳朵|ěrduo|ears ; 。'), L['02'], end_('02', .5)),
 (AN, '平……下去……往下……', 'Píng… xiàqu… wǎng xià…', 'Flat… down-and-up… falling…', toks('平|píng|flat ; …… ; 下去|xiàqu|to go down ; …… ; 往|wǎng|toward ; 下|xià|down ; ……'), L['04'], end_('04', .3)),
 (AN, '她的拳头在说……"真可爱"！', "Tā de quántou zài shuō… \"zhēn kě'ài\"!", 'Her fists are saying… "So CUTE"!', toks("她|tā|she ; 的|de|'s ; 拳头|quántou|a fist ; 在|zài|(in progress) ; 说|shuō|to say ; ……\" ; 真|zhēn|so, really ; "+KA+" ; \"！"), L['05'], end_('05', .7)),
 (SI, '……什么？？', '…Shénme??', '…WHAT??', toks('…… ; 什么|shénme|what ; ？？'), L['06'], end_('06', .45)),
 (AN, '真！', 'Zhēn!', 'SO!', toks('真|zhēn|so, really ; ！'), L['07'], DIP2),
 (AN, '可！', 'Kě!', 'CU—', toks('可|kě|(first half of "cute") ; ！'), L['08'], OVER2 + .1),
 (AN, '爱！！', 'Ài!!', '—TE!!', toks('爱|ài|love ; ！！'), L['09'], TOUCH),
 (TL, '……你说谁可爱？', "…Nǐ shuō shéi kě'ài?", "…WHO'S cute?", toks('…… ; 你|nǐ|you ; 说|shuō|to say ; 谁|shéi|who ; '+KA+' ; ？'), L['12'], end_('12', .4)),
 (AN, '你的拳！你的拳很可爱！', "Nǐ de quán! Nǐ de quán hěn kě'ài!", 'Your fists! Your FISTS are cute!', toks("你|nǐ|you ; 的|de|'s ; 拳|quán|a fist, a punch ; ！ ; 你|nǐ|you ; 的|de|'s ; 拳|quán|a fist, a punch ; 很|hěn|very ; "+KA+" ; ！"), L['13'], end_('13', .3)),
 (BAI, '他听得见。星期天，她也看得见。', 'Tā tīng de jiàn. Xīngqītiān, tā yě kàn de jiàn.', "He can hear it. On Sunday, SHE'LL be able to see it.", toks('他|tā|he ; 听得见|tīng de jiàn|can hear ; 。 ; 星期天|xīngqītiān|Sunday ; ， ; 她|tā|she ; 也|yě|too ; 看得见|kàn de jiàn|can see ; 。'), L['14'], end_('14', .55)),
 (BAI, '换一个字。', 'Huàn yí ge zì.', 'Change one word.', toks('换|huàn|to change ; 一|yí|one ; 个|ge|(measure word) ; 字|zì|a character, a word ; 。'), L['15'], end_('15', .65)),
 (TL, '真……可……怜。', 'Zhēn… kě… lián.', 'So… pi-ti-ful.', toks('真|zhēn|so, really ; …… ; 可|kě|(first half of "pitiful") ; …… ; 怜|lián|pity ; 。'), L['16a'], CROSS + .9),
 (TL, '谢谢。', 'Xièxie.', 'Thank you.', toks('谢谢|xièxie|thank you ; 。'), L['17'], end_('17', .9)),
]
C = [c[:7] + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene7', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第七场 真可爱 (scene 7)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
