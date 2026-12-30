// STT read-back (Azure speech-to-text) of scene lines. node stt.mjs <dir with 16k wavs> id:lang ...   Keys from lantern-hsk/.env.local, never printed.
import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const [dir, ...ids] = process.argv.slice(2)
for (const it of ids) {
  const [id, lang = 'zh-CN'] = it.split(':')
  const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
  cfg.speechRecognitionLanguage = lang; cfg.setProfanity(sdk.ProfanityOption.Raw)     // Raw: masking once hid a spelled-out S-H-I-T
  const ac = sdk.AudioConfig.fromWavFileInput(readFileSync(dir + '/' + id + '.wav'))
  const r = new sdk.SpeechRecognizer(cfg, ac); let out = []
  await new Promise(done => {
    r.recognized = (_, e) => { if (e.result.text) out.push(e.result.text) }
    r.sessionStopped = () => { r.stopContinuousRecognitionAsync(() => done()) }
    r.canceled = () => { r.stopContinuousRecognitionAsync(() => done()) }
    r.startContinuousRecognitionAsync()
  })
  console.log(id, lang, '|STT|', out.join(' '))
}
process.exit(0)
