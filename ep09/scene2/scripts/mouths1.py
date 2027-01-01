# Mouth-edit prompts for Ep09 scene 2, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep09/scene2/'
B_ = "a clearly open dark mouth with the upper teeth just visible, spanning the FULL width of the original mouth line from corner to corner, both corners exactly where they were, the full lower lip inside the editable area, clean skin; the nose is not changed"
Q_ = "a small dark opening between the lips, the full width of the original mouth line, both corners exactly where they were; the outline of the face stays where it is; the nose is not changed"
MOUTH = {
 'hang_open': "the black-haired young woman says one calm word, mouth a little open, no smile: " + Q_,
 'P0_open': "the black-haired young woman in PROFILE facing right says one calm word, lips parted: " + Q_,
 'rib_open': "the black-haired young woman in PROFILE facing right says one calm word, lips parted: " + Q_,
 'try_open': "the blond young man calls out a word with all his heart, mouth open mid-word: " + B_,
 'mama_open': "the cheerful older woman speaks, her smile now open mid-word: " + B_,
 'two_open': "the cheerful older woman speaks slyly, her smile now open mid-word: " + B_,
 'window_shut': "the young woman's shouting mouth is now HALF CLOSED between two shouted words: teeth together and visible, lips pulled wide, no tongue, clean skin where the big open mouth was",
 'two_brow': "this panel has NO mouth in it. Change ONLY the black eyebrow: it is now raised a very little, a few pixels higher than before, the same shape, thickness and colour, clean skin where it was; the eye and the eyelid are not changed",
 'warrior_open': "the blond young man declares something like a warrior, mouth open mid-word: " + B_,
 'water_open': "the blond young man begs for a drink, mouth open mid-word: " + B_,
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []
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
    REL = 'ep09/scene2/'
    jobs.append({'out': f'crops/{name}.png', 'prompt': '@' + REL + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [REL + f'gen/crops/{name}_base.png'], 'mask': REL + f'gen/crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(S + 'scripts/jobs_patches_' + sys.argv[1] + '.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
