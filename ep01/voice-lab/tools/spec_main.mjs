// Main experiment: per line, "0current" (exact SSML the scene scripts use today) + variants.
import { readFileSync } from 'node:fs'
import { zh, seg, logan, en, HDR } from './ssml.mjs'
const E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
const J = Object.assign({}, ...['audio', 'scene3/audio', 'scene4/audio', 'scene5/audio'].map(d => JSON.parse(readFileSync(E + d + '/lines.json', 'utf8'))))
const cur = id => J[id].ssml
const BR = 'en-US-BrianMultilingualNeural', AN = 'en-US-AndrewMultilingualNeural', DK = 'en-US-DerekMultilingualNeural', DVM = 'en-US-DavisMultilingualNeural', BRHD = 'en-US-Brian:DragonHDLatestNeural'
const XC = 'zh-CN-XiaochenNeural', XCF = 'zh-CN-Xiaochen:DragonHDFlashLatestNeural', XCHD = 'zh-CN-Xiaochen:DragonHDLatestNeural', XX = 'zh-CN-XiaoxiaoNeural', XXF = 'zh-CN-Xiaoxiao:DragonHDFlashLatestNeural', XYF = 'zh-CN-Xiaoyi:DragonHDFlashLatestNeural', XM = 'zh-CN-XiaomoNeural'
const YJ = 'zh-CN-YunjianNeural', YZ = 'zh-CN-YunzeNeural', BO = 'zh-CN-Bo:MAI-Voice-2.1', YH = 'zh-CN-Yunhan:DragonHDFlashLatestNeural', YF = 'zh-CN-YunfengNeural', YFF = 'zh-CN-Yunfeng:DragonHDFlashLatestNeural'
const YXF = 'zh-CN-Yunxi:DragonHDFlashLatestNeural', YX = 'zh-CN-YunxiNeural', YE = 'zh-CN-YunyeNeural', FAN = 'zh-CN-Yunfan:DragonHDLatestNeural', FANM = 'zh-CN-YunfanMultilingualNeural', YHAO = 'zh-CN-YunhaoNeural', YJF = 'zh-CN-Yunjie:DragonHDFlashLatestNeural'
const DVHD = 'en-US-Davis:DragonHDLatestNeural', DV = 'en-US-DavisNeural', ETH = 'en-US-Ethan:MAI-Voice-2.1', LB = 'zh-CN-liaoning-YunbiaoNeural'
const S = []; const add = (line, who, stt, expect, vs) => Object.entries(vs).forEach(([k, ssml]) => S.push({ name: `${line}_${who}__${k}`, line, who, stt, expect, ssml }))

