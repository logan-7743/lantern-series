# Caption cues for ep01 scene 1 (same JSON shape as anime-ep subs).  (EN) lines: English audio, Chinese subtitle.   usage: subs.py OUT.json
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
TARGET = {'合伙人', '客户'}
AN, SI, LEI, BIAO, TAXI, CROWD = '安守仁', '刘丝雨', '雷总', '阿彪', '无人出租车', '观众'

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
 (CROWD, '（三！二！一！）', 'Sān! Èr! Yī!', '(3! 2! 1!)', toks('（ ; 三|sān|three ; ！ ; 二|èr|two ; ！ ; 一|yī|one ; ！）'), CD[0] - 0.05, SPOT + 0.4, False),
 (LEI, '三分钟。撑得住，我就听你讲。', 'Sān fēnzhōng. Chēng de zhù, wǒ jiù tīng nǐ jiǎng.', "Three minutes. Last that long and I'll hear your pitch.",
  toks('三分钟|sān fēnzhōng|three minutes ; 。 ; 撑得住|chēng de zhù|can hold out ; ， ; 我|wǒ|I ; 就|jiù|then ; 听|tīng|listen ; 你|nǐ|you ; 讲|jiǎng|speak ; 。'), L['002'], end_('002'), False),
 (BIAO, '美国人，你会哭着找妈妈的。', 'Měiguó rén, nǐ huì kūzhe zhǎo māma de.', "American, you're gonna cry for your mommy.",
  toks('美国人|Měiguó rén|American ; ， ; 你|nǐ|you ; 会|huì|will ; 哭着|kūzhe|crying ; 找|zhǎo|look for ; 妈妈|māma|mommy ; 的|de|(for sure) ; 。'), L['003'], end_('003'), False),
 (AN, '我……没问题。我很……强壮。', 'Wǒ… méi wèntí. Wǒ hěn… qiángzhuàng.', "I… no problem. I'm very… sturdy.",
  toks('我|wǒ|I ; …… ; 没问题|méi wèntí|no problem ; 。 ; 我|wǒ|I ; 很|hěn|very ; …… ; 强壮|qiángzhuàng|strong, sturdy ; 。'), L['004'], end_('004'), False),
 (AN, '嗨，我叫安守仁，美国中西部人。', 'Hāi, wǒ jiào Ān Shǒurén, Měiguó zhōngxībù rén.', "Hi. I'm Logan. Midwesterner.",
  toks('嗨|hāi|hi ; ， ; 我|wǒ|I ; 叫|jiào|am called ; 安守仁|Ān Shǒurén|(Logan) ; ， ; 美国|Měiguó|USA ; 中西部|zhōngxībù|Midwest ; 人|rén|person ; 。'),
  L['005'], at('005', 'And') - 0.05, True),
 (AN, '还有，不，我不是在农场长大的。', 'Hái yǒu, bù, wǒ bú shì zài nóngchǎng zhǎng dà de.', "And no, I didn't grow up on a farm.",
  toks('还有|hái yǒu|and ; ， ; 不|bù|no ; ， ; 我|wǒ|I ; 不是|bú shì|was not ; 在|zài|at ; 农场|nóngchǎng|farm ; 长大|zhǎng dà|grow up ; 的|de| ; 。'),
  at('005', 'And'), at('005', "You're") - 0.05, True),
 (AN, '你可能想知道，一个程序员怎么会在中国的笼子里，', 'Nǐ kěnéng xiǎng zhīdào, yí ge chéngxùyuán zěnme huì zài Zhōngguó de lóngzi lǐ,',
  "You're probably wondering how a software engineer ended up in a cage in China,",
  toks('你|nǐ|you ; 可能|kěnéng|maybe ; 想知道|xiǎng zhīdào|want to know ; ， ; 一个|yí ge|a ; 程序员|chéngxùyuán|programmer ; 怎么会|zěnme huì|how come ; 在|zài|in ; 中国|Zhōngguó|China ; 的|de| ; 笼子|lóngzi|cage ; 里|lǐ|inside ; ，'),
  at('005', "You're"), at('005', 'about') - 0.1, True),
 (AN, '马上要被人揍扁……', 'mǎshàng yào bèi rén zòu biǎn…', 'about to get his ass kicked.',
  toks('马上|mǎshàng|right away ; 要|yào|about to ; 被|bèi|(passive) by ; 人|rén|someone ; 揍扁|zòu biǎn|beaten flat ; ……'),
  at('005', 'about') - 0.08, at('005', 'back') - 0.45, True),
 (AN, '……我们倒回去一点。', '…Wǒmen dào huíqù yìdiǎn.', '…Let\'s back up.',
  toks('…… ; 我们|wǒmen|we ; 倒回去|dào huíqù|rewind ; 一点|yìdiǎn|a bit ; 。'), at('005', 'back') - 0.4, end_('005', 0.2), True),
 (AN, '……好吧，我叔叔有个农场。', '…Hǎo ba, wǒ shūshu yǒu ge nóngchǎng.', '…Okay, my uncle has a farm.',
  toks('…… ; 好吧|hǎo ba|okay ; ， ; 我|wǒ|my ; 叔叔|shūshu|uncle ; 有|yǒu|has ; 个|ge|a ; 农场|nóngchǎng|farm ; 。'), L['006'] + 0.2, at('006', 'Shut') - 0.1, True),
 (AN, '闭嘴。', 'Bì zuǐ.', 'Shut up.', toks('闭嘴|bì zuǐ|shut up ; 。'), at('006', 'Shut') - 0.08, min(end_('006', 0.5), APT0 - 0.02), True),
 (AN, '但我是工程师，还有金融学位。', 'Dàn wǒ shì gōngchéngshī, hái yǒu jīnróng xuéwèi.', "But I'm an engineer. Finance degree too.",
  toks('但|dàn|but ; 我|wǒ|I ; 是|shì|am ; 工程师|gōngchéngshī|engineer ; ， ; 还有|hái yǒu|also have ; 金融|jīnróng|finance ; 学位|xuéwèi|degree ; 。'),
  L['006a'], at('006a', 'built') - 0.3, True),
 (AN, '我做了一个能预测人怎么动的AI。我们叫它"灯"。', 'Wǒ zuò le yí ge néng yùcè rén zěnme dòng de AI. Wǒmen jiào tā "Dēng".', 'I built an AI that predicts how people move. We call it Lantern.',
  toks('我|wǒ|I ; 做了|zuò le|made ; 一个|yí ge|a ; 能|néng|can ; 预测|yùcè|predict ; 人|rén|people ; 怎么|zěnme|how ; 动|dòng|move ; 的|de| ; AI ; 。 ; 我们|wǒmen|we ; 叫|jiào|call ; 它|tā|it ; " ; 灯|Dēng|Lantern (lamp) ; "。'),
  at('006a', 'built') - 0.25, end_('006a'), True),
 (AN, '我的合伙人说，市场在中国。', 'Wǒ de héhuǒrén shuō, shìchǎng zài Zhōngguó.', "My co-founder said the market's in China.",
  toks('我的|wǒ de|my ; 合伙人|héhuǒrén|business partner ; 说|shuō|said ; ， ; 市场|shìchǎng|market ; 在|zài|is in ; 中国|Zhōngguó|China ; 。'),
  L['006b'], at('006b', 'So') - 0.05, True),
 (AN, '所以我卖了皮卡，收拾了一个包……', 'Suǒyǐ wǒ mài le píkǎ, shōushi le yí ge bāo…', 'So I sold my pickup truck, packed one bag...',
  toks('所以|suǒyǐ|so ; 我|wǒ|I ; 卖了|mài le|sold ; 皮卡|píkǎ|pickup truck ; ， ; 收拾了|shōushi le|packed ; 一个|yí ge|one ; 包|bāo|bag ; ……'),
  at('006b', 'So'), end_('006b'), True),
 (AN, '……落地的时候，钱只够三十天。', '…Luòdì de shíhou, qián zhǐ gòu sānshí tiān.', '...and landed with thirty days of money left.',
  toks('…… ; 落地|luòdì|land (plane) ; 的时候|de shíhou|when ; ， ; 钱|qián|money ; 只|zhǐ|only ; 够|gòu|enough for ; 三十天|sānshí tiān|thirty days ; 。'),
  L['006c'], end_('006c', 0.4), True),
 (AN, '我在App上学了两年中文。我准备好了。', 'Wǒ zài App shàng xué le liǎng nián Zhōngwén. Wǒ zhǔnbèi hǎo le.', "Two years of Chinese on apps. I'm ready.",
  toks('我|wǒ|I ; 在|zài|on ; App ; 上|shàng| ; 学了|xué le|studied ; 两年|liǎng nián|two years ; 中文|Zhōngwén|Chinese ; 。 ; 我|wǒ|I ; 准备好了|zhǔnbèi hǎo le|am ready ; 。'),
  L['009'], end_('009'), True),
 (SI, '家人们！我们的CEO到了！', 'Jiārénmen! Wǒmen de CEO dào le!', 'Fam! Our CEO has landed!',
  toks('家人们|jiārénmen|fam (to viewers) ; ！ ; 我们的|wǒmen de|our ; CEO ; 到了|dào le|has arrived ; ！'), L['s10'], end_('s10'), False),
 (AN, '哇！丝雨！我的……我的火锅人！', 'Wā! Sīyǔ! Wǒ de… wǒ de huǒguō rén!', 'Whoa! Siyu! My… my hotpot person!',
  toks('哇|wā|whoa ; ！ ; 丝雨|Sīyǔ|Siyu ; ！ ; 我的|wǒ de|my ; …… ; 我的|wǒ de|my ; 火锅人|huǒguō rén|"hotpot person" ✗ ; ！'), L['s11'], end_('s11'), False),
 (SI, '合伙人。你说错了。', 'Héhuǒrén. Nǐ shuō cuò le.', 'Partner. You said it wrong.',
  toks('合伙人|héhuǒrén|business partner ; 。 ; 你|nǐ|you ; 说错了|shuō cuò le|said it wrong ; 。'), L['s12'], end_('s12'), False),
 (SI, '还有，光线不好。再抱一次。', 'Hái yǒu, guāngxiàn bù hǎo. Zài bào yí cì.', "Also, the lighting's bad. Hug me again.",
  toks('还有|hái yǒu|also ; ， ; 光线|guāngxiàn|lighting ; 不好|bù hǎo|not good ; 。 ; 再|zài|again ; 抱|bào|hug ; 一次|yí cì|once ; 。'), L['s12a'], end_('s12a'), False),
 (AN, 'Ummm……', '—', 'Ummm...', toks('Ummm……'), L['s12b'], end_('s12b'), True),
 (SI, '算了。走吧，先去吃饭。', 'Suàn le. Zǒu ba, xiān qù chī fàn.', "Forget it. Let's go. Food first.",
  toks('算了|suàn le|forget it ; 。 ; 走吧|zǒu ba|let\'s go ; ， ; 先|xiān|first ; 去|qù|go ; 吃饭|chī fàn|eat ; 。'), L['s12c'], end_('s12c'), False),
 (TAXI, '欢迎来到新海！请扫码支付。', 'Huānyíng lái dào Xīnhǎi! Qǐng sǎo mǎ zhīfù.', 'Welcome to Xinhai! Please scan to pay.',
  toks('欢迎|huānyíng|welcome ; 来到|lái dào|to arrive at ; 新海|Xīnhǎi|Xinhai (city) ; ！ ; 请|qǐng|please ; 扫码|sǎo mǎ|scan the code ; 支付|zhīfù|pay ; 。'), L['010'], end_('010'), False),
 (AN, '我可以用现金付！', 'Wǒ kěyǐ yòng xiànjīn fù!', 'I can pay with cash!',
  toks('我|wǒ|I ; 可以|kěyǐ|can ; 用|yòng|use ; 现金|xiànjīn|cash ; 付|fù|pay ; ！'), L['s13a'], end_('s13a'), False),
 (TAXI, '不行。现金？你是从哪个年代来的？', 'Bù xíng. Xiànjīn? Nǐ shì cóng nǎge niándài lái de?', 'No. Cash? What decade are you from?',
  toks('不行|bù xíng|no (not OK) ; 。 ; 现金|xiànjīn|cash ; ？ ; 你|nǐ|you ; 是|shì|are ; 从|cóng|from ; 哪个|nǎge|which ; 年代|niándài|decade, era ; 来|lái|come ; 的|de| ; ？'),
  L['s13b'], at('s13b', '请') - 0.12, False),
 (TAXI, '请扫码。', 'Qǐng sǎo mǎ.', 'Scan the code.',
  toks('请|qǐng|please ; 扫码|sǎo mǎ|scan the code ; 。'), at('s13b', '请') - 0.1, end_('s13b'), False),
 (AN, '刘丝雨……我需要你帮我。', 'Liú Sīyǔ… wǒ xūyào nǐ bāng wǒ.', 'Liu Siyu... I need you to help me.',
  toks('刘丝雨|Liú Sīyǔ|Liu Siyu ; …… ; 我|wǒ|I ; 需要|xūyào|need ; 你|nǐ|you ; 帮|bāng|help ; 我|wǒ|me ; 。'), L['s14'], at('s14', '我', 2) - 0.05, False),
 (AN, '我不知道怎么给车付钱。', 'Wǒ bù zhīdào zěnme gěi chē fù qián.', "I don't know how to pay the car.",
  toks('我|wǒ|I ; 不知道|bù zhīdào|don\'t know ; 怎么|zěnme|how ; 给|gěi|to ; 车|chē|car ; 付钱|fù qián|pay ; 。'), at('s14', '我', 2), end_('s14'), False),
 (SI, '别担心，我帮你。', 'Bié dānxīn, wǒ bāng nǐ.', "Don't worry, I'll help you.",
  toks('别|bié|don\'t ; 担心|dānxīn|worry ; ， ; 我|wǒ|I ; 帮|bāng|help ; 你|nǐ|you ; 。'), L['s15'], end_('s15'), False),
 (SI, '我们只剩三十天了。边吃边说。', 'Wǒmen zhǐ shèng sānshí tiān le. Biān chī biān shuō.', "We only have thirty days left. We'll talk while we eat.",
  toks('我们|wǒmen|we ; 只|zhǐ|only ; 剩|shèng|have left ; 三十天|sānshí tiān|thirty days ; 了|le| ; 。 ; 边吃边说|biān chī biān shuō|talk while eating ; 。'),
  L['s16'], end_('s16', 0.5), False),
]
cues = [{'i': i, 's': s, 'zh': zh, 'py': py, 'en': en, 'tokens': tk, 'start': round(a, 3), 'end': round(b, 3), 'en_audio': ea}
        for i, (s, zh, py, en, tk, a, b, ea) in enumerate(C)]
for a, b in zip(cues, cues[1:]): a['end'] = min(a['end'], b['start'] - 0.02)
json.dump({'id': 'ep01-scene1', 'kind': 'theater-video', 'title': '玉米地来的老外 · 第1集 · 第一场 (scene 1)', 'duration': round(T_END, 2),
           'targets': sorted(TARGET), 'cues': cues}, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
for c in cues: print(f"{c['start']:6.2f}-{c['end']:6.2f} {c['s']} {c['zh']}")
