// Round 2: pause control, falling exclamations, question lift, HD stability repeats, extra voice candidates.
import { zh, seg, logan, en, HDR, inline, esc } from './ssml.mjs'
const S = []; const add = (line, who, stt, expect, vs) => Object.entries(vs).forEach(([k, ssml]) => S.push({ name: `${line}_${who}__${k}`, line, who, stt, expect, ssml }))
const sil = (ssml, ...types) => ssml.replace(/(<voice [^>]+>)/g, `$1${types.map(([t, v]) => `<mstts:silence type="${t}" value="${v}ms"/>`).join('')}`)
const XC = 'zh-CN-XiaochenNeural', XCM = 'zh-CN-XiaochenMultilingualNeural', XYM = 'zh-CN-XiaoyuMultilingualNeural', YJ = 'zh-CN-YunjianNeural', YF = 'zh-CN-YunfengNeural', YFF = 'zh-CN-Yunfeng:DragonHDFlashLatestNeural', YH = 'zh-CN-Yunhan:DragonHDFlashLatestNeural'
const BR = 'en-US-BrianMultilingualNeural', AN = 'en-US-AndrewMultilingualNeural', FAN = 'zh-CN-Yunfan:DragonHDLatestNeural', YX = 'zh-CN-YunxiNeural'
// A. pause control (標準 voices inflate "！<break 200>" to ~0.8 s)
const T055 = '打！|200|一定要打！|300|这个视频会火！', o055 = { style: 'livecommercial', deg: 1.8, rate: '+8%', pitch: '+4%' }
add('055', 'siyu', 'zh-CN', '打一定要打这个视频会火', {
  'r2a_xiaochen_live_SBexact0+breaks': sil(zh(XC, T055, o055), ['Sentenceboundary-exact', 0]),
  'r2b_xiaochen_live_SBexact0_tail0_lead0': sil(zh(XC, T055, o055), ['Sentenceboundary-exact', 0], ['Tailing-exact', 0], ['Leading-exact', 0]),
  'r2c_xiaochen_live_SB(nonexact)0': sil(zh(XC, T055, o055), ['Sentenceboundary', 0]),
  'r2d_xiaochen_live_nobreaks': zh(XC, '打！一定要打！这个视频会火！', o055),
  'r2e_xiaochenML_plain': sil(zh(XCM, T055, { rate: '+8%', pitch: '+4%' }), ['Sentenceboundary-exact', 0]),
  'r2f_xiaoyuML_plain': sil(zh(XYM, T055, { rate: '+8%' }), ['Sentenceboundary-exact', 0]),
})
add('041', 'siyu', 'zh-CN', '他想说投资投资不是头子', {
  'r2a_xiaochen_tight': sil(seg(XC, [['他想说“{tou 2 zi 1|投资}”，'], [120], ['{tou 2 zi 1|投资}。', { rate: '-16%' }], [450], ['不是“{tou 2 zi 5|头子}”。', { rate: '-8%', pitch: '-4%' }]]), ['Sentenceboundary-exact', 0], ['Comma-exact', 60], ['Tailing-exact', 80]),
  'r2b_xiaochenML_tight': sil(seg(XCM, [['他想说“{tou 2 zi 1|投资}”，'], [120], ['{tou 2 zi 1|投资}。', { rate: '-16%' }], [450], ['不是“{tou 2 zi 5|头子}”。', { rate: '-8%', pitch: '-4%' }]]), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
add('058c', 'siyu', 'zh-CN', '他说他要打败你应该是吧', {
  'r2a_xiaochen_tight_drop2nd': sil(seg(XC, [['他说他要打败你。', { rate: '+2%' }], [750], ['应该是吧。', { rate: '-14%', pitch: '-6%', volume: '-10%' }]]), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2b_xiaochenML_tight_drop2nd': sil(seg(XCM, [['他说他要打败你。', { rate: '+2%' }], [750], ['应该是吧。', { rate: '-14%', pitch: '-6%', volume: '-10%' }]]), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
const T037 = '[en]Ummm...[/en]|300|雷总您好，|200|我们是灯笼AI。|400|我们|500|需要{tou 2 zi 5|头子}！'
add('037', 'logan', 'zh-CN', '雷总您好我们是灯笼AI我们需要头子', {
  'r2a_brian_tight': sil(logan(BR, T037), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2b_brian_tight_punch': sil(logan(BR, '[en]Ummm...[/en]|300|雷总您好，|200|我们是灯笼AI。|400|我们|600|需要|250|{tou 2 zi 5|头子}！', { zrate: '-10%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2c_andrew_tight_punch': sil(logan(AN, '[en]Ummm...[/en]|300|雷总您好，|200|我们是灯笼AI。|400|我们|600|需要|250|{tou 2 zi 5|头子}！', { zrate: '-10%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
// B. 听懂了！ must fall, not rise (neutral 了 after 3rd-tone 懂 sits high -> sounds like a question)
add('032c', 'logan', 'zh-CN', '听懂了', {
  'r2a_brian_le4': logan(BR, '{ting 1 dong 3 le 4|听懂了}！', { zrate: '+4%' }),
  'r2b_brian_dong2_le5': logan(BR, '{ting 1 dong 2 le 5|听懂了}！', { zrate: '+4%' }),
  'r2c_brian_la4': logan(BR, '{ting 1 dong 3 la 4|听懂了}！', { zrate: '+4%' }),
  'r2d_andrew_le4': logan(AN, '{ting 1 dong 3 le 4|听懂了}！', { zrate: '+4%' }),
  'r2e_brian_le4_up': logan(BR, '{ting 1 dong 3 le 4|听懂了}！', { zrate: '+8%', zpitch: '+8%' }),
})
const two = (v, a, o1, o2) => sil(HDR('en-US') + `<voice name="${v}"><lang xml:lang="zh-CN"><prosody ${o1}>${a}</prosody></lang><break time="800ms"/><lang xml:lang="zh-CN"><prosody ${o2}>我现在要死了。</prosody></lang></voice></speak>`, ['Sentenceboundary-exact', 0], ['Tailing-exact', 80])
add('026', 'logan', 'zh-CN', '听懂了没问题我现在要死了', {
  'r2a_brian_le4_tight_drained': two(BR, '<phoneme alphabet="sapi" ph="ting 1 dong 3 le 4">听懂了</phoneme>！<break time="120ms"/>没问题！', 'rate="+8%" pitch="+8%"', 'rate="-24%" pitch="-10%" volume="-15%"'),
  'r2b_andrew_le4_tight_drained': two(AN, '<phoneme alphabet="sapi" ph="ting 1 dong 3 le 4">听懂了</phoneme>！<break time="120ms"/>没问题！', 'rate="+8%" pitch="+8%"', 'rate="-24%" pitch="-10%" volume="-15%"'),
})
// C. 阿彪's confused question
const q = (v, o1, o2, extra = '') => sil(HDR('zh-CN') + `<voice name="${v}">${extra}<s><prosody ${o1}>打开？</prosody></s><break time="350ms"/><s><prosody ${o2}>像开门那样？</prosody></s></voice></speak>`, ['Sentenceboundary-exact', 0], ['Tailing-exact', 80])
add('058b', 'biao', 'zh-CN', '打开像开门那样', {
  'r2a_yunfeng_2nd-sentence-up': q(YF, 'rate="-8%" pitch="-3%"', 'rate="-6%" pitch="+12%"'),
  'r2b_yunfeng_ma': sil(zh(YF, '打开？|350|像开门那样吗？', { rate: '-6%', pitch: '-3%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2c_yunfeng_fearful0.5': sil(zh(YF, '打开？|350|像开门那样？', { style: 'fearful', deg: 0.5, rate: '-8%', pitch: '-3%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2d_yunxi_embarrassed_low': sil(zh(YX, '打开？|350|像开门那样？', { style: 'embarrassed', deg: 1.4, rate: '-8%', pitch: '-12%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2e_yunfengFlash_take2': zh(YFF, '打开？|300|像开门那样？ '),
  'r2f_yunfengFlash_take3_slow': zh(YFF, '打开？|300|像开门那样？', { rate: '-10%' }),
  'r2g_yunhanFlash_curious_take2': zh(YH, '打开？|300|像开门那样？ ', { style: 'curious' }),
  'r2h_yunhanFlash_curious_slow': zh(YH, '打开？|350|像开门那样？', { style: 'curious', rate: '-12%' }),
})
// D. 雷总 laugh without the voice jumping an octave
const T090 = '哈哈哈哈！|250|我喜欢这个美国人！'
add('090', 'lei', 'zh-CN', '哈哈哈哈我喜欢这个美国人', {
  'r2a_yunjian_cheerful1.3_low': sil(zh(YJ, T090, { style: 'cheerful', deg: 1.3, rate: '+2%', pitch: '-14%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2b_yunjian_laugh2_then_1.2': sil(seg(YJ, [['哈哈哈哈！', { style: 'cheerful', deg: 2, rate: '+6%', pitch: '-12%' }], [250], ['我喜欢这个美国人！', { style: 'cheerful', deg: 1.2, rate: '+0%', pitch: '-14%' }]]), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2c_yunjian_cheerful0.8_low': sil(zh(YJ, T090, { style: 'cheerful', deg: 0.8, rate: '+2%', pitch: '-12%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
const T049 = [['可是|350|我不跟不练的人做生意。', { style: 'serious', deg: 1.5, rate: '-6%', pitch: '-6%' }], [450], ['一个美国书呆子，|120|要给我的拳馆做AI？', { style: 'disgruntled', deg: 2, rate: '+2%', pitch: '-2%' }], [500], ['你懂MMA吗？', { style: 'angry', deg: 1.6, rate: '-4%', pitch: '-4%' }]]
add('049', 'lei', 'zh-CN', '可是我不跟不练的人做生意一个美国书呆子要给我的拳馆做AI你懂MMA吗', {
  'r2a_yunjian_mixed_tight': sil(seg(YJ, T049), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
add('080', 'lei', 'zh-CN', '阿彪起来膝盖', {
  'r2a_yunjian_angry2_tight': sil(zh(YJ, '阿彪！|120|起来！|180|膝盖！', { style: 'angry', deg: 2, rate: '+12%', pitch: '+4%', volume: '+20%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
// E. HD stability: same SSML 3x at default temperature vs 0.6
const T031a = '|150|weights？|250|权重？|300|还是|350|体重？'
add('031a', 'pang', 'zh-CN', 'weights权重还是体重', Object.fromEntries([1, 2, 3].flatMap(i => [
  [`r2_t1.0_take${i}`, zh(FAN, T031a + ' '.repeat(i), { rate: '-6%' })],
  [`r2_t0.6_take${i}`, zh(FAN, T031a + ' '.repeat(i), { rate: '-6%', params: 'temperature=0.6' })],
])))
// F. 瘦哥: livelier standard-family voices that still return visemes
const T031b = '体重吧。|300|我看|400|八十公斤左右。'
add('031b', 'shou', 'zh-CN', '体重吧我看八十公斤左右', {
  'r2a_yunxiaoML': sil(zh('zh-CN-YunxiaoMultilingualNeural', T031b, { pitch: '+4%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2b_yunyiML': sil(zh('zh-CN-YunyiMultilingualNeural', T031b, { pitch: '+4%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2c_yunjie': sil(zh('zh-CN-YunjieNeural', T031b, { pitch: '+4%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2d_yunxi_cheerful0.7': sil(zh(YX, T031b, { style: 'cheerful', deg: 0.7, pitch: '+6%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
  'r2e_yunhao_tight': sil(zh('zh-CN-YunhaoNeural', T031b, { pitch: '+6%' }), ['Sentenceboundary-exact', 0], ['Tailing-exact', 80]),
})
export default S
