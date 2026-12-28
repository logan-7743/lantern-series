# Ep04 scene 5 ("Lantern 眼镜") keys + mouth / face edits.  usage: mkjobs5.py <batch | key,key | key@newname | patchkey,patchkey> [quality]
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU) and ep04/ref/scripts/mkjobs.py (EVERYDAY, HEAL, TAPE).
# Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep04/scene5/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep04/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, HEAL, TAPE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'HEAL', 'TAPE'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep04.png'; GS = REF + 'lantern_glasses.png'; APTM = REF + 'set_apartment_morning.png'; SY = R + 'ep01/scene4/gen/siyu_cage.png'
NOSLEEP = (" THIS MORNING he has not slept at all: light blond STUBBLE on his jaw, chin and upper lip, and dark tired BAGS under both eyes. He wears "
           "the same clothes as yesterday; the brown corduroy jacket is ON.")
LG = LOGAN + EVERYDAY + HEAL + NOSLEEP
LREF = ("The attached character sheet shows Logan exactly (face, hair, brown corduroy jacket with the cream fleece collar, black t-shirt, blue jeans, "
        "the white tape strip on his nose, the faint pink handprints): keep him identical, and ADD the stubble and the under-eye bags.")
GLREF = (" The attached four-panel glasses sheet shows THE LANTERN GLASSES: copy them exactly: thin DARK-GREY rectangular frames with slightly rounded "
         "corners, clear colourless lenses, and exactly ONE addition, a tiny ribbed matte-GOLD barrel the size of a shirt button clipped on the outside "
         "of the wearer's RIGHT temple arm just behind the hinge. Nothing on the other arm. No lights, no wires, no glow.")
GON_F = (" He WEARS the Lantern glasses. In this FRONT view the gold module shows only as a tiny ribbed gold nub just outside the frame corner on the "
         "VIEWER'S LEFT (HIS right temple); there is NOTHING gold on the viewer's right. The lenses are clear and colourless.")
NOGL = " He is NOT wearing glasses: his face is completely bare, no glasses on his face or on his head."
INJ_F = (" Clearly visible in this front view: the short white tape strip across the bridge of his nose; a faint pale-pink handprint on his LEFT cheek "
         "(viewer's right) and a faint pale-pink handprint on his RIGHT cheek (viewer's left); the thin dark scab on his lower lip; a last faint yellow "
         "trace on the SKIN at the outer corner of his LEFT eye (viewer's right) only; stubble; under-eye bags. No blood.")
SYREF = "The attached image of the young woman with long chestnut hair shows Siyu exactly (face, hair, camel coat open over the cream cardigan and white t-shirt, light-blue jeans): keep her identical. IGNORE the cage, the ring light, the tripod and the things in her hands in that image."
SLIP = "a plain mid-GREY open-backed house SLIPPER (a soft slide slipper with one wide plain band over the front of the foot, open at the heel, a flat grey sole, no pattern, no logo)"
ROOM = ("Background, soft focus: the inside of the same small apartment in warm MORNING light: the dark wooden desk with a black angle-poise lamp at "
        "the left, grey walls, a window with pale curtains and bright daylight at the right, dark wooden floor.")
DOORBG = ("Background: he stands in front of his apartment's CLOSED front door: a plain pale grey-beige flat door with a round metal handle, filling "
          "most of the background, a strip of grey wall beside it, warm morning light from the side.")
