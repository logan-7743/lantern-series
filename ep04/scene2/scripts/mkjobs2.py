# Ep04 scene 2 ("十家") keys + mouth edits.  usage: mkjobs2.py <batch | key,key | patchkey,patchkey> [quality]
# Character wording: ep01/scripts/mkjobs.py (STYLE, NOTEXT, LOGAN, SIYU, DUO) and ep04/ref/scripts/mkjobs.py (GL_ON, EVERYDAY, HEAL, ZHENG, OWNER7, GRANNY).
# Only drawn sheets are attached as references; never a photo of a real person.  All readable text is added later in code.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep04/scene2/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep04/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, GL_ON, EVERYDAY, HEAL, ZHENG, OWNER7, GRANNY = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GL_ON', 'EVERYDAY', 'HEAL', 'ZHENG', 'OWNER7', 'GRANNY'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU, DUO = n1['SIYU'], n1['DUO']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LG = REF + 'logan_ep04.png'; ZH = REF + 'zheng.png'; OW = REF + 'owner7.png'; HE = REF + 'he_nainai.png'
SY4 = R + 'ep01/scene4/gen/siyu_cage.png'; SP = R + 'ep01/gen/sheet_spies.png'; VI = R + 'ep01/scene3/gen/v_int.png'; CAPREF = R + 'ep02/ref/logan_ep02_outfit.png'
LH = LOGAN + GL_ON + ' Plain glasses, nothing attached to them.' + EVERYDAY + HEAL
CLEAN = ' All characters are drawn with the same clean anime line and soft cel shading (the older characters too: simple clean faces, not painterly).'
LREF = ("The attached character sheet of the blond young man shows Logan's exact look this week (face, hair, thin dark-grey glasses, brown corduroy "
        "jacket with cream fleece collar, black t-shirt, blue jeans, the white tape strip on his nose, a faint pink handprint on each cheek, the small "
        "lip scab): keep him identical.")
LFACE = (" On his face, clearly visible: glasses ON; the white tape strip across the bridge of his nose; a faint pale-pink handprint on his LEFT "
         "cheek (viewer's right) and one on his RIGHT cheek (viewer's left); a thin dark scab on the middle of his lower lip; a last faint yellow "
         "trace at the outer corner of his LEFT eye (viewer's right) only. No blood. His RIGHT shoulder (viewer's LEFT) sits clearly lower than his left.")
SIYU2 = SIYU.replace("Travel outfit", "Outfit") + " Her phone is NOT in her hands: it is out of sight in her coat pocket. She is not filming."
SYREF = ("The attached image of the young woman with long chestnut hair shows Siyu's exact face, hair, camel coat, cream cardigan and light-blue "
         "jeans: keep her identical (ignore the phone, ring light, extra jacket and cage in that image).")
CAP = "a plain mid-GREY baseball CAP with a curved brim (no logo, no writing, nothing printed on it)"
CAPR = " One attached sheet (a young man in a black hoodie) is ONLY a reference for the plain grey baseball cap as a prop; do not draw that man or his clothes."
GROUND = "Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every hand, exactly two arms per person."
LAPTOP = "a closed plain dark-grey LAPTOP (no logo, no stickers)"
OFFICE = ("Setting: Coach Zheng's small, tidy GYM OFFICE on a grey weekday morning: pale walls, a plain wooden DESK, a metal filing cabinet, a few "
          "plain framed certificates with blank pale paper (no writing), a potted plant; a big interior WINDOW in the back wall looks onto the clean "
          "empty training floor with blue-grey grappling MATS. Soft cool daylight. No signs, no posters with writing.")
SPIES = DUO.replace(", holding a handful of sunflower seeds", "").replace(", holding a pen and a clipboard notebook", "")
SPREF = ("The attached model sheet shows Fat Bro and Thin Bro exactly (faces, hair, navy overalls over grey t-shirts, black headsets): keep them "
         "identical. The other attached image shows the inside of their surveillance van (cramped, dark panels, a wall of small monitors, a desk "
         "covered in sunflower-seed shells): the same van, but now it is DAYTIME and the monitors are dark and switched off.")
