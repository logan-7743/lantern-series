// Round 0: which express-as styles do anything on these voices on this resource? Same sentence, neutral vs each style.
const H = '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="en-US">'
const zh = '<lang xml:lang="zh-CN"><prosody rate="-7%">没有。我害怕。右是哪边？</prosody></lang>', en = '<lang xml:lang="en-US">I knew that one. Here is your hat back!</lang>'
const mk = (voice, style) => H + `<voice name="${voice}">` + (style ? `<mstts:express-as style="${style}" styledegree="2">${zh}<break time="300ms"/>${en}</mstts:express-as>` : `${zh}<break time="300ms"/>${en}`) + '</voice></speak>'
const T = { 'en-US-BrianMultilingualNeural': ['', 'excited', 'sad', 'angry', 'terrified', 'cheerful', 'shouting', 'whispering'],
  'en-US-AndrewMultilingualNeural': ['', 'empathetic', 'relieved', 'angry', 'terrified', 'excited'],
  'en-US-DerekMultilingualNeural': ['', 'empathetic', 'excited', 'relieved', 'shy', 'angry'] }
export default Object.entries(T).flatMap(([v, ss]) => ss.map(s => ({ name: `${v.split('-')[2].replace('MultilingualNeural', '')}_${s || 'none'}`, ssml: mk(v, s), stt: 'zh-CN' })))