GROUND = " Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every visible hand."
K = {}
K['siyu_door'] = j('siyu_door.png', STYLE + "\n" + SIYU + "\n" + SYREF + " The other attached image is the apartment: its open front door (centre-right of that drawing) is where she stands.\n"
   "Image: a FIRST-PERSON view from inside the small apartment, looking straight at its OPEN front door at eye level: the pale door frame, the grey "
   "tiled corridor outside, the door leaf swung inward and seen at the far LEFT edge of the frame, plain grey wall to the right of the door frame. "
   "Morning. SIYU STANDS in the doorway FACING the camera, full FRONT view, seen from the knees up, in the CENTRE of the frame, the top of her head "
   "a little below the top edge. Her RIGHT hand (on the VIEWER'S LEFT) hangs at her side holding a small thin white plastic carrier BAG with a few "
   "round white steamed buns showing through it (plain bag, nothing printed). Her LEFT hand (viewer's right) is in her coat pocket. No phone visible. "
   "Her face: completely deadpan and unimpressed, looking straight into the camera, eyebrows level, eyes half-lidded, mouth CLOSED in a small flat "
   "line. She wears NO glasses. Warm morning light on her from the right; cooler grey corridor behind her. The wall area to the RIGHT of the door "
   "frame and the door leaf at the LEFT are plain and calm, with nothing on them. Exactly one person, two arms, five fingers on the visible hand."
   + GROUND + " " + NOTEXT, [SY, APTM])
K['two_shot'] = j('two_shot.png', STYLE + "\n" + LG + "\n" + SIYU + "\n" +
   "The FIRST attached image is Logan's character sheet: " + LREF + " The SECOND attached image is the glasses sheet." + GLREF +
   " Its TOP-RIGHT panel shows exactly how the glasses and the gold module look on his face from HIS right side. The THIRD attached image shows Siyu: " + SYREF + "\n"
   "Image: a medium TWO-SHOT at the open front door of a small apartment, the camera inside the room, SIDE-ON. LOGAN stands on the LEFT half of the "
   "frame, just inside the door, in PROFILE facing the RIGHT of the frame: his nose points to the viewer's RIGHT, so we see the RIGHT side of his "
   "head and face. He is seen from the hips up. He WEARS the Lantern glasses, and because we see his RIGHT side the small ribbed gold module is "
   "clearly visible on the temple arm between the lens and his ear. SIYU stands on the RIGHT half of the frame, in the open doorway, in "
   "three-quarter view facing LEFT toward him, a little shorter than he is, seen from the hips up. With her RIGHT arm she POINTS at the module: her "
   "right arm is raised, index finger extended, the fingertip stopping a hand's width away from the gold module on the side of his glasses, NOT "
   "touching him. Her LEFT hand hangs at her side holding a small thin white plastic bag of round steamed buns. Her face: eyes narrowed at the "
   "module, sceptical, eyebrows drawn together, mouth slightly OPEN asking a question. LOGAN looks at her with a huge proud sleepless closed-mouth "
   "grin; both of his arms hang at his sides; his RIGHT shoulder (the one nearest the camera) sags low. On Logan from this side: the end of the "
   "white tape strip on his nose, a faint pale-pink handprint on his RIGHT cheek (the cheek we see), stubble, a dark bag under his eye; NO yellow "
   "bruise on this side. Behind them: the pale door frame and the open door, the grey corridor outside at the right, a plain grey apartment wall at "
   "the left, warm morning light. Logan has exactly two arms (both down); Siyu has exactly two arms (right: pointing; left: holding the bag). Four "
   "arms in total, each attached to the correct shoulder. Exactly two people." + GROUND + " " + NOTEXT, [LS, GS, SY])
K['logan_arms'] = j('logan_arms.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n"
   "Image: a medium shot (head to hips), FRONT view, the camera at eye level. Logan stands just inside his apartment, presenting himself like a "
   "magician: BOTH ARMS flung out wide to the sides, palms open and turned up, \"ta-da\". His LEFT arm (on the VIEWER'S RIGHT) is fully stretched "
   "out and high; his RIGHT arm (on the VIEWER'S LEFT) is out too but lower with the elbow bent, held back by a sore shoulder, and his RIGHT "
   "shoulder sits lower than the left. His face: a huge, proud, sleepless grin with the mouth CLOSED (lips together, corners far up), eyebrows "
   "raised, eyes bright and a bit manic above the bags." + INJ_F + " Both hands are inside the frame, empty, five fingers each. " + ROOM +
   " Exactly one person, exactly two arms." + GROUND + " " + NOTEXT, [LS, GS])
