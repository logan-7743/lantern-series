# Mouth-edit prompts for ep06 scene 1, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene1/'
MOUTH = {
 'siyu_open': "the young woman is speaking, dry and flat: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same soft lip colour",
 'sign_open': "the young man with glasses is speaking, deadpan: his mouth half open mid-word, a dark opening with the upper teeth visible, the same clean skin and line weight, no stubble, no marks",
 'call_open': "the old woman is calling out loudly and cheerfully: her mouth wide open mid-shout, a dark opening with a few teeth, the same wrinkles around it",
 'crouch_open': "the young man with glasses (three-quarter view) is asking a question: his mouth half open mid-word, a dark opening with the upper teeth visible, the same clean skin and line weight, no stubble, no marks",
 'shoe_open': "the old woman (three-quarter view) is scolding: her mouth open mid-word, a dark opening with a few teeth, the same wrinkles around it",
 'wall_open': "the young man with white hair (in profile, facing left) is speaking: his lips parted, a dark opening at the front of the face between the upper and the lower lip, the outline of nose and chin unchanged",
 'eyes_open': "the young man is speaking, cocky: his mouth half open mid-word, a dark opening with the upper teeth visible, the same line weight",
 'frame_open': "the young man with glasses is asking a puzzled question: his mouth half open mid-word, a dark opening with the upper teeth visible, the same clean skin and line weight, no stubble, no marks",
 'shou_open': "the thin young man with round glasses is muttering: his small mouth half open, a small dark opening with a hint of the teeth, the same thin line",
 'pang_open': "the big heavy man is speaking, sulky: his mouth open mid-word under the moustache, a small dark opening with the lower lip hanging; the moustache stays exactly as it is",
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
