"""Everything the Bilibili cut of episode 2 changes, in one place.  Times inside CLIPS are seconds inside that voice clip."""
import math

# Voice edits.  clip id -> (pieces (from, to, new position), new clip length).  Whatever is not listed is gone.
CLIPS = {
    1: {'02a': ([(0, 0.560, 0)], 1.20),                                             # "Son of a [bleep]"
        '12': ([(0, 0.80, 0)], 0.85),                                               # only "Come on! Come on!" stays
        '16': ([(0, 1.50, 0)], 1.50)},                                              # "Today?! Ten?!"
    2: {'13': ([(0.70, 4.468, 0)], 3.768)},                                         # starts at "GFC?!"
    3: {'22': ([(0, 3.125, 0), (5.57, 6.956, 4.35)], 5.736)},                       # "The smart ones do it. [beat] You've got till Friday."
}
BLEEPS = {1: [('02a', 0.600, 1.110)]}
MOUTH_KEEPS = {(1, '02a')}                                                          # he still mouths the bleeped word

# Text swaps in the scene's own scripts.  Each old text must occur exactly once or the build stops.
TIMES = {
    1: [("CARDB = L['12'] + wt('12', '变态') - 0.08\n", "CARDB = 1e5\n"),
        ("REACT0 = max(KIDBYE1 + 0.05, CARDB + 2.5)", "REACT0 = KIDBYE1 + 0.25"),
        ("TMD16 = L['16'] + wt('16', '他马得')\n", "TMD16 = 1e5\n"),
        ("SIYU16A_0 = end('16') + 0.35 ", "SIYU16A_0 = 1e5 "),
        ("L['16a'] = SIYU16A_0 + 0.3\n", ""), ("CARDT = L['16a'] + 0.1\n", "CARDT = 1e5\n"),
        ("LPR0 = end('16a') + 0.3 ", "LPR0 = 1e5 "),
        ("SIYU17_0 = LPR0 + 1.2 ", "SIYU17_0 = end('16') + 0.55 "),
        ("('siyu16a', SIYU16A_0), ('lpr', LPR0), ", "")],
    2: [("XIA0 = CARDW + 2.75 ", "XIA0 = 1e5 "), ("L['05a'] = XIA0 + 0.4\n", ""), ("HUSH0 = end('05a') + 0.12 ", "HUSH0 = 1e5 "),
        ("L['05c'] = FIX0 + 0.55\n", ""), ("CARDF = L['05c'] + wt('05c', '你') - 0.1\n", "CARDF = 1e5\n"), ("FROZE0 = L['05c'] + wt('05c', '差') - 0.12 ", "FROZE0 = 1e5 "),
        ("CLINK0 = max(end('05c') + 0.5, CARDF + 2.9) ", "CLINK0 = CARDW + 2.75 "),
        ("('xia', XIA0), ('hush', HUSH0), ('fix', FIX0), ('froze', FROZE0), ", ""),
        ("CARDWC = L['13'] - 0.05 ", "CARDWC = 1e5 ")],
    3: [("FING0 = L['22'] + wt('22', 'while') - 0.1 ", "FING0 = L['22'] + 3.17 "), ("HUD2 = L['22'] + wt('22', 'all') - 0.05 ", "HUD2 = FING0 + 0.18 ")],
}
AUDIO = {
    1: [("pop(CARDB, 0.08, 0.4); boing(CARDB + 0.02, 0.035, 0.3, 300) ", " "),
        ("hit(TMD16 - 0.02, 0.08, 100); buzz(L['16'] + speech_end('16') + 0.08, 0.035, 0.22) ", " "),
        ("for c in np.arange(SIYU16A_0 + 0.05, L['16a'] - 0.05, 0.11): keytick(c, 0.012, -0.3) ", " "),
        ("pop(CARDT, 0.08, 0.4); chime(CARDT + 0.05, 0.022, notes=(1568.0, 2093.0), pan=0.4) ", " "),
        ("plip(LPR0 + 0.12, 1700, 0.05, 0.2) ", " "),
        ("win(LP0 + 0.1, SIYU16A_0) + win(LPR0, SIYU17_0)", "win(LP0 + 0.1, SIYU17_0)"), ("win(SIYU16A_0, LPR0) + ", ""),
        ("L[lid], 1.0)\n", "L[lid], 1.0)\nBLEEP()\n")],
    2: [("whoosh(XIA0 - 0.04, 0.16, 0.05, 500, 5000, -0.2); slurp(XIA0 + 0.02, 0.04, -0.2); twinkle(XIA0 + 0.12, 0.012, 4)\n", ""),
        ("slurp(FIX0 + 0.06, 0.035, 0.3)\n", ""), ("pop(CARDF, 0.08, 0.4); chime(CARDF + 0.05, 0.022, notes=(1568.0, 2093.0), pan=0.4)\n", ""),
        ("droop(FROZE0 + 0.08, 0.03, -0.2, 620, 300, 0.6); plip(FROZE0 + 0.3, 1700, 0.03, -0.3)\n", ""), ("slurp(CLINK0 - 0.5, 0.04, -0.2) ", " "),
        ("pop(CARDWC, 0.08, -0.4); chime(CARDWC + 0.05, 0.022, notes=(1568.0, 2093.0), pan=-0.4) ", " "),
        ("tok(HUSH0 + 1.15, 0.05, 1500, 0.6); tok(HUSH0 + 1.24, 0.03, 1900, 0.65); tok(HUSH0 + 1.37, 0.018, 1700, 0.7)\n", "")],
}
RENDER = {
    1: [("d.text((200, 48), '扫码支付', font=font('heavy', 62), fill=255, anchor='mm')", "d.text((200, 48), '鲜肉包子', font=font('heavy', 62), fill=255, anchor='mm')"),
        ("q = Image.fromarray(QR).resize((330, 330), Image.NEAREST); lay.paste(q, (35, 120))", "SIGN(d, font)"),
        ("def ui_scan(t, t0):\n", "def ui_scan(t, t0): return PAY(t, t0, globals())\ndef _ui_scan_full_cut(t, t0):\n"),
        ("    return card_in(img, CARD_BT, t, CARDB, (1575, 170))", "    return img")],
    2: [("    return card_in(img, CARD_WC, t, CARDWC, (380, 165))", "    return img"),
        ("    return comp(img, CARD_WC, 1.0 if t < CARDWC + 3.0 else 0.0) ", "    return img ")],
}

