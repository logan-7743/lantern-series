// Episode 9 dialogue: one mp3 per line + lines.json (text, speaker, voice, ssml, dur, visemes, words). Cast and settings: ep09/ref/cast.json.
// node tts.mjs [--force] [ids...]   Reads ./lines.src.json (or TTS_SRC), writes ../audio/ (or TTS_OUT). Keys are read from ../lantern-hsk/.env.local beside the project (or LANTERN_ENV), never printed.
// lines.src.json = [[id, who, text, {rate, pitch, style, deg, role, vol, en, nosil}], ...]; whatever is left out comes from the V table below.
// Markup:  |300| = <break 300ms>,  [en]...[/en] = English span,  {汉字:pin1 yin1} = forced sapi pinyin.
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'
import { dirname, resolve } from 'node:path'
const HERE = dirname(fileURLToPath(import.meta.url)), ROOT = process.env.LANTERN_ROOT || resolve(HERE, '../../..')
const ENVF = process.env.LANTERN_ENV || resolve(ROOT, '../lantern-hsk/.env.local'), HSK = dirname(ENVF) + '/'
const OUT = process.env.TTS_OUT || resolve(HERE, '../audio') + '/'   // TTS_OUT needs a slash at the end
process.loadEnvFile(ENVF)
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))
// who: [voice, role, pitch, rate, style, styledegree]
const V = {
  an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], bai: ['zh-CN-YunyangNeural', null, '-16%', '-12%'], luye: ['zh-CN-YunxiaoMultilingualNeural', null, null, '+6%'],
  shou: ['zh-CN-YunhaoNeural', null, '+6%', '+2%'], lei: ['zh-CN-YunjianNeural', null, '-6%'], rex: ['en-US-Davis:DragonHDLatestNeural', null, null, '-10%'],
  mgr: ['zh-CN-YunxiNeural', null, '+2%', '+6%', 'cheerful', 1.2], dama: ['zh-CN-liaoning-XiaobeiNeural', null, '-14%', '+4%'], rider: ['zh-CN-YunxiaNeural', null, '-16%', '+8%'],
  tielan: ['zh-CN-XiaohanNeural', null, '-10%', '-4%', 'calm', 1.2], mom: ['en-US-NancyNeural', null, '-3%', '-4%', 'friendly', 1.2],
  tiema: ['zh-CN-XiaoxuanNeural', 'OlderAdultFemale', '-12%', '+4%', 'cheerful', 0.8],
  siEN: ['zh-CN-XiaoyuMultilingualNeural', null, '+0%', '+0%'],
  // tested for her English in 6.8 and 6.9 (see review.md)
  siXC: ['zh-CN-XiaochenMultilingualNeural'], siHD: ['zh-CN-Xiaochen:DragonHDLatestNeural'], siXX: ['zh-CN-XiaoxiaoMultilingualNeural'],
}
const NAME = { tielan: '铁兰', mom: '妈妈', siEN: '丝雨', siXC: '丝雨', siHD: '丝雨', siXX: '丝雨', tiema: '铁妈', an: '安守仁', si: '丝雨', bai: '白师父', luye: '陆野', shou: '瘦哥', lei: '雷总', rex: 'Rex', mgr: '品牌经理', dama: '大妈', rider: '外卖小哥' }
const L = JSON.parse(readFileSync(new URL(process.env.TTS_SRC || './lines.src.json', import.meta.url), 'utf8'))
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const ph = s => s.replace(/\{([^:}]+):([^}]+)\}/g, '<phoneme alphabet="sapi" ph="$2">$1</phoneme>')
const brk = s => ph(esc(s)).replace(/\|(\d+)\|/g, '<break time="$1ms"/>')
const HDR = lang => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${lang}">`
const SIL = '<mstts:silence type="Sentenceboundary-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="80ms"/>'
const ssml = ([, who, text, o = {}]) => {
  const [voice, role0, pitch0, rate0, style0, deg0] = V[who], role = o.role || role0, style = o.style || style0
  if (who === 'an') {
    if (o.en) return `${HDR('en-US')}<voice name="${voice}"><lang xml:lang="en-US"><prosody rate="${o.rate || '+0%'}">${brk(text)}</prosody></lang></voice></speak>`
    // ep03: an English filler gets its OWN <voice> element (a forced-pinyin phoneme tag fails with "Unknown phoneme" if English shares the element)
    const zr = o.rate || '-7%', parts = text.split(/(\[en\].*?\[\/en\]|\|\d+\|)/).filter(Boolean)
    const groups = []; let cur = null
    for (const p of parts) {
      const isEn = p.startsWith('[en]')
      if (isEn) { groups.push(`<voice name="${voice}"><lang xml:lang="en-US">${esc(p.slice(4, -5))}</lang></voice>`); cur = null; continue }
      if (cur === null) { groups.push(''); cur = groups.length - 1 }
      groups[cur] += /^\|\d+\|$/.test(p) ? `<break time="${p.slice(1, -1)}ms"/>` : `<lang xml:lang="zh-CN"><prosody rate="${zr}">${ph(esc(p))}</prosody></lang>`
    }
    return `${HDR('en-US')}${groups.map(g => g.startsWith('<voice') ? g : `<voice name="${voice}">${g}</voice>`).join('')}</speak>`
  }
  const pitch = o.pitch || pitch0
  const enspan = t => brk(t).replace(/\[en\](.*?)\[\/en\]/g, '<lang xml:lang="en-US">$1</lang>')
  let body = `<prosody rate="${o.rate || rate0 || '+0%'}"${pitch ? ` pitch="${pitch}"` : ''}${o.vol ? ` volume="${o.vol}"` : ''}>${enspan(text)}</prosody>`
  if (o.en && style) return `${HDR('en-US')}<voice name="${voice}"><mstts:express-as style="${style}" styledegree="${o.deg || deg0 || 1.3}">${body}</mstts:express-as></voice></speak>`
  if (o.en) return `${HDR('en-US')}<voice name="${voice}"><lang xml:lang="en-US">${body}</lang></voice></speak>`
  if (style || role) body = `<mstts:express-as${style ? ` style="${style}" styledegree="${o.deg || deg0 || 1.3}"` : ''}${role ? ` role="${role}"` : ''}>${body}</mstts:express-as>`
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
const plain = t => t.replace(/\|\d+\|/g, '').replace(/\[\/?en\]/g, ' ').replace(/\{([^:}]+):[^}]+\}/g, '$1').replace(/\s+/g, ' ').trim()
for (const l of L) {
  const [id, who, text] = l
  if (ONLY.length && !ONLY.includes(id)) continue
  const x = ssml(l)
  if (!FORCE && prev[id]?.ssml === x && existsSync(OUT + id + '.mp3')) continue
  let ok = false
  for (let a = 0; a < 9 && !ok; a++) {
    try {
      const r = await synth(x)
      if (r.dur < 0.2) throw new Error('empty audio')
      writeFileSync(OUT + id + '.mp3', r.audio)
      prev[id] = { file: id + '.mp3', speaker: NAME[who], voice: V[who][0], text: plain(text), ssml: x, dur: r.dur, visemes: r.visemes, words: r.words }
      console.log('ok', id, who, r.dur, 'vis', r.visemes.length, 'words', r.words.length); ok = true
    } catch (e) { console.error('retry', id, e.message.slice(0, 200)); await sleep(Math.min(60000, 5000 * 2 ** a)) }
  }
  if (!ok) console.error('FAILED', id)
  writeFileSync(JF, JSON.stringify(prev, null, 1))
  await sleep(3500)
}
console.log('done', Object.keys(prev).length, 'lines')
