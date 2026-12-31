# Mouth-edit prompts for ep07 scene 2, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene2/'
BARE = "the same clean skin and line weight, clean-shaven, glasses untouched"
OLD = "NO moustache, the same skin creases, the grey chin tuft stays exactly as it is"
SMILE = "the receptionist is SPEAKING THROUGH HER SMILE: the same smile, both mouth corners still turned up at exactly the same places, but the lips are parted: a smiling open mouth, a clean white row of upper teeth over a small dark opening, soft pink lips, the same thin line; her headset microphone untouched"
LADY = "the brown-haired young woman is speaking drily: her small mouth open mid-word, a dark opening with a hint of the upper teeth, soft pink lips, the same thin line"
MOUTH = {
 'door_open': LADY + ", in the same dim evening light",
 'desk_a_open': SMILE, 'desk_b_open': SMILE, 'desk_c_open': SMILE, 'desk_d_open': SMILE, 'desk_e_open': SMILE,
 'trio_open': "the blond young man is proclaiming proudly and loudly: his mouth wide open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_hero_open': "the blond young man is proclaiming proudly and loudly: his mouth wide open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_sign_open': "the blond young man is speaking with a confident grin: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_excuse_open': "the blond young man is speaking politely: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'si_desk_open': LADY, 'si_nod_open': LADY,
 'bai_pose_open': "the old man is proclaiming grandly: his mouth open mid-word, a dark opening with a hint of the upper teeth, " + OLD,
 'bai_slump_open': "the old man is speaking wearily: his mouth half open mid-word, a small dark opening, " + OLD,
 'hero_eyes': "NOT a mouth: the old man's two EYES are now fully CLOSED: two smooth lowered eyelids, each ending in one dark curved lash line, in quiet shame; no iris, no white of the eye visible; the black eyebrows above stay exactly as they are",
 'tuft': "NOT a mouth: a gust of WIND blows the old man's grey CHIN TUFT sideways: the tuft still grows from the middle of the chin but its tip now streams out horizontally toward the LEFT edge of the panel; where it used to hang there is only his bare neck and the dark-blue collar; the chin outline stays the same",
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
