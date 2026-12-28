# Caption cues for ep01 scene 2 (same JSON shape as anime-ep subs).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'合伙人', '客户', '倒时差'}
AN, SI, BOSS = '安守仁', '刘丝雨', '面馆老板'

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
 (SI, '你还好吗？', 'Nǐ hái hǎo ma?', 'Are you okay?', toks('你|nǐ|you ; 还好|hái hǎo|okay ; 吗|ma|? ; ？'), L['016y1'], end_('016y1'), False),
 (AN, '我……坐了十四个小时飞机……没睡觉……', 'Wǒ… zuò le shísì ge xiǎoshí fēijī… méi shuìjiào…', 'I… sat on a plane for fourteen hours… no sleep…',
  toks('我|wǒ|I ; …… ; 坐了|zuò le|sat (rode) ; 十四个小时|shísì ge xiǎoshí|fourteen hours ; 飞机|fēijī|plane ; …… ; 没|méi|didn\'t ; 睡觉|shuìjiào|sleep ; ……'), L['016y2'], end_('016y2'), False),
 (SI, '倒时差。吃完就好了。', 'Dǎo shíchā. Chī wán jiù hǎo le.', "Jet lag. You'll be fine once you've eaten.",
  toks('倒时差|dǎo shíchā|jet lag ; 。 ; 吃完|chī wán|finish eating ; 就|jiù|then ; 好了|hǎo le|fine ; 。'), L['016z'], end_('016z'), False),
 (BOSS, '两碗牛肉面！小心烫！', 'Liǎng wǎn niúròu miàn! Xiǎoxīn tàng!', 'Two beef noodles! Careful, hot!',
  toks('两|liǎng|two ; 碗|wǎn|bowls ; 牛肉面|niúròu miàn|beef noodles ; ！ ; 小心|xiǎoxīn|careful ; 烫|tàng|scalding hot ; ！'), L['017a'], end_('017a'), False),
 (SI, '家人们，美国CEO第一次在中国吃路边摊！', 'Jiārénmen, Měiguó CEO dì yī cì zài Zhōngguó chī lùbiāntān!', "Fam, the American CEO's first time eating street food in China!",
  toks('家人们|jiārénmen|fam (to viewers) ; ， ; 美国|Měiguó|American ; CEO ; 第一次|dì yī cì|first time ; 在|zài|in ; 中国|Zhōngguó|China ; 吃|chī|eat ; 路边摊|lùbiāntān|street stall ; ！'), L['017b'], end_('017b'), False),
 (AN, 'Ummm……老板，请吻……你有叉子吗？', 'Ummm… lǎobǎn, qǐng wěn… nǐ yǒu chāzi ma?', 'Ummm… boss, please kiss… do you have a fork?',
  toks('Ummm…… ; 老板|lǎobǎn|boss (shop owner) ; ， ; 请吻|qǐng wěn|please kiss ✗ (he means 请问 qǐng wèn, excuse me) ; …… ; 你|nǐ|you ; 有|yǒu|have ; 叉子|chāzi|fork ; 吗|ma|? ; ？'), L['017b1'], end_('017b1'), False),
 (BOSS, '吻？！不吻！叉子也没有！', 'Wěn?! Bù wěn! Chāzi yě méiyǒu!', 'Kiss?! No kissing! No fork either!',
  toks('吻|wěn|kiss ; ？！ ; 不|bù|not ; 吻|wěn|kiss ; ！ ; 叉子|chāzi|fork ; 也|yě|either ; 没有|méiyǒu|don\'t have ; ！'), L['017b2'], L['017b2'] + wt('017b2', '没有') + 0.75, False),
 (BOSS, '你怎么不要个奶瓶？', 'Nǐ zěnme bú yào ge nǎipíng?', "Why don't you ask for a baby bottle?",
  toks('你|nǐ|you ; 怎么|zěnme|why (how come) ; 不|bú|not ; 要|yào|ask for ; 个|ge|a ; 奶瓶|nǎipíng|baby bottle ; ？'), REACT0, end_('017b2'), False),
 (AN, '谢谢……勺子……老师……', 'Xièxie… sháozi… lǎoshī…', 'Thank you… Professor… Spoon…',
  toks('谢谢|xièxie|thank you ; …… ; 勺子|sháozi|spoon ; …… ; 老师|lǎoshī|teacher ; ……'), L['017b3'], end_('017b3'), False),
 (AN, '我……我……马上……睡觉……', 'Wǒ… wǒ… mǎshàng… shuìjiào…', 'I… I… sleep… right now…',
  toks('我|wǒ|I ; …… ; 我|wǒ|I ; …… ; 马上|mǎshàng|right away ; …… ; 睡觉|shuìjiào|sleep ; ……'), L['017c'], end_('017c'), False),
 (SI, '守仁！你醒醒！', 'Shǒurén! Nǐ xǐngxing!', 'Shouren! Wake up!',
  toks('守仁|Shǒurén|Shouren (his name) ; ！ ; 你|nǐ|you ; 醒醒|xǐngxing|wake up ; ！'), L['017d1'], L['017d1'] + wt('017d1', '你', 1) - 0.05, False),
 (SI, '你记得我们只有三十天吗？', 'Nǐ jìde wǒmen zhǐyǒu sānshí tiān ma?', 'You remember we only have thirty days?',
  toks('你|nǐ|you ; 记得|jìde|remember ; 我们|wǒmen|we ; 只有|zhǐyǒu|only have ; 三十天|sānshí tiān|thirty days ; 吗|ma|(question) ; ？'), L['017d1'] + wt('017d1', '你', 1), end_('017d1'), False),
 (AN, '我醒着！我……算过了。', 'Wǒ xǐngzhe! Wǒ… suàn guò le.', "I'm awake! I… did the math.",
  toks('我|wǒ|I ; 醒着|xǐngzhe|am awake ; ！ ; 我|wǒ|I ; …… ; 算过了|suàn guò le|have calculated ; 。'), L['017d2'], end_('017d2'), False),
 (AN, '我们的钱，只够烧三十天。', 'Wǒmen de qián, zhǐ gòu shāo sānshí tiān.', 'Our money only lasts thirty days of burn.',
  toks('我们的|wǒmen de|our ; 钱|qián|money ; ， ; 只|zhǐ|only ; 够|gòu|enough ; 烧|shāo|burn ; 三十天|sānshí tiān|thirty days ; 。'), L['018'], end_('018'), False),
 (SI, '所以我们需要一个大客户。', 'Suǒyǐ wǒmen xūyào yí ge dà kèhù.', 'So we need a big client.',
  toks('所以|suǒyǐ|so ; 我们|wǒmen|we ; 需要|xūyào|need ; 一个|yí ge|a ; 大|dà|big ; 客户|kèhù|client ; 。'), L['019'], at('019', '铁拳') - 0.05, False),
 (SI, '铁拳健身，全国两百家店。', 'Tiěquán Jiànshēn, quánguó liǎngbǎi jiā diàn.', 'Iron Fist Fitness. Two hundred gyms nationwide.',
  toks('铁拳|Tiěquán|Iron Fist ; 健身|jiànshēn|fitness ; ， ; 全国|quánguó|nationwide ; 两百|liǎngbǎi|two hundred ; 家|jiā|(measure word) ; 店|diàn|locations ; 。'), at('019', '铁拳'), end_('019'), False),
 (SI, '雷总想给两百家店，每家都配一个AI教练。', 'Léi zǒng xiǎng gěi liǎngbǎi jiā diàn, měi jiā dōu pèi yí ge AI jiàoliàn.', 'Boss Lei wants every one of the 200 gyms to get an AI coach.',
  toks('雷总|Léi zǒng|Boss Lei ; 想|xiǎng|wants ; 给|gěi|to give ; 两百家店|liǎngbǎi jiā diàn|200 locations ; ， ; 每家|měi jiā|each one ; 都|dōu|all ; 配|pèi|be equipped with ; 一个|yí ge|a ; AI ; 教练|jiàoliàn|coach ; 。'), L['020'], end_('020'), False),
 (AN, '那就用"灯"。给它看一个人十秒钟，', 'Nà jiù yòng "Dēng". Gěi tā kàn yí ge rén shí miǎozhōng,', 'Then we use "Lantern". Show it a person for ten seconds,',
  toks('那|nà|then ; 就|jiù|just ; 用|yòng|use ; " ; 灯|Dēng|Lantern (lamp) ; "。 ; 给|gěi|let ; 它|tā|it ; 看|kàn|watch ; 一个人|yí ge rén|a person ; 十秒钟|shí miǎozhōng|ten seconds ; ，'), L['021'], at('021', '它', 1) - 0.05, False),
 (AN, '它就能算出这个人下一步要做什么。', 'tā jiù néng suàn chū zhège rén xià yí bù yào zuò shénme.', "and it can work out what that person will do next.",
  toks('它|tā|it ; 就|jiù|then ; 能|néng|can ; 算出|suàn chū|calculate ; 这个人|zhège rén|this person ; 下一步|xià yí bù|next step ; 要|yào|will ; 做|zuò|do ; 什么|shénme|what ; 。'), at('021', '它', 1), end_('021'), False),
 (BOSS, '……这是什么东西？', '… Zhè shì shénme dōngxi?', '…What is this thing?',
  toks('…… ; 这|zhè|this ; 是|shì|is ; 什么|shénme|what ; 东西|dōngxi|thing ; ？'), L['021a'], end_('021a'), False),
 (AN, '严格来说，它是一个动作基础模型……再加上一点点——', 'Yángé lái shuō, tā shì yí ge dòngzuò jīchǔ móxíng… zài jiā shàng yìdiǎndiǎn—', "\"Technically it's a motion foundation model… plus a little bit of—\"",
  toks('严格来说|yángé lái shuō|technically ; ， ; 它|tā|it ; 是|shì|is ; 一个|yí ge|a ; 动作|dòngzuò|motion ; 基础模型|jīchǔ móxíng|foundation model ; …… ; 再加上|zài jiā shàng|plus ; 一点点|yìdiǎndiǎn|a little bit ; ——'), L['022'], L['023'] - 0.02, True),
 (SI, '说人话。', 'Shuō rénhuà.', 'Say it in plain words.',
  toks('说|shuō|speak ; 人话|rénhuà|human talk ; 。'), L['023'], end_('023'), False),
 (AN, '……它能看见未来。', '… Tā néng kànjiàn wèilái.', '…It can see the future.',
  toks('…… ; 它|tā|it ; 能|néng|can ; 看见|kànjiàn|see ; 未来|wèilái|the future ; 。'), L['024'], min(end_('024', 0.6), L['024a'] - 0.05), False),
 (SI, '哇……家人们一定会喜欢的！这个要上热搜！', 'Wā… jiārénmen yídìng huì xǐhuan de! Zhège yào shàng rèsōu!', 'Wow… the fam is going to love this! This is going to trend!',
  toks('哇|wā|wow ; …… ; 家人们|jiārénmen|fam (to viewers) ; 一定|yídìng|definitely ; 会|huì|will ; 喜欢|xǐhuan|like ; 的|de|(emphasis) ; ！ ; 这个|zhège|this ; 要|yào|is going to ; 上热搜|shàng rèsōu|trend (hit the hot-search list) ; ！'), L['024a'], end_('024a'), False),
 (SI, '很好。明天你去讲。用中文。我全程拍。', 'Hěn hǎo. Míngtiān nǐ qù jiǎng. Yòng Zhōngwén. Wǒ quánchéng pāi.', "Great. Tomorrow you pitch it. In Chinese. I'll film the whole thing.",
  toks('很好|hěn hǎo|great ; 。 ; 明天|míngtiān|tomorrow ; 你|nǐ|you ; 去|qù|go ; 讲|jiǎng|present ; 。 ; 用|yòng|use ; 中文|Zhōngwén|Chinese ; 。 ; 我|wǒ|I ; 全程|quánchéng|the whole way ; 拍|pāi|film ; 。'), L['025'], end_('025'), False),
 (AN, '听懂了！没问题！……我现在要死了。', 'Tīng dǒng le! Méi wèntí! … Wǒ xiànzài yào sǐ le.', "Got it! No problem! …I'm about to die now.",
  toks('听懂了|tīng dǒng le|understood ; ！ ; 没问题|méi wèntí|no problem ; ！ ; …… ; 我|wǒ|I ; 现在|xiànzài|now ; 要|yào|about to ; 死了|sǐ le|die ✗ ; 。'), L['026'], end_('026'), False),
 (BOSS, '啊？！要不要叫救护车？！', 'Á?! Yào bu yào jiào jiùhùchē?!', 'Huh?! Should I call an ambulance?!',
  toks('啊|á|huh ; ？！ ; 要不要|yào bu yào|should (I) or not ; 叫|jiào|call ; 救护车|jiùhùchē|ambulance ; ？！'), L['026a'], end_('026a'), False),
 (SI, '不用。他是说他累死了。', 'Bú yòng. Tā shì shuō tā lèi sǐ le.', "No need. He means he's dead tired.",
  toks('不用|bú yòng|no need ; 。 ; 他|tā|he ; 是|shì|(is) ; 说|shuō|saying ; 他|tā|he ; 累死了|lèi sǐ le|dead tired ✓ ; 。'), L['026b'], end_('026b', 0.6), False),
]
cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene2', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第二场 (scene 2)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
