# Mouth-edit prompts for Ep08 scene 1, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS
S = 'ep08/scene1/'; A = S + 'gen/'
BARE = "the same clean skin and line weight, no stubble, no marks, no glasses"
MOUTH = {
 'open_shut': "the young woman's mouth is CLOSED now: instead of the big open shout there is ONE wide closed excited smile, a single thin dark curved line from corner to corner with soft pink lips, and smooth clean skin everywhere else in the area; no teeth, no tongue, no dark opening",
 'bolt_shut': "the blond young man's mouth is almost CLOSED now between two words: ONE short thin tense dark line with a hint of the lower lip under it instead of the open mouth, smooth clean skin around it, " + BARE,
 'rain_open': "the old man says something quietly: his mouth is open mid-word, a dark opening the full width of the closed line, upper teeth just visible, corners unchanged; the grey chin tuft stays exactly as it is",
 'phone_open': "the young woman speaks flatly: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips, the same thin line",
 'who_open': "the wet blond young man MURMURS a quiet puzzled question: his mouth is only SLIGHTLY open, a narrow low dark gap no taller than one of his lips, a thin even strip of the upper teeth, NO lower teeth, no tongue, soft skin-coloured lips, the corners fine and thin exactly where they were; not a shout, no thick black outline, " + BARE,
 'glas_open': "the young woman murmurs: her small mouth half open mid-word, a small dark opening, soft pink lips, the same thin line",
 'smile_big': "the young woman's faint smile opens into a REAL, happy, warm smile: lips parted in a soft upward curve, both corners lifted, the upper teeth showing as one clean white band, soft pink lips",
 'tabl_open': "the old man speaks calmly: mouth open mid-word, a dark opening the full width of the closed line, upper teeth just visible, corners unchanged; the grey chin tuft stays exactly as it is",
 'post_open': "the old man speaks proudly: mouth open mid-word, a dark opening the full width of the closed line, upper teeth just visible, corners unchanged; the grey chin tuft stays exactly as it is",
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless stated otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is changed, and the whole open mouth sits inside the face.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(_R + '/' + S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(_R + '/' + S + 'scripts/jobs_patches.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