OREF = "The attached character sheet shows the huge gym owner exactly (beard, grey cap worn low, black vest top, black shorts, barefoot): keep him identical."
GYM7 = ("Setting: a rough old STRIKING GYM: bare concrete walls, a row of worn black heavy bags on chains in the background, a wide dark-red "
        "floor MAT whose front edge meets a grey concrete floor, harsh overhead tube light. No posters, no signs, no writing.")
HREF = "The attached character sheet shows Grandma He exactly (tiny, white bun, faded-blue track jacket, faded-red hand wraps, black trousers, cloth shoes): keep her identical."
GYM10 = ("Setting: a TINY old one-ring BOXING GYM in a back street, late afternoon: one small raised boxing RING with faded red and blue ropes "
         "fills most of the room, pale green paint PEELING off the walls, a single old brown HEAVY BAG hanging from the ceiling, MENDED with wide "
         "strips of silver-grey tape, a bare bulb, warm dusty low sunlight through one high window. No writing anywhere.")
K = {}
K['street'] = j('street.png', STYLE + "\n" + LH + "\n" + SIYU2 + "\n" + LREF + " " + SYREF + "\n"
   "Image: a wide shot of an ordinary Chinese city SIDE STREET on a clear cool MORNING: a row of small shopfronts and two or three small gyms "
   "(glass doors, roll-up shutters, a pair of boxing gloves hanging in one window), every signboard a BLANK plain coloured panel with no writing, "
   "parked bicycles, a tree, long soft morning shadows. LOGAN and SIYU walk side by side along the pavement TOWARD the camera, seen full-length, "
   "medium-small in the frame, a little left of centre. LOGAN is on the LEFT of the picture: he carries " + LAPTOP + " tucked under his LEFT arm "
   "(the arm on the VIEWER'S RIGHT, the side next to her), his RIGHT arm hanging heavy with the RIGHT shoulder (viewer's LEFT) clearly lower; glasses "
   "ON, the white tape strip on his nose, hopeful, looking ahead at the gyms, mouth closed. SIYU is on the RIGHT of the picture, at HIS LEFT side, "
   "looking DOWN at a small white PAPER NAPKIN that she holds open in BOTH hands in front of her chest, reading it, her mouth slightly OPEN as she "
   "talks, flat and businesslike. Exactly two people in the foreground (a couple of tiny far-away passers-by are fine). Logan has exactly two arms "
   "(left: holding the laptop against his side; right: hanging). Siyu has exactly two arms (both holding the napkin). " + GROUND + " " + NOTEXT, [LG, SY4])
K['tript'] = j('tript.png', STYLE + "\nThe attached sheet (a young man in a black hoodie) is ONLY a reference for a plain mid-grey baseball cap as a prop; do not draw that man.\n"
   "Image: a comic-style TRIPTYCH: the picture is divided into exactly THREE EQUAL TALL VERTICAL PANELS side by side, separated by two straight "
   "thin WHITE vertical gutters, each panel a separate scene in a different small Chinese gym reception, all in daylight.\n"
   "LEFT PANEL: a gym FRONT DESK seen from the customer's side. Behind the desk stands the owner, a lean Chinese man of about 45 in a plain red "
   "polo shirt, ALREADY wearing " + CAP + " on his head; he holds one open palm up toward us in a flat 'no' and his head is turned aside, eyes "
   "closed, refusing before anyone has spoken.\n"
   "MIDDLE PANEL: a CLOSED GLASS DOOR of a gym seen from OUTSIDE on the street: the glass door is shut, the lights inside are off, and " + CAP +
   " HANGS from the INSIDE door handle behind the glass. Nobody is in this panel.\n"
   "RIGHT PANEL: a young woman RECEPTIONIST in a plain white polo shirt stands behind a counter with a polite fixed smile, POINTING with one finger "
   "at a sheet of plain white PAPER taped to the wall beside her (the paper is completely BLANK, nothing written on it); behind her, through an "
   "opening, a full class of people in sportswear is busy training on mats; " + CAP + " lies on the counter in front of her.\n"
   "One grey cap in each panel, three caps in total. Each person has two arms and five fingers per hand. " + NOTEXT, [CAPREF])
