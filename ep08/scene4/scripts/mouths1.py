# Mouth-edit prompts, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep08/scene4/'
MAN = "the same clean sunburnt pink skin and line weight, clean-shaven, no stubble"
LYE = "the young man with silver hair and sunglasses"; END = "clean-shaven, the same skin and line weight"; SI = "a hint of the upper teeth, soft pink lips, the same thin line"
MOUTH = {
 'read2_open': "the blond young man is reading aloud slowly: his mouth half open mid-word, a dark opening with the upper teeth visible, " + MAN,
 'arms_up_open': "the blond young man is shouting for joy: his mouth a WIDE open, happy, laughing smile, corners up, the whole row of upper teeth visible above a dark opening with a little tongue, " + MAN,
 'ly_door_open': LYE + " is speaking quietly and unhappily: his small mouth half open mid-word, a small dark opening with a hint of the upper teeth, " + END,
 'lg_firm_open': "the blond young man is speaking calmly and firmly: his mouth half open mid-word, a dark opening with the upper teeth visible, " + MAN,
 'si_post_open': "the young woman is speaking low and fast: her small mouth open mid-word, a small dark opening with " + SI,
 'si_flat_open': "the young woman is explaining seriously: her small mouth open mid-word, a small dark opening with " + SI,
 'si_edit_open': "the young woman is speaking coldly: her small mouth a little open mid-word, a small dark opening with " + SI,
 'lg_sad_open': "the blond young man is asking, puzzled and hurt: his mouth open mid-word, a dark opening with the upper teeth visible, " + MAN,
 'lg_dignity_open': "the blond young man is making a noble declaration: his mouth open mid-word, a dark opening with the upper teeth visible, " + MAN,
 'ly_bun_open': LYE + " is speaking through a tight jaw: his mouth half open mid-word, a small dark opening with the upper teeth visible, " + END,
 'bai_nod_open': "the old man says one short sentence: his mouth half open, a dark opening with a hint of the upper teeth, NO moustache, the same skin creases, the grey chin beard stays exactly as it is",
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
open(S + 'scripts/jobs_patches_' + NM + '.json', 'w').write(json.dumps(jobs, indent=1, ensure_ascii=False).replace(_R + '/ep08/scene4/gen/crops/' + name + '.png', 'crops/' + name + '.png').replace(_R + '/', '')); print(len(jobs))      # paths relative to the project root
