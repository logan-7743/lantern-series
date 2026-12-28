// Ep04 new-voice audition (copied from ep03/ref/scripts/voice_test.mjs). node voice_test.mjs list | node voice_test.mjs '<json candidates>'
// candidate = [id, voice, rate, pitch, style|null, text, lang?, role?].  Writes mp3 + json (ssml, words, visemes) + 16 kHz wav into ref/voice_test/.
// Keys from lantern-hsk/.env.local, never printed.  Calls spaced 3.5 s (shared free tier, 20 requests a minute).
import { writeFileSync, mkdirSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep04/ref/voice_test/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const HDR = l => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${l}">`
const SIL = '<mstts:silence type="Sentenceboundary-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="80ms"/>'
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
const TICK = 1e7, r3 = x => Math.round(x * 1000) / 1000, sleep = ms => new Promise(r => setTimeout(r, ms))
if (process.argv[2] === 'list') {
  for (const [loc, g] of [['zh-CN', 'Female'], ['zh-CN', 'Male'], ['en-US', 'Female']]) {
    const s = new sdk.SpeechSynthesizer(cfg, null), r = await s.getVoicesAsync(loc); s.close()
    const m = r.voices.filter(v => v.gender === sdk.SynthesisVoiceGender[g] && v.locale === loc)
    console.log(loc, g + ':', m.map(v => v.shortName.replace(loc + '-', '') + (v.styleList?.length ? '[' + v.styleList.join('/') + ']' : '')).join('  '))
    await sleep(3500)
  }
  process.exit(0)
}
const C = JSON.parse(process.argv[2])
mkdirSync(OUT, { recursive: true })
const synth = x => new Promise((done, fail) => {
  const s = new sdk.SpeechSynthesizer(cfg, null), visemes = [], words = []
  s.visemeReceived = (_, e) => visemes.push([r3(e.audioOffset / TICK), e.visemeId])
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([r3(e.audioOffset / TICK), r3(e.duration / TICK), e.text]) }
  s.speakSsmlAsync(x, res => { s.close(); res.reason === sdk.ResultReason.SynthesizingAudioCompleted ? done({ audio: Buffer.from(res.audioData), dur: r3(res.audioDuration / TICK), visemes, words }) : fail(new Error(res.errorDetails || 'reason ' + res.reason)) }, e => { s.close(); fail(new Error(String(e))) })
})
for (const [id, voice, rate, pitch, style, text, lang = 'zh-CN', role = null] of C) {
  let body = `<prosody rate="${rate}" pitch="${pitch}">${text}</prosody>`
  if (style || role) body = `<mstts:express-as${style ? ` style="${style}" styledegree="1.2"` : ''}${role ? ` role="${role}"` : ''}>${body}</mstts:express-as>`
  const x = `${HDR(lang)}<voice name="${voice}">${lang === 'zh-CN' ? SIL : ''}${body}</voice></speak>`
  try {
    const r = await synth(x)
    writeFileSync(OUT + id + '.mp3', r.audio)
    writeFileSync(OUT + id + '.json', JSON.stringify({ voice, text, ssml: x, dur: r.dur, words: r.words, visemes: r.visemes }, null, 1))
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', OUT + id + '.mp3', '-ar', '16000', '-ac', '1', OUT + id + '.wav'])
    console.log('ok', id, voice, 'dur', r.dur, 'words', r.words.length, 'visemes', r.visemes.length)
  } catch (e) { console.log('FAIL', id, voice, e.message.slice(0, 160)) }
  await sleep(3500)
}
process.exit(0)