K['z_wide'] = j('z_wide.png', STYLE + "\n" + ZHENG + "\n" + LH + "\n" + SIYU2 + "\n" + OFFICE + "\n"
   "The attached sheets show Coach Zheng, Logan and Siyu: keep all three identical to their sheets." + CAPR + "\n"
   "Image: a WIDE establishing shot of the office seen from the side, the desk in the middle of the picture seen end-on-ish so both sides of it are "
   "clear. On the RIGHT side of the picture, COACH ZHENG sits BEHIND the desk in an office chair, facing LEFT toward his visitors, forearms resting "
   "on the desk, calm and serious, mouth closed, NOT wearing any hat. On the desk in front of him lies " + CAP + ", by itself, and beside it stands "
   "a small framed family PHOTO seen from behind. On the LEFT side of the picture, LOGAN sits on a plain visitor's chair in FRONT of the desk, "
   "facing RIGHT toward Zheng, " + LAPTOP + " held on his lap with his LEFT hand, the tape strip on his nose, glasses on, sitting up straight and "
   "hopeful. SIYU STANDS just behind Logan's chair at the far left, arms folded, coat open, watching Zheng. Through the big interior window in the "
   "back wall: the empty blue-grey mats of the gym floor. Exactly three people; each has exactly two arms. " + GROUND + " " + NOTEXT, [ZH, LG, SY4, CAPREF])
K['z_talk'] = j('z_talk.png', STYLE + "\n" + ZHENG + "\n" + OFFICE + "\nThe attached character sheet shows Coach Zheng exactly: keep him identical." + CAPR + "\n"
   "Image: a MEDIUM shot (head to desk top), straight-on FRONT view from the visitor's side of the desk: COACH ZHENG sits behind his wooden desk "
   "facing the camera, in the centre of the frame, his head in the UPPER half of the picture. He is NOT wearing a hat. His forearms rest on the "
   "desk; his RIGHT hand (viewer's left) lies flat and his LEFT hand (viewer's right, with the plain wedding band) is turned PALM UP, open, in a "
   "calm asking gesture. He looks at the person across the desk with a kind, tired, half-apologetic face, mouth CLOSED. Both cauliflower ears "
   "visible. On the desk, well ABOVE the bottom edge of the picture: on the VIEWER'S LEFT, " + CAP + " lying by itself, brim toward us; on the "
   "VIEWER'S RIGHT, a small standing framed FAMILY PHOTO angled so we can see its picture: a simple snapshot of a smiling woman and two young "
   "children (tiny simple cartoon figures, no detail). Behind him the interior window onto the empty blue-grey mats. The bottom fifth of the "
   "picture is only plain desk top. Exactly one person, two arms, five fingers on each hand, one cap, one photo frame. " + NOTEXT, [ZH, CAPREF])
K['z_cap'] = j('z_cap.png', STYLE + "\n" + ZHENG + "\n" + OFFICE + "\nThe attached character sheet shows Coach Zheng exactly: keep him identical." + CAPR + "\n"
   "Image: a MEDIUM CLOSE-UP (head to chest), three-quarter FRONT view from the visitor's side of the desk. COACH ZHENG, bare-headed (NOT wearing "
   "a hat), holds " + CAP + " UP in front of his chest, pinching it by the tip of its BRIM between the thumb and first two fingers of his RIGHT "
   "hand (the hand on the viewer's left), at arm's length away from himself, the cap dangling, the way you would hold something that smells bad. "
   "He looks at the cap sideways with a wary, unhappy face, mouth slightly OPEN as he speaks. His LEFT hand rests on the desk at the bottom of the "
   "frame. The cap is in the centre-left of the picture, clearly lit, well above the bottom of the frame. Behind him the interior window onto the "
   "blue-grey mats, soft focus. Exactly one person, two arms, five fingers on each hand, exactly ONE cap. " + NOTEXT, [ZH, CAPREF])
K['l_hat'] = j('l_hat.png', STYLE + "\n" + LH + "\n" + LREF + "\n" + OFFICE.replace("a big interior WINDOW in the back wall looks onto", "(behind him: the office door and a pale wall; NOT in view:") + ")\n"
   "Image: a MEDIUM CLOSE-UP (head to mid-chest), straight-on FRONT view from across a desk: LOGAN sits on a plain visitor's chair facing the "
   "camera, head in the UPPER half of the picture. He is completely SERIOUS, the look of a man who has learned something the hard way: brows "
   "low, eyes fixed on something held up just in front of him (below the camera), mouth CLOSED in a firm line." + LFACE + " His LEFT hand (viewer's "
   "right) holds " + LAPTOP + " upright on his lap, only its top edge in frame; his RIGHT arm (viewer's left) hangs. Behind him, soft focus: a pale "
   "office wall and a closed door. Exactly one person, two arms. " + NOTEXT, [LG])
