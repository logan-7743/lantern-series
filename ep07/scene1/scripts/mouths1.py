# Mouth-edit prompts for ep07 scene 1, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene1/'
BARE = "the same clean skin and line weight, no stubble, no marks, no glasses"
MOUTH = {
 'wake_open': "the old man speaks in alarm: his mouth is open mid-word, a wide dark opening with the upper teeth visible, both corners exactly where the closed corners were, lower lip fully drawn; the grey chin tuft stays",
 'film_open': "the young woman speaks flatly: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips, the same thin line",
 'baiend_open': "the old man speaks sternly: mouth open mid-word, a dark opening the full width of the closed line, upper teeth just visible, corners unchanged",
 'explain_open': "the blond young man explains something earnestly: mouth open mid-word, dark opening the full width of the closed line, upper teeth visible, " + BARE,
 'fist_open': "the blond young man SHOUTS with all his heart: mouth wide open, big dark opening with upper teeth and a little tongue, the full width of the closed line, the whole lower lip inside the area with skin below it, " + BARE,
 'look_open': "the old man says something quietly out of a blank face: mouth open mid-word, a dark opening the full width of the closed line, corners unchanged",
 'troll_open': "the woman in profile says something bored: her tiny mouth is a small open dark shape instead of the short closed line, same thin outline",
 'ontr_open': "the woman in profile calls out, bored: her tiny mouth is a small open dark shape instead of the short closed line, same thin outline",
 'edit_open': "the young woman murmurs: her small mouth half open mid-word, a small dark opening, soft pink lips, the same thin line",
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
    jobs.append({'out': A + f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(S + 'scripts/jobs_patches.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
