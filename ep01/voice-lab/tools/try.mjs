// quick SSML acceptance test (no files): node try.mjs voice "inner ssml" ...
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const [voice, ...inner] = process.argv.slice(2)
for (const b of inner) {
  const x = `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${process.env.ROOT || "zh-CN"}"><voice name="${voice}">${b}</voice></speak>`
  await new Promise(done => { const s = new sdk.SpeechSynthesizer(sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION), null)
    s.speakSsmlAsync(x, r => { s.close(); console.log(r.errorDetails ? 'ERR ' + r.errorDetails.slice(0, 70) : 'ok  ' + (r.audioDuration / 1e7).toFixed(2), '|', b); done() }, e => { s.close(); console.log('ERR', String(e).slice(0, 80)); done() }) })
  await new Promise(r => setTimeout(r, 3500))
}
process.exit(0)
