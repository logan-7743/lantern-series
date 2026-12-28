// Control: Andrew with exactly the version-A settings on the lines where the acted C take lost words, to tell voice from acting.
import all from './spec.mjs'
export default all.filter(x => x.version === 'A' && [1, 5, 6, 7].includes(x.line)).map(x => ({ ...x, name: `${x.line}_Cplain`, version: 'Cplain', voice: 'en-US-AndrewMultilingualNeural', ssml: x.ssml.replace('BrianMultilingualNeural', 'AndrewMultilingualNeural') }))
