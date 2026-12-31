# Mouth-edit prompts for Ep08 scene 2, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep08/scene2/'
BARE = "the same clean skin and line weight, the same sunburn, clean-shaven, NO glasses"
LADY = "the brown-haired young woman is speaking drily: her small mouth open mid-word, a dark opening with a hint of the upper teeth, soft pink lips, the same thin line"
BOSS = "the shaven-headed man with the goatee: moustache and goatee stay exactly as they are, "
SALES = "the thin black-haired salesman is speaking eagerly: a wide happy open mouth, a clean white row of upper teeth over a dark opening, both corners turned up at the same places, the same thin line"
CR = BARE + "; the white cream stays exactly as it is"
MOUTH = {
 'phone_lei_open': BOSS + "he is shouting with love: his mouth wide open, a dark opening with a clean white row of upper teeth",
 'lei_a_open': BOSS + "he is speaking loudly and happily: his mouth wide open mid-word, a dark opening with the upper teeth visible", 'lei_b_open': BOSS + "he mumbles: his mouth only a little open mid-word, a small dark opening",
 'si_arms_open': LADY, 'si_joy_open': "the brown-haired young woman is exclaiming with joy: her mouth open in a happy smile, a clean white row of upper teeth over a dark opening, soft pink lips", 'si_tell_open': "the brown-haired young woman has her mouth OPEN, about to say something: a small round dark opening with a hint of the upper teeth, soft pink lips",
 'whisper_open': LADY + "; the young man beside her is not changed at all",
 'mgr_door_open': SALES, 'mgr_a_open': SALES, 'mgr_b_open': "the thin black-haired salesman is speaking in awe: his mouth open, an oval dark opening with a hint of the upper teeth, the same thin line",
 'logan_tube_open': "the blond young man is proclaiming proudly: his mouth wide open in a grin mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_mirror_open': "the blond young man is speaking, puzzled: his mouth open mid-word, a dark opening with a hint of the upper teeth, " + BARE,
 'logan_cream_open': "the blond young man is speaking, delighted: his mouth wide open in a grin mid-word, a dark opening with the upper teeth visible, " + CR,
 'master_two_open': "the blond young man is speaking, delighted: his mouth wide open in a grin mid-word, a dark opening with the upper teeth visible, " + CR,
 'face_a_open': "the blond young man is speaking slowly and doubtfully: his mouth a little open mid-word, a small dark opening with a hint of the upper teeth, " + CR,
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []; NM = sys.argv[1]
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless stated otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is opened; the opening spans the FULL width of the original closed line, both corners stay exactly where they are, and the whole open mouth with its lower lip sits well inside the editable area.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': A + f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(S + 'scripts/jobs_patches_' + NM + '.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
