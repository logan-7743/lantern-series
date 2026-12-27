# Mouth-edit prompts for ep02 scene 1 v2 patches (exec'd by mkjobs2.py patch mode).  Keys match prep_crops.CROPS.
SI = "a small soft open mouth, a thin dark ink line along the upper lip as in the original line art, the edge of the white upper teeth showing, a dark mouth interior, natural soft pink lower lip; the same delicate anime line art as the rest of her face"
LO = "a dark open mouth with the upper teeth visible, the same skin, stubble and line weight"
KI = "a small simple anime child's open mouth: a thin dark-brown outline, a dark warm-red interior with a small pink tongue, no teeth detail, drawn directly on the same skin tone (no white or grey rim)"
MOUTH.update({
    'kidp_open': "the little boy is shouting excitedly: his mouth open mid-word in a small happy shape, " + KI,
    'kids_open': "the little boy is speaking in delighted amazement: his mouth open mid-word in a happy open smile, the corners still turned up, " + KI,
    'grin_open': "Logan is speaking cheerfully with a friendly smile: his mouth open mid-word in a happy open grin, the corners still turned up exactly where they are, " + LO,
    'ltouch_open': "Logan is speaking hesitantly while wincing: his mouth half open mid-word, lopsided with pain, " + LO + ". The fingers touching his cheek stay exactly as they are",
    'desk_open': "Siyu is speaking fast and tensely into the phone: her mouth open mid-word, " + SI,
    'dead2_open': "Siyu is speaking in a dry, flat, deadpan way: her mouth only slightly open mid-word, " + SI,
    'lok_open': "Logan is speaking with calm confidence and a determined smile: his mouth open mid-word in a firm, confident open smile, the corners still turned up exactly where they are, " + LO,
    'lphone_open': "Logan is exclaiming in alarm: his mouth open mid-word in a startled shape, " + LO,
})
