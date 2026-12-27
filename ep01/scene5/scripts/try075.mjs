// Candidates for 丝雨's English shout 075 "DOUBLE LEG, YOU IDIOT!" (user: current take sounds really bad). Synth + Azure STT round trip.
// node try075.mjs OUTDIR     Keys from lantern-hsk/.env.local, never printed.
import { writeFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const OUT = process.argv[2] + '/'
const H = l => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${l}">`
const T = 'DOUBLE LEG!<break time="120ms"/> You IDIOT!'
const T2 = 'Double leg!<break time="150ms"/> You idiot!'
const C = {
  xcm_now: `${H('en-US')}<voice name="zh-CN-XiaochenMultilingualNeural"><lang xml:lang="en-US"><prosody rate="+6%" volume="+20%">DOUBLE LEG,<break time="120ms"/> YOU IDIOT!</prosody></lang></voice></speak>`,
  xcm_tuned: `${H('en-US')}<voice name="zh-CN-XiaochenMultilingualNeural"><lang xml:lang="en-US"><prosody rate="+12%" pitch="+10%" volume="+30%">${T2}</prosody></lang></voice></speak>`,
  xym: `${H('en-US')}<voice name="zh-CN-XiaoyuMultilingualNeural"><lang xml:lang="en-US"><prosody rate="+10%" pitch="+6%" volume="+30%">${T2}</prosody></lang></voice></speak>`,
  xxm: `${H('en-US')}<voice name="zh-CN-XiaoxiaoMultilingualNeural"><lang xml:lang="en-US"><prosody rate="+10%" pitch="+6%" volume="+30%">${T2}</prosody></lang></voice></speak>`,
  jenny_shout: `${H('en-US')}<voice name="en-US-JennyNeural"><mstts:express-as style="shouting" styledegree="2"><prosody rate="+8%">${T2}</prosody></mstts:express-as></voice></speak>`,
  jenny_angry: `${H('en-US')}<voice name="en-US-JennyNeural"><mstts:express-as style="angry" styledegree="2"><prosody rate="+10%" volume="+20%">${T2}</prosody></mstts:express-as></voice></speak>`,
  aria_shout: `${H('en-US')}<voice name="en-US-AriaNeural"><mstts:express-as style="shouting" styledegree="2"><prosody rate="+8%">${T2}</prosody></mstts:express-as></voice></speak>`,
  sara_angry: `${H('en-US')}<voice name="en-US-SaraNeural"><mstts:express-as style="angry" styledegree="2"><prosody rate="+10%" volume="+20%">${T2}</prosody></mstts:express-as></voice></speak>`,
  ava_hd: `${H('en-US')}<voice name="en-US-Ava:DragonHDLatestNeural"><prosody rate="+10%" volume="+30%">${T2}</prosody></voice></speak>`,
}
const mk = () => { const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Riff24Khz16BitMonoPcm; return c }
const synth = x => new Promise((ok, no) => { const s = new sdk.SpeechSynthesizer(mk(), null), words = []
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([e.audioOffset / 1e7, e.duration / 1e7, e.text]) }
  s.speakSsmlAsync(x, r => { s.close(); r.reason === sdk.ResultReason.SynthesizingAudioCompleted ? ok({ audio: Buffer.from(r.audioData), words }) : no(new Error(r.errorDetails)) }, e => { s.close(); no(e) }) })
const stt = f => new Promise(done => { const wav = execFileSync('ffmpeg', ['-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'wav', '-'], { maxBuffer: 1 << 26 })
  const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechRecognitionLanguage = 'en-US'
  const r = new sdk.SpeechRecognizer(c, sdk.AudioConfig.fromWavFileInput(wav)), out = []
  const fin = () => r.stopContinuousRecognitionAsync(() => { r.close(); done(out.join(' ')) }, () => done(out.join(' ')))
  r.recognized = (_, e) => { if (e.result.text) out.push(e.result.text) }; r.sessionStopped = fin; r.canceled = fin; r.startContinuousRecognitionAsync() })
const res = {}
for (const [k, x] of Object.entries(C)) {
  try { const r = await synth(x); const f = OUT + k + '.wav'; writeFileSync(f, r.audio); res[k] = { words: r.words, stt: await stt(f), ssml: x }; console.log(k, '|', res[k].stt) }
  catch (e) { console.log(k, 'ERR', String(e.message || e).slice(0, 120)) }
}
writeFileSync(OUT + 'res.json', JSON.stringify(res, null, 1))