K['l_butt'] = j('l_butt.png', STYLE + "\n" + LH + "\n" + LREF + "\n"
   "Image: a MEDIUM shot, straight-on FRONT view from behind a wooden office desk: LOGAN has jumped up from his chair and LEANS forward over the "
   "desk toward the camera, BOTH hands planted FLAT on the desk top, palms down, fingers spread, arms straight (his LEFT hand on the viewer's "
   "right, his RIGHT hand on the viewer's left), like a salesman making his final offer. His face is desperate, earnest and hopeful all at once: "
   "eyebrows up, eyes wide and bright behind his glasses, mouth CLOSED, a bead of sweat on his temple. His head is in the UPPER half of the "
   "picture; the desk top and both hands are in the lower third, above the bottom edge." + LFACE + " Behind him, soft focus: a pale office wall, "
   "a closed door and an empty visitor's chair pushed back with " + LAPTOP + " left on its seat. Exactly one person, exactly two arms, five "
   "fingers on each hand. " + NOTEXT, [LG])
K['s_eyes'] = j('s_eyes.png', STYLE + "\n" + SIYU2 + "\n" + SYREF + "\n"
   "Image: a MEDIUM CLOSE-UP (head to waist), front view: SIYU stands in a small pale office with her ARMS FOLDED across her chest, coat open. "
   "Her EYES are SHUT tight and her face is tipped slightly UP toward the ceiling, lips pressed into a thin flat line, one eyebrow twitching: the "
   "face of someone silently dying of second-hand embarrassment and asking the ceiling for strength. Her head is in the upper half of the picture. "
   "Behind her, soft focus: a pale wall, the edge of a metal filing cabinet and a potted plant. Exactly one person, two arms (both folded), no "
   "phone in sight. " + NOTEXT, [SY4])
K['desk_hands'] = j('desk_hands.png', STYLE + "\nThe attached sheets are references for the two men's sleeves and hands only.\n"
   "Image: a CLOSE top-down three-quarter view of a plain clean WOODEN DESK TOP that fills the whole picture (warm mid-brown wood grain, soft cool "
   "daylight from the upper left, nothing else on it). Only TWO HANDS are in the picture, far apart, with a wide stretch of EMPTY bare wood "
   "between them in the middle of the picture.\n"
   "At the BOTTOM edge, coming up from the bottom centre: a young man's LEFT hand (thumb on the VIEWER'S RIGHT side of the hand) in the cuff of a "
   "tan-brown CORDUROY jacket sleeve, lying relaxed on the desk, palm DOWN, fingers loosely extended and pointing UP toward the middle of the "
   "desk, fingertips ending about one third of the way up the picture.\n"
   "At the TOP edge, coming down from the top centre: an older man's RIGHT hand in the cuff of a plain mid-GREY fleece sleeve, thick strong "
   "fingers; its index and middle fingers are extended and pointing DOWN toward the middle of the desk, fingertips resting on the wood, as if "
   "they had just gently PUSHED something small across the desk; the other fingers are curled. Its fingertips end about one third of the way down.\n"
   "The middle third of the desk between the two sets of fingertips is completely EMPTY, clean bare wood (no object, no mark, no shadow). "
   "Exactly two hands, five fingers on each. " + NOTEXT, [LG, ZH])
K['pave4'] = j('pave4.png', STYLE + "\n" + SIYU2 + "\n" + LH + "\n" + SYREF + " " + LREF + "\n"
   "Image: a medium shot on the PAVEMENT outside a small gym on a grey weekday morning; behind them the gym's closed glass door and a plain BLANK "
   "signboard. SIYU stands in the FOREGROUND, on the LEFT half of the picture, waist-up, facing the camera, hands deep in her coat pockets, "
   "staring flatly into the middle distance past the camera, completely deadpan, saying something dry to nobody, mouth slightly OPEN, small. "
   "LOGAN stands a step BEHIND her on the RIGHT half of the picture, smaller, shoulders slumped, " + LAPTOP + " tucked under his LEFT arm (the "
   "arm on the VIEWER'S RIGHT), his RIGHT shoulder (viewer's left) clearly lower, looking down at the ground, mouth closed, glasses on, the "
   "white tape strip on his nose. Both heads are in the upper half of the picture. Exactly two people, each with two arms. " + GROUND + " " + NOTEXT, [SY4, LG])
