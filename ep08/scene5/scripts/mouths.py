# Mouth-edit orders for Ep08 scene 5, one masked edit per SHEET of six 512 px tiles (see tiles.py).   usage: mouths.py sheet1 [sheet2]  -> jobs_patches_<sheet>.json
import os, sys, json
from prep_crops import SHEETS, _R
S = 'ep08/scene5/'
BARE = "the same clean skin and line weight, no stubble, his glasses untouched"
MOUTH = {
 'si_fam_open': "the young woman is SHOUTING a happy greeting: her mouth wide open, a dark opening with the upper teeth visible, soft pink lips",
 'rider_open': "the young man is speaking flatly and tiredly: his mouth open mid-word, a small dark opening with a hint of the upper teeth, clean-shaven",
 'dama_roll_open': "the old woman is speaking grimly: her mouth open mid-word, a dark opening with the upper teeth visible",
 'dama_two_open': "the old woman is speaking drily: her mouth open mid-word, a dark opening with the upper teeth visible",
 'lg_face_open': "the blond young man is shouting one word: his mouth wide open, a dark opening with the upper teeth visible, " + BARE,
 'lei_door_open': "the big man is gasping out a word in disbelief: his mouth open, a dark opening with the upper teeth visible, inside the outline of his black goatee, the goatee stays as it is",
 'lei_fists_open': "the big man is shouting proudly: his mouth wide open, a big dark opening with the upper teeth visible, inside the outline of his black goatee, the goatee stays as it is",
 'lei_floor_open': "the big man lying on his side of the face is speaking weakly: his lips parted along the SAME slanted line, a dark opening with a hint of the teeth, the goatee stays as it is",
 'env_up_open': "leave this panel unchanged",
 'si_hundred_open': "the young woman is SHOUTING with joy: her mouth wide open in a huge smile, a big dark opening with the upper teeth visible, soft pink lips",
 'si_sign_open': "the young woman is speaking while she thinks: her mouth open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips",
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth); everything else in every panel stays exactly as it is: same face position, same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where a mouth is opened. "
           "The open mouth spans the FULL width of the old closed line, both corners stay where they are, and the whole mouth with its lower lip sits well inside the editable area with clear skin below it.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    open(f'{_R}/{S}prompts/{name}.txt', 'w').write(txt + "No text, no letters, no captions, no numbers.")
    json.dump([{'out': f'crops/{name}.png', 'prompt': f'@{S}prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [f'{S}gen/crops/{name}_base.png'], 'mask': f'{S}gen/crops/{name}_mask.png', 'fidelity': 'high'}], open(f'{_R}/{S}scripts/jobs_patches_{name}.json', 'w'), indent=1)
