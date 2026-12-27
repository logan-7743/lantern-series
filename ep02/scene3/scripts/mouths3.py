# Mouth-edit prompts for ep02 scene 3 patches (exec'd by mkjobs3.py patch mode).  Keys match prep_crops.CROPS.
LO = "a dark open mouth with the upper teeth visible, the same skin, stubble and line weight"
RX = ("the same huge curved grin, now OPEN mid-word: the grin line becomes the upper lip, a full row of big white upper teeth directly under it, a dark "
      "mouth interior below the teeth, and a lower lip line following the same curve; the two mouth corners and the cheek creases stay exactly where "
      "they are; the same dark skin tone, shading and ink line weight")
MOUTH.update({
    'hstop_open': "Logan is speaking, wary and tired: his mouth half open mid-word, " + LO,
    'capt_open': "Logan is speaking, uneasy: his mouth half open mid-word in a small wary shape, " + LO,
    'corr_open': "Logan is speaking, politely correcting someone: his mouth half open mid-word, " + LO,
    'chk_open': "Logan is speaking, unimpressed, doing arithmetic aloud: his mouth half open mid-word, " + LO,
    'flat_open': "Logan is speaking in a flat, calm monotone: his mouth half open mid-word, barely moving, " + LO,
    'lpoint_open': "Logan is speaking firmly: his mouth open mid-word, " + LO,
    'off_open': "Logan is speaking quietly, worried: his mouth half open mid-word, " + LO,
    'cold_open': "the big man is speaking quietly and coldly, NOT smiling: his mouth slightly open mid-word, a narrow dark opening with a thin edge of the upper teeth, the corners level or turned slightly down, the same dark skin tone, shading and ink line weight",
    'arms_open': "the big man is booming a friendly greeting: " + RX,
    'keys_open': "the big man is talking cheerfully: " + RX,
    'thumb_open': "the big man is speaking proudly: " + RX,
    'rpoint_open': "the big man is talking, amused: " + RX,
    'sit_open': "the big man is talking, relaxed and smug: " + RX,
    'andring': "!Remove the ring: the masked area shows only the bare knuckles and fingers of the same clenched hand, the same skin tone, shading folds and ink lines continuing naturally. No ring, no jewellery, nothing gold.",
})