K['siyu_slipper'] = j('siyu_slipper.png', STYLE + "\n" + SIYU + "\n" + SYREF + " The other attached image is the apartment she stands in; the grey slippers by its door show the slipper design.\n"
   "Image: a FIRST-PERSON view inside the small apartment, at eye level, looking at SIYU, who stands two metres away FACING the camera, seen from "
   "the knees up, in the CENTRE-RIGHT of the frame. She is about to THROW a slipper at the camera: her RIGHT arm (on the VIEWER'S LEFT) is cocked "
   "back and raised, elbow bent, the hand up beside and above her head, gripping ONE " + SLIP + " by its heel end like a throwing dart, the toe of "
   "the slipper pointing at the camera. Her LEFT arm (viewer's right) hangs relaxed at her side, the hand empty. Her feet are planted. Her face: "
   "flat and deadpan, one eyebrow slightly raised, eyes locked on the camera, mouth CLOSED. She wears NO glasses. Exactly ONE slipper in the whole "
   "picture, in her raised right hand. " + ROOM + " The upper LEFT quarter of the frame is a calm plain area of wall. Exactly one person, two arms, "
   "five fingers on each hand." + GROUND + " " + NOTEXT, [SY, APTM])
K['dodge'] = j('dodge.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n"
   "Image: a medium shot (head to hips), FRONT view. " + DOORBG + " He has JUST DODGED something thrown at his head: his whole upper body and head "
   "LEAN far over toward the VIEWER'S LEFT (that is HIS RIGHT), head tilted that way, so his head is in the left-centre of the frame. On the door, "
   "at head height, on the VIEWER'S RIGHT side of the frame, exactly where his LEFT ear was a moment ago, ONE " + SLIP + " is flattened SOLE-FIRST "
   "against the door, caught at the instant it smacks the door, toe pointing up. It does not touch him. His LEFT hand (on the VIEWER'S RIGHT) is "
   "raised in front of his left shoulder making a capital-L shape: the index finger points straight UP, the thumb sticks straight out sideways, "
   "the other three fingers are curled into the palm, the back of the hand toward the camera. His RIGHT arm (viewer's left) hangs low at his side. "
   "His face: thrilled and amazed, eyes wide, mouth OPEN in a shout of triumph." + INJ_F + " Exactly one person, exactly two arms, exactly one "
   "slipper." + GROUND + " " + NOTEXT, [LS, GS])
K['stance'] = j('stance.png', STYLE + "\n" + LG + NOGL + "\n" + "The FIRST attached image: " + LREF + " (but here his glasses are OFF his face and in his hand). The SECOND attached image:" + GLREF +
   " Its BOTTOM-LEFT panel shows them folded in a hand.\n"
   "Image: a medium-wide shot (head to knees), FRONT view. " + DOORBG + " Logan has dropped into a fighting STANCE facing the camera: knees bent, "
   "weight low, chin tucked, eyes locked dead ahead on his opponent (the camera), deadly serious, mouth CLOSED. His RIGHT hand (on the VIEWER'S "
   "LEFT) is up beside his chin in a loose guard fist, the elbow tight to his ribs. His LEFT arm (on the VIEWER'S RIGHT) is stretched straight OUT "
   "TO THE SIDE at shoulder height toward the right edge of the frame, and that hand holds his FOLDED Lantern glasses loosely by the fingertips, "
   "offering them sideways to someone out of frame WITHOUT looking at them: the folded dark-grey glasses are clearly visible in that hand, the tiny "
   "ribbed gold module on one temple arm. His face is bare: no glasses on it." + INJ_F.replace(" Clearly visible in this front view:", " On his bare face:") +
   " Exactly one person, exactly two arms (right: guard by the chin; left: straight out to the side holding the folded glasses), one pair of "
   "glasses, in his left hand only." + GROUND + " " + NOTEXT, [LS, GS])
