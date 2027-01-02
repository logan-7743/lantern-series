# Mouth-edit prompts, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep09/scene3/'
MAN = "the same clean skin and line weight, clean-shaven, no stubble"
LYE = "the young man with silver hair"; END = "clean-shaven, the same skin and line weight"; SI = "a hint of the upper teeth, soft pink lips, the same thin line"
TL = "the calm dark-haired woman is speaking with an expressionless face: her small mouth a little open mid-word, a small dark flat opening with a hint of the upper teeth, no smile, the same thin line"
BA = "the old man says one short sentence: his mouth half open, a dark opening with a hint of the upper teeth, NO moustache, the same skin creases, the grey chin beard stays exactly as it is"
MOUTH = {
 'si_q_open': "the young woman is asking, unbelieving: her small mouth open mid-word, a small dark opening with " + SI,
 'si_rex_open': "the young woman is asking sharply: her small mouth open mid-word, a small dark opening with " + SI,
 'tl_sweep_open': TL, 'tl_flat_open': TL, 'tl_poster_open': TL, 'tl_up_open': TL,
 'ly_stool_open': LYE + " is offering himself, cocky and eager: his mouth open mid-word in a half smile, a dark opening with the upper teeth visible, " + END,
 'ly_droop_open': LYE + " is ordering more food, crushed: his mouth half open mid-word, corners down, a dark opening with a hint of the upper teeth, the small white bit of tofu at the corner of his mouth stays, " + END,
 'bai_frame_open': BA, 'bai_hair_open': BA,
 'lg_nose_open': "the blond young man is shouting in horror: his mouth WIDE open, a tall dark opening with the upper teeth and a little tongue, " + MAN,
 'lg_fourteen_open': "the blond young man is confessing, hollow: his mouth half open mid-word, a dark opening with the upper teeth visible, " + MAN,
 'lg_woman_open': "the blond young man is asking, his world falling apart: his mouth open mid-word, a dark opening with the upper teeth visible, " + MAN,
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []; NM = sys.argv[1]
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless stated otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is opened, and the whole open mouth sits inside the face.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': A + f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
open(S + 'scripts/jobs_patches_' + NM + '.json', 'w').write(json.dumps(jobs, indent=1, ensure_ascii=False).replace(_R + '/ep09/scene3/gen/crops/' + name + '.png', 'crops/' + name + '.png').replace(_R + '/', '')); print(len(jobs))      # paths relative to the project root
