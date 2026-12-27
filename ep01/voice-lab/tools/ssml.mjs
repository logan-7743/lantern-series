// SSML builders shared by the lab specs (and the suggested drop-in for scene scripts).
// Text markup: |300| break ms · [en]..[/en] English span · {tou 2 zi 5|头子} sapi-pinyin forced reading · ~text~ = (unused)
export const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
export const HDR = lang => `<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="${lang}">`
const TOK = /(\[en\].*?\[\/en\]|\|\d+\||\{[^|}]+\|[^}]+\})/
// inline markup -> SSML fragments. wrapZh/wrapEn decide what plain and English runs look like.
export const inline = (text, { zh = esc, en = s => `<lang xml:lang="en-US">${esc(s)}</lang>`, ph = true, brk = true } = {}) =>
  text.split(TOK).filter(Boolean).map(p => {
    if (/^\|\d+\|$/.test(p)) return brk ? `<break time="${p.slice(1, -1)}ms"/>` : '，'
    if (p.startsWith('[en]')) return en(p.slice(4, -5))
    if (p[0] === '{') { const [a, b] = p.slice(1, -1).split('|'); return ph ? `<phoneme alphabet="sapi" ph="${a}">${esc(b)}</phoneme>` : esc(b) }
    return zh(p)
  }).join('')
const pros = (o, body) => {
  const a = ['rate', 'pitch', 'volume', 'contour', 'range'].filter(k => o[k]).map(k => ` ${k}="${o[k]}"`).join('')
  return a ? `<prosody${a}>${body}</prosody>` : body
}
const expr = (o, body) => (o.style || o.role) ? `<mstts:express-as${o.style ? ` style="${o.style}"` : ''}${o.style && o.deg ? ` styledegree="${o.deg}"` : ''}${o.role ? ` role="${o.role}"` : ''}>${body}</mstts:express-as>` : body
const voice = (name, o, body) => `<voice name="${name}"${o.params ? ` parameters="${o.params}"` : ''}>${body}</voice>`
// Chinese-primary voice (standard neural, HD Flash, MAI, DragonHD). o: style deg role rate pitch volume contour range params lang noPh noBrk
export const zh = (name, text, o = {}) => HDR(o.lang || 'zh-CN') + voice(name, o, expr(o, pros(o, inline(text, { ph: !o.noPh, brk: !o.noBrk, en: o.enLang ? undefined : esc })))) + '</speak>'
// Segmented: [[text, opts], ...] in one voice, each segment with its own style/prosody (for "big grin -> drained" lines)
export const seg = (name, segs, o = {}) => HDR(o.lang || 'zh-CN') + voice(name, o, segs.map(([t, so = {}]) => typeof t === 'number' ? `<break time="${t}ms"/>` : expr(so, pros(so, inline(t, { ph: !o.noPh, en: o.enLang ? undefined : esc })))).join('')) + '</speak>'
// Logan: English-primary multilingual voice, Chinese spans slowed (learner), fillers native.
// Azure quirk (measured Dec 2026): sapi-pinyin <phoneme> fails with "Unknown phoneme" if ANY English text sits in the same <voice> element.
// So when a line has both a filler and a forced reading, each English span goes in its own <voice> element (same voice name).
export const logan = (name, text, o = {}) => {
  const zr = o.zrate || '-7%', wrap = b => `<lang xml:lang="zh-CN">${o.noPros ? b : `<prosody rate="${zr}"${o.zpitch ? ` pitch="${o.zpitch}"` : ''}>${b}</prosody>`}</lang>`
  const split = /\{/.test(text) && /\[en\]/.test(text) && !o.noPh, vs = [[]]   // vs = list of <voice> bodies
  let run = ''   // a Chinese run (plain text + forced-pinyin words) stays in ONE lang/prosody span so the sentence melody is not chopped
  const put = x => vs[vs.length - 1].push(x), flush = () => { if (run) put(wrap(run)); run = '' }
  for (const p of text.split(TOK).filter(Boolean)) {
    if (/^\|\d+\|$/.test(p)) { flush(); put(`<break time="${p.slice(1, -1)}ms"/>`) }
    else if (p.startsWith('[en]')) { flush(); const e = `<lang xml:lang="en-US">${esc(p.slice(4, -5))}</lang>`; if (split) { vs.push([e]); vs.push([]) } else put(e) }
    else if (p[0] === '{') { const [a, b] = p.slice(1, -1).split('|'); run += o.noPh ? esc(b) : `<phoneme alphabet="sapi" ph="${a}">${esc(b)}</phoneme>` }
    else run += esc(p)
  }
  flush()
  return HDR('en-US') + vs.filter(v => v.length).map(v => voice(name, o, expr(o, v.join('')))).join('') + '</speak>'
}
export const en = (name, text, o = {}) => HDR('en-US') + voice(name, o, expr(o, pros(o, inline(text, { en: esc, brk: !o.noBrk })))) + '</speak>'