K['g_boss'] = j('g_boss.png', STYLE + "\n" + OWNER7 + "\n" + OREF + "\n" + GYM7 + "\n"
   "Image: a LOW-ANGLE full shot looking UP at the huge gym owner. He STANDS barefoot at the front EDGE of the dark-red mat, facing the camera, "
   "legs apart, his thick ARMS FOLDED across his chest, the grey cap worn LOW so his eyes are in its shadow, glaring down at the camera with a "
   "bored, hard scowl; his mouth is slightly OPEN, baring his teeth on one short word. He fills the centre of the frame like a wall, head near the "
   "top of the picture, feet above the bottom fifth. Behind him the heavy bags and bare concrete. Exactly one person, two arms (folded), two legs. " + NOTEXT, [OW])
K['g_logan'] = j('g_logan.png', STYLE + "\n" + LH + "\n" + SIYU2 + "\n" + LREF + " " + SYREF + "\n" + GYM7 + "\n"
   "Image: a MEDIUM shot, front view. LOGAN stands in the centre-left, waist-up, facing the camera, looking UP at someone much taller just off "
   "camera, with the bright, eager face of a student who has finally understood the question: eyebrows up, a happy open smile about to form, "
   "mouth CLOSED, his LEFT index finger (the hand on the VIEWER'S RIGHT) raised beside his face in an 'aha!' gesture. His RIGHT arm (viewer's "
   "left) hangs at his side, RIGHT shoulder lower." + LFACE + " SIYU stands a step behind him on the RIGHT of the picture: she hugs " + LAPTOP +
   " flat against her chest with her LEFT arm, and her RIGHT hand is coming UP toward his shoulder to stop him, too late; her eyes are wide with "
   "alarm, mouth a small 'o'. Both heads in the upper half of the picture. Logan has exactly two arms (left: finger raised; right: hanging). Siyu "
   "has exactly two arms (left: holding the laptop; right: reaching). Exactly two people. " + GROUND + " " + NOTEXT, [LG, SY4])
ROLLCAM = ("Camera: a SIDE VIEW at mat level, looking across the front edge of the dark-red mat; the grey concrete floor is on the RIGHT of the "
           "picture and the mat stretches away to the LEFT. ")
K['roll_a'] = j('roll_a.png', STYLE + "\n" + LH + "\n" + LREF + "\n" + GYM7 + "\n"
   "Image: " + ROLLCAM + "LOGAN is about to do a judo-style FORWARD SHOULDER ROLL onto the mat. He is in the centre of the picture, in PROFILE, "
   "his whole body FACING LEFT (toward the mat), so the camera sees the LEFT side of his body. He is CROUCHED very low at the mat's edge in a "
   "deep staggered squat, in his brown corduroy jacket and blue jeans, in plain white SOCKS (no shoes on). His LEFT arm (the arm nearer the "
   "camera) reaches DOWN and forward, the LEFT hand already flat on the mat and the LEFT shoulder dipping toward the mat. His head is TUCKED: chin "
   "to his chest and turned AWAY from the camera toward his right shoulder, so we see mostly the back and top of his blond head and his left ear, "
   "the thin temple arm of his glasses just visible. His RIGHT arm (the far arm) is held TIGHT against his ribs, elbow in, protected, not reaching. "
   "His back is rounded like a ball. On the concrete floor BEHIND him, at the RIGHT of the picture, his two plain WHITE SNEAKERS stand neatly "
   "side by side, empty. Nobody else in the picture. Exactly one person, two arms, two legs, two socked feet, and two empty shoes. " + GROUND + " " + NOTEXT, [LG])
