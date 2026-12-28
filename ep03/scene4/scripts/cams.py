# Camera values measured on the finished drawings (source px: centre x, centre y, zoom). Read by render.py after its defaults.
# The drawings are 3:2 and the frame is 16:9, so zoom 1.0 shows 864 of the 1024 source rows: cy picks which.
C.update({
    'eyes': ((1075, 200, 2.25), (1075, 195, 2.38)),            # Logan's eyes in the stance drawing
    'duck': ((768, 500, 1.1), (768, 512, 1.0)),
    'drag': ((768, 500, 1.1), (768, 500, 1.0)), 'drag_miss': (1250, 250),
    'deyes': ((768, 506, 1.34), (768, 506, 1.2)),              # the drawing came with black bars top and bottom: framed inside them
    'climb': ((768, 470, 1.0), (768, 500, 1.06)),
    'back': ((768, 468, 1.0), (768, 460, 1.06)), 'card_b': (40, 56),
    'hook': ((768, 520, 1.08), (768, 520, 1.0)),
    'grip': ((768, 512, 1.0), (780, 512, 1.08)),
    'stag': ((768, 455, 1.07), (768, 455, 1.12)),
    'feet': ((800, 560, 1.0), (740, 560, 1.06)),
    'run': ((800, 440, 1.0), (600, 440, 1.2)),
    'slam': ((700, 480, 1.14), (720, 500, 1.02)), 'slam_pt': (270, 330),
    'grit': ((800, 512, 1.0), (830, 512, 1.08)),
    'fight': ((768, 470, 1.0), (760, 440, 1.08)),
    'slide': ((768, 512, 1.08), (768, 520, 1.0)),
    'lock': ((768, 505, 1.0), (768, 505, 1.0)), 'lock_pt': (740, 250), 'card_r': (36, 50),
    'rnc': ((700, 440, 1.0), (700, 440, 1.05)),
    'rncs': ((768, 512, 1.0), (800, 500, 1.06)),
    'face': ((768, 500, 1.0), (768, 480, 1.06)), 'face2': ((768, 400, 1.35), (768, 380, 1.5)), 'eyer': ((768, 330, 2.0), (768, 325, 2.25)),
    'hands': ((740, 520, 1.9), (740, 510, 2.0)),
    'sqz': ((880, 320, 1.35), (880, 320, 1.42)), 'sqz2': ((1000, 400, 1.3), (1040, 390, 1.4)),
    'knees': ((860, 320, 1.45), (768, 480, 1.0)), 'knees_pt': (720, 900),
})
C['lcl'] = ((790, 592, 1.0), (812, 592, 1.0))   # row 8: zoom 1.0 at the bottom of the drawing; a slow sideways drift only
# purple grade for Da Shan's skin after the face close-up: (centre x, centre y, rx, ry, amount, xmin, xmax) in each drawing; the x limits keep it off Logan
FL.update({'rnc_fl': (700, 250, 190, 210, 0.7, 0, 880), 'rncs_fl': (1250, 330, 330, 360, 0.6, 1040, 1536), 'lock_fl': (745, 245, 110, 125, 0.7, 0, 835)})
