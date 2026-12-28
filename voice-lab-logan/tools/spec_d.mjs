// Transcribe the ElevenLabs takes (already in audio/) with the same Azure STT used for A to C.
const EN = [3, 8]
export default ['D', 'D2'].flatMap(v => [1, 2, 3, 4, 5, 6, 7, 8].map(n => ({ name: `${n}_${v}`, sttOnly: true, version: v, line: n, stt: EN.includes(n) ? 'en-US' : 'zh-CN' })))