// ---------- LOGAN ----------
const T037 = '[en]Ummm...[/en]|300|雷总您好，|200|我们是灯笼AI。|400|我们|500|需要{tou 2 zi 5|头子}！'
add('037', 'logan', 'zh-CN', '雷总您好我们是灯笼AI我们需要头子', {
  '0current': cur('037'),
  '1brian_ph-zi5': logan(BR, T037),
  '2brian_ph-zi5_slow': logan(BR, T037, { zrate: '-14%' }),
  '3andrew_ph-zi5': logan(AN, T037),
  '4derek_shy_ph-zi5': logan(DK, T037, { style: 'shy' }),
  '5davisML_funny_ph-zi5': logan(DVM, T037, { style: 'funny' }),
  '6brianHD_ph-zi5': logan(BRHD, T037),
})
const T026a = '听懂了！没问题！', T026b = '我现在要死了。'
const two = (v, o1, o2, o = {}) => HDR('en-US') + `<voice name="${v}">` + (o.style1 ? `<mstts:express-as style="${o.style1}">` : '') + `<lang xml:lang="zh-CN"><prosody ${o1}>${T026a}</prosody></lang>` + (o.style1 ? '</mstts:express-as>' : '') + `<break time="${o.gap || 700}ms"/><lang xml:lang="zh-CN"><prosody ${o2}>${T026b}</prosody></lang></voice></speak>`
add('026', 'logan', 'zh-CN', '听懂了没问题我现在要死了', {
  '0current': cur('026'),
  '1brian_up-then-drained': two(BR, 'rate="+8%" pitch="+8%"', 'rate="-22%" pitch="-10%" volume="-15%"'),
  '2andrew_up-then-drained': two(AN, 'rate="+8%" pitch="+8%"', 'rate="-22%" pitch="-10%" volume="-15%"'),
  '3derek_excited-then-drained': two(DK, 'rate="+6%" pitch="+4%"', 'rate="-22%" pitch="-10%" volume="-15%"', { style1: 'excited' }),
  '4brianHD_up-then-drained': two(BRHD, 'rate="+8%"', 'rate="-22%"'),
})
add('032c', 'logan', 'zh-CN', '听懂了', {
  '0current': cur('032c'),
  '1brian_period_up': logan(BR, '听懂了。', { zrate: '+6%', zpitch: '+10%' }),
  '2brian_bang_up': logan(BR, '听懂了！', { zrate: '+6%', zpitch: '+10%' }),
  '3brian_ph-le5': logan(BR, '{ting 1 dong 3 le 5|听懂了}！', { zrate: '+4%' }),
  '4derek_excited': logan(DK, '听懂了！', { style: 'excited', zrate: '+4%' }),
  '5andrew_bang': logan(AN, '听懂了！', { zrate: '+4%' }),
  '6brianHD': logan(BRHD, '听懂了！', { noPros: true }),
})
add('100', 'logan', 'zh-CN', '你好我要病很多很多病', {
  '0current': logan(BR, '你好！|200|我要病！|300|很多很多病！'),
  '1brian_ph-bing4': logan(BR, '你好！|200|我要{bing 4|病}！|300|很多很多{bing 4|病}！'),
  '2brian_ph-bing4_split': logan(BR, '你好！|200|我要|250|{bing 4|病}！|300|很多很多|200|{bing 4|病}！'),
  '3andrew_ph-bing4': logan(AN, '你好！|200|我要{bing 4|病}！|300|很多很多{bing 4|病}！'),
  '4derek_excited_ph-bing4': logan(DK, '你好！|200|我要{bing 4|病}！|300|很多很多{bing 4|病}！', { style: 'excited' }),
})
add('073', 'logan', 'zh-CN', '抱退', {
  '0current': cur('073'),
  '1brian_ph-tui4': logan(BR, '抱|500|{tui 4|退}？', { zrate: '-10%' }),
  '2brian_ph-tui4_ma': logan(BR, '{bao 4|抱}|450|{tui 4|退}？', { zrate: '-10%' }),
  '3andrew_ph-tui4': logan(AN, '抱|500|{tui 4|退}？', { zrate: '-10%' }),
})
// ---------- 丝雨 ----------
const T041 = '他想说“{tou 2 zi 1|投资}”，|200|{tou 2 zi 1|投资}。|350|不是“{tou 2 zi 5|头子}”。'
add('041', 'siyu', 'zh-CN', '他想说投资投资不是头子', {
  '0current': cur('041'),
  '1xiaochen_ph': zh(XC, T041),
  '2xiaochen_ph_slowkey': seg(XC, [['他想说“{tou 2 zi 1|投资}”，'], [150], ['{tou 2 zi 1|投资}。', { rate: '-18%' }], [300], ['不是“{tou 2 zi 5|头子}”。', { rate: '-8%', pitch: '-4%' }]]),
  '3xiaochenFlash_ph': zh(XCF, T041),
  '4xiaochenHD_ph': zh(XCHD, T041),
  '5xiaoyiFlash_strict_ph': zh(XYF, T041, { style: 'strict' }),
  '6xiaoxiao_calm_ph': zh(XX, T041, { style: 'calm' }),
})
add('058c', 'siyu', 'zh-CN', '他说他要打败你应该是吧', {
  '0current': cur('058c'),
  '1xiaochen_drop2nd': seg(XC, [['他说他要打败你。', { rate: '-2%' }], [650], ['应该是吧。', { rate: '-14%', pitch: '-6%', volume: '-10%' }]]),
  '2xiaochenFlash': zh(XCF, '他说他要打败你。|650|应该是吧。'),
  '3xiaochenHD': zh(XCHD, '他说他要打败你。|650|应该是吧。'),
  '4xiaoyiFlash_complaining': zh(XYF, '他说他要打败你。|650|应该是吧。', { style: 'complaining' }),
  '5xiaoxiao_calm_drop2nd': seg(XX, [['他说他要打败你。', { style: 'calm' }], [650], ['应该是吧。', { style: 'calm', rate: '-12%', pitch: '-5%' }]]),
})
const T055 = '打！|200|一定要打！|300|这个视频会火！'
add('055', 'siyu', 'zh-CN', '打一定要打这个视频会火', {
  '0current': cur('055'),
  '1xiaochen_livecommercial': zh(XC, T055, { style: 'livecommercial', deg: 1.8, rate: '+8%', pitch: '+4%' }),
  '2xiaochenFlash_live-commercial': zh(XCF, T055, { style: 'live-commercial', rate: '+6%' }),
  '3xiaochenFlash_cheerful': zh(XCF, T055, { style: 'cheerful', rate: '+6%' }),
  '4xiaoxiao_excited': zh(XX, T055, { style: 'excited', deg: 2, rate: '+6%' }),
  '5xiaoxiaoFlash_excited': zh(XXF, T055, { style: 'excited', rate: '+6%' }),
  '6xiaochenHD': zh(XCHD, T055, { rate: '+6%' }),
})
const T045 = '家人们|350|他好像有兴趣了。'
add('045a', 'siyu', 'zh-CN', '家人们他好像有兴趣了', {
  '0current': cur('045a'),
  '1xiaochen_soft': zh(XC, T045, { rate: '-6%', pitch: '-6%', volume: '-18%' }),
  '2xiaoxiao_whispering': zh(XX, T045, { style: 'whispering', deg: 1.5 }),
  '3xiaoxiaoFlash_whispering': zh(XXF, T045, { style: 'whispering' }),
  '4xiaochenFlash_soft': zh(XCF, T045, { rate: '-6%', volume: '-18%' }),
})
// ---------- 雷总 ----------
const T049 = '可是|450|我不跟不练的人做生意。|400|一个美国书呆子，|200|要给我的拳馆做AI？|400|你懂MMA吗？'
const s049 = (v, a, b, c) => seg(v, [['可是|400|我不跟不练的人做生意。', a], [400], ['一个美国书呆子，|150|要给我的拳馆做AI？', b], [400], ['你懂MMA吗？', c]])
add('049', 'lei', 'zh-CN', '可是我不跟不练的人做生意一个美国书呆子要给我的拳馆做AI你懂MMA吗', {
  '0current': cur('049'),
  '1yunjian_serious-disgruntled-angry': s049(YJ, { style: 'serious', deg: 1.5, rate: '-6%', pitch: '-6%' }, { style: 'disgruntled', deg: 2, rate: '+2%', pitch: '-2%' }, { style: 'angry', deg: 1.6, rate: '-4%', pitch: '-4%' }),
  '2yunjian_disgruntled2': zh(YJ, T049, { style: 'disgruntled', deg: 2, rate: '-2%', pitch: '-6%' }),
  '3yunze_older_disgruntled': s049(YZ, { style: 'serious', deg: 1.5, role: 'OlderAdultMale', rate: '-4%' }, { style: 'disgruntled', deg: 2, role: 'OlderAdultMale' }, { style: 'angry', deg: 1.5, role: 'OlderAdultMale', rate: '-4%' }),
  '4bo_mai_angry': zh(BO, T049, { style: 'angry' }),
  '5yunhanFlash_serious': zh(YH, T049, { style: 'serious' }),
})
const T090 = '哈哈哈哈！|250|我喜欢这个美国人！'
add('090', 'lei', 'zh-CN', '哈哈哈哈我喜欢这个美国人', {
  '0current': zh(YJ, T090, { rate: '+4%', pitch: '-2%' }),
  '1yunjian_cheerful2': zh(YJ, T090, { style: 'cheerful', deg: 2, rate: '+4%', pitch: '-6%' }),
  '2yunjian_sports-excited': zh(YJ, T090, { style: 'sports-commentary-excited', deg: 1.6, pitch: '-6%' }),
  '3yunjian_laugh-seg': seg(YJ, [['哈！哈！哈！哈！', { style: 'cheerful', deg: 2, rate: '+25%', pitch: '-4%' }], [200], ['我喜欢这个美国人！', { style: 'cheerful', deg: 2, rate: '+2%', pitch: '-6%' }]]),
  '4yunze_older_cheerful': zh(YZ, T090, { style: 'cheerful', deg: 2, role: 'OlderAdultMale' }),
  '5bo_mai_joyful': zh(BO, T090, { style: 'joyful' }),
  '6yunfanHD_laughter-tag': zh(FAN, '[laughter]|150|我喜欢这个美国人！'),
  '7yunhanFlash_cheerful': zh(YH, T090, { style: 'cheerful' }),
})
const T080 = '阿彪！|150|起来！|200|膝盖！'
add('080', 'lei', 'zh-CN', '阿彪起来膝盖', {
  '0current': cur('080'),
  '1yunjian_angry2_up': zh(YJ, T080, { style: 'angry', deg: 2, rate: '+12%', pitch: '+6%', volume: '+20%' }),
  '2yunjian_sports-excited2': zh(YJ, T080, { style: 'sports-commentary-excited', deg: 2, rate: '+6%', volume: '+20%' }),
  '3bo_mai_shouting': zh(BO, T080, { style: 'shouting' }),
  '4yunhanFlash_angry': zh(YH, T080, { style: 'angry', rate: '+8%' }),
})
// ---------- 阿彪 ----------
const T058b = '打开？|300|像开门那样？'
add('058b', 'biao', 'zh-CN', '打开像开门那样', {
  '0current': cur('058b'),
  '1yunfeng_pitchstep': seg(YF, [['打开？', { pitch: '+8%', rate: '-6%' }], [300], ['像开门', { rate: '-4%' }], ['那样？', { pitch: '+14%', rate: '-10%' }]]),
  '2yunfeng_particle-a': zh(YF, '打开？|300|像开门那样啊？', { rate: '-4%', pitch: '-3%' }),
  '3yunfengFlash': zh(YFF, T058b),
  '4bo_mai_confused': zh(BO, T058b, { style: 'confused' }),
  '5yunhanFlash_curious': zh(YH, T058b, { style: 'curious' }),
  '6yunxiFlash_chat': zh(YXF, T058b, { style: 'chat' }),
  '7yunye_embarrassed': zh(YE, T058b, { style: 'embarrassed', deg: 1.5, pitch: '-6%' }),
  '8yunfeng_ph-rise': zh(YF, '打开？|300|像开门{na 4 yang 2|那样}？', { rate: '-4%', pitch: '-3%' }),
})
// ---------- spies ----------
const T031a = '|150|weights？|250|权重？|300|还是|350|体重？'
add('031a', 'pang', 'zh-CN', 'weights权重还是体重', {
  '0current': cur('031a'),
  '1yunfanHD_temp0.6': zh(FAN, T031a, { rate: '-6%', params: 'temperature=0.6' }),
  '2yunfanML': zh(FANM, '|150|[en]weights[/en]？|250|权重？|300|还是|350|体重？', { rate: '-6%', enLang: true }),
  '3yunhanFlash_curious': zh(YH, T031a, { style: 'curious' }),
  '4yunze_senior': zh(YZ, T031a, { role: 'SeniorMale', style: 'calm', rate: '-6%' }),
  '5bo_mai_confused': zh(BO, T031a, { style: 'confused' }),
})
const T030 = '记下来：|200|美国人能看见未来。|400|很危险。'
add('030', 'pang', 'zh-CN', '记下来美国人能看见未来很危险', {
  '0current': cur('030'),
  '1yunfanHD_temp0.6': zh(FAN, T030, { rate: '-6%', params: 'temperature=0.6' }),
  '2yunfanML': zh(FANM, T030, { rate: '-6%' }),
  '3yunhanFlash_serious': zh(YH, T030, { style: 'serious' }),
  '4yunze_serious': seg(YZ, [['记下来：|200|美国人能看见未来。', { style: 'serious', deg: 1.5, rate: '-6%' }], [400], ['很危险。', { style: 'serious', deg: 2, rate: '-16%', pitch: '-6%' }]]),
})
const T031b = '体重吧。|300|我看|400|八十公斤左右。'
add('031b', 'shou', 'zh-CN', '体重吧我看八十公斤左右', {
  '0current': cur('031b'),
  '1yunxiFlash_chat': zh(YXF, T031b, { style: 'chat' }),
  '2yunjieFlash': zh(YJF, T031b),
  '3yunxi_chat_boy': zh(YX, T031b, { style: 'chat', pitch: '+6%' }),
  '4yunhao_seg': seg(YHAO, [['体重吧。', { pitch: '+6%', rate: '+4%' }], [300], ['我看|350|八十公斤左右。', { pitch: '+6%', rate: '-6%' }]]),
})
const T031 = "I don't care about the American.|350|I want the MODEL.|400|Get me its weights."
add('031', 'rex', 'en-US', "I don't care about the American. I want the model. Get me its weights.", {
  '0current': cur('031'),
  '1davisHD_temp0.5': en(DVHD, T031, { rate: '-12%', params: 'temperature=0.5' }),
  '2davis_unfriendly': en(DV, T031, { style: 'unfriendly', deg: 1.6, rate: '-12%', pitch: '-8%' }),
  '3davis_whispering': en(DV, T031, { style: 'whispering', deg: 1.3, rate: '-10%', pitch: '-6%' }),
  '4ethan_mai_determined': en(ETH, T031, { style: 'determined', rate: '-10%' }),
  '5davisHD_whisper-tag': en(DVHD, "[whispering] I don't care about the American.|350|I want the MODEL.|400|Get me its weights.", { rate: '-12%' }),
})
// ---------- 面馆老板 ----------
add('026a', 'boss', 'zh-CN', '啊要不要叫救护车', {
  '0current': cur('026a'),
  '1yunbiao_slower-key': seg(LB, [['啊？！', { rate: '+8%', pitch: '+8%' }], [150], ['要不要叫', { rate: '+6%', pitch: '+6%' }], ['救护车？！', { rate: '-8%', pitch: '+6%' }]]),
  '2yunbiao_plain': zh(LB, '啊？！|150|要不要叫救护车？！', { pitch: '+4%' }),
})
export default S
