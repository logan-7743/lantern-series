# Mouth-edit prompts for ep06 scene 4, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene7/'
BARE = "the same clean skin and line weight, no stubble, NO blood, the reddened nose untouched"
LYE = "the young man with silver hair"; END = "clean-shaven, the same skin and line weight"; SI = "a hint of the upper teeth, soft pink lips, the same thin line"
OLD = "NO moustache, the same skin creases, the grey chin beard stays exactly as it is"
MOUTH = {
 'logan_rib_open': "the blond young man is about to object: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'ly_cam_open': LYE + " is speaking calmly and coldly: his mouth half open mid-word, a dark opening with the upper teeth visible, " + END,
 'ly_sit_open': LYE + " is speaking quietly: his small mouth half open mid-word, a small dark opening, " + END,
 'si_water_open': "the young woman is speaking calmly: her small mouth open mid-word, a small dark opening with " + SI,
 'ly_dawn_open': LYE + " is asking a startled question: his mouth open mid-word, a dark opening with the upper teeth visible, " + END,
 'si_talk_open': "the young woman is speaking matter-of-factly: her small mouth open mid-word, a dark opening with " + SI,
 'pov_shake_open': LYE + " is speaking seriously: his mouth half open mid-word, a dark opening with the upper teeth visible, " + END,
 'logan_count_open': "the blond young man is counting aloud, puzzled: his mouth open mid-word, a dark opening with the upper teeth visible, his glasses untouched, " + BARE,
 'si_pack_open': "the young woman is speaking softly: her small mouth a little open mid-word, a small dark opening with " + SI,
 'logan_grey_open': "the exhausted grey-faced young man is speaking weakly: his mouth half open mid-word, a dark opening with a hint of the upper teeth, the grey skin the same grey, clean skin, NO blood",
 'bai_face_open': "the old man barks one short word: his mouth open, a dark opening with the upper teeth visible, " + OLD,
 'guard_a_open': "the blond young man is shouting a warning: his mouth wide open, a big dark opening with the upper teeth visible, his glasses untouched, " + BARE,
 'guard_b_open': "the blond young man is giving earnest advice: his mouth open mid-word, a dark opening with the upper teeth visible, his glasses untouched, " + BARE,
 'si_soft_open': "the young woman is speaking softly: her small mouth a little open mid-word, a small dark opening with " + SI,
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
json.dump(jobs, open(S + 'scripts/jobs_patches_' + NM + '.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
