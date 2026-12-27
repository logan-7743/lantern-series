// HOW A SCENE SCRIPT WOULD APPLY voices.json (example only; nothing in scene*/ uses this yet).
//   node apply_example.mjs          prints the SSML for a few lines (dry run, no API call)
// In a scene's tts script: delete the local V table and ssml() and use ssmlFor() below; synth(), lines.json and the pacing loop stay as they are.
// Line format stays [id, who, text, opts]; opts gains  mood: '<key of voices.json styles>'  and  segs: [[text, mood] | ms, ...]  for mid-line mood changes.
import { readFileSync } from 'node:fs'
import { zh, seg, logan, en } from './ssml.mjs'
const CAST = JSON.parse(readFileSync(new URL('../voices.json', import.meta.url), 'utf8'))
const SIL = Object.entries(CAST._defaults.silence).map(([t, v]) => `<mstts:silence type="${t}" value="${v}ms"/>`).join('')
const tight = x => x.replace(/(<voice [^>]+>)/g, '$1' + SIL)                     // exact pauses: |200| really is ~0.25 s
const force = (c, t) => Object.entries(c.forced || {}).reduce((s, [w, ph]) => s.replaceAll(w, `{${ph}|${w}}`), t)   // 头子 -> {tou 2 zi 5|头子}
export function ssmlFor([id, who, text, o = {}]) {
  const c = CAST[who], t = force(c, text), mood = m => ({ ...(c.pitch ? { pitch: c.pitch } : {}), ...(c.rate ? { rate: c.rate } : {}), ...(c.styles?.[m] || {}) })
  if (o.whisper && c.whisper) return tight(zh(c.whisper.voice, t, c.whisper))
  if (who === 'an') return tight(o.en ? en(c.voice, text, { rate: o.rate }) : logan(c.voice, t, { zrate: o.rate || c.zhRate }))
  if (o.en) return en(c.voice, text, { rate: o.rate || c.rate, params: c.params })
  const base = { ...mood(o.mood), ...o, params: c.params, role: c.role, enLang: c.kind === 'multilingual' }
  if (c.kind === 'dragonhd') { delete base.pitch; return zh(c.voice, t, base) }  // HD: no pitch, no mstts:silence
  return tight(o.segs ? seg(c.voice, o.segs.map(s => typeof s === 'number' ? [s] : [force(c, s[0]), mood(s[1])]), base) : zh(c.voice, t, base))
}
if (import.meta.url === `file://${process.argv[1]}`) for (const l of [
  ['049', 'lei', '', { segs: [['可是|350|我不跟不练的人做生意。', 'cold'], 450, ['一个美国书呆子，|120|要给我的拳馆做AI？', 'scorn'], 500, ['你懂MMA吗？', 'angry']] }],
  ['090', 'lei', '', { segs: [['哈哈哈哈！', 'laugh'], 250, ['我喜欢这个美国人！', 'warm']] }],
  ['037', 'an', '[en]Ummm...[/en]|300|雷总您好，|200|我们是灯笼AI。|400|我们|600|需要|250|头子！', { rate: '-10%' }],
  ['041', 'si', '他想说“投资”，|120|投资。|450|不是“头子”。', { mood: 'deadpan' }],
  ['045a', 'si', '家人们|300|他好像有兴趣了。', { whisper: true }],
  ['098', 'shou', '老板要的[en]weights[/en]呢？'],
  ['030', 'pang', '记下来：|200|美国人能看见未来。|400|很危险。'],
]) console.log(l[0], l[1], '\n ', ssmlFor(l), '\n')