def sign(d, font):
    """the bun stall's sign: a drawn bun and the price (it was a payment code)."""
    d.pieslice([70, 150, 330, 410], 180, 360, fill=250, outline=60, width=8); d.rounded_rectangle([70, 268, 330, 330], 28, fill=250, outline=60, width=8); d.rectangle([80, 262, 320, 292], fill=250)
    for x0, x1 in ((200, 138), (200, 170), (200, 200), (200, 230), (200, 262)): d.line([(x0, 164), (x1, 222)], fill=90, width=6)
    f = font('heavy', 84); w = d.textlength('3元', font=f); d.text((200, 396), '3元', font=f, fill=40, anchor='mm')

def pay(t, t0, g):
    """the phone before the payment goes through: a plain confirm page (it was a scan screen with a code)."""
    UW, UH, font, DING = g['UW'], g['UH'], g['font'], g['DING']; press = DING - 0.55 <= t
    def dr(im, d):
        d.rectangle([0, 0, UW, 150], fill=(24, 22, 22)); d.text((UW / 2, 82), '付款', font=font('heavy', 64), fill=(255, 255, 255), anchor='mm')
        d.text((UW / 2, 330), '包子铺', font=font('hei', 74), fill=(90, 84, 78), anchor='mm')
        fy, f3 = font('hira', 150), font('heavy', 200); wy, w3 = d.textlength('¥', font=fy), d.textlength('3', font=f3); x0 = UW / 2 - (wy + 14 + w3) / 2
        d.text((x0, 560), '¥', font=fy, fill=(40, 34, 30), anchor='lm'); d.text((x0 + wy + 14, 550), '3', font=f3, fill=(40, 34, 30), anchor='lm')
        d.line([(110, 740), (UW - 110, 740)], fill=(225, 220, 212), width=4)
        d.text((UW / 2, 820), '鲜肉包子  x 1', font=font('hei', 52), fill=(130, 124, 118), anchor='mm')
        k = 10 if press else 0
        d.rounded_rectangle([90 + k, 1010 + k, UW - 90 - k, 1170 - k], 40, fill=(200, 125, 25) if press else (240, 160, 40)); d.text((UW / 2, 1090), '确认付款', font=font('heavy', 72 - k // 3), fill=(255, 255, 255), anchor='mm')
    return g['_ui'](dr, (252, 250, 246))

# Captions.  old Chinese line -> new fields, or None to drop the caption.
CAPTIONS = {
    1: {'他妈的。': dict(zh='真是[哔——]！', py='Zhēn shi [bì——]!', en='Son of a [BLEEP].', tokens='真是|zhēn shi|really ; [哔——] ; ！'),
        '走了走了！别跟变态说话！': dict(zh='走了走了！', py='Zǒu le zǒu le!', en="Come on, let's go!", tokens="走了|zǒu le|let's go ; 走了|zǒu le|let's go ; ！"),
        '今天？！十家？！他马得！': dict(zh='今天？！十家？！', py='Jīntiān?! Shí jiā?!', en='Today?! Ten?!', tokens='今天|jīntiān|today ; ？！ ; 十家|shí jiā|ten (gyms) ; ？！'),
        '"他妈的"，三个字，你错了两个声调。': None},
    2: {'老板！你下面真好吃！': None, '……是“你下的面”。差一个字，差很多。': None,
        '卧槽！GFC？！全球格斗冠军赛？！你打开了吗？！': dict(zh='GFC？！全球格斗冠军赛？！你打开了吗？！', py='GFC?! Quánqiú Gédòu Guànjūnsài?! Nǐ dǎkāi le ma?!', en='GFC?! The Global Fighting Championship?! Did you OPEN it?!', drop_tokens=2)},
    3: {'聪明人趁十根手指都还在的时候卖。': dict(zh='聪明人趁早卖。', py='Cōngmíng rén chèn zǎo mài.', en='"The smart ones do it."', at=("22", 1.78, 3.65), tokens='聪明人|cōngmíng rén|smart people ; 趁早|chèn zǎo|early, while they can ; 卖|mài|sell ; 。')},
}
UNTARGET = {'变态', '下面'}
SCENES = [1, 2, 3]
