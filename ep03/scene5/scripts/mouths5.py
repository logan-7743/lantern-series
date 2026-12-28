# Mouth-edit prompts for ep03 scene 5 patches (exec'd by mkjobs5.py patch mode).  Keys match prep_crops.CROPS.
LO = ("a dark open mouth with the upper teeth visible, the same skin and line weight; the two dark dried blood trails from the nose still run down "
      "across the lips and chin exactly where they are, and the lower lip keeps its small dark cut")
MOUTH.update({
    'on_open': "the young man is speaking, hesitant and polite: his mouth half open mid-word, " + LO,
    'lphone_open': "the young man is speaking in a flat, tired monotone: his mouth half open mid-word, barely moving, " + LO,
    'rex_open': "the big man is speaking quietly and coldly, NOT smiling: his mouth slightly open mid-word, a narrow dark opening with a thin edge of the upper teeth, the corners level or turned slightly down, the same dark skin tone, shading and ink line weight",
    'stand_sclosed': "!Change only the mouth: the young woman's mouth is now CLOSED: her lips rest together in one small calm line with the same soft natural lip colour, a neutral gentle expression, not smiling. No teeth, no dark opening; nothing of the old open mouth remains. The closed mouth sits exactly where the open mouth was, the same width, corners in the same places. Exactly ONE mouth. Same head position, same size, same skin and line weight.",
    'stand_lopen': "the young man says one quiet word through a tiny crooked grin: his mouth slightly open mid-word, a small dark opening with the edge of the upper teeth, one corner still turned up, the same skin and line weight; the two dark dried blood trails from the nose still run down across the lips and chin exactly where they are",
    'siyu_open': "the young woman is speaking softly and gently: her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same skin and line weight",
})
