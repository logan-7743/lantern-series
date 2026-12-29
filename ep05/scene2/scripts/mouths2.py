# Mouth-edit prompts for ep05 scene 2 patches (exec'd by mkjobs2.py patch mode).  Keys match prep_crops.CROPS.
LO = "a dark open mouth with the upper teeth visible, the same skin and line weight, clean-shaven"
BO = ("the thin older man is speaking loudly through his grin: his mouth open mid-word in a wide happy open grin, the corners in the same places and still "
      "turned up, a dark opening with the upper teeth visible; the wooden toothpick stays exactly where it is, stuck at the same corner of his mouth, "
      "the same length and angle; the same skin, wrinkles and line weight")
MOUTH.update({
    'arms_open': BO,
    'count_open': BO,
    'hurt_open': "the young man, seen in three-quarter profile, is speaking, hurt and indignant: his mouth open mid-word, " + LO,
    'lean_open': "the young man is speaking plainly, a polite request: his mouth half open mid-word, " + LO,
    'thumb_open': "the young man is speaking, cheerful and confident, still smiling: his mouth open mid-word in an open smile, the corners in the same places and still turned up, " + LO,
    'lump_open': "the young man is speaking flatly, dismayed, not smiling: his mouth half open mid-word, " + LO + "; the pale lump of food and the chopsticks below stay exactly as they are",
})
