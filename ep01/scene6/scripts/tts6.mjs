// Ep01 SCENE 3 dialogue TTS (copy of ep01/scripts/tts.mjs; beats 29-47, Logan fillers 37/43 = English 'Ummm...'): one mp3 per beat + lines.json (text, speaker, voice, ssml, dur, visemes, words). Adapted from ep-alpaca/scripts/tts.mjs.
// node tts.mjs [--force] [ids...]   Keys from lantern-hsk/.env.local, never printed.
// Markup in the spoken text:  |300| = <break 300ms>,  [en]...[/en] = English span (Logan's default language is zh; his EN lines are all-English).
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene6/audio/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))

// speaker -> [voice, role, default pitch]
const V = {
  an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], siEN: ['zh-CN-XiaochenMultilingualNeural'],
  lei: ['zh-CN-YunjianNeural', null, '-6%'], zhou: ['zh-CN-YunxiNeural', null, '+2%'], biao: ['zh-CN-YunfengNeural', null, '-3%'],
  pang: ['zh-CN-Yunfan:DragonHDLatestNeural'], rex: ['en-US-Davis:DragonHDLatestNeural'], shou: ['zh-CN-YunhaoNeural', null, '+6%'], shouML: ['zh-CN-YunyiMultilingualNeural', null, '+4%'],
  taxi: ['zh-CN-XiaoxiaoNeural', null, '+12%'], boss: ['zh-CN-liaoning-YunbiaoNeural', null, '-2%'], ayi: ['zh-CN-XiaomoNeural', 'OlderAdultFemale', '-4%'],
}
const NAME = { an: '安守仁', si: '丝雨', siEN: '丝雨', lei: '雷总', zhou: '周子豪', biao: '阿彪', pang: '胖哥', shou: '瘦哥', shouML: '瘦哥', rex: '神秘老板', taxi: '无人出租车', ayi: '药店阿姨', boss: '面馆老板' }
// id, speaker, spoken text (markup), opts {en: true for all-English line, style, deg, rate, pitch, vol}
const L = [   // scene 6 (Dec 25): beats 90-99b
  ['090', 'lei', '这个美国人，有种！', { rate: '+4%', pitch: '-2%' }],   // v4 (the laugh itself is synthesised in audio.py, unchanged)
  ['091', 'lei', '合同，|250|我签。|400|先在十家店|150|试试你的AI。', { style: 'serious', deg: 1.0, rate: '-4%' }],
  ['091a', 'an', '雷总，|150|谢谢！|450|我|350|我爱你！'],
  ['091c', 'si', '他的意思是“非常感谢您”。|350|美国人比较|400|热情。'],
  ['093', 'an', '丝雨|350|我们拿到客户了？', { rate: '-10%' }],
  ['094', 'si', '拿到了。|300|十家店。|350|还有你的视频。'],
  ['095', 'si', '营销部门，|300|很满意。', { rate: '-6%' }],
  ['100', 'an', '你好！|200|我要病！|300|很多很多病！'],
  ['101', 'ayi', '|200|你要冰吧？|300|冰，|200|一声。', { rate: '-6%' }],
  ['102', 'an', '听懂了！'],
  ['097', 'pang', '弱点一：|250|小腿。|400|弱点二：|300|中文。|400|弱点三：|300|脑子。', { rate: '-6%' }],   // v4
  ['098', 'shouML', '老板要的[en]weights[/en]呢？', { rate: '+2%' }],
  ['099', 'pang', '记好了：|250|七十八公斤。|400|今天打完|150|瘦了两公斤。', { rate: '-4%' }],
  ['099b', 'rex', "An AI that predicts fights...|500|Get me his address.|500|And send him a hat.|550|People will take anything if it's free.", { en: true, rate: '-12%' }],   // v4: plants the cap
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
  const enspan = t => brk(t).replace(/\[en\](.*?)\[\/en\]/g, '<lang xml:lang="en-US">$1</lang>')
  let body = `<prosody rate="${o.rate || '+0%'}"${pitch ? ` pitch="${pitch}"` : ''}${o.vol ? ` volume="${o.vol}"` : ''}>${enspan(text)}</prosody>`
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
