# Mouth-edit prompts for ep02 scene 1 patches (exec'd by mkjobs.py patch mode).  Keys match prep_crops.CROPS.
SI = "a small soft open mouth, a thin dark ink line along the upper lip as in the original line art, the edge of the white upper teeth showing, a dark mouth interior, natural soft pink lower lip; the same delicate anime line art as the rest of her face"
LO = "a dark open mouth with the upper teeth visible, the same skin, stubble and line weight"
MOUTH.update({
    'door_open': "Siyu is calling out a bright greeting: her mouth open mid-word in a small cheerful shape, " + SI,
    'touch_open': "Logan is speaking hesitantly while wincing: his mouth half open mid-word, lopsided with pain, " + LO,
    'dead_open': "Siyu is speaking in a dry, deadpan, teacherly way: her mouth slightly open mid-word, " + SI,
    'flat_open': "Logan is speaking in a flat, unamused monotone: his mouth half open mid-word, barely moving, " + LO,
    'spot_open': "Siyu is speaking, curious: her mouth slightly open mid-word, " + SI,
    'cap_open': "Logan is speaking nervously: his mouth half open mid-word in a wary grimace, " + LO,
    'weye_open': "Siyu is reading aloud in astonishment: her mouth open mid-word in a small round shape, " + SI,
    'panic_open': "Logan is shouting in panic: his mouth WIDE open mid-shout, a big dark open mouth with upper and lower teeth and the tongue visible, the corners pulled down in horror, the same skin and stubble",
    'shout_open': "Siyu is shouting a correction, exasperated: her mouth open mid-shout (a medium-size open mouth, wider than tall), a dark warm mouth interior with the white upper teeth along the top, a thin DARK BROWN ink line around the mouth as in the original line art (no white or grey rim, no outline halo), a natural soft pink lower lip directly on the skin tone",
    'vib_open': "Siyu is speaking with a huge excited open-mouthed smile: her mouth open mid-word in a wide happy grin, a row of white upper teeth, a dark mouth interior, the corners still turned up exactly where they are, natural pink lower lip; the same delicate anime line art",
    'mirror_open': "Logan is speaking, worried: his mouth half open mid-word in an anxious frown, " + LO,
    'shades_open': "Siyu is speaking with a smug little smirk: her mouth slightly open mid-word, " + SI,
})
