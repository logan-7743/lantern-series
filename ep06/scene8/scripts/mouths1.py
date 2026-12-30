# Mouth-edit prompts for ep06 scene 8, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene8/'
BARE = "the same clean skin and line weight, no stubble, no marks, no glasses"
MOUTH = {
 'siyu_open': "the young woman is reading aloud, flat and tired: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips, the same thin line",
 'spies_open': "the thin young man is speaking into a phone, worried: his mouth open mid-word, a small dark opening with the upper teeth visible, the same thin line",
 'face_open': "the blond young man is murmuring quietly: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible, spanning the full width of the closed mouth, " + BARE,
 'eye_open': "NOT the mouth: change ONLY THE EYE inside the marked area: her eye is now CLOSED, peacefully asleep: one single smooth downward-curved dark lash line with lashes, plain skin of the eyelid above it, no iris, no white showing; same tilt of the head",
 'smile_open': "her mouth stays CLOSED but the corners turn up a tiny bit: a very small, private, barely visible smile, one thin line with a soft pink lower lip; no teeth",
 'talk_open': "she is mumbling with a very small smile: her small mouth slightly open mid-word, a small dark opening, corners turned up a tiny bit, soft pink lips, the same thin line",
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
