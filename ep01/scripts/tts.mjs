// Ep01 dialogue TTS: one mp3 per beat + lines.json (text, speaker, voice, ssml, dur, visemes, words). Adapted from ep-alpaca/scripts/tts.mjs.
// node tts.mjs [--force] [ids...]   Keys from lantern-hsk/.env.local, never printed.
// Markup in the spoken text:  |300| = <break 300ms>,  [en]...[/en] = English span (Logan's default language is zh; his EN lines are all-English).
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/audio/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))

// speaker -> [voice, role, default pitch]
const V = {
  an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], siEN: ['zh-CN-XiaochenMultilingualNeural'],
  lei: ['zh-CN-YunjianNeural', null, '-6%'], zhou: ['zh-CN-YunxiNeural', null, '+2%'], biao: ['zh-CN-YunfengNeural', null, '-3%'],
  pang: ['zh-CN-YunyeNeural', 'OlderAdultMale', '-8%'], shou: ['zh-CN-YunhaoNeural', null, '+6%'],
  taxi: ['zh-CN-XiaoxiaoNeural', null, '+12%'], boss: ['zh-CN-liaoning-YunbiaoNeural', null, '-2%'], ayi: ['zh-CN-XiaomoNeural', 'OlderAdultFemale', '-4%'],
}
const NAME = { an: '安守仁', si: '丝雨', siEN: '丝雨', lei: '雷总', zhou: '周子豪', biao: '阿彪', pang: '胖哥', shou: '瘦哥', taxi: '无人出租车', ayi: '药店阿姨', boss: '面馆老板' }
// id, speaker, spoken text (markup), opts {en: true for all-English line, style, deg, rate, pitch, vol}
const L = [
  ['001a', 'biao', '三！|450|二！|450|一！', { style: 'angry', deg: 2, rate: '-4%' }],
  ['001b', 'pang', '三！|450|二！|450|一！', { style: 'angry', deg: 2, rate: '-2%' }],
  ['001c', 'shou', '三！|450|二！|450|一！', { style: 'angry', deg: 2, rate: '-6%' }],
  ['002', 'lei', '三分钟。|350|撑得住，|250|我就听你讲。', { style: 'serious', rate: '-8%' }],
  ['003', 'biao', '美国人，|200|你会哭的。', { style: 'disgruntled', rate: '-4%' }],
  ['004', 'an', '我|350|[en]uh[/en]|150|没问题。|250|我很|300|[en]um[/en]|250|强壮。'],
  ['005', 'an', "Hi. I'm Logan.|250| Midwesterner.|400| And no, I didn't grow up on a farm.|500| You're probably wondering how a software engineer|150| ended up in a cage|150| in China.|600| ...Let's back up.", { en: true }],
  ['006', 'an', '|300|Okay,|300| my uncle has a farm.', { en: true, rate: '-6%' }],
  ['006a', 'an', "But I'm an engineer.|300| Finance degree too.|400| I built an AI that predicts how people move.|350| We call it Lantern.", { en: true }],
  ['006b', 'an', "My co-founder said the market's in China.|400| So I sold my pickup truck,|250| packed one bag...", { en: true }],
  ['006c', 'an', "...and landed with thirty days of money left.", { en: true, rate: '-4%' }],
  ['s10', 'si', '家人们！|200|我们的CEO到了！', { style: 'livecommercial', rate: '+4%' }],
  ['s11', 'an', '哇！|250|丝雨！|200|我的|300|[en]uh[/en]|200|我的|350|火锅人！'],
  ['s12', 'si', '合伙人。|350|你说错了。', { rate: '-4%' }],
  ['s12a', 'si', '还有，|200|光线不好。|300|再抱一次。'],
  ['s12b', 'an', 'Ummmmm...|300| um.', { en: true, rate: '-35%' }],
  ['s12c', 'si', '算了。|300|走吧，|200|先去吃饭。'],
  ['s13a', 'an', '我可以用现金付！', { rate: '+2%' }],
  ['s13b', 'taxi', '不行。|350|你应该|150|扫一扫支付。', { rate: '-8%' }],
  ['s14', 'an', '刘丝雨……|400|我需要你帮我。|300|我不知道|200|怎么给车|150|付钱。', { rate: '-6%' }],
  ['s15', 'si', '别担心，|200|我帮你。'],
  ['s16', 'si', '我们只剩三十天了。|300|边吃边说。'],
  ['009', 'an', "Two years of Chinese on apps.|400| I'm ready.", { en: true }],
  ['010', 'taxi', '欢迎来到新海！请扫码支付。', { style: 'customerservice', rate: '+6%' }],
  ['011', 'an', '我有现金！', { rate: '-3%' }],
  ['012', 'taxi', '|300|现金|200|是什么？', { style: 'customerservice', rate: '-12%' }],
  ['012a', 'si', '家人们！我们的CEO到了！|200|看看他会不会扫码！', { style: 'livecommercial', rate: '+4%' }],
  ['012b', 'an', '丝雨？|200|帮帮我！', { rate: '-3%' }],
  ['012c', 'si', '等一下，光线不好。|300|再来一次。'],
  ['013', 'si', '好，拍到了。|300|他跟我一起的。'],
  ['014', 'an', '丝雨！|200|我的|300|[en]uh[/en]|200|我的|350|火锅人！'],
  ['015', 'si', '合伙人。|350|合|250|伙|250|人。|350|不是火锅人。', { rate: '-4%' }],
  ['016', 'si', '先吃饭。|300|我们只剩三十天了，|200|边吃边说。'],
  ['017a', 'boss', '两碗牛肉面！|250|小心烫！', { rate: '+4%' }],
  ['017b', 'si', '家人们，|150|美国CEO第一次在中国吃路边摊！', { style: 'livecommercial', rate: '+6%' }],
  ['017b1', 'an', '[en]Ummm...[/en]|250|老板，|200|你有|300|那个|250|叉子吗？', { rate: '-6%' }],
  ['017b2', 'boss', '叉子？！|200|没有！|150|这是面馆！', { rate: '+4%', pitch: '+3%' }],
  // 016x (yawn) is synthesized by scripts/yawn.py: TTS read the yawn out as words ('Hare. MMH.'). Don't re-add it here.
  ['016y1', 'si', '你还好吗？', { rate: '-2%' }],
  ['016y2', 'an', '我……|400|坐了十四个小时飞机……|500|没睡觉……', { rate: '-16%', pitch: '-6%' }],
  ['016z', 'si', '倒时差。|350|吃完就好了。', { rate: '-2%' }],
  ['017b3', 'an', '谢谢……|500|勺子……|550|老师……', { rate: '-30%', pitch: '-10%', vol: '-15%' }],
  ['017c', 'an', '我……|300|我……|350|马上……|450|睡觉……', { rate: '-18%' }],
  ['017d1', 'si', '守仁！|200|你醒醒！|300|你记得|150|我们只有三十天吗？', { rate: '+4%' }],
  ['017d2', 'an', '我醒着！|300|我|350|算过了。', { rate: '+2%' }],
  ['018', 'an', '我算过了。|250|我们的钱，|150|只够|150|烧三十天。'],
  ['019', 'si', '所以我们需要一个大客户。|200|铁拳健身，全国两百家店。', { rate: '+5%' }],
  ['020', 'si', '雷总想给两百家店，每家都配一个AI教练。', { rate: '+5%' }],
  ['021', 'an', '那就用“灯”。|250|给它看一个人|150|[en]um[/en]|150|十秒钟，|150|它就能算出这个人下一步要做什么。', { rate: '-3%' }],
  ['021a', 'boss', '|200|这是什么东西？', { rate: '-6%' }],
  ['022', 'an', "Technically it's a motion foundation model. It learns the physics of the human body from video, then rolls the skeleton forward in time like a weather forecast, plus a little bit of", { en: true, rate: '+22%' }],
  ['023', 'si', '说人话。', { rate: '-6%' }],
  ['024', 'an', '|300|它能看见未来。', { rate: '-14%' }],
  ['024a', 'si', '哇……|300|家人们一定会喜欢的！|250|这个要上热搜！', { style: 'livecommercial', rate: '+4%' }],
  ['025', 'si', '很好。|200|明天你去讲。|150|用中文。|200|我全程拍。', { rate: '+4%' }],
  ['026', 'an', '听懂了！没问题！|700|我现在要死了。', { rate: '+0%' }],
  ['026a', 'boss', '啊？！|150|要不要叫救护车？！', { rate: '+8%', pitch: '+6%' }],
  ['026b', 'si', '不用。|250|他是说他累死了。', { rate: '-2%' }],
  ['029', 'shou', '目标说：|200|“它能看见未来。”', { rate: '+2%' }],
  ['030', 'pang', '记下来：|200|美国人能看见未来。|400|很危险。', { style: 'serious', rate: '-10%' }],
  ['031', 'zhou', '不是美国人，是模型！|200|去偷他们的模型权重！', { style: 'angry', rate: '+4%' }],
  ['031a', 'pang', '|200|权重？', { style: 'serious', rate: '-12%' }],
  ['031b', 'shou', '你是说他的体重？|300|我看|400|八十公斤左右。'],
  ['033', 'lei', '坐。|400|你们有五分钟。', { style: 'serious', rate: '-6%' }],
  ['034', 'zhou', '雷总，我们镜像科技也有AI，|200|叫|400|“灯灯Pro”。', { style: 'cheerful', rate: '-2%' }],
  ['035', 'an', 'He copied the NAME?!', { en: true, rate: '+5%' }],
  ['036', 'si', '别管他。|200|讲。', { rate: '-6%', vol: '-45%' }],
  ['037', 'an', '[en]Um,[/en]|250|雷总您好，|200|[en]uh[/en]|200|我们是灯笼AI。|400|我们|300|那个|250|就是|400|需要头子！'],
  ['039', 'lei', '|300|你需要什么？', { style: 'serious', rate: '-12%' }],
  ['040', 'an', '头子！|150|很多很多头子！|400|[en]Uhh[/en]|250|您|200|可以|200|那个|300|当我们的头子吗？'],
  ['041', 'si', '他想说“投资”，|200|投资。|350|不是“头子”。'],
  ['042', 'zhou', '哈哈哈！|200|雷总，我们不要头子，|200|我们只要您的合同。', { style: 'cheerful' }],
  ['043', 'an', '呃|400|[en]um[/en]|250|我们的|200|[en]demo[/en]|150|更好。|400|[en]uh[/en]|200|灯，|200|看看雷总。'],
  ['045', 'lei', '|300|再来。', { style: 'serious', rate: '-12%' }],
  ['046', 'zhou', '我们也有！|200|灯灯Pro，看看雷总！', { style: 'cheerful', rate: '+6%' }],
  ['047', 'zhou', '这|250|这是光线不好！', { style: 'fearful', rate: '+8%' }],
  ['048', 'lei', '安静。', { style: 'serious', rate: '-10%' }],
  ['049', 'lei', '你练柔术？', { style: 'serious', rate: '-10%' }],
  ['050', 'an', '对！柔术，还有[en]MMA.[/en]|150|我每天练。'],
  ['051', 'lei', '我不看PPT。|300|我只相信一样东西。', { style: 'serious', rate: '-8%' }],
  ['052', 'lei', '擂台。', { style: 'angry', deg: 1.6, rate: '-14%' }],
  ['053', 'lei', '周总，|200|你们公司也有能打的吗？', { style: 'serious', rate: '-4%' }],
  ['054', 'zhou', '我们|400|当然也有！', { style: 'embarrassed' }],
  ['055', 'si', '打！一定要打！|200|这个视频会火！', { style: 'livecommercial', rate: '+6%' }],
  ['056', 'an', 'Siyu.|300| We make SOFTWARE.', { en: true }],
  ['057', 'si', '软件没人看。|300|打架有人看。'],
  ['058', 'an', "|300|In Iowa, we settle things with a handshake.|700| Or wrestling at the county fair.", { en: true, rate: '-8%' }],
  ['060', 'lei', '开始！', { style: 'sports-commentary-excited', deg: 2 }],
  ['063', 'an', 'Calf kicks.|300| The modern game.|400| I hate the modern game.', { en: true, rate: '-4%' }],
  ['064', 'si', '灯，看阿彪！|400|安守仁！他要出右拳！', { rate: '+8%' }],
  ['065', 'an', '好！', { rate: '+0%' }],
  ['067', 'lei', '好！肩滚！|200|这个老外懂行！', { style: 'sports-commentary-excited', deg: 2 }],
  ['068', 'si', '那是什么？'],
  ['069', 'an', '费城防守！', { rate: '+0%' }],
  ['070', 'si', '费城在哪儿？'],
  ['071', 'an', '不重要', { rate: '+0%' }],
  ['072', 'si', '灯说：|200|抱腿！抱腿！', { rate: '+8%' }],
  ['073', 'an', '抱|450|退？'],
  ['074', 'lei', '|300|他们在跳舞吗？', { style: 'disgruntled', rate: '-10%' }],
  ['075', 'siEN', 'DOUBLE LEG, YOU IDIOT!', { en: true, rate: '+4%', pitch: '+6%' }],
  ['076', 'an', 'You speak ENGLISH?!', { en: true, rate: '+4%' }],
  ['077', 'si', '我是做营销的。|300|我什么都会一点。'],
  ['079', 'an', "This one's called|500| the IOWA HARVEST!", { en: true }],
  ['080', 'zhou', '阿彪！起来！|150|膝盖！', { style: 'angry', rate: '+8%' }],
  ['082', 'lei', '飞身三角！！|200|连AI都猜不到他！', { style: 'sports-commentary-excited', deg: 2 }],
  ['084', 'biao', '我认输！我认输！', { style: 'fearful', rate: '+10%' }],
  ['085', 'an', '认识？|200|你认识我？|450|你好，|150|我叫安守仁！'],
  ['086', 'biao', '不是认识！是认输！|250|认|300|输！', { style: 'angry', deg: 2, rate: '+6%' }],
  ['087', 'si', '放开他！|150|他认输了！', { rate: '+8%' }],
  ['089', 'an', 'Oh!|200| Sorry!|250| Back home we just TAP!', { en: true }],
  ['090', 'lei', '哈哈哈哈！|200|我喜欢这个美国人！', { style: 'cheerful', deg: 2 }],
  ['091', 'lei', '下周一，带你的AI来。|300|我们好好谈。', { style: 'cheerful', rate: '-4%' }],
  ['092', 'zhou', '雷总！|200|我们也有|300|我们也有柔术！', { style: 'fearful', rate: '+6%' }],
  ['093', 'an', '丝雨|350|我们|200|[en]uh[/en]|200|拿到客户了？', { rate: '-9%' }],
  ['094', 'si', '拿到了一个会议。|350|还有你的视频。'],
  ['095', 'si', '营销部门，|300|很满意。', { rate: '-6%' }],
  ['097', 'pang', '弱点一：|200|小腿。|300|弱点二：|200|中文。', { style: 'serious', rate: '-8%' }],
  ['098', 'shou', '老板要的权重呢？'],
  ['099', 'pang', '记好了：|200|八十二公斤。|300|今天打完瘦了两公斤。', { style: 'cheerful', rate: '-4%' }],
  ['100', 'an', '你好！|200|我要|250|[en]um[/en]|200|病！|200|很多很多病！'],
  ['101', 'ayi', '|300|你要冰吧？|300|冰，|200|一声。', { style: 'calm', rate: '-6%' }],
  ['102', 'an', '听懂了！', { rate: '+0%' }],
]
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const brk = s => esc(s).replace(/\|(\d+)\|/g, '<break time="$1ms"/>')
const HDR = lang => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${lang}">`
const ssml = ([, who, text, o = {}]) => {
  const [voice, role, pitch0] = V[who]
  if (who === 'an') {
    if (o.en) return `${HDR('en-US')}<voice name="${voice}"><lang xml:lang="en-US"><prosody rate="${o.rate || '+0%'}">${brk(text)}</prosody></lang></voice></speak>`
    // Chinese learner: zh slowed (default -7%), English fillers at native speed
    const zr = o.rate || '-7%', parts = text.split(/(\[en\].*?\[\/en\]|\|\d+\|)/).filter(Boolean)
    const body = parts.map(p => {
      if (/^\|\d+\|$/.test(p)) return `<break time="${p.slice(1, -1)}ms"/>`
      if (p.startsWith('[en]')) return `<lang xml:lang="en-US">${esc(p.slice(4, -5))}</lang>`
      return `<lang xml:lang="zh-CN"><prosody rate="${zr}">${esc(p)}</prosody></lang>`
    }).join('')
    return `${HDR('en-US')}<voice name="${voice}">${body}</voice></speak>`
  }
  const pitch = o.pitch || pitch0
  let body = `<prosody rate="${o.rate || '+0%'}"${pitch ? ` pitch="${pitch}"` : ''}${o.vol ? ` volume="${o.vol}"` : ''}>${brk(text)}</prosody>`
  if (o.en) body = `<lang xml:lang="en-US">${body}</lang>`
  if (o.style || role) body = `<mstts:express-as${o.style ? ` style="${o.style}" styledegree="${o.deg || 1.3}"` : ''}${role ? ` role="${role}"` : ''}>${body}</mstts:express-as>`
  return `${HDR(o.en ? 'en-US' : 'zh-CN')}<voice name="${voice}">${body}</voice></speak>`
}
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
const TICK = 1e7, r3 = x => Math.round(x * 1000) / 1000
const synth = x => new Promise((done, fail) => {
  const s = new sdk.SpeechSynthesizer(cfg, null), visemes = [], words = []
  s.visemeReceived = (_, e) => visemes.push([r3(e.audioOffset / TICK), e.visemeId])
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([r3(e.audioOffset / TICK), r3(e.duration / TICK), e.text]) }
  s.speakSsmlAsync(x, res => { s.close(); res.reason === sdk.ResultReason.SynthesizingAudioCompleted ? done({ audio: Buffer.from(res.audioData), dur: r3(res.audioDuration / TICK), visemes, words }) : fail(new Error(res.errorDetails || 'reason ' + res.reason)) }, e => { s.close(); fail(new Error(String(e))) })
})
mkdirSync(OUT, { recursive: true })
const JF = OUT + 'lines.json'
const prev = existsSync(JF) ? JSON.parse(readFileSync(JF, 'utf8')) : {}
const sleep = ms => new Promise(r => setTimeout(r, ms))
const plain = t => t.replace(/\|\d+\|/g, '').replace(/\[\/?en\]/g, ' ').replace(/\s+/g, ' ').trim()
for (const l of L) {
  const [id, who, text] = l, x = ssml(l)
  if (ONLY.length && !ONLY.includes(id)) continue
  if (!FORCE && prev[id]?.ssml === x && existsSync(OUT + id + '.mp3')) continue
  let ok = false
  for (let a = 0; a < 5 && !ok; a++) {
    try {
      const r = await synth(x)
      if (r.dur < 0.2) throw new Error('empty audio')
      writeFileSync(OUT + id + '.mp3', r.audio)
      prev[id] = { file: id + '.mp3', speaker: NAME[who], voice: V[who][0], text: plain(text), ssml: x, dur: r.dur, visemes: r.visemes, words: r.words }
      console.log('ok', id, who, r.dur, 'vis', r.visemes.length); ok = true
    } catch (e) { console.error('retry', id, e.message.slice(0, 200)); await sleep(5000 * 2 ** a) }
  }
  if (!ok) console.error('FAILED', id)
  writeFileSync(JF, JSON.stringify(prev, null, 1))
  await sleep(3200)
}
console.log('done', Object.keys(prev).length, 'lines')
