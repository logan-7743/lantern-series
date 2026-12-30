# Caption cues for ep06 scene 8 (星期天, script rows 1-10).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'无座', '打赏', '马步', '机票', '教练', '起床'}
AN, SI, SH, REX, MUM = '安守仁', '刘丝雨', '瘦哥', 'Rex Calloway', '妈妈'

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
 (SI, '打赏一千零三十五。', 'Dǎshǎng yì qiān líng sānshíwǔ.', 'Tips: one thousand and thirty-five.',
  toks('打赏|dǎshǎng|a tip from a viewer ; 一千|yì qiān|one thousand ; 零|líng|and (zero) ; 三十五|sānshíwǔ|thirty-five ; 。'), L['02'], INS0, False),
 (SI, '三张无座，一千零三十五。', 'Sān zhāng wúzuò, yì qiān líng sānshíwǔ.', 'Three standing tickets: one thousand and thirty-five.',
  toks('三|sān|three ; 张|zhāng|(counting tickets) ; 无座|wúzuò|no seat, standing ; ， ; 一千|yì qiān|one thousand ; 零|líng|and (zero) ; 三十五|sānshíwǔ|thirty-five ; 。'), INS0, end_('02', 0.6), False),
 (SH, '老板，眼镜没拿到。他有师父了。', 'Lǎobǎn, yǎnjìng méi nádào. Tā yǒu shīfu le.', "Boss. We didn't get the glasses. He's got a master now.",
  toks('老板|lǎobǎn|boss ; ， ; 眼镜|yǎnjìng|glasses ; 没|méi|did not ; 拿到|nádào|to get hold of ; 。 ; 他|tā|he ; 有|yǒu|to have ; 师父|shīfu|master, teacher ; 了|le|(now) ; 。'), L['03'], end_('03', 0.2), False),
 (REX, '那个老古董还活着？', 'Nàge lǎo gǔdǒng hái huózhe?', '"That fossil\'s still alive?"',
  toks('那个|nàge|that ; 老古董|lǎo gǔdǒng|old fossil, antique ; 还|hái|still ; 活着|huózhe|alive ; ？'), L['04'], WRITE0, True),
 (REX, '……给陆野打电话。下个星期不是切磋。', '…Gěi Lù Yě dǎ diànhuà. Xià ge xīngqī bú shì qiēcuō.', '"…Call Lu Ye. Next week is not sparring."',
  toks('…… ; 给|gěi|to ; 陆野|Lù Yě|Lu Ye ; 打电话|dǎ diànhuà|to phone ; 。 ; 下个星期|xià ge xīngqī|next week ; 不是|bú shì|is not ; 切磋|qiēcuō|friendly sparring ; 。'), WRITE0, CALL2, True),
 (REX, '我要镜头里有东西断。', 'Wǒ yào jìngtóu lǐ yǒu dōngxi duàn.', '"I want something BROKEN on camera."',
  toks('我|wǒ|I ; 要|yào|to want ; 镜头里|jìngtóu lǐ|on camera ; 有|yǒu|there is ; 东西|dōngxi|something ; 断|duàn|to break, to snap ; 。'), CALL2, HANG0, True),
 (REX, '下周不是切磋。打断点什么。直播。', 'Xià zhōu bú shì qiēcuō. Dǎduàn diǎn shénme. Zhíbō.', '(text message) "Next week is not sparring. Break something. Live."',
  toks('下周|xià zhōu|next week ; 不是|bú shì|is not ; 切磋|qiēcuō|friendly sparring ; 。 ; 打断|dǎduàn|to break (by hitting) ; 点|diǎn|a bit ; 什么|shénme|something ; 。 ; 直播|zhíbō|live stream ; 。'), MSGL0 + 0.25, MSGL2, False),
 (REX, '合同第9条。', 'Hétong dì jiǔ tiáo.', '(text message) "Contract, clause 9."',
  toks('合同|hétong|contract ; 第9条|dì jiǔ tiáo|clause nine ; 。'), MSGL2, GYMD0 - 0.04, False),
 (MUM, '你爸还没睡。你说一声就行，宝贝。', 'Nǐ bà hái méi shuì. Nǐ shuō yì shēng jiù xíng, bǎobèi.', '(text message) "Dad\'s still up. Just say the word, honey."',
  toks('你爸|nǐ bà|your dad ; 还没|hái méi|still not ; 睡|shuì|to sleep ; 。 ; 你|nǐ|you ; 说一声|shuō yì shēng|say the word ; 就行|jiù xíng|is enough ; ， ; 宝贝|bǎobèi|honey ; 。'), BAN6 + 0.2, SLEEP0 - 0.04, False),
 (AN, '今晚不回。妈，', 'Jīnwǎn bù huí. Mā,', '"Not tonight, Mom."',
  toks('今晚|jīnwǎn|tonight ; 不|bù|not ; 回|huí|to go back ; 。 ; 妈|mā|Mom ; ，'), L['08'], TYPE0, True),
 (AN, '我找到教练了。他站着睡觉。', 'Wǒ zhǎodào jiàoliàn le. Tā zhànzhe shuìjiào.', '"I found a coach. He sleeps standing up."',
  toks('我|wǒ|I ; 找到|zhǎodào|to find ; 教练|jiàoliàn|coach ; 了|le|(done) ; 。 ; 他|tā|he ; 站着|zhànzhe|standing ; 睡觉|shuìjiào|to sleep ; 。'), TYPE0, end_('08', 0.5), True),
 (MUM, '好的，宝贝。你爸会继续盯着机票。……教练是马吗？', 'Hǎo de, bǎobèi. Nǐ bà huì jìxù dīngzhe jīpiào. …Jiàoliàn shì mǎ ma?', '(text message) "OK honey. Dad\'ll keep watching fares. …Is the coach a horse?"',
  toks('好的|hǎo de|OK ; ， ; 宝贝|bǎobèi|honey ; 。 ; 你爸|nǐ bà|your dad ; 会|huì|will ; 继续|jìxù|to keep on ; 盯着|dīngzhe|to watch closely ; 机票|jīpiào|plane ticket ; 。 ; …… ; 教练|jiàoliàn|coach ; 是|shì|to be ; 马|mǎ|horse ; 吗|ma|(question) ; ？'), REPLY + 0.1, AWAY0 - 0.04, False),
 (SI, '明天早上，拍师父起床。', 'Míngtiān zǎoshang, pāi shīfu qǐchuáng.', 'Tomorrow morning we film the master getting out of bed.',
  toks('明天|míngtiān|tomorrow ; 早上|zǎoshang|morning ; ， ; 拍|pāi|to film ; 师父|shīfu|master, teacher ; 起床|qǐchuáng|to get out of bed ; 。'), L['10'], end_('10', 0.75), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep06-scene8', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第6集 · 第八场 (scene 8)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
