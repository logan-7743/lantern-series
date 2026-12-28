# Caption cues for ep01 scene 4 (beats 48-58c) (same JSON shape as scene 3).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'认输', '客户', '投资', '合伙人', '抱腿', '冰', '说人话', '干掉', '嘴炮'}   # v4: 干掉 replaces 打败; 嘴炮 has a card
AN, SI, LEI, BIAO, CO = '安守仁', '刘丝雨', '雷总', '阿彪', '教练'

def toks(spec):
    """'词|pinyin|gloss ; ，' -> token list (punctuation tokens have no pinyin)"""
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
def at(lid, word, nth=0): return L[lid] + wt(lid, word, nth)

C = [
 (LEI, '太厉害了！', 'Tài lìhai le!', 'That\'s amazing!', toks('太|tài|so ; 厉害|lìhai|amazing ; 了|le|(!) ; ！'), L['048'], end_('048', 0.25), False),
 (LEI, '可是……我不跟不练的人做生意。', 'Kěshì… wǒ bù gēn bú liàn de rén zuò shēngyì.', 'But… I don\'t do business with people who don\'t train.',
  toks('可是|kěshì|but ; …… ; 我|wǒ|I ; 不|bù|don\'t ; 跟|gēn|with ; 不练的人|bú liàn de rén|people who don\'t train ; 做生意|zuò shēngyì|do business ; 。'),
  L['049'], at('049', '一个') - 0.05, False),
 (LEI, '一个美国书呆子，要给我的拳馆做AI？', 'Yí ge Měiguó shūdāizi, yào gěi wǒ de quánguǎn zuò AI?',
  'An American nerd wants to build AI for MY gyms?',
  toks('一个|yí ge|an ; 美国|Měiguó|American ; 书呆子|shūdāizi|nerd ; ， ; 要|yào|wants to ; 给|gěi|for ; 我的|wǒ de|my ; 拳馆|quánguǎn|gyms ; 做|zuò|make ; AI ; ？'),
  at('049', '一个'), at('049', '就') - 0.05, False),
 (LEI, '就你这小身板，我奶奶都能把你打哭。', 'Jiù nǐ zhè xiǎo shēnbǎn, wǒ nǎinai dōu néng bǎ nǐ dǎ kū.', 'Look at you. My grandmother could make you cry.',
  toks('就|jiù|just ; 你|nǐ|you ; 这|zhè|this ; 小身板|xiǎo shēnbǎn|scrawny build ; ， ; 我|wǒ|my ; 奶奶|nǎinai|grandmother ; 都|dōu|even ; 能|néng|could ; 把你|bǎ nǐ|(take) you ; 打哭|dǎ kū|beat to tears ; 。'),
  at('049', '就'), at('049', '你', 2) - 0.05, False),
 (LEI, '你懂MMA吗？', 'Nǐ dǒng MMA ma?', 'What do you know about MMA?',
  toks('你|nǐ|you ; 懂|dǒng|understand ; MMA ; 吗|ma|? ; ？'), at('049', '你', 2), end_('049'), False),
 (CO, '哈哈哈！书呆子！', 'Hāhāhā! Shūdāizi!', 'Hahaha! Nerd!', toks('哈哈哈|hāhāhā|hahaha ; ！ ; 书呆子|shūdāizi|nerd ; ！'), L['049x'], end_('049y'), False),
 (LEI, '我问你：内侧阿希和外侧阿希，有什么区别？', 'Wǒ wèn nǐ: nèicè āxī hé wàicè āxī, yǒu shénme qūbié?', 'Let me ask you: inside ashi and outside ashi. What\'s the difference?',
  toks('我问你|wǒ wèn nǐ|let me ask you ; ： ; 内侧|nèicè|inside ; 阿希|āxī|ashi ; 和|hé|and ; 外侧|wàicè|outside ; 阿希|āxī|ashi ; ， ; 有|yǒu|have ; 什么|shénme|what ; 区别|qūbié|difference ; ？'),
  L['049a'], end_('049a'), False),
 (AN, '内侧阿希：我的腿在你两腿之间，脚踩在髋上。', 'Nèicè āxī: wǒ de tuǐ zài nǐ liǎng tuǐ zhījiān, jiǎo cǎi zài kuān shàng.', '"Inside ashi: my legs stay between yours, foot on your hip."',
  toks('内侧|nèicè|inside ; 阿希|āxī|ashi ; ： ; 我的|wǒ de|my ; 腿|tuǐ|legs ; 在|zài|are ; 你|nǐ|your ; 两腿之间|liǎng tuǐ zhījiān|between two legs ; ， ; 脚|jiǎo|foot ; 踩在|cǎi zài|stepping on ; 髋|kuān|hip ; 上|shàng|on ; 。'),
  L['049b'], at('049b', 'Outside') - 0.05, True),
 (AN, '外侧阿希：我外侧的腿跨过去，那就是"收割膝盖"。', 'Wàicè āxī: wǒ wàicè de tuǐ kuà guòqù, nà jiù shì "shōugē xīgài".', '"Outside ashi: my outside leg crosses over. That\'s reaping the knee."',
  toks('外侧|wàicè|outside ; 阿希|āxī|ashi ; ： ; 我|wǒ|my ; 外侧的|wàicè de|outside ; 腿|tuǐ|leg ; 跨过去|kuà guòqù|crosses over ; ， ; 那就是|nà jiù shì|that is ; " ; 收割|shōugē|reaping ; 膝盖|xīgài|the knee ; "。'),
  at('049b', 'Outside'), at('049b', 'Illegal') - 0.05, True),
 (AN, '很多道服规则里是犯规的。', 'Hěn duō dàofú guīzé lǐ shì fànguī de.', '"Illegal in a lot of gi rulesets."',
  toks('很多|hěn duō|a lot of ; 道服|dàofú|gi ; 规则|guīzé|rules ; 里|lǐ|in ; 是|shì|is ; 犯规的|fànguī de|a foul ; 。'), at('049b', 'Illegal'), end_('049b'), True),
 (LEI, '……说得挺好。可是嘴炮谁都会打。', '…Shuō de tǐng hǎo. Kěshì zuǐpào shéi dōu huì dǎ.', '…Nicely said. But anyone can run their mouth.',
  toks('…… ; 说得|shuō de|said ; 挺好|tǐng hǎo|quite well ; 。 ; 可是|kěshì|but ; 嘴炮|zuǐpào|trash talk ("mouth cannon") ; 谁都|shéi dōu|anyone ; 会打|huì dǎ|can fire off ; 。'), L['049c'], end_('049c', 0.6), False),
 (AN, '雷总，我每天都练。柔术，还有MMA。', 'Léi zǒng, wǒ měi tiān dōu liàn. Róushù, hái yǒu MMA.', 'Boss Lei, I train every day. Jiu-jitsu, and MMA.',
  toks('雷总|Léi zǒng|Boss Lei ; ， ; 我|wǒ|I ; 每天|měi tiān|every day ; 都|dōu|(all) ; 练|liàn|train ; 。 ; 柔术|róushù|jiu-jitsu ; ， ; 还有|hái yǒu|and also ; MMA ; 。'), L['050'], end_('050'), False),
 (LEI, '我不看PPT。证明给我看。明天，笼子里。', 'Wǒ bú kàn PPT. Zhèngmíng gěi wǒ kàn. Míngtiān, lóngzi lǐ.', 'I don\'t read slide decks. Prove it. Tomorrow, in the cage.',
  toks('我|wǒ|I ; 不看|bú kàn|don\'t read ; PPT|PPT|slides ; 。 ; 证明|zhèngmíng|prove ; 给我看|gěi wǒ kàn|show me ; 。 ; 明天|míngtiān|tomorrow ; ， ; 笼子|lóngzi|cage ; 里|lǐ|in ; 。'), L['051'], end_('051'), False),
 (LEI, '我徒弟，阿彪。三分钟。你撑得住，我就听你讲。', 'Wǒ túdì, Ā Biāo. Sān fēnzhōng. Nǐ chēng de zhù, wǒ jiù tīng nǐ jiǎng.', 'My student, Biao. Three minutes. If you last, I\'ll hear your pitch.',
  toks('我|wǒ|my ; 徒弟|túdì|student ; ， ; 阿彪|Ā Biāo|Biao ; 。 ; 三分钟|sān fēnzhōng|three minutes ; 。 ; 你|nǐ|you ; 撑得住|chēng de zhù|can hold out ; ， ; 我|wǒ|I ; 就|jiù|then ; 听你讲|tīng nǐ jiǎng|hear you out ; 。'), L['053'], at('053', '撑', 1) - 0.05, False),
 (LEI, '撑不住，救护车你自己叫。', 'Chēng bu zhù, jiùhùchē nǐ zìjǐ jiào.', 'If you don\'t, call your own ambulance.',
  toks('撑不住|chēng bu zhù|can\'t hold out ; ， ; 救护车|jiùhùchē|ambulance ; 你|nǐ|you ; 自己|zìjǐ|yourself ; 叫|jiào|call ; 。'), at('053', '撑', 1), end_('053'), False),
 (SI, '打！一定要打！这个视频会火！', 'Dǎ! Yídìng yào dǎ! Zhège shìpín huì huǒ!', 'Fight! You HAVE to fight! This video is gonna blow up!',
  toks('打|dǎ|fight ; ！ ; 一定|yídìng|definitely ; 要|yào|must ; 打|dǎ|fight ; ！ ; 这个|zhège|this ; 视频|shìpín|video ; 会|huì|will ; 火|huǒ|blow up (be hot) ; ！'), L['055'], end_('055'), False),
 (AN, '丝雨，我们是做软件的。', 'Sīyǔ, wǒmen shì zuò ruǎnjiàn de.', '"Siyu. We make SOFTWARE."',
  toks('丝雨|Sīyǔ|Siyu ; ， ; 我们|wǒmen|we ; 是|shì|are ; 做|zuò|making ; 软件|ruǎnjiàn|software ; 的|de|(people who) ; 。'), L['056'], end_('056'), True),
 (SI, '软件没人看。打架有人看。', 'Ruǎnjiàn méi rén kàn. Dǎjià yǒu rén kàn.', 'Nobody watches software. Everybody watches fights.',
  toks('软件|ruǎnjiàn|software ; 没人|méi rén|nobody ; 看|kàn|watches ; 。 ; 打架|dǎjià|fights ; 有人|yǒu rén|people ; 看|kàn|watch ; 。'), L['057'], end_('057'), False),
 (SI, '你被打哭的话，看的人更多。', 'Nǐ bèi dǎ kū dehuà, kàn de rén gèng duō.', 'And if he makes you cry, even more people watch.',
  toks('你|nǐ|you ; 被|bèi|(get) ; 打哭|dǎ kū|beaten to tears ; 的话|dehuà|if ; ， ; 看的人|kàn de rén|viewers ; 更多|gèng duō|even more ; 。'), L['057b'], end_('057b', 0.45), False),
 (AN, '……在爱荷华，我们用握手解决问题。', '…Zài Àihéhuá, wǒmen yòng wòshǒu jiějué wèntí.', '"…In Iowa, we settle things with a handshake."',
  toks('…… ; 在|zài|in ; 爱荷华|Àihéhuá|Iowa ; ， ; 我们|wǒmen|we ; 用|yòng|use ; 握手|wòshǒu|a handshake ; 解决|jiějué|solve ; 问题|wèntí|problems ; 。'),
  L['058'], at('058', 'Or') - 0.05, True),
 (AN, '……或者在县里的集市上摔跤。', '…Huòzhě zài xiàn lǐ de jíshì shàng shuāijiāo.', '"…Or wrestling at the county fair."',
  toks('…… ; 或者|huòzhě|or ; 在|zài|at ; 县里的|xiàn lǐ de|the county\'s ; 集市|jíshì|fair ; 上|shàng|at ; 摔跤|shuāijiāo|wrestling ; 。'), at('058', 'Or'), end_('058'), True),
 (AN, '阿彪！我今天要……干你！', 'Ā Biāo! Wǒ jīntiān yào… gàn nǐ!', 'Biao! Today I\'m going to… DO you!',
  toks('阿彪|Ā Biāo|Biao ; ！ ; 我|wǒ|I ; 今天|jīntiān|today ; 要|yào|am going to ; …… ; 干|gàn|"do" (very rude) ✗ ; 你|nǐ|you ; ！'), L['058a'], end_('058a', 0.45), False),
 (BIAO, '……你说什么？！', '…Nǐ shuō shénme?!', '…You\'re going to WHAT?!',
  toks('…… ; 你|nǐ|you ; 说|shuō|say ; 什么|shénme|what ; ？！'), L['058b'], end_('058b'), False),
 (SI, '他是想说"干掉你"。……应该是吧。', 'Tā shì xiǎng shuō "gàndiào nǐ". …Yīnggāi shì ba.', 'He means "take you out". …Probably.',
  toks('他|tā|he ; 是|shì|(is) ; 想说|xiǎng shuō|means to say ; " ; 干掉|gàndiào|take out, beat ✓ ; 你|nǐ|you ; "。 ; …… ; 应该|yīnggāi|should ; 是吧|shì ba|be, I guess ; 。'), L['058c'], end_('058c', 0.9), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene4', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第四场 (scene 4)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
