# Caption cues for Ep08 scene 9 (十天, script rows 1-17).   usage: subs.py OUT.json [--bili]
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'走好', '照片', '活着', '空', '比', '地址', '陪练', '包住'}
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
 (BAI, '“白师父，一路走好。”', '"Bái shīfu, yílù zǒu hǎo."', '"Master Bai, rest in peace."',
  toks('“ ; 白师父|Bái shīfu|Master Bai ; ， ; 一路|yílù|all the way ; 走好|zǒu hǎo|walk well (said to the dead) ; 。”'), L['01'], OBIT0 - 0.04, False),
 (BAI, '……照片选得不好。', '…Zhàopiàn xuǎn de bù hǎo.', '…They picked a bad photo.',
  toks('…… ; 照片|zhàopiàn|photo ; 选|xuǎn|to choose ; 得|de|(how it is done) ; 不好|bù hǎo|badly ; 。'), OBIT0, GO0 - 0.04, False),
 (BAI, '我下去买油条。', 'Wǒ xiàqu mǎi yóutiáo.', "I'm going down for fried dough.",
  toks('我|wǒ|I ; 下去|xiàqu|to go down ; 买|mǎi|to buy ; 油条|yóutiáo|fried dough stick ; 。'), L['02'], end_('02', 0.4), False),
 (AN, '师父！走好！', 'Shīfu! Zǒu hǎo!', 'Master! REST IN PEACE!',
  toks('师父|shīfu|master ; ！ ; 走好|zǒu hǎo|walk well (said to the dead) ; ！'), L['03'], SHUT + 0.9, False),
 (SELLER, '（牌子）十块一根。', '(Páizi) Shí kuài yì gēn.', '(the sign) Ten yuan each.',
  toks('（牌子） ; 十块|shí kuài|ten yuan ; 一根|yì gēn|one (long thin thing) ; 。'), SELL, POST0 - 0.10, False),
 (SI, '我发了：“他活着。”', 'Wǒ fā le: "Tā huózhe."', 'I posted it: "He\'s alive."',
  toks('我|wǒ|I ; 发|fā|to post ; 了|le|(done) ; ：“ ; 他|tā|he ; 活着|huózhe|alive ; 。”'), L['05'], VID0 + 0.70, False),
 (NET, '（80万个赞）AI做的吧。', '(Bāshí wàn ge zàn) AI zuò de ba.', '(top comment, 800,000 likes) "That\'s AI."',
  toks('（80万个赞） ; AI|AI|AI ; 做的|zuò de|made (by) ; 吧|ba|(surely) ; 。'), CMT + 0.05, POST2 - 0.05, False),
 (SI, '四十七个客户。', 'Sìshíqī ge kèhù.', 'Forty-seven clients.',
  toks('四十七个|sìshíqī ge|forty-seven ; 客户|kèhù|client ; 。'), L['06'], DOOR0 - 0.02, False),
 (SI, '这次，先付钱。', 'Zhè cì, xiān fù qián.', 'This time, they pay FIRST.',
  toks('这次|zhè cì|this time ; ， ; 先|xiān|first ; 付钱|fù qián|to pay ; 。'), DOOR0, end_('06', 0.7), False),
 (SH, '（纸条）假的。我看出来了。没说。', '(Zhǐtiáo) Jiǎ de. Wǒ kàn chūlai le. Méi shuō.', '(in pencil) "Fake. I could tell. Didn\'t say."',
  toks('（纸条） ; 假的|jiǎ de|fake ; 。 ; 我|wǒ|I ; 看出来|kàn chūlai|to see, to work out ; 了|le|(done) ; 。 ; 没|méi|did not ; 说|shuō|to say ; 。'), NOTE0 + 0.35, PLOOK0 - 0.05, False),
 (AN, '你看。那是我的飞机。', 'Nǐ kàn. Nà shì wǒ de fēijī.', "Look. That's my plane.",
  toks('你|nǐ|you ; 看|kàn|to look ; 。 ; 那|nà|that ; 是|shì|is ; 我的|wǒ de|my ; 飞机|fēijī|aeroplane ; 。'), L['08'], end_('08', 0.7), False),
 (SI, '头等舱，空着。', 'Tóuděngcāng, kōngzhe.', 'First class. Empty.',
  toks('头等舱|tóuděngcāng|first class ; ， ; 空|kōng|empty ; 着|zhe|(staying that way) ; 。'), L['09'], end_('09', 0.7), False),
 (AN, '今年第一次，我的钱比时间多。', 'Jīnnián dì yī cì, wǒ de qián bǐ shíjiān duō.', '"First time all year I\'ve got more MONEY than TIME."',
  toks('今年|jīnnián|this year ; 第一次|dì yī cì|the first time ; ， ; 我的|wǒ de|my ; 钱|qián|money ; 比|bǐ|compared with ; 时间|shíjiān|time ; 多|duō|more ; 。'), L['10'], MSG0 - 0.05, True),
 (VISA, '安先生：您公司登记的地址已退租。', 'Ān xiānsheng: nín gōngsī dēngjì de dìzhǐ yǐ tuìzū.', "Mr An: the lease on your company's registered address has been ended.",
  toks('安先生|Ān xiānsheng|Mr An ; ： ; 您|nín|you (polite) ; 公司|gōngsī|company ; 登记|dēngjì|to register ; 的|de|(of) ; 地址|dìzhǐ|address ; 已|yǐ|already ; 退租|tuìzū|to end a lease ; 。'), BUB[1], BUB[2] + 0.45, False),
 (VISA, '地址没了，签证也没了。', 'Dìzhǐ méi le, qiānzhèng yě méi le.', 'No address, no visa.',
  toks('地址|dìzhǐ|address ; 没了|méi le|gone ; ， ; 签证|qiānzhèng|visa ; 也|yě|also ; 没了|méi le|gone ; 。'), BUB[2] + 0.47, MSG2 + 0.1, False),
 (VISA, '还有10天。', 'Hái yǒu shí tiān.', 'You have 10 days left.',
  toks('还有|hái yǒu|still have ; 10天|shí tiān|ten days ; 。'), BUB4, SI0 - 0.2, False),
 (SI, '换锁……', 'Huàn suǒ…', 'The lock…',
  toks('换|huàn|to change ; 锁|suǒ|lock ; ……'), L['12'], LEI0 - 0.02, False),
 (SI, '他换的不是锁。', 'Tā huàn de bú shì suǒ.', 'It was never about the lock.',
  toks('他|tā|he ; 换的|huàn de|what (he) changed ; 不是|bú shì|is not ; 锁|suǒ|lock ; 。'), LEI0, end_('12', 0.5), False),
 (REX, '没有门的地方。真可爱。', 'Méiyǒu mén de dìfang. Zhēn kě\'ài.', '"Place with no door. Cute."',
  toks('没有|méiyǒu|not have ; 门|mén|door ; 的|de|(of) ; 地方|dìfang|place ; 。 ; 真|zhēn|really ; 可爱|kě\'ài|cute ; 。'), L['13'], LIS0, True),
 (REX, '我锁不了你，', 'Wǒ suǒ bu liǎo nǐ,', '"I can\'t lock you out of it."',
  toks('我|wǒ|I ; 锁不了|suǒ bu liǎo|cannot lock (out) ; 你|nǐ|you ; ，'), LIS0, HUT0, True),
 (REX, '可是也没人能给你寄信。', 'kěshì yě méi rén néng gěi nǐ jì xìn.', '"But nobody can mail you there either."',
  toks('可是|kěshì|but ; 也|yě|also ; 没人|méi rén|nobody ; 能|néng|can ; 给你|gěi nǐ|to you ; 寄信|jì xìn|to send a letter ; 。'), HUT0, CALL2, True),
 (REX, '小子，我来告诉你我要为你做什么：', 'Xiǎozi, wǒ lái gàosu nǐ wǒ yào wèi nǐ zuò shénme:', '"Here\'s what I\'m gonna do for you, kid."',
  toks('小子|xiǎozi|kid ; ， ; 我来|wǒ lái|let me ; 告诉|gàosu|to tell ; 你|nǐ|you ; 我要|wǒ yào|I am going to ; 为你|wèi nǐ|for you ; 做|zuò|to do ; 什么|shénme|what ; ：'), CALL2, W_('13', 'Nothing') - 0.08, True),
 (REX, '什么都不做。', 'Shénme dōu bú zuò.', '"Nothing."',
  toks('什么|shénme|anything ; 都|dōu|at all ; 不|bú|not ; 做|zuò|to do ; 。'), W_('13', 'Nothing') - 0.06, W_('13', 'For', 1) - 0.1, True),
 (REX, '做十天。', 'Zuò shí tiān.', '"For ten days."',
  toks('做|zuò|to do ; 十天|shí tiān|ten days ; 。'), W_('13', 'For', 1) - 0.08, end_('13', 0.6), True),
 (TL, '缺一个陪练。包住。有地址。敢来吗？', 'Quē yí ge péiliàn. Bāo zhù. Yǒu dìzhǐ. Gǎn lái ma?', "Short one sparring partner. Bed included. There's an address. Dare you?",
  toks('缺|quē|to be short of ; 一个|yí ge|one ; 陪练|péiliàn|sparring partner ; 。 ; 包住|bāo zhù|a bed is included ; 。 ; 有|yǒu|there is ; 地址|dìzhǐ|address ; 。 ; 敢|gǎn|to dare ; 来|lái|to come ; 吗|ma|(question) ; ？'), BT[0] + 0.05, ASK0 - 0.05, False),
 (AN, '……“陪练”是什么？', '…"Péiliàn" shì shénme?', '…What\'s a "péiliàn"?',
  toks('……“ ; 陪练|péiliàn|sparring partner ; ” ; 是|shì|is ; 什么|shénme|what ; ？'), L['15'], end_('15', 0.4), False),
 (BAI, '挨打的。', 'Ái dǎ de.', 'The one who gets hit.',
  toks('挨打|ái dǎ|to take a beating ; 的|de|the one who ; 。'), L['16'], end_('16', 1.3), False),
 (AN, '……我会！', '…Wǒ huì!', '…I can DO that!',
  toks('…… ; 我|wǒ|I ; 会|huì|can, know how to ; ！'), L['17'], BLACK0 - 0.05, False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene9', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第九场 (scene 9)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
