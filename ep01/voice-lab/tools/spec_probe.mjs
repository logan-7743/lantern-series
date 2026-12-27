// Feature probe: which SSML controls actually take effect per voice family (measured by duration / events / pitch), on this F0 resource.
import { HDR } from './ssml.mjs'
const T = '我们需要头子，很多很多头子。'
const fams = { std: 'zh-CN-YunfengNeural', dialect: 'zh-CN-liaoning-YunbiaoNeural', mling: 'en-US-BrianMultilingualNeural', zhmling: 'zh-CN-YunfanMultilingualNeural', hd: 'zh-CN-Yunfan:DragonHDLatestNeural',
  flash: 'zh-CN-Yunxi:DragonHDFlashLatestNeural', omni: 'zh-CN-Yunqi:DragonHDOmniLatestNeural', mai: 'zh-CN-Bo:MAI-Voice-2.1', maiflash: 'zh-CN-Bo:MAI-Voice-2.1-Flash', enhd: 'en-US-Brian:DragonHDLatestNeural' }
const out = []
for (const [k, v] of Object.entries(fams)) {
  const L = /^en-/.test(v) ? 'en-US' : 'zh-CN', w = b => `${HDR(L)}<voice name="${v}">${L === 'en-US' ? `<lang xml:lang="zh-CN">${b}</lang>` : b}</voice></speak>`
  out.push({ name: `probe_${k}_0plain`, ssml: w(T) })
  out.push({ name: `probe_${k}_1rate-30`, ssml: w(`<prosody rate="-30%">${T}</prosody>`) })
  out.push({ name: `probe_${k}_2pitch+25`, ssml: w(`<prosody pitch="+25%">${T}</prosody>`) })
  out.push({ name: `probe_${k}_3break1500`, ssml: w(`我们需要<break time="1500ms"/>头子，很多很多头子。`) })
  out.push({ name: `probe_${k}_4phon_zi1`, ssml: w(`我们需要<phoneme alphabet="sapi" ph="tou 2 zi 1">头子</phoneme>，很多很多<phoneme alphabet="sapi" ph="tou 2 zi 1">头子</phoneme>。`) })
  out.push({ name: `probe_${k}_5contour`, ssml: w(`<prosody contour="(0%,+0%) (70%,+0%) (100%,+60%)">${T}</prosody>`) })
}
export default out
