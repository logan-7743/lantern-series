# Caption cues for ep04 scene 1 (打针, script rows 1-19).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'打针', '屁股', '冰', '有病', '听懂', '关心', '看热闹'}
AN, SI = '安守仁', '刘丝雨'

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
def at(lid, w, d=-0.08): return L[lid] + wt(lid, w) + d

DOC, PA = '医生', '广播'
C = [
 (PA, '请106号，到3号诊室。', 'Qǐng yāo líng liù hào, dào sān hào zhěnshì.', '(loudspeaker) Number 106, to room 3.',
  toks('请|qǐng|please ; 106号|yāo líng liù hào|number 106 ; ， ; 到|dào|go to ; 3号|sān hào|number 3 ; 诊室|zhěnshì|consulting room ; 。'), L['00'], end_('00', 0.35), False),
 (DOC, '脸怎么了？', 'Liǎn zěnme le?', 'What happened to your face?',
  toks('脸|liǎn|face ; 怎么了|zěnme le|what happened ; ？'), L['02'], end_('02', 0.7), False),
 (AN, '一个冠军……扇我耳光。', 'Yí ge guànjūn… shān wǒ ěrguāng.', 'A champion… slapped me.',
  toks('一个|yí ge|a ; 冠军|guànjūn|champion ; …… ; 扇|shān|to slap ; 我|wǒ|me ; 耳光|ěrguāng|a slap in the face ; 。'), L['03'], at('03', '两次', -0.2), False),
 (AN, '两次。', 'Liǎng cì.', 'Twice.', toks('两|liǎng|two ; 次|cì|times ; 。'), at('03', '两次', -0.1), end_('03', 0.6), False),
 ('表格', '职业：CEO　受伤原因：钢管 ×1，耳光 ×2', 'Zhíyè: CEO   Shòushāng yuányīn: gāngguǎn ×1, ěrguāng ×2', '(the form) Occupation: CEO.  Cause of injury: steel pipe ×1, slaps ×2',
  toks('职业|zhíyè|occupation ; ： ; CEO ; 　 ; 受伤|shòushāng|injury ; 原因|yuányīn|cause ; ： ; 钢管|gāngguǎn|steel pipe ;  ×1 ; ， ; 耳光|ěrguāng|slap in the face ;  ×2'), FORM0 + 0.3, TAPE0 - 0.1, False),
 (DOC, '鼻子没断。肩膀回家冰敷。', 'Bízi méi duàn. Jiānbǎng huí jiā bīngfū.', "The nose isn't broken. Ice the shoulder at home.",
  toks('鼻子|bízi|nose ; 没|méi|not ; 断|duàn|broken ; 。 ; 肩膀|jiānbǎng|shoulder ; 回家|huí jiā|go home ; 冰|bīng|ice ; 敷|fū|apply (a compress) ; 。'), L['05'], end_('05', 0.45), False),
 (AN, '冰。一声。不是“病”。', 'Bīng. Yī shēng. Bú shì "bìng".', 'Ice. First tone. Not "disease".',
  toks('冰|bīng|ice ; 。 ; 一声|yī shēng|first tone ; 。 ; 不是|bú shì|is not ; “ ; 病|bìng|illness ; ” ; 。'), L['06'], end_('06', 0.35), False),
 (DOC, '……你有病。', '…Nǐ yǒu bìng.', '…There is something wrong with you.',
  toks('…… ; 你|nǐ|you ; 有病|yǒu bìng|be ill; slang: "you\'re nuts" ; 。'), L['07'], end_('07', 0.9), False),
 (DOC, '被钢管打的？', 'Bèi gāngguǎn dǎ de?', 'Hit with a steel pipe?',
  toks('被|bèi|by (passive) ; 钢管|gāngguǎn|steel pipe ; 打|dǎ|hit ; 的|de|(it was) ; ？'), L['08'], at('08', '那', -0.15), False),
 (DOC, '那要打针。打屁股。', 'Nà yào dǎ zhēn. Dǎ pìgu.', 'Then you get a shot. In the butt.',
  toks('那|nà|then ; 要|yào|need to ; 打针|dǎ zhēn|get an injection ; 。 ; 打|dǎ|"hit" / give (a shot) ; 屁股|pìgu|butt ; 。'), at('08', '那', -0.08), end_('08', 0.3), False),
 (AN, '打……屁股？！', 'Dǎ… pìgu?!', 'Hit… my butt?!',
  toks('打|dǎ|hit ; …… ; 屁股|pìgu|butt ; ？！'), L['09'], at('09', '丝雨', -0.12), False),
 (AN, '丝雨！她要打我的屁股！', 'Sīyǔ! Tā yào dǎ wǒ de pìgu!', "Siyu! She's going to SPANK me!",
  toks('丝雨|Sīyǔ|Siyu ; ！ ; 她|tā|she ; 要|yào|is going to ; 打|dǎ|hit ; 我的|wǒ de|my ; 屁股|pìgu|butt ; ！'), at('09', '丝雨', -0.06), end_('09', 0.35), False),
 (DOC, '是打针。针，打在屁股上。', 'Shì dǎ zhēn. Zhēn, dǎ zài pìgu shang.', "It's an injection. The needle goes in the butt.",
  toks('是|shì|it is ; 打针|dǎ zhēn|an injection ; 。 ; 针|zhēn|needle ; ， ; 打|dǎ|goes ; 在|zài|in ; 屁股|pìgu|butt ; 上|shang|on ; 。'), L['10'], end_('10', 0.6), False),
 (SI, '今天打你的人够多了。', 'Jīntiān dǎ nǐ de rén gòu duō le.', 'Enough people have hit you today.',
  toks('今天|jīntiān|today ; 打|dǎ|hit ; 你|nǐ|you ; 的|de|(who) ; 人|rén|people ; 够|gòu|enough ; 多|duō|many ; 了|le|(already) ; 。'), L['11'], end_('11', 0.5), False),
 (DOC, '一个星期不能喝酒，不能吃辣，', 'Yí ge xīngqī bù néng hē jiǔ, bù néng chī là,', 'One week: no drinking, no spicy food,',
  toks('一个|yí ge|one ; 星期|xīngqī|week ; 不能|bù néng|may not ; 喝酒|hē jiǔ|drink alcohol ; ， ; 不能|bù néng|may not ; 吃辣|chī là|eat spicy food ; ，'), L['13'], BLANK0 - 0.03, False),
 (DOC, '不能打架。听懂了吗？', 'bù néng dǎjià. Tīng dǒng le ma?', 'no fighting. Got it?',
  toks('不能|bù néng|may not ; 打架|dǎjià|fight ; 。 ; 听懂|tīng dǒng|understand (by ear) ; 了|le|(done) ; 吗|ma|(question) ; ？'), BLANK0, end_('13', 0.35), False),
 (AN, '听懂了！', 'Tīng dǒng le!', 'Totally got it!',
  toks('听懂|tīng dǒng|understand (by ear) ; 了|le|(done) ; ！'), L['14'], end_('14', 0.9), False),
 ('评论', '今天怎么没更新？', 'Jīntiān zěnme méi gēngxīn?', '(comment) Why no upload today?',
  toks('今天|jīntiān|today ; 怎么|zěnme|how come ; 没|méi|no ; 更新|gēngxīn|update ; ？'), CMT[0] + 0.05, CMT[1], False),
 ('评论', '老外呢？', 'Lǎowài ne?', "(comment) Where's the foreigner?", toks('老外|lǎowài|foreigner ; 呢|ne|(where is…?) ; ？'), CMT[1] + 0.05, CMT[2], False),
 ('评论', '老外死了吗？', 'Lǎowài sǐ le ma?', '(comment) Is the foreigner dead?', toks('老外|lǎowài|foreigner ; 死了|sǐ le|dead ; 吗|ma|(question) ; ？'), CMT[2] + 0.05, CMT[3], False),
 ('评论', '死了记得发视频。', 'Sǐ le jìde fā shìpín.', "(comment) If he's dead, remember to post the video.",
  toks('死了|sǐ le|if dead ; 记得|jìde|remember to ; 发|fā|post ; 视频|shìpín|video ; 。'), CMT[3] + 0.05, DRAFT, False),
 ('手机', '草稿箱 · 2个视频 · 未发布', 'Cǎogǎo xiāng · liǎng ge shìpín · wèi fābù', '(her phone) Drafts · 2 videos · not posted',
  toks('草稿箱|cǎogǎo xiāng|drafts folder ;  ·  ; 2个|liǎng ge|two ; 视频|shìpín|videos ;  ·  ; 未|wèi|not yet ; 发布|fābù|posted'), DRAFT + 0.1, OTS0 - 0.1, False),
 (AN, '你的粉丝……很关心我。', 'Nǐ de fěnsī… hěn guānxīn wǒ.', 'Your followers… really care about me.',
  toks('你的|nǐ de|your ; 粉丝|fěnsī|followers, fans ; …… ; 很|hěn|really ; 关心|guānxīn|care about ; 我|wǒ|me ; 。'), L['16'], end_('16', 0.4), False),
 (SI, '那不叫关心。那叫看热闹。', 'Nà bú jiào guānxīn. Nà jiào kàn rènao.', "That's not caring. That's rubbernecking.",
  toks('那|nà|that ; 不|bú|not ; 叫|jiào|is called ; 关心|guānxīn|caring ; 。 ; 那|nà|that ; 叫|jiào|is called ; 看热闹|kàn rènao|watching the trouble for fun ; 。'), L['17'], end_('17', 0.7), False),
 (AN, 'Rex说，这个城市没人会要我们。', 'Rex shuō, zhège chéngshì méi rén huì yào wǒmen.', '"Rex said nobody in this city will touch us."',
  toks('Rex ; 说|shuō|said ; ， ; 这个|zhège|this ; 城市|chéngshì|city ; 没人|méi rén|nobody ; 会|huì|will ; 要|yào|want ; 我们|wǒmen|us ; 。'), L['18'], end_('18', 0.4), True),
 (SI, '他说了不算。', 'Tā shuō le bú suàn.', "He doesn't get to decide that.",
  toks('他|tā|he ; 说了不算|shuō le bú suàn|doesn\'t have the final say ; 。'), L['19'], end_('19', 1.2), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep04-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第4集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
