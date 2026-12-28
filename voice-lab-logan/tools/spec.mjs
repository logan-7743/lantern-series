// The eight test lines in versions A (current), B (Brian, acted with SSML), C (Andrew Multilingual) and C2 (Derek Multilingual).
// Small markup: each take is a list of parts. [text, opts] = one span; a number = break in ms.
// opts: en (English span), rate, pitch, volume. Take-level: style, deg (express-as around everything).
const H = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US">'
const SIL = '<mstts:silence type="Sentenceboundary-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="80ms"/>'
const BRIAN = 'en-US-BrianMultilingualNeural', ANDREW = 'en-US-AndrewMultilingualNeural', DEREK = 'en-US-DerekMultilingualNeural'
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
// inside a span: {text|rate} = word-level rate change, *word* = strong emphasis (English only)
const inner = t => esc(t).replace(/\{([^|}]+)\|([^}]+)\}/g, '<prosody rate="$2">$1</prosody>').replace(/\*([^*]+)\*/g, '<emphasis level="strong">$1</emphasis>')
const span = ([t, o = {}]) => { const a = ['rate', 'pitch', 'volume'].filter(k => o[k]).map(k => ` ${k}="${o[k]}"`).join(''); return `<lang xml:lang="${o.en ? 'en-US' : 'zh-CN'}">${a ? `<prosody${a}>${inner(t)}</prosody>` : inner(t)}</lang>` }
const build = (voice, parts, o = {}) => { const body = parts.map(p => typeof p === 'number' ? `<break time="${p}ms"/>` : span(p)).join(''); return `${H}<voice name="${voice}">${o.sil ? SIL : ''}${o.style ? `<mstts:express-as style="${o.style}" styledegree="${o.deg || 1.5}">${body}</mstts:express-as>` : body}</voice></speak>` }
const Z = '-7%'   // the pipeline's default learner rate for Chinese spans
const LINES = {
  1: { text: '对！胸毛！我有很大的胸毛！', mood: 'proud, cheerful', stt: 'zh-CN',
    A: [[['对！', { rate: Z }], 200, ['胸毛！', { rate: Z }], 250, ['我有很大的胸毛！', { rate: Z }]]],
    B: [[['对！', { rate: '+6%', pitch: '+10%', volume: '+15%' }], 120, ['胸毛！', { rate: '+0%', pitch: '+15%', volume: '+22%' }], 220, ['我有{很大|-22%}的胸毛！', { rate: '-4%', pitch: '+8%', volume: '+15%' }]], { sil: 1 }],
    C: [[['对！', { rate: '+4%', pitch: '+4%', volume: '+10%' }], 120, ['胸毛！', { rate: '-2%', pitch: '+6%', volume: '+15%' }], 220, ['我有{很大|-20%}的胸毛！', { rate: '-6%', pitch: '+3%', volume: '+10%' }]], { sil: 1, style: 'excited', deg: 2 }] },
  2: { text: '没有。我……害怕。', mood: 'scared, small', stt: 'zh-CN',
    A: [[['没有。', { rate: Z }], 400, ['我', { rate: Z }], 500, ['害怕。', { rate: Z }]]],
    B: [[['没有。', { rate: '-8%', pitch: '+7%', volume: '-25%' }], 550, ['我', { rate: '-22%', pitch: '+9%', volume: '-35%' }], 700, ['害怕。', { rate: '-26%', pitch: '+4%', volume: '-42%' }]], { sil: 1 }],
    C: [[['没有。', { rate: '-8%', pitch: '+6%', volume: '-25%' }], 550, ['我', { rate: '-22%', pitch: '+8%', volume: '-35%' }], 700, ['害怕。', { rate: '-26%', pitch: '+3%', volume: '-42%' }]], { sil: 1 }],
    C2: { style: 'shy', deg: 2 } },
  3: { text: 'Above. 上 is up. I KNEW that one.', mood: 'in pain, through gritted teeth', stt: 'en-US',
    A: [[['Above.', { en: 1 }], 250, ['上', { rate: Z }], 150, ['is up. I KNEW that one.', { en: 1 }]]],
    B: [[['Above.', { en: 1, rate: '-14%', pitch: '-8%', volume: '-12%' }], 450, ['上', { rate: '-14%', pitch: '-6%', volume: '-8%' }], 140, ['is up.', { en: 1, rate: '-12%', pitch: '-9%', volume: '-8%' }], 520, ['I *knew* that one.', { en: 1, rate: '-8%', pitch: '-3%', volume: '+18%' }]], { sil: 1 }],
    C: [[['Above.', { en: 1, rate: '-14%', pitch: '-8%', volume: '-12%' }], 450, ['上', { rate: '-14%', pitch: '-6%', volume: '-8%' }], 140, ['is up.', { en: 1, rate: '-12%', pitch: '-9%', volume: '-8%' }], 520, ['I *knew* that one.', { en: 1, rate: '-8%', pitch: '-3%', volume: '+18%' }]], { sil: 1 }] },
  4: { text: '不卖！', mood: 'angry, defiant', stt: 'zh-CN',
    A: [[['不卖！', { rate: Z }]]],
    B: [[['{不|+4%}{卖|-28%}！', { pitch: '-9%', volume: '+45%' }]], { sil: 1 }],
    C: [[['{不|+4%}{卖|-28%}！', { pitch: '-9%', volume: '+45%' }]], { sil: 1 }] },
  5: { text: '听……懂……', mood: 'exhausted, fading', stt: 'zh-CN',
    A: [[['听', { rate: Z }], 500, ['懂', { rate: Z }]]],
    B: [[['听', { rate: '-30%', pitch: '-10%', volume: '-15%' }], 850, ['懂', { rate: '-42%', pitch: '-18%', volume: '-48%' }]], { sil: 1 }],
    C: [[['听', { rate: '-28%', pitch: '-6%', volume: '-15%' }], 850, ['懂', { rate: '-40%', pitch: '-12%', volume: '-48%' }]], { sil: 1, style: 'relieved', deg: 2 }] },
  6: { text: '右……右是哪边？！', mood: 'panicked', stt: 'zh-CN',
    A: [[['右', { rate: '-4%' }], 450, ['右是哪边？', { rate: '-4%' }]]],   // exactly ep03/scene3 line 08
    B: [[['右', { rate: '+10%', pitch: '+14%', volume: '+15%' }], 260, ['右是{哪边|+10%}？！', { rate: '+20%', pitch: '+20%', volume: '+30%' }]], { sil: 1 }],
    C: [[['右', { rate: '+8%', pitch: '+8%', volume: '+15%' }], 260, ['右是{哪边|+10%}？！', { rate: '+16%', pitch: '+12%', volume: '+30%' }]], { sil: 1, style: 'excited', deg: 2 }] },
  7: { text: '丝雨……灯……死了。', mood: 'flat, beaten, sad', stt: 'zh-CN',
    A: [[['丝雨', { rate: Z }], 450, ['灯', { rate: Z }], 450, ['死了。', { rate: Z }]]],
    B: [[['丝雨', { rate: '-18%', pitch: '-10%', volume: '-20%' }], 750, ['灯', { rate: '-26%', pitch: '-14%', volume: '-28%' }], 850, ['死了。', { rate: '-30%', pitch: '-18%', volume: '-36%' }]], { sil: 1 }],
    C: [[['丝雨', { rate: '-16%', pitch: '-6%', volume: '-20%' }], 750, ['灯', { rate: '-24%', pitch: '-9%', volume: '-28%' }], 850, ['死了。', { rate: '-28%', pitch: '-12%', volume: '-36%' }]], { sil: 1, style: 'empathetic', deg: 2 }] },
  8: { text: "And here's your free hat back.", mood: 'cocky trash talk', stt: 'en-US',
    A: [[["And here's your free hat back.", { en: 1, rate: '+0%' }]]],   // exactly ep03/scene1 line 08
    B: [[["And here's your", { en: 1, rate: '-4%', pitch: '+5%' }], 220, ['{*free*|-22%} {hat|-14%} back.', { en: 1, rate: '-6%', pitch: '+5%', volume: '+10%' }]], { sil: 1 }],
    C: [[["And here's your", { en: 1, rate: '-4%', pitch: '+3%' }], 220, ['{*free*|-22%} {hat|-14%} back.', { en: 1, rate: '-6%', pitch: '+3%', volume: '+10%' }]], { sil: 1, style: 'excited', deg: 1 }] },
}
export { LINES }
const out = []
for (const [n, L] of Object.entries(LINES)) {
  const meta = { line: +n, text: L.text, mood: L.mood, stt: L.stt }
  out.push({ name: `${n}_A`, version: 'A', voice: BRIAN, ssml: build(BRIAN, ...L.A), ...meta })
  out.push({ name: `${n}_B`, version: 'B', voice: BRIAN, ssml: build(BRIAN, ...L.B), ...meta })
  out.push({ name: `${n}_C`, version: 'C', voice: ANDREW, ssml: build(ANDREW, ...L.C), ...meta })
  out.push({ name: `${n}_C2`, version: 'C2', voice: DEREK, ssml: build(DEREK, L.C[0], { ...L.C[1], ...(L.C2 || {}) }), ...meta })
}
export default out
