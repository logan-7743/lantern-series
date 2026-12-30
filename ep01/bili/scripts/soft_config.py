"""Everything the Bilibili cut of episode 1 changes, in one place.  Times inside CLIPS are seconds inside that voice clip."""

# Voice edits.  clip id -> pieces (from, to, new position).  Whatever is not listed is silent.  Every piece gets short fades.
CLIPS = {
    3: {'031c': [(0, 1.040, 0), (1.620, 2.28, 1.075)],                              # "surrounded by [goddamn] idiots"
        '045c': []},                                                                # the whole word goes; a comic sound replaces it
    4: {'058a': [(0, 2.050, 0)]},                                                   # last two syllables go; BLEEPS covers them
    5: {'063': [(0, 0.95, 0), (1.568, 2.50, 1.318), (2.50, 4.16, 2.50)],            # "[Goddamn] calf kicks"
        '080': [(0, 0.52, 0), (0.937, 2.06, 0.637)]},                               # "Biao! [..] Get up! Knee!"
}
BLEEPS = {4: [('058a', 2.095, 2.600)]}                                              # clip id, from, to

# Text swaps in the scene's own audio.py and render.py.  Each old text must occur exactly once or the build stops.
AUDIO_SWAPS = {
    3: [("pop(WOWC0 + 0.04, 0.07, -0.4); chime(WOWC0 + 0.09, 0.02, notes=(1568.0, 2093.0), pan=-0.4)",
         "pop(WOWC0 + 0.04, 0.0, -0.4); chime(WOWC0 + 0.09, 0.0, notes=(1568.0, 2093.0), pan=-0.4); COMIC(L['045c'])")],
}
RENDER_SWAPS = {
    3: [("    return comp(img, CARD_WC, min(1, k * 1.5), scale=0.9 + 0.1 * k, cx=WC_XY[0] + 310, cy=WC_XY[1] + 95)", "    return img")],
    4: [("d.text((x + 34, y + 154), '干', font=font('hira', 70), fill=(200, 70, 60, 255))",
         "d.text((x + 30, y + 158), '[哔——]', font=font('hira', 56), fill=(200, 70, 60, 255))"),
        ("d.text((x + 210, y + 156), 'gàn', font=font('song', 40), fill=(110, 70, 45, 255))",
         "d.text((x + 300, y + 156), '少了一个字', font=font('hira', 36), fill=(110, 70, 45, 255))"),
        ("d.text((x + 210, y + 208), '= \"to do\" (very rude)', font=font('song', 30), fill=(110, 80, 60, 255))",
         "d.text((x + 300, y + 208), '= one word short', font=font('song', 30), fill=(110, 80, 60, 255))")],
}

# Captions.  old Chinese line -> new fields, or None to drop the caption.  'end' moves the end of the cue (seconds, relative).
CAPTIONS = {
    3: {'我身边全是他妈的白痴。': dict(zh='我身边全是白痴。', py='Wǒ shēnbiān quán shì báichī.', en='"I am surrounded by idiots."', end=-0.54,
            tokens='我|wǒ|I ; 身边|shēnbiān|around me ; 全是|quán shì|are all ; 白痴|báichī|idiots ; 。'),
        '卧槽。': None},
    4: {'阿彪！我今天要……干你！': dict(zh='阿彪！我今天要……[哔——]！', py='Ā Biāo! Wǒ jīntiān yào… [bì——]!', en="Biao! Today I'm going to… [BLEEP] you!",
            tokens='阿彪|Ā Biāo|Biao ; ！ ; 我|wǒ|I ; 今天|jīntiān|today ; 要|yào|am going to ; …… ; [哔——] ; ！')},
    5: {'踢小腿。现代打法。我讨厌现代打法。': dict(en='(thinking) "Calf kicks. Calf kicks. I hate the modern game."'),
        '阿彪！他妈的起来！膝盖！': dict(zh='阿彪！起来！膝盖！', py='Ā Biāo! Qǐlái! Xīgài!', en='Biao! Get UP! KNEE!', end=-0.30,
            tokens='阿彪|Ā Biāo|Biao ; ！ ; 起来|qǐlái|get up ; ！ ; 膝盖|xīgài|knee ; ！')},
}
SCENES = [1, 2, 3, 4, 5, 6]
