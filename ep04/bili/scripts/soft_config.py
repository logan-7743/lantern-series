"""Everything the Bilibili cut of episode 4 changes, in one place.  Text patches must match the scene's own script exactly once or the build stops.
soft: shapes in source pixels of a drawing (see soften.py): dry = brown trace, clean = red removed, pale = part of the way back to skin."""
import os
N = 5                                                       # scenes in the episode
LIP = {'mode': 'tint', 'open': 0, 'rmin': 0.3, 'clean_lift': 0.85, 'dry_lift': 0.6, 'dry_tone': (1.06, 0.95, 0.86), 'edge_guard': 0}      # a drop on a lip: recoloured in place, so the mouth line stays
INK = (52, 22, 16)                                          # the drawings' mouth-line colour
P = 0.5                                                     # slap marks: how far back to skin
def _block(f, a, b):                                                           # the text of a scene script from a up to b
    s = open(_E + f).read(); i = s.index(a); return s[i:s.index(b, i)]
_E = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
TIMES5 = _block('scene5/scripts/times.py', "LIST0 = end('04')", 'SLIP0 = ').rstrip('\n')
SUBS5 = _block('scene5/scripts/subs.py', " (AN, '戴：帽子", " (SI, '它真的能用吗？'")
S = {
 1: dict(
  soft={
   'room_wide.png': {'pale': [[755, 384, 774, 414], [796, 376, 814, 412]], 'pale_amt': P, 'open': 0, 'then': {'clean': [[772, 398, 794, 426]], 'ref_at': [783, 418], **LIP, 'rmin': 0.2, 'ink': [((105, 60, 48), 1, [[775, 409], [784, 408], [792, 408]])]}},
   'doc_chin.png': {'pale': [[1100, 335, 1250, 510], [930, 340, 990, 425]], 'pale_amt': P,
                    'then': {'dry': [[996, 384, 1062, 441]], 'ref_at': [1015, 420], **LIP, 'then': {'clean': [[1040, 448, 1068, 482]], 'ref_at': [1020, 458], **LIP, 'ink': [(INK, 1, [[1040, 447], [1052, 451], [1064, 456], [1078, 462]])]}}},
   'logan_two.png': {'pale': [[595, 365, 682, 500], [785, 330, 880, 500]], 'pale_amt': P,
                     'then': {'dry': [[694, 424, 746, 476]], 'ref_at': [722, 455], **LIP, 'rmin': 0.17, 'then': {'clean': [[690, 470, 713, 510], [746, 470, 772, 510]], 'ref_at': [728, 484], **LIP,
                              'ink': [(INK, 1, [[683, 482], [692, 480], [702, 478], [714, 476]]), (INK, 1, [[738, 476], [748, 476.5], [760, 477], [772, 477]])]}}},
   'tape.png': {'pale': [[995, 350, 1330, 985], [270, 395, 380, 530], [480, 610, 560, 740]], 'pale_amt': P, 'edge_guard': 0, 'then': {'clean': [[925, 855, 992, 930]], 'ref_at': [985, 905], **LIP}},
   'logan_finger.png': {'pale': [[478, 370, 575, 510], [700, 330, 800, 520]], 'pale_amt': P, 'then': {'clean': [[640, 482, 676, 520]], 'ref_at': [625, 500], **LIP, 'ink': [(INK, 1, [[644, 486], [656, 485.5], [668, 485], [678, 483]])]}},
   'logan_wall.png': {'pale': [[715, 150, 748, 212], [794, 145, 830, 212]], 'pale_amt': P, 'open': 0, 'then': {'clean': [[750, 210, 791, 228]], 'ref_at': [770, 230], **LIP}},
   'pillow_yelp.png': {'pale': [[[920, 250], [1240, 250], [1240, 780], [1070, 780], [1050, 690], [920, 600]]], 'pale_amt': P, 'edge_guard': 0},
   'pillow_thumb.png': {'pale': [[500, 470, 625, 645]], 'pale_amt': P},
   'over_shoulder.png': {'pale': [[860, 310, 912, 420], [955, 300, 1085, 435]], 'pale_amt': P},
   'doc_pen.png': {'pale': [[826, 355, 900, 530], [1030, 345, 1160, 600]], 'pale_amt': P, 'then': {'clean': [[970, 556, 1010, 592]], 'ref_at': [955, 562], **LIP}}},
  patch_soft={                                                              # open-mouth patches where the drop sits lower than on the closed mouth
   'two_open': {'pale': [[595, 365, 682, 500], [785, 330, 880, 500]], 'pale_amt': P, 'then': {'dry': [[694, 420, 746, 466]], 'ref_at': [722, 455], **LIP, 'rmin': 0.17, 'then': {'clean': [[743, 498, 763, 516]], 'ref_at': [730, 507], **LIP}}},
   'fing_open': {'pale': [[478, 370, 575, 510], [700, 330, 800, 520]], 'pale_amt': P, 'then': {'clean': [[652, 508, 674, 531]], 'ref_at': [662, 537], **LIP}}},
  patch_base={'two_open': 'logan_two.png', 'fing_open': 'logan_finger.png', 'ots_open': 'over_shoulder.png', 'wall_closed': 'logan_wall.png'},
  voice={'07': ['你没事吧？']},                                            # was: 你有病。
  patch={
   'cams.py': [("'有病', 'yǒu bìng', 'to be ill', 'slang: \"you\\'re nuts\"  (rude)'", "'没事', 'méi shì', 'to be fine, all right', '你没事吧？ = \"are you all right?\"'")],
   'subs.py': [("'听懂', '关心'", "'听懂', '没事', '关心'"), ("'冰', '有病', ", "'冰', "),
               ("'……你有病。', '…Nǐ yǒu bìng.', '…There is something wrong with you.'", "'……你没事吧？', '…Nǐ méi shì ba?', '…Are you all right?'"),
               ("有病|yǒu bìng|be ill; slang: \"you\\'re nuts\" ; 。", "没事|méi shì|be all right ; 吧|ba|(I hope) ; ？")]}),
 2: dict(
  voice={'18': ['那个美国人来了，请说“不”。|250|不然，您的拳馆会有麻烦。|300|祝您生活愉快！'],      # was: 会着火
         '19': ['“麻烦”要说慢一点。客户听不清。']},                          # was: “着火”
  patch={
   'times.py': [("TICK10 = L['18'] + wt('18', '着火')", "TICK10 = L['18'] + wt('18', '麻烦')"), ("CARDZH = L['18'] + wt('18', '着火')", "CARDZH = L['18'] + wt('18', '麻烦')")],
   'render.py': [("'着火', 'zháohuǒ', 'to catch fire'", "'麻烦', 'máfan', 'trouble'"), ("'不然，您的拳馆会着火。'", "'不然，您的拳馆会有麻烦。'"),
                 ("d.textlength('不然，您的拳馆会', font=f); x1 = x0 + d.textlength('着火', font=f)", "d.textlength('不然，您的拳馆会有', font=f); x1 = x0 + d.textlength('麻烦', font=f)"),
                 ("'\"get lost!\" (rude)'", "'\"go away!\"'")],
   'subs.py': [("'滚', '着火', '惹不起'", "'滚', '麻烦', '惹不起'"),
               ("'不然，您的拳馆会着火。', 'Bùrán, nín de quánguǎn huì zháohuǒ.', 'Otherwise your gym will catch fire.'", "'不然，您的拳馆会有麻烦。', 'Bùrán, nín de quánguǎn huì yǒu máfan.', 'Otherwise your gym will have trouble.'"),
               ("会|huì|will ; 着火|zháohuǒ|catch fire", "会|huì|will ; 有|yǒu|have ; 麻烦|máfan|trouble"),
               ("'“着火”要说慢一点。客户听不清。', '\"Zháohuǒ\" yào shuō màn yìdiǎn. Kèhù tīng bu qīng.', 'Say \"catch fire\" slower. The customers can\\'t make it out.'", "'“麻烦”要说慢一点。客户听不清。', '\"Máfan\" yào shuō màn yìdiǎn. Kèhù tīng bu qīng.', 'Say \"trouble\" slower. The customers can\\'t make it out.'"),
               ("“ ; 着火|zháohuǒ|catch fire", "“ ; 麻烦|máfan|trouble"),
               ("'滚。', 'Gǔn.', 'Get out.', toks('滚|gǔn|\"get lost\" / \"roll\"", "'滚。', 'Gǔn.', 'Go away.', toks('滚|gǔn|\"go away\" / \"roll\""),
               ("toks('滚|gǔn|\"get lost\" / \"roll\" ; ？ ; 肩滚|jiān gǔn|shoulder roll ; 的|de|as in ; 滚|gǔn|roll", "toks('滚|gǔn|\"go away\" / \"roll\" ; ？ ; 肩滚|jiān gǔn|shoulder roll ; 的|de|as in ; 滚|gǔn|roll"),
               ("你|nǐ|you ; 滚|gǔn|\"get lost\" / \"roll\"", "你|nǐ|you ; 滚|gǔn|\"go away\" / \"roll\"")]}),
 3: dict(
  replace={'thumb1_ep03s3_logan_sit.png': 'ep03/bili/gen/scene3/logan_sit.png', 'thumb2_ep03s5_logan_nog.png': 'ep03/bili/gen/scene5/logan_nog.png'},   # the drafts folder shows two Ep 3 stills: use the softened ones
  patch={
   'cams.py': [("bw=((768, 512, 1.0), (745, 520, 1.06))", "bw=((735, 200, 2.25), (735, 196, 2.33))")],      # row 19: the owner's face only, looking at the sky
   'render.py': [("        if 0 <= t - th < 0.45: img = emph_marks(img, *pt(M, *BUCKET_PT), 60 * M[0, 0], t, 0.9, col=(1, 1, 1))", "        pass")],
   'audio.py': [("add(sp.astype(np.float32) * g * 0.75, t0 + d * 0.7, 1, pan)", "pass                                    # no splash in the soft cut"),
                ("retch(RETCH, 0.2, -0.25, 1.0); retch(RETCH + 1.05, 0.16, -0.25, 0.8)", "retch(RETCH, 0.11, -0.25, 1.0); retch(RETCH + 1.05, 0.09, -0.25, 0.8)")]}),
 5: dict(                                                                   # rows 5 to 7 (the "安全……" list) are cut: her correction goes straight to 它真的能用吗？
  patch={
   'times.py': [(TIMES5, "TWO8_0 = max(end('04') + 0.5, CARDD + 2.8); INN0 = TWO8_0    # rows 5-7 cut\nCARDD_END = TWO8_0\nL['08'] = TWO8_0 + 0.3"),
                ("('list', LIST0), ('read', READ0), ('list2', LIST2_0),\n         ('palm', PALM0), ('hat', HAT0), ('inn', INN0), ", "\n         ")],
   'audio.py': [("for i, ti in enumerate(ITEMS): keytick(ti, 0.03, 0.3); tickup(ti + 0.02, i)", "pass"), ("whap(PALM0 + 0.08, 0.2, 0.0); thud(PALM0 + 0.09, 0.35, 0.0)", "pass"),
                ("whoosh(HAT0, 0.28, 0.04, 400, 4000, 0.3)", "pass"), ("ding(HATDONE, 0.04); pop(CARDHAT, 0.08, -0.3); twinkle(INN0 + 0.2, 0.012, 4)", "pass"),
                ("place(SC.st_comedy(PALM0 - ARMS0, {'bpm': 104}, {}), ARMS0, PALM0 - ARMS0 + 0.08, D_LVL - 11.5, fade_in=0.3, end='cut')", "place(SC.st_comedy(TWO8_0 - ARMS0, {'bpm': 104}, {}), ARMS0, TWO8_0 - ARMS0 - 0.1, D_LVL - 11.5, fade_in=0.3, end='ring', tail=0.3)")],
   'subs.py': [(SUBS5, "")],
   'render.py': [("('有病', 'yǒu bìng', 'sick; \"you\\'re nuts\"')", "('没事', 'méi shì', 'to be all right')"), ("('滚', 'gǔn', 'get lost'), ('着火', 'zháohuǒ', 'on fire')", "('滚', 'gǔn', 'go away; to roll'), ('麻烦', 'máfan', 'trouble')")]}),
}
