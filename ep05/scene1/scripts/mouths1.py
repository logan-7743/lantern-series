# Mouth-edit prompts for ep05 scene 1, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene1/'
LO = "his mouth half open mid-word: a dark opening with the upper teeth visible, the same skin, stubble and line weight; the thin dark scab on his lower lip stays exactly where it is"
MOUTH = {
 'seat_open': "the young woman is speaking, dry and flat: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same soft lip colour",
 'ticket_open': "the young man is asking a question, hopeful: " + LO,
 'seat5_open': "the young man (three-quarter view) is speaking through a happy grin: his mouth open mid-word in an open smile, the corners in the same places and still turned up, a dark opening with the upper teeth visible, same stubble",
 'trolley_open': "the train attendant is calling out, bored: her small mouth open in a small dark oval, drawn in the same simple flat style with the same thin line",
 'reads_open': "the train attendant (in profile, facing left) is speaking: her lips parted, a small dark opening at the front of the face between the lips, drawn in the same simple flat style; the outline of the face stays the same",
 'rest_open': "the young man is protesting, indignant: his mouth open wide mid-word, a dark opening with the upper teeth visible, the same skin, stubble and line weight; the thin dark scab on his lower lip stays exactly where it is",
 'cheek_open': "the young man is asking a puzzled question: " + LO,
 'spies_open': "the thin young man with round glasses is hissing a warning out of the side of his mouth: his small mouth half open, a small dark opening with a hint of teeth, same thin line",
 'beckon_open': "the young woman is speaking, flat and businesslike: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same soft lip colour",
 'man_shut': "the big bald man's OPEN eye is now CLOSED: a single calm curved closed-eyelid line with short lashes where the open eye was, exactly like his other closed eye; no iris, no white. Everything else in this panel, including his mouth, stays exactly as it is",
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
