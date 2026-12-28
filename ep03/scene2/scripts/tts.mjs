// Ep02 SCENE 3 dialogue TTS (adapted from ep01/scene6/scripts/tts6.mjs; same cast): one mp3 per line + lines.json (text, speaker, voice, ssml, dur, visemes, words).
// node tts.mjs [--force] [ids...]   Keys from lantern-hsk/.env.local, never printed.
// Markup:  |300| = <break 300ms>,  [en]...[/en] = English span,  {汉字:pin1 yin1} = forced sapi pinyin.
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/scene2/audio/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))
const V = { an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], shou: ['zh-CN-YunhaoNeural', null, '+6%'], gun: ['zh-CN-YunjieNeural'], dashan: ['zh-CN-YunyeNeural', null, '-10%'], pang: ['zh-CN-Yunfan:DragonHDLatestNeural'] }   // ep03/ref/cast.json
const NAME = { an: '安守仁', si: '丝雨', shou: '瘦哥', gun: '阿棍', dashan: '大山', pang: '胖哥' }
const DEF = { shou: { rate: '+2%' }, gun: { rate: '+8%' }, dashan: { rate: '-24%', style: 'calm', deg: 1.2 } }
const L = JSON.parse(readFileSync(new URL('./lines.src.json', import.meta.url), 'utf8'))
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const ph = s => s.replace(/\{([^:}]+):([^}]+)\}/g, '<phoneme alphabet="sapi" ph="$2">$1</phoneme>')
const brk = s => ph(esc(s)).replace(/\|(\d+)\|/g, '<break time="$1ms"/>')
const HDR = lang => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${lang}">`
const SIL = '<mstts:silence type="Sentenceboundary-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="80ms"/>'
const ssml = ([, who, text, o0 = {}]) => {
  const o = { ...(DEF[who] || {}), ...o0 }
  const [voice, role, pitch0] = V[who]
  if (who === 'an') {
    if (o.en) {   // English line; [zh]..[/zh] = a Chinese word inside it
      const parts = text.split(/(\[zh\].*?\[\/zh\]|\|\d+\|)/).filter(Boolean)
      const body = parts.map(p => /^\|\d+\|$/.test(p) ? `<break time="${p.slice(1, -1)}ms"/>` : p.startsWith('[zh]') ? `<lang xml:lang="zh-CN"><prosody rate="-7%">${ph(esc(p.slice(4, -5)))}</prosody></lang>` : `<lang xml:lang="en-US"><prosody rate="${o.rate || '+0%'}">${esc(p)}</prosody></lang>`).join('')
      return `${HDR('en-US')}<voice name="${voice}">${body}</voice></speak>`
    }
    const zr = o.rate || '-7%', parts = text.split(/(\[en\].*?\[\/en\]|\|\d+\|)/).filter(Boolean)
    const body = parts.map(p => {
      if (/^\|\d+\|$/.test(p)) return `<break time="${p.slice(1, -1)}ms"/>`
      if (p.startsWith('[en]')) return `<lang xml:lang="en-US">${esc(p.slice(4, -5))}</lang>`
      return `<lang xml:lang="zh-CN"><prosody rate="${zr}">${ph(esc(p))}</prosody></lang>`
    }).join('')
    return `${HDR('en-US')}<voice name="${voice}">${body}</voice></speak>`
  }
  const pitch = o.pitch || pitch0
  const enspan = t => brk(t).replace(/\[en\](.*?)\[\/en\]/g, '<lang xml:lang="en-US">$1</lang>')
  let body = `<prosody rate="${o.rate || '+0%'}"${pitch ? ` pitch="${pitch}"` : ''}${o.vol ? ` volume="${o.vol}"` : ''}>${enspan(text)}</prosody>`
  if (o.en) return `${HDR('en-US')}<voice name="${voice}"><lang xml:lang="en-US">${body}</lang></voice></speak>`
  if (o.style) body = `<mstts:express-as style="${o.style}" styledegree="${o.deg || 1.3}">${body}</mstts:express-as>`
  return `${HDR('zh-CN')}<voice name="${voice}">${o.nosil ? '' : SIL}${body}</voice></speak>`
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
const plain = t => t.replace(/\|\d+\|/g, '').replace(/\[\/?(en|zh)\]/g, ' ').replace(/\{([^:}]+):[^}]+\}/g, '$1').replace(/\s+/g, ' ').trim()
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
      console.log('ok', id, who, r.dur, 'vis', r.visemes.length, 'words', r.words.length); ok = true
    } catch (e) { console.error('retry', id, e.message.slice(0, 200)); await sleep(5000 * 2 ** a) }
  }
  if (!ok) console.error('FAILED', id)
  writeFileSync(JF, JSON.stringify(prev, null, 1))
  await sleep(3200)
}
console.log('done', Object.keys(prev).length, 'lines')
