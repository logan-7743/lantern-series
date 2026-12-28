// Round 0b: is Andrew deterministic (none twice), and do styles NOT in its list do anything?
const H = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US">'
const zh = '<lang xml:lang="zh-CN"><prosody rate="-7%">没有。我害怕。右是哪边？</prosody></lang>', en = '<lang xml:lang="en-US">I knew that one. Here is your hat back!</lang>'
const mk = (voice, style) => H + `<voice name="${voice}">` + (style && !style.startsWith('none') ? `<mstts:express-as style="${style}" styledegree="2">${zh}<break time="300ms"/>${en}</mstts:express-as>` : `${zh}<break time="300ms"/>${en}`) + (style === 'none2' ? '<!-- again -->' : '') + '</voice></speak>'
const T = { 'en-US-AndrewMultilingualNeural': ['none2', 'sad', 'cheerful', 'shouting', 'whispering', 'fearful', 'depressed', 'unfriendly', 'notarealstyle'], 'en-US-DerekMultilingualNeural': ['sad', 'whispering'] }
export default Object.entries(T).flatMap(([v, ss]) => ss.map(s => ({ name: `${v.split('-')[2].replace('MultilingualNeural', '')}_${s}`, ssml: mk(v, s), stt: 'zh-CN' })))
