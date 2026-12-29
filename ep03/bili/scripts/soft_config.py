# Bilibili soft cut: what is softened, keyed by drawing filename ("sceneN/<path under gen/>").  Shapes are source pixels of the 1536x1024 drawing:
# a rect [x0, y0, x1, y1] or a polygon [[x, y], ...].  See soften.py for what dry / clean / pale do.  A drawing that is replaced upstream keeps its
# entry as long as the face stays where it was; if a redraw moves the face, re-measure (scripts/try.py shows the before/after pair).
SMALL = {'open': 0, 'line': 0.26, 'grow': 1, 'dry_amt': 0.6}      # small faces: a streak is 2-3 px wide and the line art is brown, not black
MID = {'open': 0, 'line': 0.22}                                    # mid-size faces
TINT = {'mode': 'tint', 'open': 0}                                     # recolour in place, no fill: bared teeth and very small faces
SOFT = {
 # ---------------------------------------------------------------- scene 3  (open: 0 on small faces, where a streak is only 2-3 px wide)
 'scene3/logan_car.png':    {'clean': [[798, 190, 862, 258]], 'pale': [[850, 180, 890, 238], [788, 172, 812, 202]], **TINT},
 'scene3/logan_touch.png':  {'dry': [[770, 435, 850, 492]], 'clean': [[760, 492, 885, 625]], 'pale': [[865, 320, 972, 530]]},
 'scene3/logan_thumbs.png': {'dry': [[748, 392, 802, 446]], 'clean': [[745, 446, 825, 545]], 'pale': [[840, 300, 945, 470]]},
 'scene3/logan_sit.png':    {'dry': [[1008, 228, 1032, 252]], 'clean': [[1000, 250, 1060, 318]], 'pale': [[962, 205, 1002, 265], [1045, 180, 1095, 262]], **TINT},
 'scene3/logan_yell.png':   {'dry': [[826, 388, 860, 424]], 'clean': [[798, 424, 872, 490]], 'pale': [[715, 305, 805, 450], [890, 350, 925, 400]]},
 'scene3/logan_flat.png':   {'dry': [[785, 165, 832, 193]], 'clean': [[776, 193, 842, 258]], 'pale': [[742, 140, 782, 210], [836, 135, 880, 210]], **TINT},
 # ---------------------------------------------------------------- scene 5
 'scene5/logan_nog.png':    {'dry': [[812, 432, 885, 492]], 'clean': [[800, 490, 925, 628]], 'pale': [[680, 395, 790, 515], [915, 340, 1035, 545]]},
 'scene5/logan_on.png':     {'dry': [[797, 455, 862, 507]], 'clean': [[790, 505, 890, 628]], 'pale': [[675, 385, 770, 530], [892, 380, 990, 550]]},
 'scene5/logan_tissue.png': {'dry': [[605, 465, 668, 492]], 'clean': [[600, 520, 730, 680]], 'pale': [[470, 445, 580, 585], [715, 355, 812, 480]], 'then': {'clean': [[600, 545, 730, 680]], 'open': 0, 'line': 0.2, 'grow': 1}},   # second pass: the spatter dots on his chin
 'scene5/logan_phone.png':  {'dry': [[760, 296, 803, 328]], 'clean': [[755, 326, 825, 412]], 'pale': [[690, 255, 748, 360], [826, 222, 885, 345]], **TINT},
 'scene5/siyu_tissue.png':  {'dry': [[545, 288, 565, 316]], 'clean': [[538, 316, 592, 368]], 'pale': [[462, 250, 522, 342], [596, 245, 618, 288]], **TINT},
 'scene5/stand.png':        {'dry': [[594, 238, 628, 262]], 'clean': [[588, 262, 640, 335]], 'pale': [[520, 200, 572, 282], [645, 185, 672, 270]], **TINT},
 # ---------------------------------------------------------------- scene 4 (v2 picks in render.py: KEYS + CAND).  大山's maroon tracksuit and flushed face sit right
 # beside Logan's face in most of these: shapes stop short of them, and soften.py's edge guard refuses any big red area that runs out of a shape.
 'scene4/wipe.png':         {'dry': [[845, 445, 910, 482]], 'clean': [[835, 482, 915, 522]], 'pale': [[765, 330, 835, 480], [925, 385, 1090, 512]],
                             'then': {'pale': [[790, 512, 1030, 660]], 'pale_amt': 0.8, 'edge_guard': 0}},      # the smear on the back of his hand
 'scene4/logan_close.png':  {'dry': [[750, 598, 860, 690]], 'clean': [[[740, 690], [910, 690], [910, 850], [880, 872], [760, 872], [740, 850]]],
                             'pale': [[[600, 470], [720, 470], [720, 740], [640, 740], [600, 640]], [925, 420, 1110, 760]], 'edge_guard': 0},
 'scene4/dashan_face.png':  {'skin': {'shapes': [[0, 0, 1536, 1024]], 'amt': 0.9}},                 # the choke close-up: purple -> flushed red-brown
 'scene4/stance.png':       {'clean': [[1048, 183, 1082, 232]], 'pale': [[1022, 150, 1048, 200], [1082, 145, 1118, 205]], **TINT},
 'scene4/pillar.png':       {'clean': [[398, 148, 440, 222]], 'pale': [[332, 140, 395, 205]], **TINT},
 'scene4/down.png':         {'clean': [[1120, 243, 1156, 292]], 'pale': [[1108, 240, 1126, 268], [1150, 240, 1168, 268]], **TINT},
 'scene4/cand/ins_duck.png': {'dry': [[728, 508, 792, 538]], 'clean': [[720, 538, 805, 595]], 'pale': [[640, 455, 715, 565], [785, 470, 825, 550]], **TINT},
 'scene4/cand/drag_C.png':  {'clean': [[500, 395, 535, 420]], 'pale': [[465, 370, 510, 410]], **TINT},
 'scene4/cand/back_D.png':  {'clean': [[[828, 160], [872, 160], [872, 212], [850, 220], [828, 205]]], 'pale': [[818, 120, 834, 165], [874, 145, 920, 205]], **TINT},
 'scene4/cand/back_B.png':  {'clean': [[822, 135, 868, 167]], 'pale': [[803, 100, 822, 140], [853, 120, 900, 170]], **TINT},
 'scene4/cand/ins_run2.png': {'pale': [[490, 120, 528, 172]], **TINT},
 'scene4/cand/ins_grit.png': {'dry': [[760, 660, 900, 738]], 'clean': [[700, 738, 1020, 1024]], 'pale': [[555, 505, 705, 745], [995, 400, 1235, 775]], **TINT, 'tint_sigma': 9},
 'scene4/cand/seq_fight.png': {'dry': [[1115, 430, 1180, 452]], 'clean': [[1095, 450, 1200, 560]], 'pale': [[1055, 330, 1100, 470], [1185, 390, 1290, 480]], **TINT},
 'scene4/cand/rnc_C.png':   {'clean': [[852, 252, 915, 300]], 'pale': [[832, 205, 850, 245], [915, 215, 965, 275]], **TINT},
 'scene4/cand/rnc_G.png':   {'dry': [[965, 345, 1020, 368]], 'clean': [[940, 366, 1050, 440]], 'pale': [[900, 270, 960, 360], [1040, 290, 1130, 400]], **TINT},
 'scene4/cand/rnc_J.png':   {'pale': [[350, 310, 500, 440]]},
 'scene4/cand/knees_B.png': {'clean': [[832, 176, 870, 230]], 'pale': [[810, 160, 832, 200], [865, 135, 895, 195]], **TINT},
}
# mouth / blink patches (gen/layers/<name>.png + .txt offset) that sit over a softened area: softened as part of their base drawing
PATCH_BASE = {
 'scene3/touch_open': 'scene3/logan_touch.png', 'scene3/thumbs_open': 'scene3/logan_thumbs.png', 'scene3/yell_open': 'scene3/logan_yell.png',
 'scene5/on_open': 'scene5/logan_on.png', 'scene5/lphone_open': 'scene5/logan_phone.png', 'scene5/stand_lopen': 'scene5/stand.png', 'scene5/stand_sclosed': 'scene5/stand.png',
 'scene4/lcl_open': 'scene4/logan_close.png',
}

