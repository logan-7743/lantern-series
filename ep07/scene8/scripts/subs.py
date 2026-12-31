# Caption cues for ep07 scene 8 (换锁, script rows 1-14).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'锁', '换锁', '租约', '单程', '头等舱', '沙发', '票', '还'}
BILI = '--bili' in sys.argv
AN, SI, SH, REX, MUM, BAI, FXN, TKT = '安守仁', '刘丝雨', '瘦哥', 'Rex Calloway', '妈妈', '白师父', '音效', '机票'

def toks(spec):
    out = []
    for part in spec.split(' ; '):
        f = part.split('|')
        d = {'t': f[0]}
        if len(f) > 1: d['p'] = f[1]
        if len(f) > 2: d['e'] = f[2]
        if f[0] in TARGET and not (f[0] == '还' and d.get('p') == 'hái'): d['target'] = True
        out.append(d)
    return out
def end_(lid, pad=0.3): return L[lid] + speech_end(lid) + pad
def at(lid, i, d=-0.08): return L[lid] + wi(lid, i) + d

C = [
 (SI, '“租约第9条：', '"Zūyuē dì jiǔ tiáo:', '"Lease, clause 9:',
  toks('“ ; 租约|zūyuē|lease, rental contract ; 第9条|dì jiǔ tiáo|clause nine ; ：'), L['02'], NOTE0, False),
 (SI, '只能住一个人。”', 'zhǐ néng zhù yí ge rén."', 'one occupant only."',
  toks('只能|zhǐ néng|may only ; 住|zhù|to live (somewhere) ; 一个人|yí ge rén|one person ; 。”'), NOTE0, end_('02', 0.4), False),
 (SH, '椅子太响，修好了。', 'Yǐzi tài xiǎng, xiūhǎo le.', '(in pencil) "The chair squeaked. Fixed it."',
  toks('椅子|yǐzi|chair ; 太|tài|too ; 响|xiǎng|loud, noisy ; ， ; 修好|xiūhǎo|to fix ; 了|le|(done) ; 。'), PENC + 0.1, BAI0 - 0.04, False),
 (BAI, '我站着睡，也算？', 'Wǒ zhànzhe shuì, yě suàn?', 'I sleep STANDING UP. That counts?',
  toks('我|wǒ|I ; 站着|zhànzhe|standing ; 睡|shuì|to sleep ; ， ; 也|yě|also ; 算|suàn|to count ; ？'), L['03'], end_('03', 0.4), False),
 (FXN, '（椅子没响。）', '(Yǐzi méi xiǎng.)', '(The chair does not squeak.)',
  toks('（ ; 椅子|yǐzi|chair ; 没|méi|did not ; 响|xiǎng|to make a sound ; 。）'), SIT0 + 0.9, CHAIR0 - 0.04, False),
 (AN, '……这家伙把我的椅子修好了。', '…Zhè jiāhuo bǎ wǒ de yǐzi xiūhǎo le.', '"…Son of a GUN fixed my CHAIR."',
  toks('…… ; 这家伙|zhè jiāhuo|this guy ; 把|bǎ|(takes the object) ; 我的|wǒ de|my ; 椅子|yǐzi|chair ; 修好|xiūhǎo|to fix ; 了|le|(done) ; 。'), L['4a'], end_('4a', 0.4), True) if BILI else
 (AN, '……这王八蛋把我的椅子修好了。', '…Zhè wángbādàn bǎ wǒ de yǐzi xiūhǎo le.', '"…Son of a bitch fixed my CHAIR."',
  toks('…… ; 这|zhè|this ; 王八蛋|wángbādàn|son of a bitch ; 把|bǎ|(takes the object) ; 我的|wǒ de|my ; 椅子|yǐzi|chair ; 修好|xiūhǎo|to fix ; 了|le|(done) ; 。'), L['4a'], end_('4a', 0.4), True),
 (REX, '恭喜，小子。', 'Gōngxǐ, xiǎozi.', '"Congratulations, kid."',
  toks('恭喜|gōngxǐ|congratulations ; ， ; 小子|xiǎozi|kid ; 。'), L['05'], LIS0, True),
 (REX, '你还站着。我来告诉你我要为你做什么：', 'Nǐ hái zhànzhe. Wǒ lái gàosu nǐ wǒ yào wèi nǐ zuò shénme:', '"You\'re still standing. Here\'s what I\'m gonna do for you."',
  toks('你|nǐ|you ; 还|hái|still ; 站着|zhànzhe|standing ; 。 ; 我来|wǒ lái|let me ; 告诉|gàosu|to tell ; 你|nǐ|you ; 我要|wǒ yào|I am going to ; 为你|wèi nǐ|for you ; 做|zuò|to do ; 什么|shénme|what ; ：'), LIS0, CALL2, True),
 (REX, '我让你继续站着。', 'Wǒ ràng nǐ jìxù zhànzhe.', '"I\'m gonna let you keep standing."',
  toks('我|wǒ|I ; 让|ràng|to let ; 你|nǐ|you ; 继续|jìxù|to keep on ; 站着|zhànzhe|standing ; 。'), CALL2, DOOR0, True),
 (REX, '站外面。', 'Zhàn wàimiàn.', '"OUTSIDE."',
  toks('站|zhàn|to stand ; 外面|wàimiàn|outside ; 。'), DOOR0, L['06'] - 0.1, True),
 (REX, '信封里有样东西。', 'Xìnfēng lǐ yǒu yàng dōngxi.', '"There\'s something in the envelope."',
  toks('信封|xìnfēng|envelope ; 里|lǐ|in ; 有|yǒu|there is ; 样|yàng|(counting things) ; 东西|dōngxi|thing ; 。'), L['06'], CALL3, True),
 (REX, '这次，别还回来。', 'Zhè cì, bié huán huílái.', '"This one, DON\'T give back."',
  toks('这次|zhè cì|this time ; ， ; 别|bié|don\'t ; 还|huán|to give back ; 回来|huílái|(coming back) ; 。'), CALL3, HANG0 + 0.3, True),
 (TKT, '单程，头等舱，星期五。已付款。', 'Dānchéng, tóuděngcāng, xīngqīwǔ. Yǐ fùkuǎn.', '(printed) One way. First class. Friday. Paid.',
  toks('单程|dānchéng|one way ; ， ; 头等舱|tóuděngcāng|first class ; ， ; 星期五|xīngqīwǔ|Friday ; 。 ; 已|yǐ|already ; 付款|fùkuǎn|to pay ; 。'), TICK0 + 0.6, REACT0 - 0.04, False),
 (MUM, '那匹马怎么样？你吃了吗？', 'Nà pǐ mǎ zěnmeyàng? Nǐ chī le ma?', '(text message) "How\'s the horse? Did you eat?"',
  toks('那|nà|that ; 匹|pǐ|(counting horses) ; 马|mǎ|horse ; 怎么样|zěnmeyàng|how is it ; ？ ; 你|nǐ|you ; 吃|chī|to eat ; 了|le|(done) ; 吗|ma|(question) ; ？'), MSGIN + 0.1, TYPE0, False),
 (AN, '他很好。我很好。', 'Tā hěn hǎo. Wǒ hěn hǎo.', '(text message) "He\'s good. I\'m good."',
  toks('他|tā|he ; 很好|hěn hǎo|very well ; 。 ; 我|wǒ|I ; 很好|hěn hǎo|very well ; 。'), TYPE0 + 0.4, FACE0 + 0.5, False),
 (AN, '去你家，行吗？', 'Qù nǐ jiā, xíng ma?', 'Can we go to yours?',
  toks('去|qù|to go ; 你家|nǐ jiā|your home ; ， ; 行|xíng|OK ; 吗|ma|(question) ; ？'), L['10'], end_('10', 0.45), False),
 (SI, '我家？六个人，两张床。', 'Wǒ jiā? Liù ge rén, liǎng zhāng chuáng.', 'Mine? Six people, two beds.',
  toks('我家|wǒ jiā|my home ; ？ ; 六个|liù ge|six ; 人|rén|person ; ， ; 两张|liǎng zhāng|two (flat things) ; 床|chuáng|bed ; 。'), L['11'], MINE2, False),
 (SI, '我睡沙发。', 'Wǒ shuì shāfā.', "I've got the sofa.",
  toks('我|wǒ|I ; 睡|shuì|to sleep (on) ; 沙发|shāfā|sofa ; 。'), MINE2, end_('11', 0.5), False),
 (BAI, '我在新海有个地方。没有门。', 'Wǒ zài Xīnhǎi yǒu ge dìfang. Méiyǒu mén.', 'I have a place in Xinhai. It has no door.',
  toks('我|wǒ|I ; 在|zài|in ; 新海|Xīnhǎi|Xinhai ; 有|yǒu|to have ; 个|ge|a ; 地方|dìfang|place ; 。 ; 没有|méiyǒu|not have ; 门|mén|door ; 。'), L['12'], STAIR1, False),
 (BAI, '没有门，就不用锁。', 'Méiyǒu mén, jiù búyòng suǒ.', 'No door, no lock.',
  toks('没有|méiyǒu|not have ; 门|mén|door ; ， ; 就|jiù|then ; 不用|búyòng|no need ; 锁|suǒ|lock; to lock ; 。'), STAIR1, end_('12', 0.45), False),
 (SI, '帽子，你还了。', 'Màozi, nǐ huán le.', 'The hat, you gave back.',
  toks('帽子|màozi|hat, cap ; ， ; 你|nǐ|you ; 还|huán|to give back ; 了|le|(done) ; 。'), L['13'], L['13'] + wt('13', '票') - 0.35, False),
 (SI, '……票呢？', '…Piào ne?', '…And the ticket?',
  toks('…… ; 票|piào|ticket ; 呢|ne|and what about…? ; ？'), L['13'] + wt('13', '票') - 0.1, end_('13', 0.6), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep07-scene8', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第7集 · 第八场 (scene 8)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
