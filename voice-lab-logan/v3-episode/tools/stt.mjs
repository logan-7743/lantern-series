// Transcribe takes back with Azure speech-to-text (same method as ../tools/lab.mjs). Key from lantern-hsk/.env.local, never printed.
// node stt.mjs <name:lang> ...   -> merges into ../stt.json. Calls are spaced 6 s apart; a take is given up after three failed tries.
import { existsSync, writeFileSync, readFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
import path from 'node:path'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const LAB = path.resolve(import.meta.dirname, '..') + '/', OUT = LAB + 'stt.json', sleep = ms => new Promise(r => setTimeout(r, ms))
const stt = (mp3, lang) => new Promise((done, fail) => {
  const wav = execFileSync('ffmpeg', ['-v', 'error', '-i', mp3, '-ac', '1', '-ar', '16000', '-af', 'apad=pad_dur=0.6,adelay=400', '-f', 'wav', '-'], { maxBuffer: 1 << 26 })
  const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechRecognitionLanguage = lang
  const r = new sdk.SpeechRecognizer(c, sdk.AudioConfig.fromWavFileInput(wav)), out = []; let err = null
  const fin = () => r.stopContinuousRecognitionAsync(() => { r.close(); err ? fail(new Error(err)) : done(out.join(' ')) }, () => err ? fail(new Error(err)) : done(out.join(' ')))
  r.recognized = (_, e) => { if (e.result.text) out.push(e.result.text) }
  r.canceled = (_, e) => { if (e.reason === sdk.CancellationReason.Error) err = String(e.errorDetails).slice(0, 160); fin() }
  r.sessionStopped = fin; r.startContinuousRecognitionAsync()
})
const R = existsSync(OUT) ? JSON.parse(readFileSync(OUT, 'utf8')) : {}
for (const a of process.argv.slice(2)) {
  const [name, lang] = a.split(':'), key = name + ':' + lang
  if (R[key]?.text !== undefined) continue
  let rec = { error: 'not tried' }
  for (let t = 1; t <= 3; t++) {
    try { rec = { text: await stt(LAB + 'takes/' + name + '.mp3', lang), tries: t }; break } catch (e) { rec = { error: e.message.replace(/key=[^&\s]+/g, 'key=…'), tries: t }; await sleep(6000) }
  }
  R[key] = rec; writeFileSync(OUT, JSON.stringify(R, null, 1)); console.log(key, JSON.stringify(rec)); await sleep(6000)
}
