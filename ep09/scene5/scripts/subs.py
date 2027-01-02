# Caption cues for Ep09 scene 5 (地址, script rows 1-12).   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'地址', '废纸', '罚', '收', '朋友', '付钱', '家', '审核', '加急'}
AN, SI, TL = '安守仁', '刘丝雨', '铁兰'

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

X1, X3, X4, X6, X8, X12 = at('01', 2), at('03', 5), at('04', 3), at('06', 2), at('08', 1), at('12', 2)
C = [
 (SI, '没有地址，', 'Méiyǒu dìzhǐ,', 'With no address,', toks('没有|méiyǒu|to not have ; 地址|dìzhǐ|an address ; ，'), L['01'], X1),
 (SI, '四十七个合同都是废纸。', 'sìshíqī ge hétong dōu shì fèizhǐ.', 'all forty-seven contracts are scrap paper.',
  toks('四十七|sìshíqī|forty-seven ; 个|ge|(measure word) ; 合同|hétong|a contract ; 都|dōu|all ; 是|shì|to be ; 废纸|fèizhǐ|scrap paper ; 。'), X1, end_('01', 0.5)),
 (TL, '写这儿。', 'Xiě zhèr.', 'Write this one.', toks('写|xiě|to write ; 这儿|zhèr|here, this place ; 。'), L['02'], end_('02', 0.7)),
 (SI, '这就是“合作”了。', 'Zhè jiù shì "hézuò" le.', 'That makes it "working together".',
  toks('这|zhè|this ; 就是|jiù shì|is exactly ; “ ; 合作|hézuò|to work together ; ” ; 了|le|(a new situation) ; 。'), L['03'], X3),
 (SI, 'Rex会罚你。', 'Rex huì fá nǐ.', 'Rex will punish you.', toks('Rex ; 会|huì|will ; 罚|fá|to fine, to punish ; 你|nǐ|you ; 。'), X3, end_('03', 0.9)),
 (TL, '他收腰带。', 'Tā shōu yāodài.', 'He collects belts.', toks('他|tā|he ; 收|shōu|to collect ; 腰带|yāodài|a belt ; 。'), L['04'], X4),
 (TL, '我收朋友。', 'Wǒ shōu péngyou.', "I'm collecting friends.", toks('我|wǒ|I ; 收|shōu|to collect ; 朋友|péngyou|a friend ; 。'), X4, end_('04', 0.9)),
 (AN, '家人们！', 'Jiārenmen!', 'Fam!', toks('家人们|jiārenmen|family (what streamers call their viewers) ; ！'), L['06'], X6),
 (AN, '来吃铁兰家的豆腐！', 'Lái chī Tiě Lán jiā de dòufu!', "Come and eat Tie Lan's FAMILY'S tofu!",
  toks('来|lái|come and ; 吃|chī|to eat ; 铁兰|Tiě Lán|Tie Lan ; 家|jiā|family, home ; 的|de|(belonging to) ; 豆腐|dòufu|tofu ; ！'), X6, COMM0),
 (SI, '九个客户付钱了！！', 'Jiǔ ge kèhù fù qián le!!', 'NINE clients have PAID!!', toks('九|jiǔ|nine ; 个|ge|(measure word) ; 客户|kèhù|a client ; 付钱|fù qián|to pay ; 了|le|(done) ; ！！'), L['07'], end_('07', 0.9)),
 (AN, '一年？！', 'Yì nián?!', 'A YEAR?!', toks('一|yì|one ; 年|nián|a year ; ？！'), L['08'], X8),
 (AN, '我们有一年？！', 'Wǒmen yǒu yì nián?!', "We've got a YEAR?!", toks('我们|wǒmen|we ; 有|yǒu|to have ; 一|yì|one ; 年|nián|a year ; ？！'), X8, end_('08', 0.9)),
 (AN, '十五……减六……', 'Shíwǔ… jiǎn liù…', 'Fifteen… minus six…', toks('十五|shíwǔ|fifteen ; …… ; 减|jiǎn|minus ; 六|liù|six ; ……'), L['10'], end_('10', 0.7)),
 (SI, '有钱，没时间。', 'Yǒu qián, méi shíjiān.', 'Money, and no time.', toks('有|yǒu|to have ; 钱|qián|money ; ， ; 没|méi|to not have ; 时间|shíjiān|time ; 。'), L['11'], MSG0),
 (AN, '哪个公司……', 'Nǎge gōngsī…', 'Which company…', toks('哪个|nǎge|which ; 公司|gōngsī|a company ; ……'), L['12'], X12),
 (AN, '很大？', 'hěn dà?', 'is very big?', toks('很|hěn|very ; 大|dà|big ; ？'), X12, end_('12', 0.45)),
]
C = [c if len(c) == 8 else c + (False,) for c in C]

cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep09-scene5', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第9集 · 第五场 (scene 5)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