K['roll_b'] = j('roll_b.png', STYLE + "\n" + LH + "\n" + OWNER7 + "\n" + SIYU2 + "\n" + LREF + " " + OREF + " " + SYREF + "\n" + GYM7 + "\n"
   "Image: a WIDE shot across the dark-red mat, the moment AFTER a forward roll. Three people, well separated, no one touching.\n"
   "LEFT of the picture, on the mat: LOGAN has rolled and come up KNEELING, facing the camera: his LEFT KNEE is DOWN on the mat and his RIGHT FOOT "
   "is PLANTED flat in front (right knee up), in white SOCKS, no shoes. BOTH ARMS are thrown out wide to the sides, palms open: 'ta-da!'. A huge "
   "proud grin, mouth open, hair ruffled, glasses on and slightly crooked, the white tape strip on his nose, brown corduroy jacket rumpled.\n"
   "CENTRE of the picture: the HUGE gym owner stands barefoot on the mat with his thick ARMS still FOLDED, grey cap low, head turned to look DOWN "
   "over his shoulder at Logan with flat disbelief. He has not moved.\n"
   "RIGHT of the picture, on the grey concrete floor off the mat: SIYU stands hugging " + LAPTOP + " against her chest with her LEFT arm, her "
   "RIGHT HAND flat over her EYES. On the floor near her feet: two plain white SNEAKERS, empty, side by side.\n"
   "Logan has exactly two arms (both spread wide) and two legs. The owner has exactly two arms (folded) and two legs. Siyu has exactly two arms "
   "(left: laptop; right: hand over her eyes). Exactly three people." + CLEAN + " " + GROUND + " " + NOTEXT, [LG, OW, SY4])
K['g_point'] = j('g_point.png', STYLE + "\n" + OWNER7 + "\n" + OREF + "\n" + GYM7 + "\n"
   "Image: a MEDIUM shot (head to waist), front three-quarter view. The huge gym owner ROARS, mouth wide OPEN, teeth showing, a vein standing "
   "out on his thick neck, the grey cap low over furious eyes. His RIGHT arm (on the VIEWER'S LEFT) is thrust out STRAIGHT to the side at "
   "shoulder height, his whole arm one rigid line, index finger POINTING hard toward the LEFT edge of the picture: at the door. His LEFT arm "
   "hangs at his side with the fist clenched. His head is in the upper half of the picture, on the right of centre, so the long pointing arm "
   "fits inside the frame. Behind him the heavy bags and bare concrete, soft focus. Exactly one person, exactly two arms, five fingers on each hand. " + NOTEXT, [OW])
K['van_pang'] = j('van_pang.png', STYLE + "\n" + SPIES + "\n" + SPREF + "\n"
   "Image: a MEDIUM shot of FAT BRO alone, sitting at the cluttered desk inside the van in DAYLIGHT (pale daylight comes through a small side "
   "window on the left; the monitors behind him are dark). He is in the centre of the picture, facing the camera, head in the UPPER half. There "
   "is a plain beige STICKING PLASTER (a band-aid) stuck ACROSS THE BRIDGE OF HIS NOSE. He holds a plain black SMARTPHONE to his LEFT ear with "
   "his LEFT hand (the hand on the VIEWER'S RIGHT); his headset hangs round his neck. With his RIGHT hand (viewer's left) he holds up a small "
   "glossy LAMINATED CARD at chest height, its BACK toward us (a plain blank white rectangle), and his eyes are on the card: he is reading from "
   "it. His face wears a big, fake, sugary customer-service SMILE, eyebrows politely raised, mouth CLOSED in the smile. The desk in front of him "
   "and the floor are covered in black-and-white striped sunflower-seed SHELLS, with an open paper bag of seeds. Only Fat Bro is in the picture. "
   "Exactly one person, two arms, five fingers on each hand, one phone, one card. " + NOTEXT, [SP, VI])
K['van_shou'] = j('van_shou.png', STYLE + "\n" + SPIES + "\n" + SPREF + "\n"
   "Image: a MEDIUM shot of THIN BRO alone, sitting on a low seat inside the same van in DAYLIGHT, facing the camera, head in the UPPER half of "
   "the picture, round wire glasses on, headset on. On his KNEES sits an open, completely EMPTY brown CARDBOARD CARTON, its flaps open, its "
   "front side facing the camera as one large flat BLANK plain cardboard panel (nothing printed on it). His LEFT hand (viewer's right) holds a "
   "CLIPBOARD upright on the box's edge, its paper turned toward himself so we see only the brown BACK of the clipboard. His RIGHT hand (viewer's "
   "left) holds a PEN RAISED beside his head like a teacher making a point. His expression is serious and professional, a consultant giving "
   "feedback, eyebrows together, mouth slightly OPEN mid-sentence. Sunflower-seed shells on the floor; dark van panels and a dark switched-off "
   "monitor behind him. Only Thin Bro is in the picture. Exactly one person, two arms, five fingers on each hand, one box, one clipboard, one pen. " + NOTEXT, [SP, VI])
