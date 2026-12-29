# Mouth-edit prompts for ep05 scene 3 patches (exec'd by mkjobs3.py patch mode).  Keys match prep_crops.CROPS.
LO = "a dark open mouth with the upper teeth visible, the same skin and line weight"
SO = "her small mouth half open mid-word, a small dark opening with a hint of the upper teeth, the same soft lip colour, skin and line weight"
MOUTH.update({
    'two_siyu_open': "the young woman is speaking, dry and flat: " + SO,
    'two_logan_open': "the young man is speaking, worried and a little queasy, not smiling: his mouth half open mid-word, " + LO,
    'cond_open': "the young man is speaking slowly and carefully, concentrating, not smiling: his mouth open mid-word in a rounded shape, " + LO,
    'wave_open': "the young man is calling out a cheerful greeting: his mouth wide open mid-word in a happy open grin, the corners in the same places and still turned up, " + LO,
    'kid_open': "the little boy is shouting happily: his mouth wide open mid-shout in a big delighted open grin, a dark opening with a row of small upper teeth and a hint of tongue, the corners still turned up, the same skin and line weight",
    'point_open': "the young man is protesting, alarmed: his mouth open wide mid-word, " + LO,
    'kplain_open': "the stocky woman is speaking flatly, unimpressed, not smiling: her mouth half open mid-word, the corners still turned down, a dark opening with a hint of the upper teeth, the same skin and line weight",
    'collar_open': "the young woman is speaking, dry and flat: " + SO,
    'crowd_arm': "!Change only the central young man's arm in the editable area: his arm on the viewer's left side of his body now HANGS STRAIGHT DOWN at his side, relaxed, the brown corduroy sleeve continuous from the shoulder down to the cuff, the hand low by his thigh just above the wooden rail with the fingers loosely curled (one hand, five fingers). There is NO raised hand any more: where the raised hand was there is now the front of his brown corduroy jacket (a chest pocket with a button) and the edge of the fleece collar. Exactly one arm on that side. The people beside him, the background and everything outside the editable area stay exactly as they are.",
    'collar_phone': "!Change only the young woman's arm in the editable area: she is NOT holding a phone any more. The phone is gone completely. Her arm on the viewer's right side of her body now hangs down at her side with the hand tucked into the pocket of her long camel coat. Where the phone and the raised hand were there is now her white T-shirt, the cream knit cardigan with its buttons, the coat front and her long brown hair, drawn to continue what is around them. No phone, no raised hand, no extra fingers. Everything outside the editable area stays exactly as it is.",
})
