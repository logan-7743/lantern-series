# Mouth-edit prompts for ep06 scene 6, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene6/'
BARE = "the same clean skin and line weight, no stubble, no marks, no glasses"
BAI_ = "a lean tanned old man with a grey tuft on his chin (the tuft stays), no moustache"
MOUTH = {
 'turn_open': BAI_ + ", speaking dryly: his mouth open a LITTLE, a narrow dark opening between the same two lips, stern",
 'baiface_open': BAI_ + ", speaking dryly: his mouth open mid-word, a dark opening with a hint of the upper teeth, stern",
 'handshake2_open': "the blond young man (profile, facing left) is speaking happily: his lips parted, a small dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose and chin stays where it is",
 'pick_open': BAI_ + ", speaking calmly: his mouth open a LITTLE, a narrow dark opening between the same two lips",
 'logan7_open': "the blond young man is quietly admitting something: his mouth open only a LITTLE mid-word, a small dark opening with a hint of the upper teeth, no smile, " + BARE,
 'spies8_open': "the thin young man is speaking politely: his small mouth open mid-word, a small dark opening",
 'tuft_open': "the heavy man lying down (the thin black moustache stays exactly as it is) is speaking with dignity: his mouth open mid-word below the moustache, a dark opening with a hint of the upper teeth",
 'tl_in_open': "the woman is speaking calmly: her small mouth open only a LITTLE, a narrow dark opening",
 'siyu14_open': "the young woman asks one blank word: her small mouth open a little and round, a dark opening",
 'read15_open': BAI_ + ", head tilted, reading something aloud: his mouth open mid-word, a dark opening with a hint of the upper teeth, following the tilt of the face",
 'logan16_open': "the blond young man is indignant: his mouth open mid-word, a dark opening with the upper teeth visible, the same clean skin, no stubble",
 'face20_open': BAI_ + ", front view, speaking seriously and kindly: his mouth open mid-word, a dark opening with a hint of the upper teeth",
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
