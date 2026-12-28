# Measured on the finished keys (source px of each 1536x1024 drawing).  CAM[shot] = (start, end) camera: (centre x, centre y, zoom).  exec'd by render.py.
CAM.update({
    'car': ((768, 470, 1.0), (810, 380, 1.18)),
    'touch': ((800, 430, 1.08), (805, 415, 1.17)),
    'fat': ((296, 300, 2.6), (296, 660, 2.6)),          # a tilt from the raised finger down to his face (the cars behind him stay out of frame)
    'fat2': ((330, 700, 2.45), (332, 704, 2.55)),
    'scan': ((800, 375, 1.3), (800, 365, 1.36)),        # framed above the parked cars
    'thumbs': ((768, 440, 1.05), (775, 425, 1.12)),
    'sit': ((790, 432, 1.0), (880, 400, 1.14)),
    'yell': ((800, 512, 1.0), (830, 500, 1.08)),
    'kick': ((768, 520, 1.0), (768, 470, 1.1)),
    'flat': ((768, 440, 1.05), (768, 330, 1.35)),
    'puck': ((700, 560, 1.05), (640, 580, 1.2)),
    'pinch': ((760, 512, 1.0), (735, 525, 1.12)),
    'disc': ((768, 512, 1.0), (770, 505, 1.1)),
    'siyu03': ((768, 470, 1.0), (770, 440, 1.1)),
    'siyu11': ((775, 430, 1.25), (775, 420, 1.32)),
})
PTS.update({
    'palm_c': (768, 500), 'car_glass': (850, 190), 'fat_tip': (288, 180), 'fat_card': (60, 60, (830, 190)),
    'loom_rect': (430, 30, 1320, 1000), 'loom_seed': [(760, 300, 150, 200), (780, 620, 130, 250)],
    'loom_hand': (1215, 190, 200), 'loom_hit': (760, 400, 430), 'scan_hud': (50, 50, (760, 330)),
    'thumbs_card': (60, 50, (570, 330)), 'sit_head': (995, 72, 140), 'kick_pt': (768, 400),
    'puck_top': (505, 550, 230), 'pinch_top': (722, 452, 260), 'disc_pt': (768, 510), 'disc_hud': (50, 50, (620, 250)),
    'siyu_face': (775, 400), 'siyu03_card': (50, 50, (730, 190)), 'yell_landscape': False,
})
CAM.update({
    'siyu07': ((720, 450, 1.05), (700, 440, 1.12)),
    'siyu10': ((705, 425, 1.2), (700, 420, 1.26)),      # tighter than siyu07, and two other shots sit between them
    'hips': ((768, 452, 1.0), (768, 445, 1.05)),
    'heel': ((768, 512, 1.0), (745, 545, 1.08)),
})
PTS.update({'hips_card': (455, 560, (1010, 260))})
CAM.update({'chair': ((768, 512, 1.0), (768, 500, 1.06)), 'look': ((768, 470, 1.0), (880, 335, 1.42))})
PTS.update({'chair_card': (60, 60, (760, 260)), 'look_card': (60, 60, (660, 180)),
            'HQ': [(352, 490), (1085, 490), (1062, 705), (302, 705)]})      # the heel hides the screen's far end: corners set by hand
PTS.update({'loom_cut': [(808, 30, 1010, 138)]})
