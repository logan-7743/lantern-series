# Caption cues for Ep08 scene 3 (三招, script rows 1-17).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'真的', '真', '道具', '招', '蛇', '兔', '兔子', '等', '摔', '年轻'}
AN, BAI, DM, FXN, LT = '安守仁', '白师父', '大妈', '音效', 'Lantern'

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
 (BAI, '红，是别人给的。', 'Hóng, shì biérén gěi de.', 'Famous is something others give you.',
  toks('红|hóng|famous (red) ; ， ; 是|shì|is ; 别人|biérén|other people ; 给|gěi|to give ; 的|de|(thing given) ; 。'), L['01'], at('01', 5, -0.12), False),
 (BAI, '站，是自己的。', 'Zhàn, shì zìjǐ de.', 'Standing is yours.',
  toks('站|zhàn|to stand ; ， ; 是|shì|is ; 自己的|zìjǐ de|one\'s own ; 。'), at('01', 5, -0.10), end_('01', 0.35), False),
 (BAI, '三个木人。', 'Sān ge mùrén.', 'Three wooden men.',
  toks('三个|sān ge|three ; 木人|mùrén|wooden man, training dummy ; 。'), L['02'], THREE0, False),
 (BAI, '一个是真的，两个是道具。', 'Yí ge shì zhēn de, liǎng ge shì dàojù.', 'One is real, two are props.',
  toks('一个|yí ge|one ; 是|shì|is ; 真的|zhēn de|real ; ， ; 两个|liǎng ge|two ; 是|shì|are ; 道具|dàojù|a prop ; 。'), THREE0, at('02', 9, -0.12), False),
 (BAI, '哪个是真的？', 'Nǎge shì zhēn de?', "Which one's real?",
  toks('哪个|nǎge|which one ; 是|shì|is ; 真的|zhēn de|real ; ？'), at('02', 9, -0.10), end_('02', 0.3), False),
 (FXN, '（轻轻一碰，手臂掉了）', '(Qīngqīng yí pèng, shǒubì diào le)', '(One light tap. The arm falls off.)',
  toks('（ ; 轻轻|qīngqīng|lightly ; 一碰|yí pèng|one touch ; ， ; 手臂|shǒubì|arm ; 掉|diào|to fall off ; 了|le|(done) ; ）'), TAP + 0.15, KICK0 - 0.15, False),
 (AN, '……中间那个是真的。', '…Zhōngjiān nàge shì zhēn de.', '"…Middle one\'s REAL."',
  toks('…… ; 中间|zhōngjiān|middle ; 那个|nàge|that one ; 是|shì|is ; 真的|zhēn de|real ; 。'), L['04'], end_('04', 0.6), True),
 (LT, '木人，预测：不动，100%。', 'Mùrén, yùcè: bú dòng, bǎi fēn zhī bǎi.', '(on the glasses) Wooden man. Prediction: will not move. 100%.',
  toks('木人|mùrén|wooden man ; ， ; 预测|yùcè|prediction ; ： ; 不动|bú dòng|does not move ; ， ; 100%|bǎi fēn zhī bǎi|100% ; 。'), HUD5 + 0.1, TEACH1 - 0.1, False),
 (BAI, '第一招：打草惊蛇。', 'Dì yī zhāo: dǎ cǎo jīng shé.', 'Technique one: hit the grass, scare the snake.',
  toks('第一|dì yī|first ; 招|zhāo|move, technique ; ： ; 打草|dǎ cǎo|hit the grass ; 惊|jīng|to startle ; 蛇|shé|snake ; 。'), L['06'], BELLY0 - 0.04, False),
 (BAI, '第二招：守株待兔。', 'Dì èr zhāo: shǒu zhū dài tù.', 'Technique two: guard the zhū, wait for the rabbit.',
  toks('第二|dì èr|second ; 招|zhāo|move, technique ; ： ; 守|shǒu|to guard ; 株|zhū|(tree) stump ; 待|dài|to wait for ; 兔|tù|rabbit ; 。'), L['07'], end_('07', 0.2), False),
 (AN, '守猪？我会！', 'Shǒu zhū? Wǒ huì!', 'Guard the PIG? I can do that!',
  toks('守|shǒu|to guard ; 猪|zhū|pig ; ？ ; 我|wǒ|I ; 会|huì|can, know how ; ！'), L['08'], at('08', 4, -0.10), False),
 (AN, '我叔叔有农场！', 'Wǒ shūshu yǒu nóngchǎng!', 'My uncle has a farm!',
  toks('我|wǒ|my ; 叔叔|shūshu|uncle ; 有|yǒu|to have ; 农场|nóngchǎng|farm ; ！'), at('08', 4, -0.08), end_('08', 0.3), False),
 (BAI, '……是树。没有猪。', '…Shì shù. Méiyǒu zhū.', '…It\'s a tree stump. There is no pig.',
  toks('…… ; 是|shì|it is ; 树|shù|tree ; 。 ; 没有|méiyǒu|there is no ; 猪|zhū|pig ; 。'), L['09'], end_('09', 0.9), False),
 (BAI, '你等。', 'Nǐ děng.', 'You wait.',
  toks('你|nǐ|you ; 等|děng|to wait ; 。'), L['10'], WAIT2 - 0.04, False),
 (BAI, '他来。', 'Tā lái.', 'He comes.',
  toks('他|tā|he ; 来|lái|to come ; 。'), at('10', 1), WAIT3 - 0.04, False),
 (BAI, '你打。', 'Nǐ dǎ.', 'You hit.',
  toks('你|nǐ|you ; 打|dǎ|to hit ; 。'), at('10', 3), SWING0 - 0.04, False),
 (DM, '让开！收衣服！', 'Ràngkāi! Shōu yīfu!', 'MOVE! Laundry!',
  toks('让开|ràngkāi|get out of the way ; ！ ; 收|shōu|to take in ; 衣服|yīfu|clothes ; ！'), L['11'], end_('11', 0.4), False),
 (FXN, '（呼——）', '(Hū—)', '(A miss.)',
  toks('（ ; 呼|hū|whoosh ; —— ; ）'), SLIP0 + 0.45, FIST0 - 0.1, False),
 (BAI, '嗯。兔子。', 'Ǹg. Tùzi.', 'Mm. Rabbit.',
  toks('嗯|ǹg|mm ; 。 ; 兔子|tùzi|rabbit ; 。'), L['13'], end_('13', 0.5), False),
 (AN, '第三招呢？', 'Dì sān zhāo ne?', "What's technique three?",
  toks('第三|dì sān|third ; 招|zhāo|move, technique ; 呢|ne|and what about…? ; ？'), L['14'], end_('14', 0.4), False),
 (BAI, '假戏真做。', 'Jiǎ xì zhēn zuò.', 'Play it fake, do it real.',
  toks('假|jiǎ|fake ; 戏|xì|play, acting ; 真|zhēn|real ; 做|zuò|to do ; 。'), L['15'], NWIDE2, False),
 (BAI, '你太年轻。要先摔四十年。', 'Nǐ tài niánqīng. Yào xiān shuāi sìshí nián.', "You're too young. You have to fall for forty years first.",
  toks('你|nǐ|you ; 太|tài|too ; 年轻|niánqīng|young ; 。 ; 要|yào|must ; 先|xiān|first ; 摔|shuāi|to fall ; 四十年|sìshí nián|forty years ; 。'), NWIDE2, end_('15', 0.45), False),
 (BAI, '我打了四十年。', 'Wǒ dǎ le sìshí nián.', 'I fought for forty years.',
  toks('我|wǒ|I ; 打|dǎ|to fight ; 了|le|(done) ; 四十年|sìshí nián|forty years ; 。'), L['16'], at('16', 4, -0.12), False),
 (BAI, '……没真的打过一次。', '…Méi zhēn de dǎguo yí cì.', '…I never had one real fight.',
  toks('…… ; 没|méi|did not ; 真的|zhēn de|really ; 打|dǎ|to fight ; 过|guo|(ever) ; 一次|yí cì|once ; 。'), at('16', 4, -0.10), end_('16', 0.55), False),
 (AN, '可是，你真的摔了。', 'Kěshì, nǐ zhēn de shuāi le.', 'But you really fell.',
  toks('可是|kěshì|but ; ， ; 你|nǐ|you ; 真的|zhēn de|really ; 摔|shuāi|to fall ; 了|le|(done) ; 。'), L['17'], end_('17', 0.8), False),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep08-scene3', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第8集 · 第三场 (scene 3)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
