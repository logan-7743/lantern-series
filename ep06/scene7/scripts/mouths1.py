# Mouth-edit prompts for ep06 scene 4, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep06/scene7/'
BARE = "the same clean skin and line weight, no stubble, the red print on his cheek and his glasses untouched"
OLD = "NO moustache, the same skin creases, the grey chin beard stays exactly as it is"
MOUTH = {
 'logan_table_open': "the blond young man is speaking gloomily: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_worry_open': "the blond young man is speaking, worried: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_lean_open': "the blond young man is asking a sincere favour: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'logan_daddy_open': "the blond young man is asking a very sincere question: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'last_open': "the blond young man is speaking quietly: his mouth a little open mid-word, a small dark opening with a hint of the upper teeth, " + BARE,
 'si_ask_open': "the young woman is making a cheerful offer: her small mouth open mid-word, a dark opening with a hint of the upper teeth, soft pink lips, the same thin line",
 'si_bet_open': "the young woman is speaking slyly: her small mouth open mid-word, a dark opening with a hint of the upper teeth, soft pink lips, the same thin line",
 'si_shut_open': "the young woman mouths a silent word through clenched teeth: her lips parted wide, both rows of small teeth together visible, soft pink lips, the same thin line; her eyes stay shut",
 'tielan_talk_open': "the calm young woman is speaking flatly: her mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same thin line",
 'tielan_close_open': "the calm young woman is speaking flatly: her mouth half open mid-word, a dark opening with a hint of the upper teeth, the same thin line",
 'tl_cloud_open': "the young woman (in profile, facing left) is speaking: her lips parted, a narrow dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose, lips and chin stays where it is",
 'luye_in_open': "the young man with silver hair is SHOUTING with a grin: his mouth wide open, a big dark opening with the upper teeth visible, inside the outline of the face, clean-shaven",
 'ly_point_open': "the young man with silver hair is speaking in awe: his mouth open mid-word, a dark opening with the upper teeth visible, clean-shaven",
 'bai_bowl_open': "the old man is speaking gruffly: his mouth half open mid-word, a dark opening with a hint of the lower teeth, " + OLD,
 'bai_title_open': "the old man is proclaiming proudly: his mouth open mid-word, a dark opening with the upper teeth visible, " + OLD,
 'bai_talk_open': "the old man is speaking gruffly: his mouth open mid-word, a dark opening with a hint of the upper teeth, " + OLD,
 'bai_gaze_open': "the old man is speaking firmly: his mouth open mid-word, a dark opening with a hint of the upper teeth, " + OLD,
 'bai_horizon_open': "the old man (in profile, facing left) is speaking solemnly: his lips parted, a dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose, lips and chin stays where it is, " + OLD,
 'shake_open': "the old man is speaking gruffly: his mouth half open mid-word, a small dark opening, " + OLD,
 'bai_stand_open': "the old man is speaking coldly: his mouth half open mid-word, a small dark opening with a hint of the upper teeth, " + OLD,
 'brow_up': "NOT a mouth: change ONLY the one thick jet-black EYEBROW inside the marked area: its outer half has jumped UP and arches sharply in irritation, two short skin creases above it; the skin under it is smooth and empty where the brow was; the eye below stays exactly as it is",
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
