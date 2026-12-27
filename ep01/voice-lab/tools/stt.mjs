// node stt.mjs <lang> file...  -> "file<TAB>transcript" per line (Azure STT; key from lantern-hsk/.env.local, never printed)
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const [lang, ...files] = process.argv.slice(2)
for (const f of files) {
  const wav = execFileSync('ffmpeg', ['-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'wav', '-'], { maxBuffer: 1 << 26 })
  const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechRecognitionLanguage = lang
  const r = new sdk.SpeechRecognizer(c, sdk.AudioConfig.fromWavFileInput(wav)), out = []
  await new Promise(done => { const fin = () => r.stopContinuousRecognitionAsync(() => { r.close(); done() }, () => done()); r.recognized = (_, e) => { if (e.result.text) out.push(e.result.text) }; r.sessionStopped = fin; r.canceled = fin; r.startContinuousRecognitionAsync() })
  console.log(f + '\t' + out.join(' '))
}
process.exit(0)
