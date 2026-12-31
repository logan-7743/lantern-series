# Mouth-edit prompts for ep07 scene 3, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import sys, json
from prep_crops import SHEETS, A
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/'
BARE = "the same clean skin and line weight, no stubble, his glasses untouched"
OLD = "NO moustache, the same skin creases, the grey chin beard stays exactly as it is"
MOUTH = {
 'fam_open': "the young man with silver hair is SHOUTING a greeting: his mouth wide open, a big dark opening with the upper teeth visible, inside the outline of the face, clean-shaven",
 'ly_terms_open': "the young man with silver hair is speaking smugly: his mouth open mid-word, a dark opening with the upper teeth visible, clean-shaven",
 'ly_quiet_open': "the young man with silver hair is speaking very quietly: his lips parted, a small dark opening with a hint of the upper teeth, inside the outline of the face, clean-shaven",
 'lg_kind_open': "the blond young man is speaking warmly: his mouth open mid-word in a kind smile, a dark opening with the upper teeth visible, " + BARE,
 'si_deal_open': "the young woman is speaking: her very small mouth open mid-word, a small dark opening with a hint of the upper teeth, the same thin line",
 'lg_think_open': "the blond young man is murmuring to himself: his lips a little parted, a small narrow dark opening with a hint of the upper teeth; the hand under his chin stays exactly as it is, " + BARE,
 'ly_pale_open': "the young man with silver hair is speaking faintly: his lips parted, a small dark opening with a hint of the upper teeth, clean-shaven",
 'hand_sh_open': "the blond young man (in profile, facing right) is speaking: his lips parted, a dark opening between the upper and the lower lip that starts at the front of the face; the outline of nose, lips and chin stays where it is",
 'lg_thumb_open': "the blond young man is speaking happily: his mouth open mid-word in a big friendly smile, a dark opening with the upper teeth visible, " + BARE,
 'bai_brow_open': "the old man is speaking gruffly: his mouth half open mid-word, a dark opening with a hint of the lower teeth, " + OLD,
 'lg_salute_open': "the blond young man is announcing himself: his mouth open mid-word, a dark opening with the upper teeth visible, " + BARE,
 'lyk_fist_open': "the young man with silver hair is speaking respectfully: his mouth open mid-word, a dark opening with the upper teeth visible, clean-shaven",
 'si_shock_open': "the young woman is exclaiming in disbelief: her mouth wide open, a dark opening with the upper teeth visible, soft pink lips, the same thin line, her glasses untouched",
 'lg_monkey_open': "the blond young man (he wears NO glasses) is speaking cheerfully: his mouth open mid-word, a dark opening with the upper teeth visible, the same clean skin, no stubble",
 'lg_bare_open': "the blond young man (he wears NO glasses) is speaking quietly and firmly: his mouth open mid-word, a small dark opening with the upper teeth visible, the same clean skin, no stubble",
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
