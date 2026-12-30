# Mouth-edit prompts for ep06 scene 4, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene4/'
BARE = "the same clean skin and line weight, no stubble, no marks, no glasses"
MOUTH = {
 'trio_open': "the blond young man is chatting, friendly: his smiling mouth half open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'spies_open': "the thin young man is speaking through a tight false smile: his mouth open mid-word, a small dark opening with the upper teeth visible, the same line weight",
 'button_open': "the blond young man (three-quarter view, chin raised) is calling out politely: his mouth open mid-word, a dark opening with the upper teeth visible, inside the outline of the face, " + BARE,
 'ask_open': "the big heavy man is asking a sincere question: his mouth open mid-word UNDER the moustache, a dark opening with the lower lip hanging; the moustache stays exactly as it is",
 'teach_open': "the blond young man is explaining kindly: his smiling mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'point_open': "the blond young man is speaking, wronged and dignified: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'shou_open': "the thin young man is speaking casually: his small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same thin line",
 'up_open': "the thin young man is whispering: his small mouth half open, a small dark opening with a hint of the upper teeth, the same thin line",
 'phone_open': "the blond young man (seen in profile, facing left) is murmuring to himself: his lips parted, a narrow dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose, lips and chin stays where it is, " + BARE,
 'lookup_open': "NOT the mouth: change ONLY THE EYES inside the marked area: the blond young man is short-sighted and SQUINTS hard, both eyes narrowed to thin slits with only a sliver of the grey-blue iris showing, the same thick dark upper lash line; the mouth in this panel stays closed; no glasses",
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
