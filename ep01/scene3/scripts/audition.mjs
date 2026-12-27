// audition candidate voices for 胖哥 (line 030 + 031a); writes audio/audition/<voice>.mp3 + stats
import { writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene3/audio/audition/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const T = process.argv[2] === 'b' ? '……weights？<break time="250ms"/>权重？<break time="300ms"/>还是……<break time="300ms"/>体重？' : '记下来：<break time="200ms"/>美国人能看见未来。<break time="400ms"/>很危险。'
const C = [
  ['zh-CN-YunyeNeural', 'serious', 'OlderAdultMale', '-8%'],
  ['zh-CN-YunzeNeural', 'serious', null, null],
  ['zh-CN-Yunye:DragonHDFlashLatestNeural'], ['zh-CN-Yunfeng:DragonHDFlashLatestNeural'], ['zh-CN-Yunhan:DragonHDFlashLatestNeural', 'serious'],
  ['zh-CN-Yunfan:DragonHDLatestNeural'], ['zh-CN-Bo:MAI-Voice-2.1', 'determined'], ['zh-CN-Wei:MAI-Voice-2.1'],
  ['zh-CN-shandong-YunxiangNeural'], ['zh-CN-Yunjie:DragonHDFlashLatestNeural'],
]
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
for (const [v, st, role, pitch] of C) {
  let body = `<prosody rate="-6%"${pitch ? ` pitch="${pitch}"` : ''}>${T}</prosody>`
  if (st || role) body = `<mstts:express-as${st ? ` style="${st}"` : ''}${role ? ` role="${role}"` : ''}>${body}</mstts:express-as>`
  const x = `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="zh-CN"><voice name="${v}">${body}</voice></speak>`
  const r = await new Promise(done => {
    const s = new sdk.SpeechSynthesizer(cfg, null); let nv = 0, nw = 0
    s.visemeReceived = () => nv++; s.wordBoundary = () => nw++
    s.speakSsmlAsync(x, res => { s.close(); done({ ok: res.reason === sdk.ResultReason.SynthesizingAudioCompleted, err: res.errorDetails, a: res.audioData, nv, nw, d: res.audioDuration / 1e7 }) }, e => { s.close(); done({ ok: false, err: String(e) }) })
  })
  const f = OUT + (process.argv[2] || 'a') + '_' + v.replace(/[:]/g, '_') + '.mp3'
  if (r.ok) writeFileSync(f, Buffer.from(r.a))
  console.log(v, r.ok ? `dur ${r.d.toFixed(2)} visemes ${r.nv} words ${r.nw}` : 'ERR ' + r.err)
}
