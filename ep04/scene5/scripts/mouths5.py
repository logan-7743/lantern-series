# Mouth-edit prompts for ep04 scene 5 patches (exec'd by mkjobs5.py patch mode).  Keys match prep_crops.CROPS.
LO = ("a dark open mouth with the upper teeth visible, the same skin, stubble and line weight; the lower lip keeps its thin dark scab exactly where it is")
SO = "her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same soft lip colour, skin and line weight"
MOUTH.update({
    'door_open': "the young woman is speaking, dry and flat: " + SO,
    'door_eyes': "!Change only the eyes: the young woman is ROLLING HER EYES. Both irises and pupils have rolled UP and a little to one side, half hidden under the upper eyelids, with clear white showing BELOW each iris; the upper eyelids are half lowered, bored and exasperated. Exactly two eyes, in exactly the same places and the same size as before, the same brown iris colour, the same lashes and line weight. The eyebrows, the hair and the skin stay exactly as they are.",
    'arms_open': "the young man is speaking, loud and delighted, grinning: his mouth wide open mid-word in a happy open grin, the corners in the same places and still turned up, " + LO,
    'two_sclosed': "!Change only the mouth: the young woman's mouth is now CLOSED: her lips rest together in one small calm line with the same soft natural lip colour, a flat unimpressed expression, not smiling. No teeth, no dark opening; nothing of the old open mouth remains. The closed mouth sits exactly where the open mouth was, the same width, corners in the same places. Exactly ONE mouth. Same head position, same size, same skin and line weight.",
    'holds_open': "the young woman is speaking quietly: " + SO,
    'wears_open': "the young woman is speaking quietly and flatly: " + SO + "; the glasses and their frame stay exactly as they are",
    'on_open': "the young man is speaking calmly and plainly, not smiling: his mouth half open mid-word, " + LO,
    'phone_open': "the young woman is speaking through a small sly smile: her small mouth half open mid-word, the corners still lifted a little, a small dark opening with a hint of the upper teeth, the same soft lip colour, skin and line weight",
})
