// hdvoice test: Azure Dragon HD takes.  node hd_tts.mjs <out dir> <jobs.json>
// jobs.json: [{name, voice, params?, segs: [{text, style?, lang?}]}]   style -> <mstts:express-as> (Omni); for DragonHD write the style as a [marker] in the text  -> <out dir>/<name>.wav (48 kHz mono) and merges {name: {voice, ssml, dur, words, chars}} into <out dir>/takes.json
// Never re-requests a take name that already exists.  Key from lantern-hsk/.env.local, never printed.  Shared resource (20 requests/min): calls are spaced, 429 backs off.
// HD Omni voices take <mstts:express-as style> and <lang>, but not <prosody>, <break> or visemes (Microsoft Learn, "What are neural text to speech HD voices", Dec 2026).
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const OUT = process.argv[2].replace(/\/?$/, '/'), JOBS = JSON.parse(readFileSync(process.argv[3], 'utf8'))
mkdirSync(OUT, { recursive: true })
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
const ssml = j => {
  const body = j.segs.map(s => {
    let b = esc(s.text).replace(/\|(\d+)\|/g, '<break time="$1ms"/>')      // |400| = a pause (DragonHD only; Omni ignores <break>)
    if (s.lang) b = `<lang xml:lang="${s.lang}">${b}</lang>`
    if (s.style) b = `<mstts:express-as style="${s.style}">${b}</mstts:express-as>`
    return b
  }).join(' ')
  return `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US"><voice name="${j.voice}"${j.params ? ` parameters="${j.params}"` : ''}>${body}</voice></speak>`
}
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Riff48Khz16BitMonoPcm
const TICK = 1e7, r3 = x => Math.round(x * 1000) / 1000, sleep = ms => new Promise(r => setTimeout(r, ms))
const synth = x => new Promise((done, fail) => {
  const s = new sdk.SpeechSynthesizer(cfg, null), words = []
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([r3(e.audioOffset / TICK), r3(e.duration / TICK), e.text]) }
  s.speakSsmlAsync(x, res => { s.close(); res.reason === sdk.ResultReason.SynthesizingAudioCompleted ? done({ audio: Buffer.from(res.audioData), dur: r3(res.audioDuration / TICK), words }) : fail(new Error(res.errorDetails || 'reason ' + res.reason)) }, e => { s.close(); fail(new Error(String(e))) })
})
const TF = OUT + 'takes.json', T = existsSync(TF) ? JSON.parse(readFileSync(TF, 'utf8')) : {}
let chars = 0, calls = 0
for (const j of JOBS) {
  if (T[j.name] && existsSync(OUT + j.name + '.wav')) { console.log('have', j.name); continue }
  const x = ssml(j); let ok = false
  for (let a = 0; a < 5 && !ok; a++) {
    try {
      calls++
      const r = await synth(x)
      if (r.dur < 0.15) throw new Error('empty audio')
      writeFileSync(OUT + j.name + '.wav', r.audio)
      const n = j.segs.reduce((s, q) => s + [...q.text].length, 0); chars += n
      T[j.name] = { voice: j.voice, params: j.params || null, segs: j.segs, ssml: x, dur: r.dur, words: r.words, chars: n, at: new Date().toISOString() }
      console.log('ok', j.name, r.dur, 'words', r.words.length); ok = true
    } catch (e) {
      const m = e.message.replace(/key=[^&\s]+/gi, 'key=…').slice(0, 220), busy = /429|too many|throttl/i.test(m)
      console.error('retry', j.name, m); await sleep((busy ? 20000 : 5000) * 2 ** a)
    }
  }
  if (!ok) console.error('FAILED', j.name)
  writeFileSync(TF, JSON.stringify(T, null, 1)); await sleep(3500)
}
console.log('calls', calls, 'chars billed this run', chars)
process.exit(0)