K['he_wide'] = j('he_wide.png', STYLE + "\n" + GRANNY + "\n" + HREF + CAPR + "\n" + GYM10 + "\n"
   "Image: a WIDE establishing shot from inside the gym. In the CENTRE-LEFT, GRANDMA HE, tiny, sits on the edge (apron) of the boxing ring with "
   "her feet dangling above the floor, her wrapped hands resting on her knees, looking toward the door. Right beside her, on the floor on the "
   "VIEWER'S RIGHT of her, stands a plain wooden STOOL, and on the stool lies " + CAP + ", by itself. On the wall behind the ring, high up, hangs "
   "one old faded POSTER: a pale sun-bleached rectangle with only the dark SILHOUETTE of a tall standing fighter on it (no face, no writing). At "
   "the RIGHT of the picture hangs the old heavy bag mended with tape. In the FAR BACKGROUND at the right, the open street DOOR with a small brass "
   "bell above it: two small figures stand in the doorway against the daylight, a blond young man in a brown jacket with a laptop under his LEFT "
   "arm and a young woman in a long camel coat beside him, both hesitating on the threshold. Exactly three people; each has two arms and two legs. " + NOTEXT, [HE, CAPREF])
K['he_close'] = j('he_close.png', STYLE + "\n" + GRANNY + "\n" + HREF + CAPR + "\n" + GYM10 + "\n"
   "Image: a MEDIUM shot (head to knees), front view: GRANDMA HE sits on the edge of the boxing ring, the ropes behind her, her head in the UPPER "
   "half of the picture, a little LEFT of centre. Her wrapped hands rest on her knees. She looks straight at the camera (at the young people in "
   "her doorway) with a gentle, sorry, clear-eyed face, mouth CLOSED, and her head TILTS a little toward her LEFT (the viewer's RIGHT), nodding "
   "at the stool beside her. On the VIEWER'S RIGHT of the picture, level with her waist and well above the bottom edge, the top of a plain wooden "
   "STOOL with " + CAP + " lying on it, clearly visible. Warm dusty light. Exactly one person, two arms, five fingers on each wrapped hand, one cap. " + NOTEXT, [HE, CAPREF])
K['poster'] = j('poster.png', STYLE + "\n" + GYM10 + "\n"
   "Image: a straight-on, flat, FRONTAL close view of one old fight POSTER pinned to the peeling pale-green wall of the gym, the poster upright "
   "(portrait), filling most of the picture's height, in the CENTRE; peeling paint, a crack and an old nail on the wall to both sides. The poster "
   "is sun-FADED and curling at one corner, its colours washed out: a faded dark-red background with a pale gold glow in the middle. On it, ONLY "
   "A SILHOUETTE: the solid flat BLACK shape of a very TALL, lean, LONG-ARMED fighter standing in a relaxed pose seen from the front, long arms "
   "hanging, with a wide championship BELT slung over ONE SHOULDER (the belt also in silhouette, with a single dull gold plate). The figure is "
   "an anonymous flat black shape: NO face, NO features, NO skin, NO hair detail, no tattoos. The poster has a plain empty faded band across the "
   "TOP and a plain empty faded band across the BOTTOM (both blank, for lettering to be added later), and a plain white rectangular STICKER, "
   "blank, stuck slightly crooked across the lower part of the poster below the figure's knees. Warm dusty late-afternoon light, the shadow of "
   "a ring rope falling across the wall. Nobody in the picture. " + NOTEXT)
