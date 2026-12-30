# Mouth-edit prompts for ep06 scene 5, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene5/'
BARE = "the same clean skin and line weight, no stubble, no marks, no glasses"
MOUTH = {
 'fanying_open': "the blond young man is confessing something with complete sincerity, out of breath: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'tieclose_open': "the woman is speaking coldly, barely moving her lips: her mouth open only a LITTLE, a narrow dark opening between the same two lips, no smile, no anger",
 'siyu_open': "the young woman is calling out, out of breath: her small mouth open mid-word, a dark opening with a hint of the upper teeth",
 'palms_open': "the blond young man is protesting loudly: his mouth wide open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'champ_open': "the young woman is exclaiming, thrilled: her small mouth open round and wide, a dark opening with a hint of the upper teeth",
 'point_open': "the blond young man is shouting, wronged: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'tieup_open': "the woman is speaking calmly, barely moving her lips: her mouth open only a LITTLE, a narrow dark opening between the same two lips",
 'phoneup_open': "the blond young man is shouting an offer: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'shout_open': "the blond young man is SHOUTING in horror: his mouth wide open, a big dark opening with the upper teeth and a little tongue, the whole mouth and lower lip inside the marked area, " + BARE,
 'rail_open': "the blond young man (three-quarter view, facing left) is shouting: his mouth open mid-word, a dark opening with the upper teeth visible, inside the outline of the face, " + BARE,
 'two_open': "the blond young man (profile, facing right) is speaking: his lips parted, a small dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose and chin stays where it is",
 'pass_open': "the woman (profile, facing right) is speaking: her lips parted, a small dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose and chin stays where it is",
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
