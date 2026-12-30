"""Everything the Bilibili cut of episode 5 changes, in one place.  Text patches must match the scene's own script exactly once or the build stops."""
N = 5                                                       # scenes in the episode
S = {
 1: dict(
  clips={'19': [('bleep', 0.49, 1.0)]},                                     # Son of a [bleep]
  patch={'subs.py': [(""" (AN, '他妈的！', 'Tā mā de!', '"Son of a bitch!"', toks('他妈的|tā mā de|damn it (rude) ; ！')""",
                      """ (AN, '疼死我了！', 'Téng sǐ wǒ le!', '"Son of a [beep]!"', toks('疼死|téng sǐ|hurts like crazy ; 我|wǒ|me ; 了|le|(so much) ; ！')""")]}),
 3: dict(
  voice={'11': ['怎么又是这个怪叔叔！|200|我们都到四川了！']},              # was: 变态
  patch={                                                                   # row 19 stays on the keeper: no cut to the panda's back, no lump, no plop
   'times.py': [("BACK0 = L['19'] + wt('19', '拉') - 0.12", "#"), ("LUMP = BACK0 + 0.75", "#"), ("SI20_0 = max(end('19') + 0.6, LUMP + 1.9)", "SI20_0 = end('19') + 0.6"), ("('back', BACK0), ", "")],
   'audio.py': [("plop(LUMP + 0.22, 0.2, 0.0); tok(LUMP + 0.23, 0.07, 300, 0.0); aww(LUMP + 0.55, 0.05, 1.1)", "pass"),
                ("for k_ in (0.5, 0.8, 1.25): shutter(LUMP + k_, 0.022, br.uniform(-0.6, 0.6))", "pass")],
   'subs.py': [("怎么又是这个变态！我们都到四川了！', 'Zěnme yòu shì zhège biàntài!", "怎么又是这个怪叔叔！我们都到四川了！', 'Zěnme yòu shì zhège guài shūshu!"), ("'THIS pervert again?!", "'THIS weird uncle again?!"),
               ("变态|biàntài|pervert", "怪叔叔|guài shūshu|weird uncle, strange man"), ("and craps forty times", "and poops forty times"), ("'Eat, sleep, crap.", "'Eat, sleep, poop.")]}),
 4: dict(
  voice={'17': ['我不敢动。|400|我肚子疼。']},                              # was: 一动，就出来了。
  patch={
   'times.py': [("LFACE0 = q(L['17'] + wi('17', 5) - 0.12)", "LFACE0 = q(L['17'] + wi('17', 3) - 0.12)")],
   'render.py': [("'to have diarrhoea  (拉 lā: 1st tone)'", "'an upset stomach  (拉 lā: 1st tone)'"), ("wi('17', 6)", "wi('17', 4)")],
   'audio.py': [("gurgle(L['17'] + 2.02, 0.5, 0.08, -0.1)", "gurgle(end('17') + 0.05, 0.5, 0.08, -0.1)")],
   'subs.py': [("""'"Lā" as in the runs!'""", """'"Lā" as in upset stomach!'"""), ("拉肚子|lā dùzi|to have diarrhoea", "拉肚子|lā dùzi|to have an upset stomach"),
               ("'一动……就出来了。', 'Yí dòng… jiù chūlái le.', 'If I move… it comes out.'", "'我肚子疼。', 'Wǒ dùzi téng.', 'My stomach hurts.'"),
               ("一|yí|as soon as ; 动|dòng|move ; …… ; 就|jiù|then ; 出来|chūlái|come out ; 了|le|(done) ; 。", "我|wǒ|my ; 肚子|dùzi|stomach, belly ; 疼|téng|hurts ; 。")]}),
 5: dict(                                                                   # 我干 -> 我肝: the swap list's 我赶 sounds exactly like 我敢 (both gǎn), so nothing would be left to correct
  voice={'12': ['我{肝:gan 1}！'], '13': ['是：|300|[pr -30% -15%]敢[/pr]。|500|三声。|450|{肝:gan 1}，是猪肝。']},
  patch={
   'render.py': [("dict(h='干', py='gàn', en='the F-word  (rude!)'", "dict(h='肝', py='gān', en='liver  (1st tone)'"), ("dict(h='脏话', py='zānghuà', en='swearing, dirty words'", "dict(h='猪肝', py='zhūgān', en='pork liver'"),
                 ("'to have the runs'", "'to have an upset stomach'")],
   'subs.py': [("""'我干！', 'Wǒ gàn!', "I'll f— it!  (he means 我敢 wǒ gǎn: I dare!)\"""", """'我肝！', 'Wǒ gān!', "I LIVER!  (he means 我敢 wǒ gǎn: I dare!)\""""), ("干|gàn|the F-word (he means 敢 gǎn, dare)", "肝|gān|liver (he means 敢 gǎn, dare)"),
               ("""'是“敢”。三声。“干”是脏话。', 'Shì "gǎn". Sān shēng. "Gàn" shì zānghuà.', 'It\\'s "gǎn". Third tone. "Gàn" is a swear word.'""",
                """'是“敢”。三声。“肝”是猪肝。', 'Shì "gǎn". Sān shēng. "Gān" shì zhūgān.', 'It\\'s "gǎn". Third tone. "Gān" is pork liver.'"""),
               ("干|gàn|the F-word ; ” ; 是|shì|is ; 脏话|zānghuà|swearing", "肝|gān|liver (first tone) ; ” ; 是|shì|is ; 猪肝|zhūgān|pork liver")]}),
}
