// Yawn-option TTS attempts (raw SSML: IPA phonemes / interjections), for the scene 2 yawn options reel.
// node yawn_tts.mjs OUTDIR    -> OUTDIR/tts_<name>.mp3   Keys from lantern-hsk/.env.local, never printed.
import { writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
const HSK = '/Users/loganbishop/Documents/Personal/lantern-hsk/'
process.loadEnvFile(HSK + '.env.local')
const sdk = createRequire(HSK + 'package.json')('microsoft-cognitiveservices-speech-sdk')
const OUT = process.argv[2]
const H = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US">'
const V = 'en-US-BrianMultilingualNeural'
const X = {
  a1: `${H}<voice name="${V}"><prosody rate="-55%" pitch="-10%"><phoneme alphabet="ipa" ph="ɦɑːːːːəː">ah</phoneme></prosody></voice></speak>`,
  a2: `${H}<voice name="${V}"><prosody rate="-55%" contour="(0%,+5%) (25%,+30%) (100%,-30%)"><phoneme alphabet="ipa" ph="ɑːːːːɔːː">ah</phoneme></prosody></voice></speak>`,
  a3: `${H}<voice name="${V}"><prosody rate="-50%" pitch="-12%"><phoneme alphabet="ipa" ph="hɑːːːəːm">ah</phoneme></prosody></voice></speak>`,
  a4: `${H}<voice name="${V}"><prosody rate="-60%" contour="(0%,+20%) (35%,+45%) (100%,-35%)"><phoneme alphabet="ipa" ph="ɐːːɑːːːɔː">ah</phoneme></prosody></voice></speak>`,
}
const cfg = sdk.SpeechConfig.fromSubscription(process.env.AZURE_SPEECH_KEY, process.env.AZURE_SPEECH_REGION)
cfg.speechSynthesisOutputFormat = sdk.SpeechSynthesisOutputFormat.Audio48Khz192KBitRateMonoMp3
for (const [k, x] of Object.entries(X)) {
  await new Promise(done => {
    const s = new sdk.SpeechSynthesizer(cfg, null)
    s.speakSsmlAsync(x, r => { s.close(); if (r.audioData?.byteLength) writeFileSync(`${OUT}/tts_${k}.mp3`, Buffer.from(r.audioData)); console.log(k, r.reason, (r.audioDuration / 1e7).toFixed(2), r.errorDetails || ''); done() },
      e => { s.close(); console.log(k, 'ERR', String(e)); done() })
  })
}
