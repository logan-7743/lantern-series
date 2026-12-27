# Ep02 scene 1 (the morning after) key drawings + mouth edits.  usage: mkjobs.py <batch> -> jobs_<batch>.json   (batch name, or comma list of patch keys)
import sys, json
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/'
G0 = E1 + 'gen/'; G1 = E1 + 'scene1/gen/'; G4 = E1 + 'scene4/gen/'; G6 = E1 + 'scene6/gen/'; G = S + 'gen/'; P = S + 'prompts/'
ns = {}
exec(open(E1 + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, GLASSES, SIYU = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GLASSES', 'SIYU'))
EYE = (" FIGHT DAMAGE from yesterday (must be clearly visible): a big BLACK EYE on his LEFT eye (the eye on the VIEWER'S RIGHT when he faces the camera): "
       "a dark purple-blue bruise ring around that eye socket, the upper and lower lids puffy and swollen, that eye narrower than the other; a small "
       "adhesive bandage strip on his LEFT cheekbone just below that bruise (viewer's right), exactly as in the attached images. His RIGHT cheek (viewer's "
       "left) has NO bandage. His RIGHT eye (viewer's left) is completely normal with NO bruise.")
HOME = GLASSES + " At home: a soft grey hoodie, black shorts, bare feet. His glasses are ON and the purple black eye shows around and under the LEFT lens (viewer's right)."
MARKS = " He slept on his keyboard: a faint pink GRID of small square key imprints is pressed into his LEFT cheek and jaw (viewer's right), below the bandage."
LG = LOGAN + EYE + HOME
LREF = ("Use the attached images as the exact reference for Logan (same character: face, hair, glasses, black eye, grey hoodie); the night-time desk image "
        "also shows his apartment.")
SREF = "Use the attached images as the exact reference for Siyu's face, hair and camel coat over a cream cardigan (same character)."
APT = ("Setting: Logan's tiny rented studio apartment in a Chinese city, EARLY MORNING, the same room as in the attached night-time desk image: a small "
       "dark-wood desk against the left wall with a black articulated desk lamp (switched off), a silver laptop, stacked orange instant-noodle cups and a "
       "palm-sized ribbed gold paper-lantern-shaped device glowing softly; dark metal folding chairs; a window with open grey curtains showing a pale "
       "blue-gold morning sky and apartment towers; an unmade bed; a small kitchenette at the back. Warm golden morning sunlight streams in, soft dust "
       "motes, bright and airy (NOT night).")
APTBG = ("Background: Logan's small studio apartment in soft focus, bright EARLY MORNING: warm golden sunlight from a window with grey curtains, a "
         "kitchenette shelf, pale walls.")
GROUND = ("Everything is grounded: hands wrapping what they hold, nothing floating. Correct anatomy, five fingers on every hand, exactly two arms per person.")
LR = [G6 + 'apt_desk.png', G1 + 'logan_cash.png']
SR = [G1 + 'siyu_ring.png', G4 + 'siyu_cage.png']
ENV = "a thick matte GOLD envelope with a round black wax seal (the seal is blank, no letters)"
CAPP = "a cheap plain RED baseball cap (no logo, no writing)"

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
K = {}
K['wide_sleep'] = j('wide_sleep.png', STYLE + "\n" + LG + " A large purple-red bruise on the outside of his LEFT calf.\n" + LREF +
   " Prop: use the attached product image for the glowing Lantern device.\n" + APT + "\n"
   "Image: the SAME medium-wide camera angle as the attached night-time desk image, but the next MORNING. Logan has fallen ASLEEP at the desk: slumped "
   "forward FACE-DOWN on the open laptop's keyboard, his face hidden (we see only the top and side of his blond head, his glasses pushed up crooked into "
   "his hair), both arms limp on the desk either side of the laptop. His bruised LEFT leg is still stretched out with the heel resting on the second folding "
   "chair, and a MELTED ice pack, a limp, sagging, half-empty clear-blue plastic bag of water, is draped over the calf, with a small puddle on the floor under "
   "it. On the desk beside the softly glowing gold Lantern device lie " + ENV + ", still SEALED, lying flat, and " + CAPP + ". The desk lamp is off. "
   + GROUND + " " + NOTEXT, [G6 + 'apt_desk.png', G0 + 'prop_lantern.png'])
K['screen'] = j('screen.png', STYLE + "\nThe attached image shows Logan (blond, grey hoodie) and his desk at night; this is the next morning.\n"
   "Image: a close-up insert from directly BEHIND Logan: in the lower third of the frame, the back of his short blond head (faded sides, messy top) and "
   "his grey hoodie shoulders, slumped face-down asleep with his forehead on the laptop keyboard. Above his head, the open silver laptop's SCREEN faces "
   "the camera squarely and fills the upper two-thirds of the frame: a large flat rectangle showing a completely BLANK, plain, pure white empty page "
   "(nothing on it at all), with a thin dark bezel. Warm morning sunlight from the right, the desk and wall softly blurred. " + NOTEXT, [G6 + 'apt_desk.png'])
K['door_siyu'] = j('door_siyu.png', STYLE + "\n" + SIYU + "\n" + SREF + " The attached night-time doorway image is the reference for this apartment's "
   "wooden front door and entry (coat hook on the left wall, a low shelf), now in bright morning light.\n"
   "Image: a medium shot from inside the apartment looking at the open front door in the MORNING: Siyu has just let herself in and is stepping through "
   "the doorway, bright daylight in the hallway behind her. Her LEFT hand, lowered at her side, carries a thin translucent white plastic takeaway bag "
   "holding a sealed paper cup of soy milk and two long golden fried dough sticks (youtiao) poking out of a paper sleeve. Her RIGHT hand holds her "
   "smartphone up at chest height pointed into the room, filming (we see the BACK of the phone with its camera lenses). A bright, breezy vlogger pose "
   "with her usual deadpan face and a tiny smile, mouth closed. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, SR + [G6 + 'apt_door.png'])
K['logan_lift'] = j('logan_lift.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APT + "\n"
   "Image: a medium close-up across the desk, front three-quarter view: Logan has JUST lifted his head a few centimetres off the laptop keyboard, only "
   "half awake: hair flattened on one side, eyes half-open and unfocused, squinting toward the camera, mouth closed in a groggy confused grimace. His "
   "glasses sit crooked on his nose. Both forearms on the desk beside the open laptop (seen from behind/side). " + GROUND + " " + NOTEXT, LR)
K['phone_pov'] = j('phone_pov.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APTBG + "\n"
   "Image: a straight-on, centred close-up portrait of Logan's head and shoulders, as a phone camera held in front of him sees him: he stares blankly "
   "into the lens, just woken up, hair messy, a flat, confused, slightly embarrassed expression, mouth closed. The black eye is big and obvious. His "
   "glasses sit slightly crooked. Even framing with some empty background above his head and in the top corners. " + NOTEXT, LR)
K['touch_eye'] = j('touch_eye.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APTBG + "\n"
   "Image: a medium close-up of Logan sitting at his desk facing the camera, gingerly touching the swollen cheek just BELOW his bruised LEFT eye with "
   "the fingertips of his LEFT hand (the hand on the viewer's right side of the frame) and WINCING at the sting: the bruised eye squeezed nearly shut, "
   "eyebrows pinched, shoulders hunched, lips pressed in a pained flat line (mouth closed). His right forearm rests on the desk. Glasses slightly crooked. "
   + GROUND + " " + NOTEXT, LR)
K['siyu_deadpan'] = j('siyu_deadpan.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + APTBG + "\n"
   "Image: a medium close-up (chest up) of Siyu standing in the apartment, placed on the LEFT half of the frame, body turned slightly toward camera-right, "
   "a perfectly DEADPAN teacherly face, eyes half-lidded, one eyebrow a touch raised, mouth closed. Her RIGHT hand holds her smartphone up at shoulder "
   "height, filming something off-frame to the right (we see the back of the phone). Her left arm hangs down out of frame. The RIGHT half of the frame "
   "is calm, empty, softly blurred background. " + GROUND + " " + NOTEXT, SR)
K['logan_flat'] = j('logan_flat.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APT + "\n"
   "Image: a medium shot across the desk of Logan sitting facing the camera, his face completely FLAT and unamused: eyes half-lidded, eyebrows level, "
   "mouth closed in a straight line. His RIGHT arm reaches across the desk and his right hand is closing around a white paper cup of soy milk with a "
   "plastic lid and a straw, which stands on the desk beside an open thin white plastic takeaway bag with two long golden fried dough sticks (youtiao) in "
   "a paper sleeve. His left forearm rests on the desk. At the near edge of the desk lie " + ENV + ", still sealed, and " + CAPP + ". Glasses on straight. "
   + GROUND + " " + NOTEXT, LR)
K['siyu_spot'] = j('siyu_spot.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + APTBG + "\n"
   "Image: a medium shot of Siyu standing beside a dark-wood desk in the apartment, leaning forward a little, eyes narrowed with sudden sharp curiosity, "
   "looking down toward the lower right of the frame, her LEFT hand pointing down with the index finger at something on the desk (off-frame, lower "
   "right). Her right hand holds her smartphone lowered at her side. Mouth closed. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, SR)
K['env_cu'] = j('env_cu.png', STYLE + "\nThe attached image shows the exact gold envelope with its black wax seal and the exact red cap; draw the SAME two objects.\n"
   "Image: a close-up INSERT, three-quarter view from above, of a dark-wood desk in warm golden MORNING sunlight: lying flat on the desk, " + ENV +
   ", still SEALED, its flap side up with the seal in the middle, the gold surface catching the sunlight; beside it " + CAPP + ". A corner of a ribbed "
   "gold lantern-shaped device glows at the top edge of the frame. Soft shadows, both objects flat on the desk. " + NOTEXT, [G6 + 'mat_insert.png'])
K['logan_cap'] = j('logan_cap.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APTBG + "\n"
   "Image: a medium shot of Logan sitting on his folding chair, leaning AWAY, holding " + CAPP + " out at arm's length in front of him, pinched gingerly "
   "by the brim between the thumb and fingers of BOTH hands, as if it might bite him; he eyes the cap sideways with a nervous, wary grimace, shoulders "
   "hunched, mouth closed. Logan has exactly two arms, both holding the cap. " + GROUND + " " + NOTEXT, LR)
K['rip'] = j('rip.png', STYLE + "\nThe attached image shows the exact gold envelope with its black wax seal.\n"
   "Image: a dynamic close-up of a young woman's two slim hands (camel wool coat sleeves with cream chunky-knit cardigan cuffs) TEARING the short end of "
   "the thick matte gold envelope open in one decisive rip: her left hand grips the envelope, her right hand has ripped a strip off its end, the torn "
   "strip pulled away to the right, small gold paper scraps flying, the edge of a gold card peeking out of the torn end. The black wax seal is visible on "
   "the envelope. Blurred dark-wood desk and warm morning light behind. Exactly two hands, five fingers on each. " + NOTEXT, [G6 + 'mat_insert.png'])
K['card_cu'] = j('card_cu.png', STYLE + "\n"
   "Image: a close-up of a young woman's hand (camel wool coat sleeve with a cream chunky-knit cuff) holding up a thick rectangular LANDSCAPE-format "
   "luxury invitation card made of matte GOLD foil with a thin embossed darker-gold border line near its edge. The face of the card is completely BLANK "
   "smooth gold (no writing, no emblem) and faces the camera squarely, filling most of the frame; her thumb rests on the card's bottom-left corner and "
   "her fingers are behind it. Soft-focus bright morning apartment background. Five fingers. " + NOTEXT)
K['siyu_wide'] = j('siyu_wide.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + APTBG + "\n"
   "Image: a medium close-up of Siyu holding a thick gold foil card in BOTH hands at chest height, reading it (we see the plain gold BACK of the card, "
   "no writing). Her eyes have gone WIDE with shock and dawning excitement, eyebrows high, pupils small, mouth closed tight. Siyu has exactly two arms. "
   + GROUND + " " + NOTEXT, SR)
K['logan_panic'] = j('logan_panic.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APTBG + "\n"
   "Image: a comedic medium shot of Logan in full PANIC, half risen from his folding chair: eyes wide (the bruised left eye open as far as the swelling "
   "allows), eyebrows shot up, his LEFT hand clutching the hair on top of his head, his RIGHT hand clutching " + CAPP + " against his chest, mouth closed "
   "in a tight, wobbly, horrified line, a few sweat drops flying off him. Logan has exactly two arms. " + GROUND + " " + NOTEXT, LR)
K['siyu_shout'] = j('siyu_shout.png', STYLE + "\n" + SIYU + "\n" + SREF + " The third attached image shows her a moment earlier holding the gold "
   "invitation card: draw the SAME card, the same size (a large LANDSCAPE rectangle about 20 cm wide, wider than her hand is long).\n" + APTBG + "\n"
   "Image: a medium shot of Siyu STANDING, placed on the LEFT half of the frame, leaning forward toward camera-right, exasperated: eyebrows furrowed, "
   "eyes sharp, mouth closed in a tight annoyed pout. Her RIGHT hand holds the large landscape gold foil card up beside her face, held horizontally "
   "(wider than tall), its plain BLANK gold front toward the camera, and her LEFT index finger jabs at the card. The RIGHT half of the frame is empty, "
   "softly blurred background. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, SR + [G + 'siyu_wide.png'])
K['siyu_vibrate'] = j('siyu_vibrate.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + APTBG + "\n"
   "Image: a close-up of Siyu's face and shoulders, both fists clenched up under her chin, trembling with barely contained excitement: eyes HUGE and "
   "sparkling with star-shaped highlights, a wide closed-mouth grin, a pink blush, small tremble lines around her shoulders. Siyu has exactly two arms. "
   + NOTEXT, SR)
K['logan_mirror'] = j('logan_mirror.png', STYLE + "\n" + LG + MARKS + "\n" + LREF + "\n" + APTBG + "\n"
   "Image: a close-up seen from his dark laptop screen's point of view: Logan leans in close toward the camera, studying his own face in the dark "
   "screen, chin tilted up a little, eyebrows knitted with worry, mouth closed in a worried frown. His LEFT hand (on the viewer's right side of the "
   "frame) pinches the left temple arm of his glasses beside his ear, nudging the glasses as he inspects the bruise; the hand does NOT cover his face, "
   "the bruise or the bandage. His right hand is out of frame. The blurred top edge of the laptop keyboard at the very bottom of the frame. Warm morning "
   "light. Five fingers. " + NOTEXT, LR)
K['siyu_shades'] = j('siyu_shades.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + APTBG + "\n"
   "Image: a medium shot of Siyu standing facing the camera with a smug, confident deadpan smirk, mouth closed. Her RIGHT hand holds up a pair of "
   "comically OVERSIZED glossy black square sunglasses at shoulder height (held by one temple arm), just pulled out of her coat pocket, and her LEFT "
   "hand holds " + CAPP + " at chest height. She carries NO bag: no tote, no strap on her shoulders. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, SR)
K['reveal'] = j('reveal.png', STYLE + "\n" + LOGAN + GLASSES + " At home: a soft grey hoodie.\n" + LREF + "\n" + APTBG + "\n"
   "Image: a straight-on, symmetrical medium close-up of Logan sitting facing the camera, wearing " + CAPP + " pulled low on his head and a pair of "
   "comically OVERSIZED glossy black sunglasses worn ON TOP OF his regular thin-rimmed glasses: the thin dark-grey frames of his normal glasses are "
   "clearly visible peeking out just above the top edge of the big sunglasses and at the temples. The huge sunglasses completely hide both eyes. A small "
   "adhesive bandage strip on his RIGHT cheekbone (viewer's left). A totally deadpan, flat, defeated expression, mouth closed in a straight line. He looks "
   "like a cheap knock-off of a fight-promoter tycoon. Clear empty background in the upper right of the frame. " + NOTEXT, LR)
BATCH = {'a': ['wide_sleep', 'screen', 'door_siyu', 'logan_lift', 'phone_pov', 'touch_eye', 'siyu_deadpan', 'env_cu'],
         'b': ['logan_flat', 'siyu_spot', 'logan_cap', 'rip', 'card_cu', 'siyu_wide', 'logan_panic', 'siyu_shout', 'siyu_vibrate', 'logan_mirror', 'siyu_shades', 'reveal']}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including "
       "the full lower-lip outline, sits well inside the editable area with clear skin below it.")
MOUTH = {}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        body = MOUTH[k]
        txt = STYLE + "\n" + EDIT + (body[1:] if body.startswith('!') else "Change only the mouth: " + body + "." + SYM + " Same head position, same size.") + " No text."
        open(P + k + '.txt', 'w').write(txt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
if __name__ == '__main__':
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k in K for k in b.split(',')):
        jobs = [dict(K[k], quality=q) for k in b.split(',')]; name = 'redo'
    else:
        exec(open(S + 'scripts/mouths.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