K['l_bow'] = j('l_bow.png', STYLE + "\n" + LH + "\n" + SIYU2 + "\n" + LREF + " " + SYREF + "\n"
   "Image: a MEDIUM shot, front view, in the open DOORWAY of a tiny old boxing gym, warm late-afternoon daylight from the street behind them. "
   "LOGAN stands in the centre-left, waist-up, facing the camera, and gives a small respectful BOW OF THE HEAD: his head is dipped a little "
   "forward, eyes lowered, face quiet, sad and sincere, mouth CLOSED (no smile). " + LAPTOP + " is tucked under his LEFT arm (the arm on the "
   "VIEWER'S RIGHT); his RIGHT arm (viewer's left) hangs, RIGHT shoulder lower." + LFACE + " SIYU stands beside him on the RIGHT of the picture, "
   "at HIS LEFT side, half a step back, hands in her coat pockets, looking sideways at him, surprised and quiet, mouth closed. Both heads are in "
   "the upper half of the picture. Behind them the bright street, a peeling pale-green door frame and a small brass bell above the door. Exactly "
   "two people, each with two arms. " + GROUND + " " + NOTEXT, [LG, SY4])
K['dusk_backs'] = j('dusk_backs.png', STYLE + "\n"
   "The attached sheets show the two characters' clothes and hair (a blond young man in a brown corduroy jacket with a cream fleece collar and blue "
   "jeans; a young woman with long chestnut hair in a long camel coat and light-blue jeans).\n"
   "Image: a wide shot of an ordinary Chinese city back street at DUSK, orange-pink sky going violet, the first street lamps and shop lights "
   "coming on, every signboard a BLANK plain panel with no writing. Two people seen from BEHIND walk slowly AWAY from the camera down the middle "
   "of the pavement, full-length, medium-small in the centre of the frame, in the UPPER two thirds of the picture, long shadows stretching back "
   "toward us. On the RIGHT: the blond young man in the brown corduroy jacket (cream fleece collar), blue jeans and white sneakers; his RIGHT "
   "shoulder (on the RIGHT side of the picture, since we see his back) hangs clearly LOWER than his left, his right arm hanging heavy; a closed "
   "dark-grey laptop is tucked under his LEFT arm (the arm on the LEFT, next to her). On the LEFT: the young woman in the long camel coat, long "
   "chestnut hair down her back, hands in her pockets. They walk side by side, a small gap between them, heads a little down, not talking. Nobody "
   "else near them. Exactly two people, each with two arms and two legs. " + NOTEXT, [LG, SY4])
K['nap_hands'] = j('nap_hands.png', STYLE + "\nThe attached image of the young woman is ONLY a reference for her coat and cardigan sleeves and her hands.\n"
   "Image: a CLOSE-UP, looking down over a young woman's shoulder at her own two hands as she walks along a city pavement in clear morning light. "
   "She holds one thin white PAPER NAPKIN, unfolded and stretched FLAT and nearly square-on to the camera, so that the napkin is a big, almost "
   "rectangular, completely BLANK white sheet filling the CENTRE of the picture (about half the picture's width and half its height), in the UPPER "
   "two thirds of the frame, with faint fold creases and a soft paper texture and NOTHING drawn or written on it. Her LEFT hand pinches the napkin's "
   "LEFT edge and her RIGHT hand pinches its RIGHT edge, only the thumbs lying on the front of the paper at the very edges, the fingers behind it. "
   "Each wrist shows the cuff of a cream chunky-knit cardigan inside a camel wool coat sleeve. Behind the napkin, out of focus: grey paving stones "
   "with long morning shadows. Exactly two hands, five fingers on each, one napkin, no pen. " + NOTEXT, [SY4])
BATCH = {'a': ['street', 'z_wide', 'z_talk', 'z_cap', 'l_hat', 'l_butt', 's_eyes', 'desk_hands', 'pave4', 'tript', 'poster'],
         'b': ['g_boss', 'g_logan', 'roll_a', 'roll_b', 'g_point', 'van_pang', 'van_shou', 'he_wide', 'he_close', 'l_bow', 'dusk_backs']}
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
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k.split('@')[0] in K for k in b.split(',')):   # key or key@newname (a retry written to a new file)
        jobs = []
        for k in b.split(','):
            kk, _, nn = k.partition('@'); d = dict(K[kk], quality=q)
            if nn: d['out'] = G + nn + '.png'
            jobs.append(d)
        name = 'redo'
    else:
        exec(open(S + 'scripts/mouths2.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
