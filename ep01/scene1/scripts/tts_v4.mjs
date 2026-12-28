// Scene 1 v4 pass (Dec 27): re-voices ONLY the four changed lines into scene1/audio/v4/ (+ lines.json there).
// Same voices and settings as ep01/scripts/tts.mjs (which is shared and not edited). node tts_v4.mjs [--force] [ids...]
// Keys from lantern-hsk/.env.local, never printed. Skips a line whose SSML is unchanged and whose mp3 exists.
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene1/audio/v4/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))
const V = { an: ['en-US-BrianMultilingualNeural'], biao: ['zh-CN-YunfengNeural', null, '-3%'], taxi: ['zh-CN-XiaoxiaoNeural', null, '+12%'] }
const NAME = { an: '安守仁', biao: '阿彪', taxi: '无人出租车' }
const L = [
  ['003', 'biao', '美国人，|200|你会哭着找妈妈的。', { style: 'disgruntled', rate: '-4%' }],
  ['005', 'an', "Hi. I'm Logan.|250| Midwesterner.|400| And no, I didn't grow up on a farm.|500| You're probably wondering how a software engineer|150| ended up in a cage|150| in China,|250| about to get his ass kicked.|600| ...Let's back up.", { en: true }],
  ['006', 'an', '|300|Okay,|300| my uncle has a farm.|450| Shut up.', { en: true, rate: '-6%' }],
  // exact sentence-boundary silence so the three extra sentence stops do not each add ~1 s of dead air (voice-lab recipe); voice, pitch, rate as v3
  ['s13b', 'taxi', '不行。|600|现金？|350|你是从哪个年代来的？|500|请扫码。', { rate: '-8%', exact: true }],
]
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const brk = s => esc(s).replace(/\|(\d+)\|/g, '<break time="$1ms"/>')
const HDR = lang => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${lang}">`
const ssml = ([, who, text, o = {}]) => {
  const [voice, role, pitch0] = V[who]
  if (who === 'an') return `${HDR('en-US')}<voice name="${voice}"><lang xml:lang="en-US"><prosody rate="${o.rate || '+0%'}">${brk(text)}</prosody></lang></voice></speak>`
  const pitch = o.pitch || pitch0
  let body = `<prosody rate="${o.rate || '+0%'}"${pitch ? ` pitch="${pitch}"` : ''}>${brk(text)}</prosody>`
  if (o.style) body = `<mstts:express-as style="${o.style}" styledegree="${o.deg || 1.3}">${body}</mstts:express-as>`
  const sil = o.exact ? '<mstts:silence type="Sentenceboundary-exact" value="0ms"/>' : ''
  return `${HDR('zh-CN')}<voice name="${voice}">${sil}${body}</voice></speak>`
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
const plain = t => t.replace(/\|\d+\|/g, '').replace(/\s+/g, ' ').trim()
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
    } catch (e) { console.error('retry', id, e.message.slice(0, 200)); await sleep(20000 * (a + 1)) }
  }
  if (!ok) console.error('FAILED', id)
  writeFileSync(JF, JSON.stringify(prev, null, 1))
  await sleep(6000)
}
console.log('done', Object.keys(prev).length, 'lines')
