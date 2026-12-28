// Ep01 SCENE 3 dialogue TTS (copy of ep01/scripts/tts.mjs; beats 29-47, Logan fillers 37/43 = English 'Ummm...'): one mp3 per beat + lines.json (text, speaker, voice, ssml, dur, visemes, words). Adapted from ep-alpaca/scripts/tts.mjs.
// node tts.mjs [--force] [ids...]   Keys from lantern-hsk/.env.local, never printed.
// Markup in the spoken text:  |300| = <break 300ms>,  [en]...[/en] = English span (Logan's default language is zh; his EN lines are all-English).
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene3/audio/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))

// speaker -> [voice, role, default pitch]
const V = {
  an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], siEN: ['zh-CN-XiaochenMultilingualNeural'],
  lei: ['zh-CN-YunjianNeural', null, '-6%'], zhou: ['zh-CN-YunxiNeural', null, '+2%'], biao: ['zh-CN-YunfengNeural', null, '-3%'],
  pang: ['zh-CN-Yunfan:DragonHDLatestNeural'], rex: ['en-US-Davis:DragonHDLatestNeural'], shou: ['zh-CN-YunhaoNeural', null, '+6%'],
  taxi: ['zh-CN-XiaoxiaoNeural', null, '+12%'], boss: ['zh-CN-liaoning-YunbiaoNeural', null, '-2%'], ayi: ['zh-CN-XiaomoNeural', 'OlderAdultFemale', '-4%'],
}
const NAME = { an: '安守仁', si: '丝雨', siEN: '丝雨', lei: '雷总', zhou: '周子豪', biao: '阿彪', pang: '胖哥', shou: '瘦哥', rex: '神秘老板', taxi: '无人出租车', ayi: '药店阿姨', boss: '面馆老板' }
// id, speaker, spoken text (markup), opts {en: true for all-English line, style, deg, rate, pitch, vol}
const L = [   // v2 story (Dec 25): beats 28-45a; Zhou cut; spies work for the shadow boss (Rex); 胖哥 recast (old Yunye was too robotic)
  ['029', 'shou', '目标说：|200|“它能看见未来。”', { rate: '+2%' }],
  ['030', 'pang', '记下来：|200|美国人能看见未来。|400|很危险。', { rate: '-6%' }],
  ['031', 'rex', "I don't give a damn about the American.|350|I want the MODEL.|400|Get me its weights.", { en: true, rate: '-12%' }],   // v4 (Dec 27)
  ['031c', 'rex', "I am surrounded by goddamn idiots.", { en: true, rate: '-12%' }],   // v4 new row: speakerphone, after the sigh
  ['031a', 'pang', '|150|weights？|250|权重？|300|还是|350|体重？', { rate: '-6%' }],
  ['031b', 'shou', '体重吧。|300|我看|400|八十公斤左右。'],
  ['032a', 'si', '雷总很难约。|300|我找了他三个月，|250|今天只有五分钟。'],
  ['032b', 'si', '慢慢说。|250|别说错话。', { rate: '-4%' }],
  ['032c', 'an', '听懂了！', { rate: '+0%' }],
  ['033', 'lei', '坐。|400|你们有五分钟。', { style: 'serious', rate: '-6%' }],
  ['033a', 'an', '好，|200|我们开始吧。'],
  ['037', 'an', '[en]Ummm...[/en]|300|雷总您好，|200|我们是灯笼AI。|400|我们|500|需要头子！'],
  ['039', 'lei', '|300|你需要什么？', { style: 'serious', rate: '-12%' }],
  ['040', 'an', '头子！|150|很多很多头子！|400|您可以|200|当我们的头子吗？'],
  ['041', 'si', '他想说“投资”，|200|投资。|350|不是“头子”。'],
  ['041a', 'an', '对对对！|150|投资！|400|我们的技术|450|是一块蛋糕！', { rate: '-3%' }],
  ['041b', 'lei', '|200|蛋糕？', { style: 'serious', rate: '-14%' }],
  ['041c', 'si', '他的意思是，|150|这个技术对我们来说，|200|小菜一碟。', { rate: '+4%' }],
  ['042', 'lei', '我没时间听蛋糕。|350|给我看。', { style: 'serious', rate: '-6%' }],
  ['043', 'an', '好！|250|灯，|200|看看您的助理。'],
  ['044a', 'lei', '|200|这是什么意思？', { style: 'serious', rate: '-10%' }],
  ['044b', 'an', '等一下……', { rate: '-12%' }],
  // v4 new row 45c: three takes of the same word on Lei's voice; the chosen one is copied to 045c by pick045c.py
  ['045c_s', 'lei', '{卧槽:wo 4 cao 4}。', { style: 'serious', rate: '-10%' }],
  ['045c_n', 'lei', '{卧槽:wo 4 cao 4}。', { rate: '-10%' }],
  ['045c_c', 'lei', '{卧槽:wo 4 cao 4}！', { style: 'cheerful', deg: 1.2, rate: '-8%' }],
  ['045a', 'si', '家人们|350|他好像有兴趣了。', { rate: '-8%', vol: '-40%' }],
]
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const ph = s => s.replace(/\{([^:}]+):([^}]+)\}/g, '<phoneme alphabet="sapi" ph="$2">$1</phoneme>')   // v4: {字:pin 1 yin 1} forced reading
const brk = s => ph(esc(s)).replace(/\|(\d+)\|/g, '<break time="$1ms"/>')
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
const plain = t => t.replace(/\{([^:}]+):[^}]+\}/g, '$1').replace(/\|\d+\|/g, '').replace(/\[\/?en\]/g, ' ').replace(/\s+/g, ' ').trim()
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
    } catch (e) { console.error('retry', id, e.message.slice(0, 200)); await sleep(/429|Too Many/i.test(e.message) ? 30000 : 5000 * 2 ** a) }
  }
  if (!ok) console.error('FAILED', id)
  writeFileSync(JF, JSON.stringify(prev, null, 1))
  await sleep(3200)
}
console.log('done', Object.keys(prev).length, 'lines')
