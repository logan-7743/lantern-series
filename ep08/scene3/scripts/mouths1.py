# Mouth-edit prompts for Ep08 scene 3, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep08/scene3/'
G_ = "a clearly open dark mouth with the upper teeth just visible, spanning the FULL width of the original closed mouth line from corner to corner, both corners exactly where they were, the full lower lip inside the editable area with clear skin below it; the grey chin tuft is not changed"
B_ = "a clearly open dark mouth with the upper teeth just visible, spanning the FULL width of the original mouth line from corner to corner, both corners exactly where they were, the full lower lip inside the editable area, clean skin; the nose and the glasses are not changed"
MOUTH = {
 'towel_open': "the old man is speaking calmly, mouth open mid-word: " + G_,
 'three_open': "the old man is speaking, a small open mouth mid-word: " + G_,
 'teach1_open': "the old man lectures sternly, mouth open mid-word: " + G_,
 'teach2_open': "the old man recites, eyes unchanged, mouth open mid-word: " + G_,
 'tree_open': "the old man speaks flatly and wearily, mouth moderately open mid-word: " + G_,
 'rabbit_open': "the old man murmurs, mouth a little open mid-word: " + G_,
 'pig_open': "the blond young man calls out with joy, his grin now WIDE open mid-word: " + B_,
 'nlogan_open': "the blond young man speaks quietly, mouth a little open mid-word: " + B_,
 'nwide_open': "the old man speaks quietly, a small open mouth mid-word: " + G_,
 'swing_shut': "the woman's shouting mouth is now HALF CLOSED between two shouted words: the lips pulled into a short angry snarl, upper and lower teeth clenched together and visible, no tongue, clean skin where the big open mouth was",
 'ground_open': "the blond young man groans a few words through the pain, mouth open mid-word, crooked: " + B_,
 'nbai_open': "the old man speaks very quietly, mouth a little open mid-word: " + G_,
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
    REL = 'ep08/scene3/'
    jobs.append({'out': f'crops/{name}.png', 'prompt': '@' + REL + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [REL + f'gen/crops/{name}_base.png'], 'mask': REL + f'gen/crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(S + 'scripts/jobs_patches_' + sys.argv[1] + '.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