K['handoff'] = j('handoff.png', STYLE + "\nThe attached four-panel sheet shows THE LANTERN GLASSES; its BOTTOM-LEFT panel shows them folded in a hand." + GLREF + "\n"
   "Image: a CLOSE-UP insert of TWO HANDS and ONE pair of folded glasses, at chest height, in front of a soft-focus plain pale grey-beige door. "
   "From the LEFT edge of the frame: a young man's LEFT hand, fair skin, in the cuff of a tan-brown CORDUROY jacket sleeve, holding the FOLDED "
   "glasses by their left end between thumb and fingertips. From the RIGHT edge of the frame: a slim young woman's RIGHT hand, in the cuff of a "
   "CREAM chunky-knit cardigan showing under a CAMEL wool coat sleeve, her fingers closing round the right end of the same folded glasses. BOTH "
   "hands hold the glasses at the same moment: a handover. The glasses are in the MIDDLE of the frame, large and clear, folded flat, lenses toward "
   "the camera: thin dark-grey rectangular frames, and on ONE folded temple arm, near the hinge, the tiny ribbed matte-gold barrel module, clearly "
   "visible between the two hands. Only ONE gold module. Exactly two hands, five fingers on each, one pair of glasses. No faces in the frame. "
   "Warm morning light." + GROUND + " " + NOTEXT, [GS])
K['hit'] = j('hit.png', STYLE + "\n" + LG + NOGL + "\n" + LREF + " (but here he wears NO glasses).\n"
   "Image: a comic IMPACT close-up, FRONT view: Logan's head and shoulders fill the frame. ONE " + SLIP + " has just SMACKED flat onto the middle of "
   "his face, SOLE-FIRST: the grey sole is pressed flat against his nose and the white tape strip, lying upright (toe up, heel down) along the line "
   "of his nose, covering his nose, the tape and the space between his eyes; we see the TOP of the slipper (its band) facing the camera. His cheeks "
   "and lips squash outward round it, both eyes are squeezed SHUT at either side of it, his eyebrows shoot up, his hair flies up and his head snaps "
   "back a little. The faint pink handprint on each cheek is visible beside the slipper. Nothing is holding the slipper: it was thrown. His hands "
   "are out of frame. Plain pale grey-beige door behind him, soft focus. No blood. No motion lines, no stars (they are added later). Exactly one "
   "person, exactly one slipper. " + NOTEXT, [LS])
K['floor'] = j('floor.png', STYLE + "\n" + LG + NOGL + "\n" + LREF + " (but here he wears NO glasses).\n"
   "Image: a HIGH-ANGLE shot looking almost straight DOWN at the dark wooden floorboards of the small apartment. Logan lies flat on his BACK on the "
   "floor, knocked down, FACE UP toward the camera. His head is in the UPPER-LEFT part of the frame and his body runs diagonally toward the "
   "lower-right; we see him from the top of his head to his knees; he fills the LEFT two-thirds of the frame. His arms are flopped out loosely on "
   "the floor on either side, hands open and empty. ONE " + SLIP + " rests on the middle of his chest, sole down. His face: dazed, staring straight "
   "up at the ceiling (into the camera), eyebrows raised, mouth slightly open; the short white tape strip is still across the bridge of his nose; a "
   "faint pale-pink handprint on each cheek; the thin dark scab on his lower lip; stubble; bags under his eyes. The brown corduroy jacket with the "
   "cream fleece collar is ON, open over the black t-shirt; blue jeans, brown belt. The RIGHT third of the frame is empty dark floorboards with a "
   "soft patch of warm morning light, calm, nothing on it. No blood. Exactly one person, two arms, two legs, exactly one slipper." + GROUND + " " + NOTEXT, [LS])
