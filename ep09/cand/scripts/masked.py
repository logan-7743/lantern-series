# One masked edit: only the clear area of the mask is redrawn.   usage: masked.py jobsN.json   (inside_overhand_r2: Logan's legs)
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkjobs import STYLE, NOTEXT, CAND, R
from PIL import Image, ImageDraw
m = Image.new('RGBA', (1536, 1024), (0, 0, 0, 255)); ImageDraw.Draw(m).polygon([(655, 640), (745, 585), (790, 560), (960, 560), (960, 690), (1180, 780), (1180, 950), (620, 950)], fill=(0, 0, 0, 0)); m.save(CAND + 'refs/mask_inside_legs.png')
p = (STYLE + "\nRedraw ONLY the transparent area of this picture: the legs of the blond man in navy-blue shorts, and the front foot of the woman. Everything else stays. A wrestler's deep lunge seen from the side, both figures in profile, blue mats, warm bulb light, dark night.\n"
  "THE MAN faces LEFT. His leg NEAREST THE CAMERA is the BACK leg: it comes out of the near leg of the navy shorts, in FRONT of everything else, goes back and down to the RIGHT of the picture, knee bent, heel up, toes on the mat at the lower RIGHT, large and near. His FAR leg is the FRONT leg: it comes out from BEHIND the near thigh, goes to the LEFT, knee bent forward, shin upright, bare foot flat on the mat, a little HIGHER in the picture than the back foot because it is further from us, partly hidden, in slightly deeper shadow.\n"
  "THE WOMAN'S far front shin and bare foot stand flat on the mat behind and beside his front foot. The man has exactly two legs; the woman has exactly two legs." + NOTEXT)
f = CAND + 'prompts/inside_overhand_r6.txt'; open(f, 'w').write(p)
json.dump([{'out': 'inside_overhand_r6.png', 'prompt': '@' + os.path.relpath(f, R), 'size': '1536x1024', 'quality': 'medium', 'refs': [os.path.relpath(CAND + 'inside_overhand_r2.png', R)], 'mask': os.path.relpath(CAND + 'refs/mask_inside_legs.png', R), 'fidelity': 'high'}], open(CAND + 'scripts/' + sys.argv[1], 'w'), indent=1)
