# sample times for a preview: early and late in every shot
from times import *
o = []
for n, t in SHOTS:
    d = shot_end(n) - t; o += [t + (min(.13, d / 2) if n in ('bonk', 'bonk2', 'arrive') else d * .3), t + d - .06]
print(','.join(f'{x:.2f}' for x in o))
