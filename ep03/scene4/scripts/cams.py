# Camera values measured on the finished drawings (source px: centre x, centre y, zoom). Read by render.py after its defaults.
# The drawings are 3:2 and the frame is 16:9, so zoom 1.0 shows 864 of the 1024 source rows: cy picks which.
C.update({
    'eyes': ((1075, 200, 2.25), (1075, 195, 2.38)),            # Logan's eyes in the stance drawing (face at about x 1075, y 170)
    'back': ((768, 432, 1.0), (768, 432, 1.06), (768, 440, 1.0)),   # heads to shins: the seatbelt and both hooks stay in frame
    'card_b': (40, 56),                                        # screen px, top-left: empty wall left of Da Shan's head
    'rnc': ((768, 548, 1.0), (768, 425, 1.03)),                # tilt up: the two hooks first, then the choke (the drawing is taller than the frame)
    'sqz': ((880, 330, 1.7), (885, 322, 1.82)),                # the two heads, held left of the corner counter
    'slam_pt': (270, 330),
    'card_r': (36, 50),                                        # screen px, top-left over the pillar: clear of the choke and of the hooks
    'knees': ((860, 320, 1.45), (768, 480, 1.0)), 'knees_pt': (720, 900),
})
# row 8: the face sits high so the caption (top edge about y=849 on screen) clears his chin, and left of the corner counter
C['lcl'] = ((790, 592, 1.0), (812, 592, 1.0))   # zoom 1.0 at the bottom of the drawing; a slow sideways drift only
