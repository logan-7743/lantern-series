# measured points on the drawings (source px) and per-shot cameras (centre x, centre y, zoom), exec'd by render.py
MEAS.update({
    'bell': (800, 290),                       # megaphone sound arcs: in the clear air beside the bell (keeper_mega; the bell itself is at 497,288)
    'kid13': ((540, 412, 1.6), (548, 404, 1.68)),
    'si5': ((1050, 404, 1.58), (1056, 398, 1.62)),          # tight enough that Logan's face is out of frame (only his shoulder)
    'log14': ((452, 296, 1.7), (456, 292, 1.74), (470, 250, 2.1), (472, 247, 2.15)),   # 丝雨's face stays out of his single
    'log16': ((490, 300, 1.62), (496, 294, 1.7)),
    'sit': ((745, 480, 1.0), (780, 470, 1.08)),
    'gulu': (330, 720),
    'q16': (610, 150),
    'collar': ((800, 470, 1.05), (768, 470, 1.0), (775, 462, 1.04)),
    # v2: sweat drops sit ON the skin at the temple hairline (viewer's right), measured on a gridded enlargement; they were floating beside the head
    'frz_sweat': (784, 160),                  # logan_wave: forehead skin just inside the hairline, above the outer end of the eyebrow
    'crowd_sweat': (793, 262),                # crowd: Logan's temple, inside the head outline (hair edge at x 808)
})
