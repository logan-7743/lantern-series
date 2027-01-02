# Mouth-edit orders for Ep09 scene 5, one masked edit per SHEET of six 512 px tiles (see tiles.py).   usage: mouths.py sheet1 [sheet2]  -> jobs_patches_<sheet>.json
import sys, json
from prep_crops import SHEETS, _R
S = 'ep09/scene5/'
BARE = "the same clean skin and line weight, no stubble, his glasses untouched"
MOUTH = {
 'si_stacks_open': "the young woman is speaking drily: her mouth open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips",
 'tl_form_open': "the calm woman is speaking quietly: her mouth open mid-word, a small dark opening with a hint of the upper teeth, no smile",
 'si_warn_open': "the young woman is speaking seriously: her mouth open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips",
 'lg_live_open': "the blond young man is calling out happily: his mouth wide open in a big smile, a dark opening with the upper teeth visible, " + BARE,
 'tl_sign_open': "the calm woman is speaking quietly: her mouth open mid-word, a small dark opening with a hint of the upper teeth, no smile",
 'lg_jia_open': "the blond young man is proudly pronouncing one word: his mouth wide open, a dark opening with the upper teeth visible, along the SAME slanted line, " + BARE,
 'si_nine_open': "the young woman is SHOUTING with joy: her mouth wide open in a huge smile, a big dark opening with the upper teeth visible, soft pink lips; nothing of the old narrow smile remains",
 'lg_count_open': "the blond young man is counting slowly aloud: his mouth open mid-word, a dark opening with the upper teeth visible, along the SAME slanted line, " + BARE,
 'lg_which_open': "the blond young man is asking slowly: his mouth open mid-word, a dark opening with the upper teeth visible, along the SAME slanted line, " + BARE,
 'si_time_open': "the young woman is speaking soberly: her mouth open mid-word, a small dark opening with a hint of the upper teeth, soft pink lips, no smile",
 'tm_face': "this is NOT a child: redraw the whole face, ears and visible hair as a cheerful 58-YEAR-OLD Chinese woman: dark hair strongly streaked with GREY, laugh lines and crow's feet at the closed happy eyes, clear smile folds from nose to mouth, slightly hollow mature cheeks with a firm adult jaw, thin short eyebrows, rosy cheeks, still laughing with the mouth open and the upper teeth visible; the white headscarf, collar and sleeves untouched",
 'bai_face': "the old man's mouth and chin: the mouth is now CLOSED in a flat line, his cheek a little full of food; NO moustache and no white strands at all, clean skin above the lip; only the short neat GREY beard tuft on the chin stays, and ONE small white cube of TOFU is stuck in it; the jaw line and the collar untouched",
 'lg_year_open': "the blond young man is SHOUTING with joy: his mouth wide open, a big dark opening with the upper teeth visible, " + BARE,
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the " + ('mouth' if name != 'sheet3' else 'part of the face') + "); everything else in every panel stays exactly as it is: same face position, same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where a mouth is opened. "
           "The open mouth spans the FULL width of the old closed line, both corners stay where they are, and the whole mouth with its lower lip sits well inside the editable area with clear skin below it.\n")
    if name == 'sheet3': txt = txt[:txt.index('Each panel keeps')] + "Flat clean anime colours, the same line weight as the rest.\n"
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    open(f'{_R}/{S}prompts/{name}.txt', 'w').write(txt + "No text, no letters, no captions, no numbers.")
    json.dump([{'out': f'crops/{name}.png', 'prompt': f'@{S}prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [f'{S}gen/crops/{name}_base.png'], 'mask': f'{S}gen/crops/{name}_mask.png', 'fidelity': 'high'}], open(f'{_R}/{S}scripts/jobs_patches_{name}.json', 'w'), indent=1)
