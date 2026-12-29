# Ep05 scene 4: everything that is read off the drawings (source px, 1536x1024) or placed on the 1920x1080 frame.  exec'd by render.py after the drawings are loaded.
IM['run_toilet'] = np.ascontiguousarray(IM['run_toilet'][:, ::-1])     # drawn with the flag arm on the picture's right (= his RIGHT, seen from behind): mirrored, so the flag is in his LEFT
# camera: (cx, cy, zoom) from -> to
C = {
 'pale':   ((700, 440, 1.05), (690, 405, 1.16)),
 'rail':   ((860, 500, 1.04), (860, 485, 1.10)),
 'pale2':  ((690, 395, 1.30), (690, 390, 1.36)),
 'shout':  ((790, 420, 1.16), (800, 430, 1.04)),
 'pov4':   ((700, 470, 1.04), (690, 455, 1.09)),
 'path':   ((768, 520, 1.03), (800, 500, 1.12)),
 'run':    ((720, 540, 1.05), (860, 540, 1.12)),
 'feet':   ((700, 560, 1.05), (800, 560, 1.10)),
 'grp':    ((768, 480, 1.04), (768, 500, 1.22)),
 'sqz':    ((700, 470, 1.06), (680, 440, 1.14)),
 'out':    ((820, 470, 1.05), (900, 440, 1.12)),
 'chase':  ((768, 470, 1.05), (800, 460, 1.10)),
 'keep':   ((900, 500, 1.04), (935, 380, 1.60)),
 'past':   ((700, 470, 1.05), (760, 450, 1.10)),
 'bam':    ((768, 520, 1.04), (768, 560, 1.14)),
 'dive':   (765, 580, 2.7),
 'jab':    ((768, 480, 1.03), (740, 470, 1.09)),
 'burst':  ((640, 480, 1.06), (900, 450, 1.20)),
 'broken': ((740, 480, 1.30), (740, 500, 1.06)),
 'spin':   ((640, 470, 1.12), (700, 470, 1.04)),
 'kick':   ((768, 432, 1.00), (700, 410, 1.10)),      # 16:9 of a 3:2 drawing: the heads, the flag and the foot are kept; the feet on the paving are below the frame
 'lclose': ((820, 480, 1.04), (850, 475, 1.10)),
 'rigid':  ((760, 480, 1.04), (740, 455, 1.10)),
 'lface':  ((900, 575, 1.10), (880, 575, 1.04)),      # framed low so his mouth sits above the caption band
 'point':  ((760, 480, 1.12), (820, 470, 1.04)),
 'toil':   ((768, 520, 1.04), (640, 470, 1.22)),
 'door':   ((640, 520, 1.10), (620, 510, 1.16)),
 'queue':  ((768, 520, 1.03), (768, 520, 1.07)),
}
# cards and HUD panels on the frame (top-left corners)
STAMP_XY = (1120, 150); CARD_LA_XY = (1090, 400)
CARD_JIE_XY = (40, 630); CARD_DUO_XY = (110, 170); CARD_LUYE_XY = (1035, 44)
CHASE_XY = (1480, 800); HUDK_XY = (1190, 480); STILL_XY = (1220, 730)
# points on drawings
SHOUT_HAND = (1140, 215); GUIDE_FIST = (562, 415); KEEP_HORN = (850, 185); PAST_SPARK = (720, 330)
EDGE_RUN = (np.array([150, 200, 250, 300, 350, 400, 470, 560, 650, 740, 830, 900], np.float32), np.array([740, 650, 590, 500, 480, 500, 640, 640, 610, 575, 560, 600], np.float32))   # (ys, xs): his trailing edge (hair, jacket tail, seat, back leg)
ROUTE_PATH = [(760, 1010, 150), (745, 860, 112), (790, 730, 72), (850, 645, 42), (925, 598, 22), (985, 578, 10)]
ROUTE_BAM = [(800, 1010, 140), (792, 890, 100), (782, 800, 70), (772, 725, 48), (766, 665, 32), (763, 612, 22)]
JAB_WALL = (300, 400); BURST_HOLE = (330, 430); CRASH_PT = (1500, 400); BROKEN_PT = (718, 470)
MODULE = {'past_keeper': (613, 176.5, 17, 6.5, 4.5)}
SIGN = {'toilet_a': [([(313, 443), (373, 444), (373, 521), (313, 521)], '女'), ([(794, 453), (833, 454), (833, 515), (794, 515)], '男')],     # he went in by the door next to the flag
        'toilet_q': [([(318, 443), (375, 444), (375, 522), (318, 521)], '女'), ([(795, 453), (834, 454), (834, 516), (795, 515)], '男')]}
DOOR_PT = (705, 560); TOIL_VP = (560, 480)
GLOOM_AVOID = (600, 1920)
# the kick (gen/kick.png = candidate D) and its gold ghost in pov_spin
LEG_POLY = [(528, 105), (575, 98), (640, 168), (662, 190), (850, 268), (960, 328), (1032, 400), (992, 472), (930, 442), (820, 372), (650, 258), (610, 252), (570, 247), (534, 172)]
LEG_HIP = (1000, 410); KICK_FOOT = (580, 180)
GHOST_HIP = (420, 440); GHOST_S = 1.15; GHOST_SWEEP = 62; GHOST_HIT = (905, 172)
