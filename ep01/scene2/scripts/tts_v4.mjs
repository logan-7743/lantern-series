// Ep01 scene 2, v4 script pass (Dec 27): TTS for the two changed lines only (017b1, 017b2).
// Same voices and settings as ep01/scripts/tts.mjs (Logan = Brian Multilingual, zh slowed 6%; owner = liaoning Yunbiao +4% / +3%).
// Writes scene2/audio/src_v4/<name>.mp3 + <name>.json (same shape as an ep01/audio/lines.json entry); never touches ep01/audio/.
// node tts_v4.mjs [--force] [names...]     Key from lantern-hsk/.env.local, never printed.  Skips finished outputs.
import { existsSync, writeFileSync, mkdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
const OUT = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene2/audio/src_v4/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const args = process.argv.slice(2), FORCE = args.includes('--force'), ONLY = args.filter(a => !a.startsWith('--'))
const HDR = lang => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${lang}">`
const BR = 'en-US-BrianMultilingualNeural', BOSS = 'zh-CN-liaoning-YunbiaoNeural'
const zh = (s, r = '-6%') => `<lang xml:lang="zh-CN"><prosody rate="${r}">${s}</prosody></lang>`
const brk = ms => `<break time="${ms}ms"/>`
const ph = (p, s) => `<phoneme alphabet="sapi" ph="${p}">${s}</phoneme>`
// English filler in its own <voice> element: pinyin phoneme tags fail if English shares the element (voice-lab REPORT).
const um = `<voice name="${BR}"><lang xml:lang="en-US">Ummm...</lang></voice>`
const an = body => `${HDR('en-US')}${um}<voice name="${BR}">${body}</voice></speak>`
const an1 = body => `${HDR('en-US')}<voice name="${BR}"><lang xml:lang="en-US">Ummm...</lang>${body}</voice></speak>`
const boss = body => `${HDR('zh-CN')}<voice name="${BOSS}"><prosody rate="+4%" pitch="+3%">${body}</prosody></voice></speak>`
const T = {
  // 17b1  "Ummm……老板，请吻……你有叉子吗？"   吻 must be a dipping 3rd tone (wěn), not a falling 4th (wèn)
  '017b1_plain': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an1(brk(250) + zh('老板，') + brk(200) + zh('请吻……') + brk(450) + zh('你有叉子吗？'))],
  '017b1_ph': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an(brk(250) + zh('老板，') + brk(200) + zh(ph('qing 2 wen 3', '请吻') + '……') + brk(450) + zh('你有叉子吗？'))],
  '017b1_ph33': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an(brk(250) + zh('老板，') + brk(200) + zh(ph('qing 3 wen 3', '请吻') + '。') + brk(450) + zh('你有叉子吗？'))],
  '017b1_slow': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an(brk(250) + zh('老板，') + brk(200) + zh(ph('qing 2 wen 3', '请吻') + '。', '-22%') + brk(450) + zh('你有叉子吗？'))],
  '017b1_slowc': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an(brk(250) + zh('老板，') + brk(200) + zh(ph('qing 2 wen 3', '请吻') + '，', '-25%') + brk(450) + zh('你有叉子吗？'))],
  '017b1_slowp': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an1(brk(250) + zh('老板，') + brk(200) + zh('请吻……', '-28%') + brk(450) + zh('你有叉子吗？'))],
  '017b1_sep': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an1(brk(250) + zh('老板，') + brk(200) + zh('请', '-12%') + brk(120) + zh('吻……', '-28%') + brk(450) + zh('你有叉子吗？'))],
  '017b1_sep2': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an1(brk(250) + zh('老板，') + brk(200) + zh('请', '-12%') + brk(120) + zh('吻。', '-28%') + brk(450) + zh('你有叉子吗？'))],
  '017b1_sep3': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an(brk(250) + zh('老板，') + brk(200) + zh('请', '-12%') + brk(120) + zh(ph('wen 3', '吻') + '。', '-28%') + brk(450) + zh('你有叉子吗？'))],
  '017b1_sep4': ['安守仁', BR, 'Ummm 老板，请吻……你有叉子吗？', an1(brk(250) + zh('老板，') + brk(200) + zh('请，吻。', '-25%') + brk(450) + zh('你有叉子吗？'))],
  // reference only (NOT used in the cut): the correct word 请问, to compare the pitch contour of 问 (4th) against 吻 (3rd)
  'ref_qingwen4': ['安守仁', BR, 'Ummm 老板，请问……你有叉子吗？', an1(brk(250) + zh('老板，') + brk(200) + zh('请问……') + brk(450) + zh('你有叉子吗？'))],
  // 17b2  "吻？！不吻！叉子也没有！你怎么不要个奶瓶？"
  '017b2_a': ['面馆老板', BOSS, '吻？！不吻！叉子也没有！你怎么不要个奶瓶？', boss('吻？！' + brk(200) + '不吻！' + brk(150) + '叉子也没有！' + brk(300) + '你怎么不要个奶瓶？')],
  '017b2_b': ['面馆老板', BOSS, '吻？！不吻！叉子也没有！你怎么不要个奶瓶？', boss('吻？！' + brk(250) + '不吻！' + brk(200) + '叉子，也没有！' + brk(350) + '你怎么不要个奶瓶？')],
}
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio24Khz48KBitRateMonoMp3
const TICK = 1e7, r3 = x => Math.round(x * 1000) / 1000
const synth = x => new Promise((done, fail) => {
  const s = new sdk.SpeechSynthesizer(cfg, null), visemes = [], words = []
  s.visemeReceived = (_, e) => visemes.push([r3(e.audioOffset / TICK), e.visemeId])
  s.wordBoundary = (_, e) => { if (e.boundaryType !== 'PunctuationBoundary') words.push([r3(e.audioOffset / TICK), r3(e.duration / TICK), e.text]) }
  s.speakSsmlAsync(x, res => { s.close(); res.reason === sdk.ResultReason.SynthesizingAudioCompleted ? done({ audio: Buffer.from(res.audioData), dur: r3(res.audioDuration / TICK), visemes, words }) : fail(new Error(res.errorDetails || 'reason ' + res.reason)) }, e => { s.close(); fail(new Error(String(e))) })
})
mkdirSync(OUT, { recursive: true })
const sleep = ms => new Promise(r => setTimeout(r, ms))
for (const [name, [speaker, voice, text, x]] of Object.entries(T)) {
  if (!ONLY.includes(name)) continue            // always name the takes you want: no accidental bulk calls on the shared free key
  if (!FORCE && existsSync(OUT + name + '.mp3')) { console.log('skip', name); continue }
  let ok = false
  for (let a = 0; a < 5 && !ok; a++) {
    try {
      const r = await synth(x)
      if (r.dur < 0.2) throw new Error('empty audio')
      writeFileSync(OUT + name + '.mp3', r.audio)
      writeFileSync(OUT + name + '.json', JSON.stringify({ file: name + '.mp3', speaker, voice, text, ssml: x, dur: r.dur, visemes: r.visemes, words: r.words }, null, 1))
      console.log('ok', name, r.dur, 'vis', r.visemes.length, JSON.stringify(r.words.map(w => [w[0], w[2]]))); ok = true
    } catch (e) { console.error('retry', name, e.message.slice(0, 200)); await sleep(20000 * (a + 1)) }
  }
  if (!ok) console.error('FAILED', name)
  await sleep(6000)
}
process.exit(0)
