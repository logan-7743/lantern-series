# Mouth-edit prompts for ep04 scene 2 patches (exec'd by mkjobs2.py patch mode).  Keys match prep_crops.CROPS.
LO = ("a dark open mouth with the upper teeth visible, the same skin and line weight; the small dark scab at the corner of his lower lip stays exactly where it is")
MOUTH.update({
    'zt_open': "the middle-aged man is speaking calmly and kindly: his mouth half open mid-word, a modest dark opening with the edge of the upper teeth, the corners level, the same weathered skin, shading and ink line weight",
    'lhat_open': "the young man is speaking carefully and slowly: his mouth half open mid-word, " + LO,
    'lb_open': "the young man is speaking loudly and urgently: his mouth wide open mid-word, " + LO,
    'gl_open': "the young man is speaking brightly, eager: his mouth open mid-word in a happy shape, " + LO,
    'vp_open': "the big man is speaking in a sweet, polite customer-service voice: his mouth open mid-word, a rounded dark opening with the upper teeth visible, directly under his thin dark moustache which stays exactly as it is, the same skin, shading and ink line weight",
    'he_open': "the old woman is speaking softly and slowly: her mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, the same wrinkled skin, shading and ink line weight",
    'bow_open': "the young man is speaking quietly and plainly: his mouth half open mid-word, " + LO,
    'ra_fix': "!Change only the masked area: remove the fist completely. In its place there is only the shadowed front of the brown corduroy jacket above and the blue denim thigh below, meeting in a dark fold, matching the cloth, colours, shading and ink lines around it. No hand, no fingers, no skin anywhere in the area.",
})
