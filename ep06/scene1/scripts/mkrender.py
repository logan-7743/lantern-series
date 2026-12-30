# one-off: takes the unchanged helper blocks from the ep05 scene 3 renderer and joins them to shots_ep06s1.py -> render.py
import re
s = open('/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene3/scripts/render.py').read()
def cut(a, b): i = s.index(a); return s[i:s.index(b, i)]
imports = cut('import sys, os, math', 'KEYS = [')
help1 = cut('def lids(', 'CARD_MYS =')
help1 = help1[:help1.index('def gun_card(')]
hud = cut('# ------------------------------------------------------------------ Lantern HUD', 'def _status():')
hud = hud.replace("                elif it[0] == 'q':", "                elif it[0] == 'ell':\n                    for k_ in range(6): dot(d, cx + 12 + k_ * 17, cy + 2, 5, TXT)\n                    cx += 116\n                elif it[0] == 'q':")
lens = cut('def _lensv():', 'def pov(')
rec = cut('def rec_pill(', 'TAG2_P =')
main = s[s.index('def frame(t):'):]
sh = open('shots.py').read()
pre, post = sh.split('#====HUD====\n')
open('render.py', 'w').write(pre.split('#====HEAD====\n')[0] + imports + pre.split('#====HEAD====\n')[1] + help1 + hud + lens + rec + post + '\n' + main)
