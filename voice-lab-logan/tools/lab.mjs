// Voice-lab harness, adapted from ep01/voice-lab/tools/lab.mjs: synthesise takes on Azure Speech (F0 pacing), keep word and viseme events, transcribe back with Azure STT.
// node lab.mjs <spec.mjs> [nameFilterRegex] [--force] [--nostt] [--dir=probe]    Key from lantern-hsk/.env.local, never printed.
// spec.mjs default-exports [{ name, ssml, stt: 'zh-CN'|'en-US', ...meta }]. Results merge into ../results.json (or ../<dir>/results.json).
import { existsSync, writeFileSync, readFileSync, mkdirSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { createRequire } from 'node:module'
import { pathToFileURL } from 'node:url'
import path from 'node:path'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const args = process.argv.slice(2), FORCE = args.includes('--force'), NOSTT = args.includes('--nostt'), pos = args.filter(a => !a.startsWith('--'))
const DIR = (args.find(a => a.startsWith('--dir=')) || '').slice(6)
const LAB = path.resolve(import.meta.dirname, '..') + '/', OUT = LAB + (DIR ? DIR + '/' : 'audio/'), RF = DIR ? OUT + 'results.json' : LAB + 'results.json'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const spec = (await import(pathToFileURL(path.resolve(pos[0])).href)).default, filt = pos[1] ? new RegExp(pos[1]) : null
const TICK = 1e7, r3 = x => Math.round(x * 1000) / 1000, sleep = ms => new Promise(r => setTimeout(r, ms))
const mk = () => { const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3; return c }
const synth = x => new Promise((done, fail) => {
  const s = new sdk.SpeechSynthesizer(mk(), null), visemes = [], words = []
  s.visemeReceived = (_, e) => visemes.push([r3(e.audioOffset / TICK), e.visemeId])
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([r3(e.audioOffset / TICK), r3(e.duration / TICK), e.text]) }
  s.speakSsmlAsync(x, res => { s.close(); res.reason === sdk.ResultReason.SynthesizingAudioCompleted ? done({ audio: Buffer.from(res.audioData), dur: r3(res.audioDuration / TICK), visemes, words }) : fail(new Error(res.errorDetails || 'reason ' + res.reason)) }, e => { s.close(); fail(new Error(String(e))) })
})
const stt = (mp3, lang) => new Promise(done => {
  const wav = execFileSync('ffmpeg', ['-v', 'error', '-i', mp3, '-ac', '1', '-ar', '16000', '-af', 'apad=pad_dur=0.6,adelay=400', '-f', 'wav', '-'], { maxBuffer: 1 << 26 })
  const c = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION); c.speechRecognitionLanguage = lang
  const r = new sdk.SpeechRecognizer(c, sdk.AudioConfig.fromWavFileInput(wav)), out = []
  const fin = () => r.stopContinuousRecognitionAsync(() => { r.close(); done(out.join(' ')) }, () => done(out.join(' ')))
  r.recognized = (_, e) => { if (e.result.text) out.push(e.result.text) }
  r.sessionStopped = fin; r.canceled = fin; r.startContinuousRecognitionAsync()
})
mkdirSync(OUT, { recursive: true })
const R = existsSync(RF) ? JSON.parse(readFileSync(RF, 'utf8')) : {}
for (const v of spec) {
  if (filt && !filt.test(v.name)) continue
  const f = OUT + v.name + '.mp3'
  const { ssml, name, sttOnly, ...meta } = v
  let rec = sttOnly ? { ...(R[name] || {}), ...meta } : { ...meta, ssml }
  if (!sttOnly) {
    if (!FORCE && R[v.name]?.ssml === v.ssml && existsSync(f) && !R[v.name].error) continue
    for (let a = 0; a < 5; a++) {
      try {
        const r = await synth(ssml)
        if (r.dur < 0.15) throw new Error('empty audio')
        writeFileSync(f, r.audio); delete rec.error
        Object.assign(rec, { dur: r.dur, nWords: r.words.length, nVis: r.visemes.length, words: r.words, visemes: r.visemes }); break
      } catch (e) {
        rec.error = e.message.replace(/\s+/g, ' ').slice(0, 300)
        if (!/429|Too many|quota|throttl|timeout|ECONN/i.test(rec.error)) break   // SSML/voice errors: don't retry
        console.error('retry', name, rec.error.slice(0, 120)); await sleep(20000 * (a + 1))
      }
    }
    await sleep(4200)
  }
  if (!rec.error && !NOSTT) { try { rec.stt = await stt(f, v.stt || 'zh-CN') } catch (e) { rec.stt = 'STT_ERR ' + e.message.slice(0, 80) } await sleep(4200) }
  R[name] = rec; writeFileSync(RF, JSON.stringify(R, null, 1))
  console.log(rec.error ? 'ERR ' : 'ok  ', name, rec.error ? rec.error.slice(0, 160) : `${rec.dur ?? ''}s w${rec.nWords ?? '-'} v${rec.nVis ?? '-'} | ${rec.stt ?? ''}`)
}
process.exit(0)
