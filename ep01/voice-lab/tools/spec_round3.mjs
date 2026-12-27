// Round 3: make Logan's 头子 (tóuzi) audibly NOT 投资 (tóuzī); final tight versions of two more lines.
import { zh, seg, logan } from './ssml.mjs'
const S = []; const add = (line, who, stt, expect, vs) => Object.entries(vs).forEach(([k, ssml]) => S.push({ name: `${line}_${who}__${k}`, line, who, stt, expect, ssml }))
const sil = (ssml, ...types) => ssml.replace(/(<voice [^>]+>)/g, `$1${types.map(([t, v]) => `<mstts:silence type="${t}" value="${v}ms"/>`).join('')}`)
const TIGHT = [['Sentenceboundary-exact', 0], ['Tailing-exact', 80]]
const BR = 'en-US-BrianMultilingualNeural', XC = 'zh-CN-XiaochenNeural', XX = 'zh-CN-XiaoxiaoNeural'
const t040 = z => `{tou 2 zi ${z}|头子}！|150|很多很多{tou 2 zi ${z}|头子}！|400|您可以|200|当我们的{tou 2 zi ${z}|头子}吗？`
add('040', 'logan', 'zh-CN', '头子很多很多头子您可以当我们的头子吗', {
  '0current': logan(BR, '头子！|150|很多很多头子！|400|您可以|200|当我们的头子吗？'),
  'r3a_brian_zi5_tight': sil(logan(BR, t040(5)), ...TIGHT),
  'r3b_brian_zi3_tight': sil(logan(BR, t040(3)), ...TIGHT),
  'r3c_brian_zi4_tight': sil(logan(BR, t040(4)), ...TIGHT),
})
add('100', 'logan', 'zh-CN', '你好我要病很多很多病', {
  'r3a_brian_bing4_tight': sil(logan(BR, '你好！|200|我要|200|{bing 4|病}！|300|很多很多{bing 4|病}！'), ...TIGHT),
})
add('041', 'siyu', 'zh-CN', '他想说投资投资不是头子', {
  'r3a_xiaochen_tight_zi1-long_zi5': sil(seg(XC, [['他想说“{tou 2 zi 1|投资}”，'], [120], ['{tou 2 zi 1|投资}。', { rate: '-22%' }], [450], ['不是“{tou 2 zi 5|头子}”。']]), ...TIGHT),
  'r3b_xiaochen_tight_spelled': sil(seg(XC, [['他想说“{tou 2 zi 1|投资}”，'], [120], ['{tou 2|投}', { rate: '-20%' }], [120], ['{zi 1|资}。', { rate: '-25%' }], [450], ['不是“{tou 2 zi 5|头子}”。']]), ...TIGHT),
})
add('045a', 'siyu', 'zh-CN', '家人们他好像有兴趣了', {
  'r3a_xiaoxiao_whispering_tight': sil(zh(XX, '家人们|300|他好像有兴趣了。', { style: 'whispering', deg: 1.5, pitch: '-4%' }), ...TIGHT),
})
add('032c', 'logan', 'zh-CN', '听懂了', {
  'r3a_brian_le4_tight': sil(logan(BR, '{ting 1 dong 3 le 4|听懂了}！', { zrate: '+4%' }), ['Tailing-exact', 80], ['Leading-exact', 0]),
})
export default S
