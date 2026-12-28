// Ep03 new-voice audition: lists the zh-CN male voices the region offers, then synthesises one test line per candidate into ref/voice_test/
// with word timings and visemes.  node voice_test.mjs   Keys from lantern-hsk/.env.local, never printed.  Calls spaced 3.5 s (shared free tier).
import { writeFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep03/ref/voice_test/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const HDR = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="zh-CN">'
const SIL = '<mstts:silence type="Sentenceboundary-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="80ms"/>'
// id, voice, rate, pitch, style, text
const C = JSON.parse(process.argv[2] || 'null') || [
  ['dashan_yunze', 'zh-CN-YunzeNeural', '-14%', '-8%', 'calm', '轮到我了。'],
  ['dashan_yunye', 'zh-CN-YunyeNeural', '-14%', '-10%', 'calm', '轮到我了。'],
  ['agun_yunjie', 'zh-CN-YunjieNeural', '+8%', '+0%', null, '让开，废物。'],
  ['agun_yunxia', 'zh-CN-YunxiaNeural', '+6%', '-4%', 'angry', '让开，废物。'],
]
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
const TICK = 1e7, r3 = x => Math.round(x * 1000) / 1000, sleep = ms => new Promise(r => setTimeout(r, ms))
if (!process.argv[2]) {
  const s = new sdk.SpeechSynthesizer(cfg, null), r = await s.getVoicesAsync('zh-CN'); s.close()
  const m = r.voices.filter(v => v.gender === sdk.SynthesisVoiceGender.Male)
  console.log('zh-CN male voices:', m.map(v => v.shortName + (v.styleList?.length ? '[' + v.styleList.join('/') + ']' : '')).join('  '))
  await sleep(3500)
}
mkdirSync(OUT, { recursive: true })
const synth = x => new Promise((done, fail) => {
  const s = new sdk.SpeechSynthesizer(cfg, null), visemes = [], words = []
  s.visemeReceived = (_, e) => visemes.push([r3(e.audioOffset / TICK), e.visemeId])
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([r3(e.audioOffset / TICK), r3(e.duration / TICK), e.text]) }
  s.speakSsmlAsync(x, res => { s.close(); res.reason === sdk.ResultReason.SynthesizingAudioCompleted ? done({ audio: Buffer.from(res.audioData), dur: r3(res.audioDuration / TICK), visemes, words }) : fail(new Error(res.errorDetails || 'reason ' + res.reason)) }, e => { s.close(); fail(new Error(String(e))) })
})
for (const [id, voice, rate, pitch, style, text] of C) {
  let body = `<prosody rate="${rate}" pitch="${pitch}">${text}</prosody>`
  if (style) body = `<mstts:express-as style="${style}" styledegree="1.2">${body}</mstts:express-as>`
  const x = `${HDR}<voice name="${voice}">${SIL}${body}</voice></speak>`
  try {
    const r = await synth(x)
    writeFileSync(OUT + id + '.mp3', r.audio)
    writeFileSync(OUT + id + '.json', JSON.stringify({ voice, text, ssml: x, dur: r.dur, words: r.words, visemes: r.visemes }, null, 1))
    console.log('ok', id, voice, 'dur', r.dur, 'words', r.words.length, JSON.stringify(r.words), 'visemes', r.visemes.length)
  } catch (e) { console.log('FAIL', id, voice, e.message.slice(0, 160)) }
  await sleep(3500)
}
