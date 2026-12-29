# Caption cues for ep05 scene 1 (无座, script rows 1-19).  (EN) lines: English audio, Chinese subtitle + pinyin + the English.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'座位', '无座', '站', '休息', '素材', '赞助', '硬座', '四川'}
AN, SI, AT, SH = '安守仁', '刘丝雨', '乘务员', '瘦哥'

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
 (SI, '家人们，我们去四川。', 'Jiārénmen, wǒmen qù Sìchuān.', "Fam, we're going to Sichuan.",
  toks('家人们|jiārénmen|"fam" (how streamers greet viewers) ; ， ; 我们|wǒmen|we ; 去|qù|go to ; 四川|Sìchuān|Sichuan ; 。'), L['02'], at('02', 5, -0.2), False),
 (SI, '他需要休息，我需要素材。', 'Tā xūyào xiūxi, wǒ xūyào sùcái.', 'He needs rest. I need content.',
  toks('他|tā|he ; 需要|xūyào|needs ; 休息|xiūxi|rest ; ， ; 我|wǒ|I ; 需要|xūyào|need ; 素材|sùcái|footage, material ; 。'), at('02', 5, -0.1), end_('02', 0.4), False),
 (AN, '丝雨，我的座位在哪儿？', 'Sīyǔ, wǒ de zuòwèi zài nǎr?', "Siyu, where's my seat?",
  toks('丝雨|Sīyǔ|Siyu ; ， ; 我的|wǒ de|my ; 座位|zuòwèi|seat ; 在|zài|is at ; 哪儿|nǎr|where ; ？'), L['03'], end_('03', 0.4), False),
 (SI, '你的票是无座。', 'Nǐ de piào shì wú zuò.', 'Your ticket is "no seat".',
  toks('你的|nǐ de|your ; 票|piào|ticket ; 是|shì|is ; 无座|wú zuò|no seat (a standing ticket) ; 。'), L['04'], end_('04', 0.5), False),
 (AN, '五座？好！五号！', 'Wǔ zuò? Hǎo! Wǔ hào!', 'Seat five? Great! Number five!',
  toks('五|wǔ|five (he heard wǔ, not wú) ; 座|zuò|seat ; ？ ; 好|hǎo|good ; ！ ; 五|wǔ|five ; 号|hào|number ; ！'), L['05'], end_('05', 0.45), False),
 (AT, '啤酒饮料矿泉水，花生瓜子八宝粥！', 'Píjiǔ yǐnliào kuàngquánshuǐ, huāshēng guāzǐ bābǎozhōu!', 'Beer, soft drinks, mineral water! Peanuts, sunflower seeds, eight-treasure porridge!',
  toks('啤酒|píjiǔ|beer ; 饮料|yǐnliào|soft drinks ; 矿泉水|kuàngquánshuǐ|mineral water ; ， ; 花生|huāshēng|peanuts ; 瓜子|guāzǐ|sunflower seeds ; 八宝粥|bābǎozhōu|eight-treasure porridge ; ！'),
  L['06'], end_('06', 0.35), False),
 (AT, '票。无座。', 'Piào. Wú zuò.', 'Ticket. "No seat."', toks('票|piào|ticket ; 。 ; 无座|wú zuò|no seat (a standing ticket) ; 。'), L['07'], at('07', 3, -0.12), False),
 (AT, '“没有”的“无”。你没有座位。', '"Méiyǒu" de "wú". Nǐ méiyǒu zuòwèi.', '"Wú" as in "there is none". You have no seat.',
  toks('“ ; 没有|méiyǒu|there is none ; ” ; 的|de|(as in) ; “ ; 无|wú|none, without ; ” ; 。 ; 你|nǐ|you ; 没有|méiyǒu|do not have ; 座位|zuòwèi|seat ; 。'),
  at('07', 3, -0.06), end_('07', 0.4), False),
 (AT, '站着。腿收一下。', 'Zhànzhe. Tuǐ shōu yíxià.', 'Stand. Mind your legs.',
  toks('站|zhàn|stand ; 着|zhe|(keep -ing) ; 。 ; 腿|tuǐ|legs ; 收|shōu|pull in ; 一下|yíxià|a bit ; 。'), L['08'], end_('08', 0.35), False),
 (AN, '你说我需要休息！', 'Nǐ shuō wǒ xūyào xiūxi!', 'You said I need rest!',
  toks('你|nǐ|you ; 说|shuō|said ; 我|wǒ|I ; 需要|xūyào|need ; 休息|xiūxi|rest ; ！'), L['10'], end_('10', 0.4), False),
 (SI, '站着也能睡。马就是这样。', 'Zhànzhe yě néng shuì. Mǎ jiù shì zhèyàng.', "You can sleep standing up. Horses do.",
  toks('站|zhàn|stand ; 着|zhe|(-ing) ; 也|yě|also ; 能|néng|can ; 睡|shuì|sleep ; 。 ; 马|mǎ|horses ; 就是|jiù shì|are exactly ; 这样|zhèyàng|like this ; 。'), L['11'], end_('11', 0.4), False),
 (AN, '我不是在农场长大的！', 'Wǒ bú shì zài nóngchǎng zhǎngdà de!', "I didn't grow up on a farm!",
  toks('我|wǒ|I ; 不是|bú shì|did not (it was not) ; 在|zài|on, at ; 农场|nóngchǎng|farm ; 长大|zhǎngdà|grow up ; 的|de|(that is how it was) ; ！'), L['12'], end_('12', 0.5), False),
 (AN, '耳光哥？是我吗？', 'Ěrguāng gē? Shì wǒ ma?', '"Slap Bro"? Is that me?',
  toks('耳光|ěrguāng|a slap in the face ; 哥|gē|bro ; ？ ; 是|shì|is ; 我|wǒ|me ; 吗|ma|(question) ; ？'), L['14'], end_('14', 0.4), False),
 (SI, '是你。有名字，就有赞助。', 'Shì nǐ. Yǒu míngzi, jiù yǒu zànzhù.', "It's you. Get a name, get a sponsor.",
  toks('是|shì|is ; 你|nǐ|you ; 。 ; 有|yǒu|have ; 名字|míngzi|a name ; ， ; 就|jiù|then ; 有|yǒu|have ; 赞助|zànzhù|sponsorship ; 。'), L['15'], at('15', 7, -0.15), False),
 (SI, '包吃包住。', 'Bāo chī bāo zhù.', 'Food and bed included.',
  toks('包吃|bāo chī|meals included ; 包住|bāo zhù|a bed included ; 。'), at('15', 7, -0.08), end_('15', 0.45), False),
 (SH, '别挥手。我们在跟踪。', 'Bié huīshǒu. Wǒmen zài gēnzōng.', "Don't wave. We're tailing them.",
  toks('别|bié|do not ; 挥手|huīshǒu|wave ; 。 ; 我们|wǒmen|we ; 在|zài|(are -ing) ; 跟踪|gēnzōng|tail, follow ; 。'), L['17'], end_('17', 0.4), False),
 (SI, '过来。赞助商不要胶布。', 'Guòlái. Zànzhùshāng bú yào jiāobù.', "Come here. Sponsors don't want tape.",
  toks('过来|guòlái|come here ; 。 ; 赞助|zànzhù|sponsorship ; 商|shāng|(business: sponsor) ; 不要|bú yào|do not want ; 胶布|jiāobù|medical tape ; 。'), L['18'], min(end_('18', 0.4), TAPE0 - 0.04), False),
 (AN, '他妈的！', 'Tā mā de!', '"Son of a bitch!"', toks('他妈的|tā mā de|damn it (rude) ; ！'), L['19'], end_('19', 0.7), True),
]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep05-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第5集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
