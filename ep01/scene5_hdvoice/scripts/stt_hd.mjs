// hdvoice test (copied from the v4voice test): Azure speech-to-text with word timings.  node stt_hd.mjs <audio dir> <id:lang> ...  -> merges into <audio dir>/hd_stt.json
// Key from lantern-hsk/.env.local, never printed.  Calls are spaced 6 s apart (free tier).
import { existsSync, writeFileSync, readFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const AU = process.argv[2].replace(/\/?$/, '/'), OUT = AU + 'hd_stt.json', sleep = ms => new Promise(r => setTimeout(r, ms)), PAD = 0.4
const stt = (f, lang) => new Promise((done, fail) => {
  const wav = execFileSync('ffmpeg', ['-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-af', `adelay=${PAD * 1000},apad=pad_dur=0.6`, '-f', 'wav', '-'], { maxBuffer: 1 << 26 })
  const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechRecognitionLanguage = lang
  c.requestWordLevelTimestamps(); c.outputFormat = sdk.OutputFormat.Detailed
  const r = new sdk.SpeechRecognizer(c, sdk.AudioConfig.fromWavFileInput(wav)), out = [], words = []; let err = null
  const fin = () => r.stopContinuousRecognitionAsync(() => { r.close(); err ? fail(new Error(err)) : done({ text: out.join(' '), words }) }, () => err ? fail(new Error(err)) : done({ text: out.join(' '), words }))
  r.recognized = (_, e) => {
    if (!e.result.text) return
    out.push(e.result.text)
    try { for (const w of JSON.parse(e.result.json).NBest[0].Words || []) words.push([Math.round((w.Offset / 1e7 - PAD) * 100) / 100, Math.round(w.Duration / 1e5) / 100, w.Word]) } catch {}
  }
  r.canceled = (_, e) => { if (e.reason === sdk.CancellationReason.Error) err = String(e.errorDetails).slice(0, 160); fin() }
  r.sessionStopped = fin; r.startContinuousRecognitionAsync()
})
const R = existsSync(OUT) ? JSON.parse(readFileSync(OUT, 'utf8')) : {}
for (const a of process.argv.slice(3)) {
  const [name, lang, tag] = a.split(':'), key = name + ':' + lang + (tag ? ':' + tag : ''), f = name.includes('/') ? name : AU + name + '.wav'
  let rec = { error: 'not tried' }
  for (let t = 1; t <= 3; t++) {
    try { rec = { ...(await stt(f, lang)), tries: t }; break } catch (e) { rec = { error: e.message.replace(/key=[^&\s]+/g, 'key=…'), tries: t }; await sleep(8000) }
  }
  R[key] = rec; writeFileSync(OUT, JSON.stringify(R, null, 1)); console.log(key, JSON.stringify(rec)); await sleep(6000)
}
process.exit(0)