K['siyu_holds'] = j('siyu_holds.png', STYLE + "\n" + SIYU + "\n" + SYREF + " The other attached image is a four-panel sheet of THE LANTERN GLASSES; its BOTTOM-LEFT panel shows them folded." + GLREF + "\n"
   "Image: a medium shot (head to hips) of Siyu standing in the small apartment, FRONT three-quarter view, her body turned slightly toward the "
   "viewer's left, in the CENTRE-LEFT of the frame. Her RIGHT hand (on the VIEWER'S LEFT) is raised in front of her chest, palm up, and lying on it, "
   "held lightly by her fingers, is the FOLDED pair of Lantern glasses: thin dark-grey rectangular frames folded flat, the tiny ribbed matte-gold "
   "module on one temple arm clearly visible. She is LOOKING DOWN at the glasses in her own hand, head tilted down a little: puzzled, a little "
   "guilty, eyebrows slightly raised, mouth CLOSED in a small line. Her LEFT arm (viewer's right) hangs at her side, the hand empty. She does NOT "
   "wear glasses: her face is bare. No phone visible. " + ROOM + " The upper RIGHT of the frame is a calm plain area of wall. Exactly one person, "
   "two arms, five fingers on each hand, one pair of glasses." + GROUND + " " + NOTEXT, [SY, GS])
K['siyu_wears'] = j('siyu_wears.png', STYLE + "\n" + SIYU + "\n" + SYREF + " The other attached image is a four-panel sheet of THE LANTERN GLASSES; its TOP-LEFT panel shows them on a face from the front." + GLREF + "\n"
   "Image: a CLOSE-UP of Siyu's face and shoulders, FRONT view, eye level, her head in the centre of the frame. She is WEARING a man's glasses "
   "that are clearly TOO BIG for her face: the Lantern glasses (thin dark-grey rectangular frames) have slid halfway DOWN her small nose and sit "
   "low and slightly crooked, so that her eyes look out OVER the top rim of the frames and the lenses sit over her cheeks. The tiny ribbed "
   "matte-gold module is on HER RIGHT temple arm, which is on the VIEWER'S LEFT side of the picture, just outside the frame corner; there is "
   "NOTHING gold on the viewer's right side. The index finger of her RIGHT hand (entering from the viewer's LEFT) touches the outer corner of the "
   "frame on that side, steadying the glasses. Her eyes look straight ahead at something in front of her, flat and unimpressed, eyebrows level; "
   "her mouth is CLOSED in a small line, well below the glasses, with clear skin between the bottom rim and the mouth. The lenses are clear and "
   "colourless. " + ROOM + " Exactly one person, one hand visible with five fingers, one pair of glasses." + GROUND + " " + NOTEXT, [SY, GS])
K['logan_sit'] = j('logan_sit.png', STYLE + "\n" + LG + NOGL + "\n" + LREF + " (but here he wears NO glasses).\n"
   "Image: a HIGH-ANGLE view from a standing person's eye level, looking DOWN at Logan, who SITS on the dark wooden floorboards of his small "
   "apartment, in the CENTRE of the frame, his whole body inside the frame. He sits with his knees drawn up loosely and his forearms resting on his "
   "knees, hands hanging empty. He is turned THREE-QUARTERS AWAY from the camera, facing the upper-left of the frame toward the window light, head "
   "slightly bowed: we see his back in the brown corduroy jacket, the cream fleece collar, the back and side of his blond head, one ear and the "
   "line of one cheek with light stubble, but we do NOT see his eyes or his mouth. He is not looking at the camera. No glasses on him or near him. "
   "On the floor beside him, a little apart: ONE " + SLIP + ". A long warm patch of morning window light lies across the floorboards; the rest of "
   "the floor around him is empty and calm. Blue jeans, white sneakers. Exactly one person, two arms, two legs, exactly one slipper." + GROUND + " " + NOTEXT, [LS])
