# Caption cues for Ep09 scene 6 (成交, script rows 1-17).   usage: subs.py OUT.json [--bili]
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'通知', '陪', '赔', '赔钱', '输', '赢', '签', '成交', '错'}
BILI = '--bili' in sys.argv
AN, SI, SH, REX, BAI, TL, VISA, NET, SELLER, FXN = '安守仁', '刘丝雨', '瘦哥', 'Rex Calloway', '白师父', '铁兰', '签证代办', '网友', '卖蜡烛的', '音效'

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
 ('GFC', '通知：铁兰合作违约，赔三百万。', 'Tōngzhī: Tiě Lán hézuò wéiyuē, péi sānbǎi wàn.', 'Notice: Tie Lan broke her contract by working with you. Pay 3,000,000 yuan.',
  toks('通知|tōngzhī|a notice ; ： ; 铁兰|Tiě Lán|Tie Lan ; 合作|hézuò|to work together ; 违约|wéiyuē|to break a contract ; ， ; 赔|péi|to pay damages ; 三百万|sānbǎi wàn|three million ; 。'), 0.25, GROUP0 - 0.02, False),
 (AN, '陪……三百万？她要陪谁？', 'Péi… sānbǎi wàn? Tā yào péi shéi?', 'Keep… three million COMPANY? Who does she have to keep company?',
  toks('陪|péi|to keep someone company ; …… ; 三百万|sānbǎi wàn|three million ; ？ ; 她|tā|she ; 要|yào|has to ; 陪|péi|to keep someone company ; 谁|shéi|who ; ？'), L['02'], SI30 + 0.05, False),
 (SI, '是“赔”。赔钱。', 'Shì "péi". Péi qián.', "It's the other \"péi\". PAY.",
  toks('是|shì|is ; “ ; 赔|péi|to pay damages ; ”。 ; 赔钱|péi qián|to pay money ; 。'), L['03'], end_('03', 1.0), False),
 (REX, '晚上好，小子。豆腐店！这么小，', 'Wǎnshang hǎo, xiǎozi. Dòufu diàn! Zhème xiǎo,', '"Evening, kid. A tofu shop! So small."',
  toks('晚上好|wǎnshang hǎo|good evening ; ， ; 小子|xiǎozi|kid ; 。 ; 豆腐店|dòufu diàn|tofu shop ; ！ ; 这么|zhème|so ; 小|xiǎo|small ; ，'), L['04'], CLV0, True),
 (REX, '这么好拆。', 'zhème hǎo chāi.', '"So easy to knock down."',
  toks('这么|zhème|so ; 好|hǎo|easy to ; 拆|chāi|to tear down ; 。'), CLV0, LIS0 + 0.1, True),
 (REX, '星期天她输。她没有钱。', 'Xīngqītiān tā shū. Tā méiyǒu qián.', '"Sunday she loses. She can\'t pay."',
  toks('星期天|xīngqītiān|Sunday ; 她|tā|she ; 输|shū|to lose ; 。 ; 她|tā|she ; 没有|méiyǒu|not have ; 钱|qián|money ; 。'), L['05'], MA0, True),
 (REX, '那家店就是我的停车场。', 'Nà jiā diàn jiù shì wǒ de tíngchēchǎng.', '"And Mom\'s shop is my new parking lot."',
  toks('那家|nà jiā|that ; 店|diàn|shop ; 就是|jiù shì|will simply be ; 我的|wǒ de|my ; 停车场|tíngchēchǎng|parking lot ; 。'), MA0, HARD0 - 0.05, True),
 (AN, '你说过你什么都不做。', 'Nǐ shuō guo nǐ shénme dōu bú zuò.', '"You said you\'d do NOTHING."',
  toks('你|nǐ|you ; 说过|shuō guo|said (before) ; 你|nǐ|you ; 什么|shénme|anything ; 都|dōu|at all ; 不|bú|not ; 做|zuò|to do ; 。'), L['06'], CALL2 + 0.1, True),
 (REX, '我是什么都没做。', 'Wǒ shì shénme dōu méi zuò.', '"I didn\'t do a thing."',
  toks('我|wǒ|I ; 是|shì|(indeed) ; 什么|shénme|anything ; 都|dōu|at all ; 没|méi|did not ; 做|zuò|to do ; 。'), L['07'], HAND0, True),
 (REX, '你签的地址。我只是会看日历。', 'Nǐ qiān de dìzhǐ. Wǒ zhǐshì huì kàn rìlì.', '"YOU wrote the address. I just own a calendar."',
  toks('你|nǐ|you ; 签|qiān|to sign ; 的|de|(the one who) ; 地址|dìzhǐ|address ; 。 ; 我|wǒ|I ; 只是|zhǐshì|only ; 会|huì|can ; 看|kàn|to read ; 日历|rìlì|calendar ; 。'), HAND0, PICK0 + 0.05, True),
 (SI, 'Rex。我来告诉你，我要为你做什么。', 'Rex. Wǒ lái gàosu nǐ, wǒ yào wèi nǐ zuò shénme.', '"Rex. Here\'s what I\'M gonna do for YOU."',
  toks('Rex ; 。 ; 我来|wǒ lái|let me ; 告诉|gàosu|to tell ; 你|nǐ|you ; ， ; 我要|wǒ yào|I am going to ; 为你|wèi nǐ|for you ; 做|zuò|to do ; 什么|shénme|what ; 。'), L['08'], LGB0 + 0.35, True),
 (SI, '她赢了：三百万不要了，', 'Tā yíng le: sānbǎi wàn bú yào le,', '"She wins: no three million,"',
  toks('她|tā|she ; 赢|yíng|to win ; 了|le|(once it happens) ; ： ; 三百万|sānbǎi wàn|three million ; 不要了|bú yào le|no longer wanted ; ，'), L['09'], DEAL1, True),
 (SI, 'GFC签灯。直播。', 'GFC qiān Dēng. Zhíbō.', '"and the GFC signs Lantern. Live on air."',
  toks('GFC ; 签|qiān|to sign ; 灯|dēng|Lantern (lamp) ; 。 ; 直播|zhíbō|live broadcast ; 。'), DEAL1, PICK2 - 0.1, True),
 (REX, '那她输了呢，宝贝？', 'Nà tā shū le ne, bǎobèi?', '"And when she loses, sweetheart?"',
  toks('那|nà|then ; 她|tā|she ; 输|shū|to lose ; 了|le|(once it happens) ; 呢|ne|what about ; ， ; 宝贝|bǎobèi|sweetheart ; ？'), L['10'], LOOK0 + 0.5, True),
 (AN, '……灯，给他。', '…Dēng, gěi tā.', '…He gets Lantern.',
  toks('…… ; 灯|dēng|Lantern (lamp) ; ， ; 给|gěi|to give ; 他|tā|him ; 。'), L['11'], end_('11', 0.7), False),
 (REX, '好。可是小子自己上台讲。', 'Hǎo. Kěshì xiǎozi zìjǐ shàng tái jiǎng.', '"Fine. But the kid pitches it himself."',
  toks('好|hǎo|fine ; 。 ; 可是|kěshì|but ; 小子|xiǎozi|kid ; 自己|zìjǐ|himself ; 上台|shàng tái|to go on stage ; 讲|jiǎng|to speak ; 。'), L['12'], BLK0, True),
 (REX, '用中文。', 'Yòng Zhōngwén.', '"On my stage. In CHINESE."',
  toks('用|yòng|using ; 中文|Zhōngwén|Chinese ; 。'), BLK0, L['13'] - 0.08, True),
 (REX, '说错一个字，就没了。', 'Shuō cuò yí ge zì, jiù méi le.', '"One wrong word, and it\'s off."',
  toks('说|shuō|to say ; 错|cuò|wrong ; 一个|yí ge|one ; 字|zì|word, character ; ， ; 就|jiù|then ; 没了|méi le|gone ; 。'), L['13'], end_('13', 0.8), True),
 (AN, '……一个字？', '…Yí ge zì?', '"…One WORD?"',
  toks('…… ; 一个|yí ge|one ; 字|zì|word, character ; ？'), L['14'], SDL0 - 0.02, True),
 (SI, '成交。', 'Chéngjiāo.', 'Deal.',
  toks("成交|chéngjiāo|it's a deal ; 。"), L['15'], OVER0 + 0.5, False),
 (AN, '……我一天错四十个。', '…Wǒ yì tiān cuò sìshí ge.', '…I get forty wrong a DAY.',
  toks('…… ; 我|wǒ|I ; 一天|yì tiān|one day ; 错|cuò|wrong ; 四十个|sìshí ge|forty ; 。'), L['16'], TL0 - 0.02, False),
 (TL, '那，再挨四十下。', 'Nà, zài ái sìshí xià.', 'Then you take forty more.',
  toks('那|nà|then ; ， ; 再|zài|again, more ; 挨|ái|to take (a beating) ; 四十下|sìshí xià|forty hits ; 。'), L['17'], END0 - 0.02, False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene6', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第六场 (scene 6)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