# ------------------------------------------------------------------------------------------------ captions and cards (audio is never changed)
# Scenes with no blood and no caption swap: the soft cut is the full cut (build_scene.sh links to it).
PASSTHROUGH = {1, 2}
# On-screen caption swaps, keyed by scene number then by the Chinese line as it stands in the scene's own subs JSON.  tokens: "汉字|pinyin|gloss ; ..."
CAPTION_SWAPS = {
 3: {
  '不是面！是蛋！踢他的蛋！': {
      'zh': '不是面！是要害！踢他的要害！', 'py': 'Bú shì miàn! Shì yàohài! Tī tā de yàohài!', 'en': 'Not noodles! His weak spot! Kick his weak spot!',
      'tokens': '不是|bú shì|not ; 面|miàn|noodles ; ！ ; 是|shì|it is ; 要害|yàohài|weak spot, vital point ; ！ ; 踢|tī|kick ; 他的|tā de|his ; 要害|yàohài|weak spot, vital point ; ！',
      'targets': ['要害'], 'untarget': ['蛋']},
  '铁裆功。练了十年。': {
      'zh': '铁裆功。练了十年。', 'py': 'Tiědānggōng. Liàn le shí nián.', 'en': 'Iron Body kung fu, the below-the-belt kind. Ten years of training.',
      'tokens': '铁裆功|tiědānggōng|"iron body" kung fu, below the belt ; 。 ; 练|liàn|train ; 了|le|(for) ; 十|shí|ten ; 年|nián|years ; 。'},
  '老板会杀了我们的。': {
      'zh': '老板不会放过我们的。', 'py': 'Lǎobǎn bú huì fàngguò wǒmen de.', 'en': "The boss won't let us off for this.",
      'tokens': '老板|lǎobǎn|boss ; 不会|bú huì|will not ; 放过|fàngguò|let off, spare ; 我们|wǒmen|us ; 的|de|(for sure) ; 。'},
 },
}
# Card text drawn by the scene's render.py: exact source text -> replacement.  Each must occur exactly once or the build stops (upstream changed).
RENDER_SWAPS = {
 3: [("word_card(0, 0, 760, '蛋', 'dàn', 'egg', hsz=120, h=210, en2='slang: balls (rude)')",
      "word_card(0, 0, 760, '要害', 'yàohài', 'weak spot', hsz=120, h=210, en2='(a vital point)')"),
     ("'tiědānggōng', '\"iron crotch\" kung fu', hsz=96, h=210, en2='(a real stunt art)')",
      "'tiědānggōng', '\"iron body\" kung fu', hsz=96, h=210, en2='(below the belt; a real stunt art)')")],
 4: [("tint = np.concatenate([lum * 1.04 + 0.02, lum * 0.62, lum * 0.74], 2)",          # the code grade that keeps 大山 purple after the close-up
      "tint = np.concatenate([lum * 1.16 + 0.02, lum * 0.70, lum * 0.56], 2)")],         # -> a flushed red-brown at the same lightness
 5: [("('蛋', 'dàn', 'egg; slang: balls')", "('要害', 'yàohài', 'weak spot, vital point')")],          # the end card's gold-word list
}
# Python-level tweaks applied to a scene's render namespace after it has loaded and before it draws (ns = the module's globals).
def _hook4(ns):
    """the choke, softened: no push in on the rolled eyes.  Timing, order and every other shot are untouched.
       face2 (was a closer framing of the face as the eyes go) -> the same wide framing as the shot before it, still drifting in a little;
       eyer  (was an extreme close-up of the rolled eyes)      -> his hands slackening on the sleeve (the framing of the 'hands' insert), dimming the same way."""
    C, FN, IM = ns.get('C'), ns.get('FN'), ns.get('IM')
    if not (C and FN and IM) or 'face' not in C: print('  hook4: camera table not found, choke shots left as upstream'); return
    if 'face2' in C: C['face2'] = ((768, 480, 1.06), (768, 474, 1.10))
    if 'eyer' in FN and 'hands' in C and 'lock_fl' in IM:
        view, vig, shot_end = ns['view'], ns['vig'], ns['shot_end']
        def S_eyer_soft(t, t0):
            u = (t - t0) / max(0.05, shot_end('eyer') - t0); a = C['hands'][1]
            img, M = view(IM['lock_fl'], a[0], a[1] + 6 * u, a[2] * (1.0 - 0.04 * u))          # a slow ease back from where the hands insert ended
            return vig(img * (1 - 0.25 * u), 0.85 + 0.6 * u)                                    # the lights go down for him, as in the full cut
        FN['eyer'] = S_eyer_soft
    else: print('  hook4: eyer / hands / lock_fl not found, eye close-up left as upstream')
HOOKS = {4: _hook4}