K['logan_on'] = j('logan_on.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows exactly how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's face and shoulders, FRONT view, eye level, his head in the centre of the frame, a plain soft-focus pale grey wall "
   "behind him with warm morning light from one side. He looks straight at the camera: worn out but calm and decided, a steady honest look, "
   "eyebrows relaxed, mouth CLOSED in a straight line. The lenses of the glasses are clear and colourless, each with a large calm blank area." +
   INJ_F + " The cream fleece collar of the brown corduroy jacket at his neck, black t-shirt. His RIGHT shoulder (viewer's left) is a little lower "
   "than the left. No hands in the frame. Exactly one person. " + NOTEXT, [LS, GS])
K['siyu_phone'] = j('siyu_phone.png', STYLE + "\n" + SIYU + "\n" + SYREF + "\n"
   "Image: a FIRST-PERSON view from someone sitting on the floor, looking slightly UP at SIYU, who stands close in front of the camera, bending "
   "forward a little, seen from the waist up, in the CENTRE-LEFT of the frame. Her RIGHT hand (on the VIEWER'S LEFT) holds a plain black "
   "smartphone UP beside her face at cheek height, its BACK and camera lenses pointing at us: she is FILMING the viewer. The phone is beside her "
   "face and does NOT cover it: her whole face is visible. Her face: the SMALLEST smile, only the corners of her closed mouth lifted a little, "
   "mouth CLOSED, eyes bright and scheming, one eyebrow a touch raised. Her LEFT hand (viewer's right) rests on her hip. She wears NO glasses and "
   "holds NO glasses. The phone is plain black with no logo. " + ROOM + " The RIGHT third of the frame is a calm plain area of wall. No red light "
   "or dot anywhere. Exactly one person, two arms, five fingers on each visible hand, one phone." + GROUND + " " + NOTEXT, [SY])
K['palm'] = j('palm.png', STYLE + "\nImage: an EXTREME close-up, first-person view: the open PALM of a slim young woman's hand pressed flat right "
   "against the camera, covering almost the whole frame: the palm fills the centre, the bases of the four fingers run off the top edge, the thumb "
   "runs off the left edge, the heel of the hand at the bottom. The hand is dark, in shadow and out of focus; thin slivers of bright warm daylight "
   "leak in between the fingers and round the edges of the hand. Exactly one hand, five fingers. " + NOTEXT, [], q='low')
K['slipper'] = j('slipper.png', STYLE + "\nImage: a single prop on a perfectly flat, plain, saturated bright GREEN background with no shadow and no "
   "floor: ONE " + SLIP + ", seen from above at a three-quarter angle, toe pointing to the upper left, filling most of the frame, clean anime "
   "line art and soft cel shading. Nothing else in the picture. " + NOTEXT, [], size='1024x1024', q='low')
BATCH = {'a': ['siyu_door', 'logan_arms', 'siyu_slipper', 'dodge', 'logan_on', 'siyu_holds', 'palm', 'slipper'],
         'b': ['two_shot', 'stance', 'handoff', 'hit', 'floor', 'siyu_wears', 'logan_sit', 'siyu_phone']}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including "
       "the full lower-lip outline, sits well inside the editable area with clear skin below it. There is exactly ONE mouth; nothing of the old closed "
       "mouth line remains.")
MOUTH = {}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        body = MOUTH[k]
        txt = STYLE + "\n" + EDIT + (body[1:] if body.startswith("!") else "Change only the mouth: " + body + "." + SYM + " Same head position, same size.") + " No text."
        open(P + k + '.txt', 'w').write(txt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
if __name__ == '__main__':
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else None
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k.split('@')[0] in K for k in b.split(',')):   # key or key@newname (a retry written to a new file)
        jobs = []
        for k in b.split(','):
            kk, _, nn = k.partition('@'); d = dict(K[kk])
            if q: d['quality'] = q
            if nn: d['out'] = G + nn + '.png'
            jobs.append(d)
        name = 'redo'
    else:
        exec(open(S + 'scripts/mouths5.py').read()); jobs = patch_jobs(b.split(','), q or 'medium'); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
