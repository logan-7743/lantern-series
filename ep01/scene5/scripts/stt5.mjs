// STT check of the tightened scene-4 lines (Azure speech-to-text). node stt4.mjs   Keys from lantern-hsk/.env.local, never printed.
import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const AU = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene5/audio/'
const J = JSON.parse(readFileSync(AU + 'lines2.json', 'utf8'))
const EN = new Set(['063', '075', '076', '079', '089'])
const ONLY = process.argv.slice(2)   // v4: optional ids
for (const id of Object.keys(J)) {
  if (ONLY.length && !ONLY.includes(id)) continue
  await new Promise(r => setTimeout(r, 3500))
  const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
  cfg.speechRecognitionLanguage = EN.has(id) ? 'en-US' : 'zh-CN'
  const ac = sdk.AudioConfig.fromWavFileInput(readFileSync(AU + id + '.wav'))
  const r = new sdk.SpeechRecognizer(cfg, ac); let out = []
  await new Promise(done => {
    r.recognized = (_, e) => { if (e.result.text) out.push(e.result.text) }
    r.sessionStopped = () => { r.stopContinuousRecognitionAsync(() => done()) }
    r.canceled = () => { r.stopContinuousRecognitionAsync(() => done()) }
    r.startContinuousRecognitionAsync()
  })
  console.log(id, '|', J[id].text, '|STT|', out.join(' '))
}
process.exit(0)
