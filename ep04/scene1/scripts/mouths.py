# Mouth-edit prompts for ep04 scene 1 patches (exec'd by mkjobs.py patch mode).  Keys match prep_crops.CROPS.
LA_ = ("a dark open mouth with the upper teeth visible, the same skin and line weight; the two dark dried blood lines from the nose still run down "
       "across the lips exactly where they are, and the lower lip keeps its small red cut")
LB_ = ("a dark open mouth with the upper teeth visible, the same skin and line weight; the small red cut and drop of blood on the lower lip stay "
       "exactly where they are; there is no other blood")
DO_ = ("a narrow dark opening with a thin edge of the upper teeth, the corners level, NOT smiling, the same pale skin tone, the same fine lines beside "
       "the mouth, the same ink line weight; the blue mask under her chin is untouched")
MOUTH.update({
    'two_open': "the young man is speaking, earnest and careful: his mouth half open mid-word, " + LA_,
    'fing_open': "the young man is speaking, pleased with himself, pronouncing one word very clearly: his mouth half open mid-word, the smug little smile still at the corners, " + LB_,
    'docw_open': "the older woman is speaking flatly while she writes, barely moving her lips: her mouth slightly open mid-word, " + DO_,
    'syr_open': "the older woman is speaking flatly and patiently: her mouth half open mid-word, " + DO_,
    'siyu_open': "the young woman is speaking quietly, deadpan: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same soft lip colour, the same skin and line weight",
    'ots_open': "the young man resting his chin on the woman's shoulder is speaking quietly, mid-word: his mouth slightly open, a small dark opening with a thin edge of the upper teeth along the same slanted mouth line, the same skin and line weight; the small red cut on the lip stays; the brown coat shoulder and her hair below the mouth are untouched",
    'wall_closed': "!Change only the mouth: the young man's mouth is now CLOSED tight in fright: his lips pressed together in one short wobbly horizontal line, the corners pulled down, the lower lip with its small red cut. No teeth, no dark opening, no tongue; nothing of the old open mouth remains. The closed mouth sits where the middle of the open mouth was, the same width. The skin of the chin below it is plain skin. Exactly ONE mouth. Same head position, same size, same skin tone, shading and line weight; the red slap marks on the cheeks are untouched.",
})
