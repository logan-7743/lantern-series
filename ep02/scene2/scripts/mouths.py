# Mouth-edit prompts for ep02 scene 2 patches (exec'd by mkjobs.py patch mode).  Keys match prep_crops.CROPS.
SI = "a small soft open mouth, a thin dark ink line along the upper lip as in the original line art, the edge of the white upper teeth showing, a dark mouth interior, natural soft pink lower lip; the same delicate anime line art as the rest of her face"
LO = "a dark open mouth with the upper teeth visible, the same skin and line weight"
MOUTH.update({
    'trophy_open': "Logan is speaking, moved and grateful: his mouth open mid-word in a warm open smile, the corners still turned up exactly where they are, " + LO + ". The bandage on his cheek stays exactly as it is",
    'oflat_open': "the man is speaking in a flat, dry, deadpan way: his mouth only slightly open mid-word under the moustache, a small dark opening with a hint of the lower teeth, the same skin, stubble and line weight. The thick black moustache above the mouth stays EXACTLY as it is, every hair unchanged",
    'clink_open': "Siyu is speaking with a small proud smile: her mouth open mid-word, the corners still turned up, " + SI,
    'slump_open': "Logan is speaking wearily, complaining in pain: his mouth open mid-word in a tired, downturned shape, " + LO,
    'talk_open': "Siyu is speaking pleasantly, explaining good news: her mouth open mid-word, " + SI,
    'rich_open': "Logan is mumbling with his mouth full: his lips are parted only a LITTLE, a narrow dark slit of an opening a few pixels tall between the lips (no teeth), cheeks still bulging. VERY IMPORTANT: the short pale-yellow NOODLE end hanging down from the right part of his lips is STILL THERE, drawn exactly as in the original, same position, same length, same colour, hanging over the lower lip; do not remove it. The same skin and line weight",
    'eat_open': "Siyu says one word flatly without looking up: her mouth slightly open mid-word, " + SI,
    'yes_open': "Logan is exclaiming happily: his mouth open mid-word in a big open smile, the corners still turned up exactly where they are, " + LO,
    'grab_open': "Siyu is exclaiming in disbelief: her mouth open wide mid-word, " + SI,
    'small_open': "Logan is speaking in a very small, guilty voice: his mouth only slightly open mid-word, a small worried shape, " + LO,
    'point_open': "Siyu is giving a strict order: her mouth open mid-word, firm, " + SI,
    'nod_open': "Logan is mumbling in his sleep: his slack mouth hanging a little open, a small soft dark opening, no teeth showing, the same skin and line weight. The bandage on his cheek stays exactly as it is",
    'film_open': "Siyu is speaking in a dry, flat, deadpan way: her mouth only slightly open mid-word, " + SI,
    'rect_open': "Logan is speaking hesitantly, searching for a word: his mouth half open mid-word, pulled a little to one side, " + LO,
    'xia_open': "Logan is calling out happily to someone: his mouth open mid-word in a big open smile, the corners still turned up exactly where they are, " + LO + ". The nose above and the bandage on his cheek stay exactly as they are",
    'yell_open': "Siyu is shouting in exasperation: her mouth open wide mid-shout, " + SI,
})
