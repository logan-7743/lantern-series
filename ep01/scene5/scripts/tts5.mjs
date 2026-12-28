// Ep01 SCENE 5 (fight) dialogue TTS (copy of scene3/scripts/tts3.mjs; beats 48-58c, same voices): one mp3 per beat + lines.json (text, speaker, voice, ssml, dur, visemes, words). Adapted from ep-alpaca/scripts/tts.mjs.
// node tts.mjs [--force] [ids...]   Keys from lantern-hsk/.env.local, never printed.
// Markup in the spoken text:  |300| = <break 300ms>,  [en]...[/en] = English span (Logan's default language is zh; his EN lines are all-English).
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene5/audio/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))

// speaker -> [voice, role, default pitch].  siEN (075 only): Xiaoyu Multilingual replaced Xiaochen Multilingual (user: the English shout sounded
// really bad); closest median pitch to Xiaochen (281 vs 255 Hz), widest range, Azure STT exact.
const V = {
  an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], siEN: ['zh-CN-XiaoyuMultilingualNeural'],
  lei: ['zh-CN-YunjianNeural', null, '-6%'], zhou: ['zh-CN-YunxiNeural', null, '+2%'], biao: ['zh-CN-YunfengNeural', null, '-3%'],
  pang: ['zh-CN-Yunfan:DragonHDLatestNeural'], rex: ['en-US-Davis:DragonHDLatestNeural'], shou: ['zh-CN-YunhaoNeural', null, '+6%'],
  taxi: ['zh-CN-XiaoxiaoNeural', null, '+12%'], boss: ['zh-CN-liaoning-YunbiaoNeural', null, '-2%'], ayi: ['zh-CN-XiaomoNeural', 'OlderAdultFemale', '-4%'],
  coach1: ['zh-CN-YunyeNeural', null, '-8%'], coach2: ['zh-CN-YunxiNeural', null, '-4%'],
}
const NAME = { an: '安守仁', si: '丝雨', siEN: '丝雨', lei: '雷总', zhou: '周子豪', biao: '阿彪', pang: '胖哥', shou: '瘦哥', rex: '神秘老板', taxi: '无人出租车', ayi: '药店阿姨', boss: '面馆老板', coach1: '教练', coach2: '教练' }
// id, speaker, spoken text (markup), opts {en: true for all-English line, style, deg, rate, pitch, vol}
const L = [   // scene 5: beats 59-89 (THE FIGHT)
  ['060', 'lei', '开始！', { style: 'angry', deg: 1.4, rate: '+6%' }],
  ['063', 'an', "Calf kicks.|250| Goddamn calf kicks.|400| I hate the modern game.", { en: true, rate: '-6%' }],
  ['064', 'si', '灯，|150|看阿彪！|350|安守仁！|150|他要出右拳！', { rate: '+10%', vol: '+10%' }],
  ['065', 'an', '好！', { rate: '+0%' }],
  ['067', 'lei', '好！|200|肩滚！|250|这个老外懂行！', { style: 'cheerful', deg: 1.8, rate: '+6%' }],
  ['070', 'si', '费城在哪儿？', { rate: '+4%' }],
  ['071', 'an', '不重要', { rate: '+8%' }],
  ['072', 'si', '灯说：|200|抱腿！|150|抱腿！', { rate: '+10%', vol: '+15%' }],
  ['073', 'an', '抱|500|退？', { rate: '-10%' }],
  ['074', 'lei', '他们在跳舞吗？', { style: 'serious', rate: '-8%' }],
  ['075', 'siEN', 'Double leg!|150| You dumbass!', { en: true, rate: '+10%', pitch: '+6%', vol: '+30%' }],
  ['076', 'an', 'You speak ENGLISH?!', { en: true, rate: '+4%' }],
  ['077', 'si', '我是做营销的。|300|我什么都会一点。', { rate: '-2%' }],
  ['079', 'an', "This one's called|300| the IOWA HARVEST!", { en: true, rate: '+2%' }],
  ['080', 'lei', '阿彪！|150|他妈的起来！|200|膝盖！', { style: 'angry', deg: 1.6, rate: '+8%' }],
  ['082', 'lei', '飞身三角！|300|连AI都猜不到他！', { style: 'cheerful', deg: 2, rate: '+6%' }],
  ['084', 'biao', '我认输！|150|我认输！', { rate: '+12%', pitch: '+6%' }],
  ['085', 'an', '认识？|250|你认识我？|400|你好，|200|我叫安守仁！', { rate: '-2%' }],
  ['086', 'biao', '不是认识！|150|是认输！|200|认——|150|输——！', { rate: '+8%', pitch: '+8%' }],
  ['087', 'si', '放开他！|150|他认输了！', { rate: '+10%', vol: '+15%' }],
  ['089', 'an', "Oh! Sorry!|250| Back home we just TAP!", { en: true, rate: '+2%' }],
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
