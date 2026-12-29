# Ep05 scene 2 ("微辣", the hotpot restaurant) keys + mouth edits.  usage: mkjobs2.py <batch | key,key | key@newname | patchkey,patchkey> [quality]
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU) and ep05/ref/scripts/mkjobs.py (EVERYDAY, CLEAN, BOSS).
# Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep05/scene2/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep05/ref/'
ns = {'sys': sys}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, CLEAN, BOSS = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'CLEAN', 'BOSS'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep05.png'; GS = REF + 'lantern_glasses.png'; SY = REF + 'siyu_phone.png'; BS = REF + 'boss.png'; SET = REF + 'set_hotpot.png'
LG = LOGAN + EVERYDAY + CLEAN
LREF = ("The attached character sheet of the blond man shows Logan exactly (face, hair, brown corduroy jacket with the cream fleece collar, black "
        "t-shirt, brown belt, blue jeans, white sneakers, clean healed face): keep him identical.")
GLREF = (" The attached four-panel glasses sheet shows THE LANTERN GLASSES he wears: copy them exactly: THIN DARK-GREY rectangular frames with "
         "slightly rounded corners (thin dark grey, NOT thick black frames), clear colourless lenses, and exactly ONE addition, a tiny ribbed "
         "matte-GOLD barrel the size of a shirt button clipped on the outside of the wearer's RIGHT temple arm just behind the hinge. Nothing on the "
         "other arm. No lights, no wires, no glow. IGNORE the nose tape and the pink cheek marks on the face in that glasses sheet: his face is clean.")
GON_F = (" He WEARS the Lantern glasses (thin dark-grey frames, not thick black). In this FRONT view the gold module shows only as a tiny ribbed gold "
         "nub just outside the frame corner on the VIEWER'S LEFT (HIS right temple); there is NOTHING gold on the viewer's right.")
CLEAR = " The lenses are clear and colourless, each with a large calm blank area."
FOG = (" BOTH LENSES of his glasses are completely FOGGED with steam: both lenses are opaque milky WHITE with fog, the eyes are NOT visible through "
       "them at all; the thin dark-grey frames are unchanged.")
REDFACE = (" HIS FACE NOW: his whole face is SCARLET red from the collar to the hairline, the ears and neck red too (drawn as real red skin with "
           "shading, like a boiled lobster); TEARS run down both cheeks from under the glasses; his lips are swollen and bright red; beads of SWEAT "
           "on his forehead and temples. His hair is still golden BLOND and his jacket still TAN-BROWN.")
SYREF = ("The attached image of the young woman with long chestnut hair shows Siyu exactly (face, hair, camel coat open over the cream cardigan and "
         "white t-shirt, light-blue jeans): keep her identical. IGNORE the street, the building and the phone in her hand in that image.")
BREF = ("The attached character sheet shows Boss Jiang exactly (long thin face, jet-black comb-over, big ears, crinkled eyes, the shirt with big red "
        "flowers on dark blue under the plain red bib apron, brown wooden beads on his LEFT wrist, the long steel ladle, the white enamel bowl of dried "
        "chillies): keep him identical.")
PICK = " A wooden TOOTHPICK sticks out of the corner of his mouth on the VIEWER'S RIGHT."
HOT = ("Background, soft focus: the inside of a loud old neighbourhood hotpot restaurant in Chengdu at NIGHT: rows of red paper lanterns under dark "
       "wooden beams, warm yellow bulbs, a haze of steam, other dark wooden tables FULL of ordinary local diners eating from steaming brass pots "
       "(anonymous dark-haired adults, small and out of focus, none of them blond, none with glasses, none resembling the main characters), plain "
       "BLANK red banners on the walls with no writing.")
COL = (" The room light is warm red-gold, but Logan keeps his own colours: his hair stays golden BLOND and his jacket stays TAN-BROWN corduroy with "
       "the CREAM fleece collar, sleeves to the wrists; do not tint him red.")
STICKS = "a pair of plain pale WOODEN CHOPSTICKS (two straight sticks of exactly the same length, no pattern)"
GROUND = " Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every visible hand."
K = {}
K['wide'] = j('wide.png', STYLE + "\n" + LG + "\n" + SIYU + "\n"
   "The FIRST attached image is the restaurant set, empty. The SECOND attached image is Logan's character sheet: " + LREF + " The THIRD attached image is "
   "the glasses sheet." + GLREF + " The FOURTH attached image shows Siyu: " + SYREF + "\n"
   "Image: REDRAW THE FIRST IMAGE (the restaurant) from exactly the same camera position with the same layout: the red lanterns, the dark beams, the "
   "serving hatch to the steamy kitchen on the back wall at the left with the long plain BLANK red banner above it, the glass-door fridge on the back "
   "wall at the right, the open shop front and wet night street on the right, the square wooden HERO TABLE in the centre foreground with a bench on "
   "its left and a bench on its right. CHANGES: (1) every OTHER table is now FULL: groups of ordinary local diners (anonymous dark-haired adults, "
   "small, soft focus, none blond, none with glasses) eating from steaming brass pots, steam everywhere, a busy night. (2) THE HERO TABLE IS BARE: "
   "there is NO pot on it, NO plates, NO bowls, NO chopsticks, NO food: only the dark wooden table top with the round hole in its middle holding a "
   "small UNLIT black gas-burner ring. (3) TWO PEOPLE have just arrived at the hero table. LOGAN stands at the LEFT side of the table, in front of the "
   "left bench, seen full-body in side view facing the RIGHT of the frame (his nose points to the viewer's right): after 22 hours standing on a "
   "train he is BENT FORWARD AT THE WAIST at a right angle like a folding chair, back stiff and flat, knees locked, his LEFT hand flat on the table "
   "top to hold himself up, his RIGHT arm hanging straight down; exhausted face, mouth closed. He wears his thin dark-grey glasses. He carries NO bag. "
   "SIYU stands at the RIGHT side of the table, in front of the right bench, facing left, upright and brisk: with both hands she is setting a small "
   "black TABLETOP TRIPOD holding her plain black smartphone down on the FAR edge of the table top, the phone's camera aimed at Logan. She is deadpan, "
   "mouth closed. The banner above the hatch stays completely BLANK plain red. Exactly two main characters; Logan has two arms and two legs; Siyu has "
   "two arms and two legs." + COL + GROUND + " " + NOTEXT, [SET, LS, GS, SY])
K['boss_arms'] = j('boss_arms.png', STYLE + "\n" + BOSS + "\n" + BREF + "\n"
   "Image: a medium shot (head to mid-thigh), FRONT view, eye level. BOSS JIANG strides toward the camera between the tables with BOTH ARMS FLUNG "
   "WIDE OPEN in a huge welcome, taking up the middle of the frame. His RIGHT hand (on the VIEWER'S LEFT) holds the long steel LADLE upright like a "
   "sceptre, the ladle's bowl above his head height. His LEFT hand (on the VIEWER'S RIGHT) is open, palm up, fingers spread, the brown wooden beads "
   "on that wrist. His face: overjoyed, eyebrows high, eyes crinkled almost shut, an enormous delighted grin with the LIPS CLOSED (lips together, "
   "corners pulled far up, no teeth showing)." + PICK + " " + HOT + " Exactly one main person, exactly two arms, exactly one ladle." + GROUND + " " + NOTEXT, [BS])
K['two_a'] = j('two_a.png', STYLE + "\n" + LG + "\n" + SIYU + "\n"
   "The FIRST attached image is Logan's character sheet: " + LREF + " The SECOND attached image is the glasses sheet." + GLREF + " Its TOP-RIGHT panel "
   "shows how the glasses and the gold module look from HIS right side. The THIRD attached image shows Siyu: " + SYREF + "\n"
   "Image: a medium TWO-SHOT across a square dark wooden restaurant table, camera at the front of the table at seated eye level. The table top "
   "between them is BARE: no pot, no plates, no food; only a round hole in the middle with a small unlit black gas-burner ring, and at the far "
   "edge a small black tabletop tripod holding a plain black smartphone aimed toward the left. LEFT HALF of the frame: LOGAN stands at the left "
   "side of the table, seen from the thighs up, still BENT FORWARD at the waist at about 45 degrees, stiff-backed, his LEFT hand flat on the table "
   "top holding himself up, his RIGHT arm hanging down. His body and face are turned toward the RIGHT of the frame, toward Siyu (three-quarter "
   "view, his nose points to the viewer's right, we see the RIGHT side of his face), so the small ribbed gold module is visible on the temple arm "
   "between the lens and his ear. His face: HURT and wounded, eyebrows tilted up in the middle like a kicked puppy, eyes wide, mouth CLOSED in a "
   "small unhappy line. RIGHT HALF of the frame: SIYU sits on the wooden bench at the right side of the table, turned three-quarters toward the "
   "left, seen from the waist up. With BOTH hands she holds a tall plain dark-red MENU folder open and upright in front of her, HIGH, so that the "
   "menu HIDES HER MOUTH AND CHIN completely: we see only her eyes, eyebrows and hair above the top edge of the menu. Her eyes look DOWN at the "
   "menu, half-lidded, completely deadpan; she is not looking at him. The menu cover is plain dark red with NO writing and no picture. "
   + HOT + " Logan has exactly two arms; Siyu has exactly two arms, both holding the menu; four arms in total. Exactly two main characters." + COL + GROUND + " " + NOTEXT, [LS, GS, SY])
K['boss_lean'] = j('boss_lean.png', STYLE + "\n" + LG + GON_F + CLEAR + "\n" + BOSS + "\n"
   "The FIRST attached image is Logan's character sheet: " + LREF + " The SECOND attached image is the glasses sheet." + GLREF + " The THIRD attached "
   "image: " + BREF + "\n"
   "Image: an OVER-THE-SHOULDER shot from BEHIND Boss Jiang. RIGHT THIRD of the frame, large, in the foreground, seen from BEHIND: Boss Jiang's back "
   "and the back of his head (the jet-black comb-over, one big ear, the long neck, the flowered shirt, the red apron strings tied behind his neck "
   "and waist); he LEANS forward over the table toward Logan; the long steel LADLE rests over his RIGHT shoulder like a rifle, held by his right "
   "hand, its bowl up behind his head. We do NOT see his face. LEFT-CENTRE of the frame, in the middle distance, facing the camera: LOGAN SITS on a "
   "wooden bench at the dark wooden restaurant table, seen from the waist up in FRONT three-quarter view, looking UP at the tall man with a blank, "
   "polite, slightly worried look, eyebrows a little raised, mouth CLOSED. His LEFT hand (on the VIEWER'S RIGHT of his body) is raised at chest "
   "height beside his shoulder, well away from his face, with exactly ONE index finger pointing up, the other fingers curled: a polite request. "
   "His RIGHT arm rests on his lap, out of sight. The table top in front of him is BARE (no pot, no plates, no food). BEHIND Logan: three other "
   "tables of ordinary local diners at steaming brass pots have STOPPED EATING and turned to STARE at him, chopsticks frozen in mid-air (anonymous "
   "dark-haired adults, smaller, soft focus, none blond, none with glasses); red paper lanterns, dark beams, steam, plain blank red banners with no "
   "writing. Logan has exactly two arms; the boss has exactly two arms; exactly one ladle." + COL + GROUND + " " + NOTEXT, [LS, GS, BS])
K['logan_pinch'] = j('logan_pinch.png', STYLE + "\n" + LG + GON_F + CLEAR + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows exactly how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's head, shoulders and one hand, FRONT view, eye level, his head a little left of the centre of the frame. He is "
   "seated in the restaurant and very PLEASED with himself: a relieved, confident closed-mouth smile (lips together), eyebrows up, eyes bright. His "
   "LEFT hand (on the VIEWER'S RIGHT) is raised beside his cheek showing 'just a tiny bit': the tip of the THUMB and the tip of the INDEX finger "
   "held about one centimetre apart, the other three fingers loosely curled, the back of the hand toward the camera. Only this one hand is in the "
   "frame. No table, no pot and no food are visible in the frame. " + HOT + " The top-right corner of the frame is calm empty background. Exactly "
   "one main person, one visible hand." + COL + GROUND + " " + NOTEXT, [LS, GS])
K['pot'] = j('pot.png', STYLE + "\nThe attached image is the restaurant; its centre table with the brass pot is the subject.\n"
   "Image: a CLOSE high three-quarter view looking DOWN at the middle of the square dark wooden table. A wide BRASS HOTPOT POT with two handles "
   "(the same pot as in the attached image) has just been dropped into the round hole in the table: it is filled to the brim with dark RED chilli "
   "OIL, and so many whole DRIED RED CHILLIES and peppercorns float on it that no broth shows at all; it bubbles thickly; steam rises; a little "
   "red oil has slopped over the rim onto the wood. The pot fills the centre of the frame. Round it on the table: at the LEFT, one small ceramic "
   "DIPPING BOWL of golden sesame oil with chopped garlic and green onion; a plate of thin raw meat slices; at the RIGHT, a plate of grey-black "
   "frilly tripe strips and a plate with a coil of pale pink tube; at the top, a second small dipping bowl and a plate of leafy greens. NO people, "
   "NO hands, no chopsticks in the air. Warm red-gold light, soft dark restaurant floor beyond the table edge. " + NOTEXT, [SET])
K['boss_tip'] = j('boss_tip.png', STYLE + "\n" + BOSS + "\n" + BREF + "\n"
   "Image: a medium shot across a steaming brass hotpot pot. BOSS JIANG stands behind the dark wooden table in the CENTRE of the frame, seen from "
   "the waist up, FRONT view, and with BOTH hands he TIPS a big white ENAMEL BOWL (thin blue rim) upside-down over the pot: a thick cascade of "
   "whole DRIED RED CHILLIES pours out of the bowl and falls into the pot at the bottom centre of the frame. Both of his hands are on the bowl; "
   "the wooden beads are on his LEFT wrist (viewer's right). The long steel ladle lies on the table beside the pot. His face: pure delight, eyes "
   "crinkled, a huge grin with the lips closed." + PICK + " The pot at the bottom of the frame is full of dark red oil covered with floating "
   "chillies, steaming. In the LEFT foreground, entering from the LEFT EDGE of the frame, a seated man's TWO HANDS are raised toward the pot with "
   "the palms open and fingers spread in a 'stop, please no' gesture: two forearms in TAN-BROWN CORDUROY jacket sleeves with buttoned cuffs, fair "
   "skin, five fingers each; the nearer hand is a little lower than the farther one. That man's face and body are OUT of frame: only his two "
   "forearms and hands show. " + HOT + " Exactly one visible person plus the two hands; the boss has exactly two arms; four hands in the picture "
   "in total; one enamel bowl; one ladle." + GROUND + " " + NOTEXT, [BS])
K['chop_handoff'] = j('chop_handoff.png', STYLE + "\n"
   "Image: a CLOSE-UP insert of TWO HANDS and ONE pair of chopsticks above a restaurant table, no faces in the frame. From the LEFT edge of the "
   "frame: a young man's LEFT hand, fair skin, in the buttoned cuff of a TAN-BROWN CORDUROY jacket sleeve, held out open with the palm UP, the "
   "fingers pointing to the right, the thumb on the far side of the hand (the upper side in the picture). From the RIGHT edge of the frame: a slim "
   "young woman's RIGHT hand, in the cuff of a CREAM chunky-knit cardigan showing under a CAMEL wool coat sleeve, pressing " + STICKS + " down into "
   "his open palm: she holds the chopsticks together by their thick upper ends between her thumb and fingers, and his fingers are just starting to "
   "close round their middle. BOTH hands touch the chopsticks at the same moment: a handover. The chopsticks lie level across the MIDDLE of the "
   "frame, large and clear. Exactly two hands, five fingers on each, exactly two chopsticks. Background, soft focus: below and behind the hands the "
   "rim of a steaming brass hotpot pot full of red oil and floating dried chillies, red lantern glow, steam. " + GROUND + " " + NOTEXT, [])
K['boss_count'] = j('boss_count.png', STYLE + "\n" + BOSS + "\n" + BREF + "\n"
   "Image: a medium close shot (head to waist), FRONT view, eye level. BOSS JIANG stands on the LEFT half of the frame, laying down the rules, "
   "fast and cheerful. His LEFT hand (on the VIEWER'S RIGHT of his body, the wrist with the brown wooden beads) is held up beside his face, the "
   "back of the hand toward the camera, COUNTING: exactly THREE fingers up (index, middle and ring finger straight and spread), the little finger "
   "folded down and held by the thumb. His RIGHT hand (viewer's left) holds the long steel ladle upright at his side like a staff. His face: "
   "eyebrows up, eyes crinkled and bright, a wide cheerful grin with the LIPS CLOSED (lips together, no teeth showing)." + PICK + " " + HOT +
   " The RIGHT third of the frame is calm soft-focus background with nothing important in it. Exactly one main person, exactly two arms, one "
   "ladle." + GROUND + " " + NOTEXT, [BS])
K['logan_thumb'] = j('logan_thumb.png', STYLE + "\n" + LG + GON_F + CLEAR + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows exactly how they look on his face from the front.\n"
   "Image: a medium close shot (head to chest), FRONT view, eye level, Logan seated at the restaurant table, his head a little LEFT of the centre "
   "of the frame. He has understood nothing and is pretending he understood everything: a big, confident, slightly too wide fake smile with the "
   "LIPS CLOSED (lips together), eyebrows high, eyes a little glassy. His LEFT hand (on the VIEWER'S RIGHT) gives a THUMBS-UP at chest height in "
   "the lower right-centre of the frame: the thumb straight up, and the four curled fingers of the SAME fist still grip " + STICKS + ", which stick "
   "up diagonally out of the fist. His RIGHT arm is down, out of sight. At the very bottom edge of the frame, the brass rim of a steaming hotpot "
   "pot and a warm red glow from below. " + HOT + " The top-right and top-left corners of the frame are calm empty background. Exactly one main "
   "person, one visible hand with five fingers, exactly two chopsticks." + COL + GROUND + " " + NOTEXT, [LS, GS])
K['pov_food'] = j('pov_food.png', STYLE + "\nThe attached image shows the table and the pot: keep the same pot, table and plates.\n"
   "Image: a FIRST-PERSON view of a man seated at the dark wooden table, looking down and forward at the wide brass hotpot pot of dark red oil "
   "covered with floating dried red chillies, steaming, which fills the lower-middle of the frame. His own LEFT HAND enters from the BOTTOM-LEFT "
   "corner of the frame: fair skin, the buttoned cuff of a TAN-BROWN CORDUROY jacket sleeve, holding " + STICKS + ". The tips of the chopsticks, in "
   "the UPPER-LEFT-CENTRE of the frame, have just lifted ONE pale cream-white, soft, wobbling, lobed LUMP about the size of a small fist out of the "
   "red oil (a hotpot 'brain flower': smooth pale folds like a soft walnut-shaped custard, dripping red oil); it is clearly held between the two "
   "chopstick tips, high above the pot. On the table at the RIGHT, in the MIDDLE-RIGHT of the frame: a white plate of grey-black FRILLY strips "
   "(tripe, with a honeycomb-and-frill texture). On the table at the UPPER RIGHT, beyond it and well separated: a white plate with ONE neat COIL "
   "of pale PINK thin tube. The three foods (the pale lump, the grey frilly strips, the pink coil) are far apart from each other with clear space "
   "round each one. Nobody else is in the frame: beyond the table only soft-focus red lantern glow and steam. Exactly one hand, five fingers, "
   "exactly two chopsticks. " + GROUND + " " + NOTEXT, ['@pot'])
K['logan_lump'] = j('logan_lump.png', STYLE + "\n" + LG + GON_F + CLEAR + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows exactly how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's head and shoulders, FRONT view, eye level, his head in the centre of the frame, steam drifting up from a hotpot "
   "below the frame and a warm red glow on the underside of his chin. His LEFT hand (on the VIEWER'S RIGHT) holds " + STICKS + " up at the level "
   "of his collar, and between their tips, low at the right of his chin, hangs ONE pale cream-white soft lobed lump about the size of a small "
   "fist, dripping red oil (the same piece of food he lifted from the pot). He is NOT looking at the food: his eyes are rolled UP and to one side, "
   "glaring at his own glasses lens, flat and betrayed, eyebrows lowered, mouth CLOSED in a straight line. Only this one hand is in the frame. "
   + HOT + " Exactly one main person, one visible hand, exactly two chopsticks." + COL + GROUND + " " + NOTEXT, [LS, GS])
K['logan_eat'] = j('logan_eat.png', STYLE + "\n" + LG + GON_F + CLEAR + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows exactly how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's head and shoulders, FRONT view, eye level, his head in the centre of the frame, steam drifting up from a hotpot "
   "below the frame. He has JUST put a big bite of food in his mouth: his LEFT hand (on the VIEWER'S RIGHT) holds " + STICKS + " with their tips "
   "between his CLOSED lips; his cheeks bulge; BOTH EYES are squeezed tightly SHUT behind the glasses, eyebrows clenched, bracing himself. His skin "
   "is still its normal colour (not red yet), no tears yet. Only this one hand is in the frame. " + HOT + " Exactly one main person, one visible "
   "hand, exactly two chopsticks." + COL + GROUND + " " + NOTEXT, [LS, GS])
K['logan_red'] = j('logan_red.png', STYLE + "\n" + LG + "\n" + "The FIRST attached image: " + LREF + " (His skin colour changes in this picture, see below.) The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows how they sit on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's head and shoulders, FRONT view, eye level, his head in the centre of the frame, one second after eating something "
   "far too spicy." + REDFACE + " His mouth hangs OPEN in a silent gasp, the tip of his tongue out, breathing out heat. He WEARS the Lantern glasses "
   "(thin dark-grey frames, not thick black), with the tiny gold nub just outside the frame corner on the VIEWER'S LEFT only." + FOG +
   " His LEFT hand (on the VIEWER'S RIGHT) is low at the bottom of the frame, still holding " + STICKS + ", now empty. Do NOT draw steam or smoke "
   "coming off his head (it is added later). " + HOT + " Exactly one main person, one visible hand, exactly two chopsticks. " + GROUND + " " + NOTEXT, [LS, GS])
K['logan_drink'] = j('logan_drink.png', STYLE + "\n" + LG + "\n" + "The FIRST attached image: " + LREF + " (His skin colour changes in this picture, see below.) The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows how they sit on his face from the front.\n"
   "Image: a medium close shot (head to chest), FRONT view, eye level, Logan seated at the restaurant table, a steaming brass hotpot pot at the "
   "bottom edge of the frame. Desperate for water, he has grabbed the nearest small bowl and is DRINKING it: his head is tipped BACK, and his LEFT "
   "hand (on the VIEWER'S RIGHT) holds a small round CERAMIC DIPPING BOWL tipped up against his lips, pouring everything into his open mouth. What "
   "pours out is not water: thick golden SESAME OIL with bits of chopped garlic and green onion, some of it running down his chin and dripping." +
   REDFACE + " He WEARS the Lantern glasses (thin dark-grey frames, not thick black), the tiny gold nub just outside the frame corner on the "
   "VIEWER'S LEFT only." + FOG + " His RIGHT hand rests flat on the table. The chopsticks lie dropped on the table beside the pot. " + HOT +
   " Exactly one main person, exactly two arms, exactly one small bowl. " + GROUND + " " + NOTEXT, [LS, GS])
K['boss_laugh'] = j('boss_laugh.png', STYLE + "\n" + BOSS + "\n" + BREF + "\n"
   "Image: a medium-wide shot (head to knees), three-quarter front view. BOSS JIANG is BENT DOUBLE with laughter beside the restaurant table, in "
   "the centre-left of the frame: folded forward at the waist, knees bent, his LEFT hand (the wrist with the wooden beads) slapping his own thigh, "
   "his RIGHT hand gripping the long steel ladle planted upright on the floor like a walking staff to hold himself up. His head hangs DOWN so far "
   "that his FACE IS HIDDEN: we see only the top of his head with the shiny black comb-over, his two big ears and the back of his long neck; a few "
   "small tears of laughter fly off. His shoulders are hunched and shaking. We do NOT see his mouth or eyes. " + HOT + " The upper RIGHT of the "
   "frame is calm soft-focus background. Exactly one main person, exactly two arms, two legs, one ladle." + GROUND + " " + NOTEXT, [BS])
K['boss_film'] = j('boss_film.png', STYLE + "\n" + BOSS + "\n" + BREF + "\n"
   "Image: a medium close shot (head to waist), FRONT view, eye level, BOSS JIANG on the LEFT half of the frame, FILMING the viewer with his own "
   "phone. His RIGHT hand (on the VIEWER'S LEFT) holds a plain black SMARTPHONE upright right in front of his face, so the phone COVERS HIS NOSE, "
   "MOUTH AND CHIN completely: over the top edge of the phone we see only his eyes, crinkled almost shut with delight, his raised eyebrows, his "
   "forehead, comb-over and big ears. The BACK of the phone faces the camera: plain black, a small cluster of camera lenses, no logo, no writing. "
   "His LEFT hand (on the VIEWER'S RIGHT, the wrist with the brown wooden beads) gives a big THUMBS-UP beside his shoulder. The long steel ladle "
   "is tucked under his right arm. No toothpick is visible (his mouth is hidden behind the phone). " + HOT + " The RIGHT third of the frame is "
   "calm soft-focus background. Exactly one main person, exactly two arms, one phone, one ladle." + GROUND + " " + NOTEXT, [BS])
K['wrist'] = j('wrist.png', STYLE + "\n" + LG + "\n" + SIYU + "\n"
   "The FIRST attached image is Logan's character sheet: " + LREF + " (His skin colour changes in this picture, see below.) The SECOND attached image "
   "is the glasses sheet." + GLREF + " The THIRD attached image shows Siyu: " + SYREF + "\n"
   "Image: an OVER-THE-SHOULDER shot from BEHIND Siyu, across a restaurant table with a steaming brass hotpot pot of red chilli oil in the lower "
   "middle of the frame. RIGHT foreground, seen from BEHIND: the back of Siyu's head and her right shoulder (long straight chestnut hair down her "
   "back, the camel coat); we do NOT see her face. CENTRE-LEFT, beyond the pot, facing the camera: LOGAN, seated, seen from the chest up in FRONT "
   "view." + REDFACE + " His mouth is closed, lips trembling. He WEARS the Lantern glasses (thin dark-grey frames, not thick black), the tiny gold nub "
   "just outside the frame corner on the VIEWER'S LEFT only." + FOG + " He was about to WIPE HIS EYES with his jacket sleeve: his LEFT forearm (on the "
   "VIEWER'S RIGHT of his body) is raised, the tan-brown corduroy cuff ten centimetres from his cheek, and it has been STOPPED: SIYU'S RIGHT HAND, "
   "reaching forward from her right shoulder across the table (cream cardigan cuff under the camel coat sleeve), GRIPS HIS LEFT WRIST firmly and "
   "holds it there. Her LEFT hand, at the LEFT side of the foreground, rests on a small black TABLETOP TRIPOD that stands on the near edge of the "
   "table holding her plain black smartphone, turning it a little toward him; we see the phone from behind/the side, its screen a plain dim dark "
   "rectangle with nothing on it. Logan's RIGHT hand lies flat on the table. Logan has exactly two arms (left: raised and caught by the wrist; "
   "right: on the table). Siyu has exactly two arms (right: gripping his wrist; left: on the tripod). Four arms in total, each attached to the "
   "correct shoulder. Exactly two people. " + HOT + GROUND + " " + NOTEXT, [LS, GS, SY])
K['stomach'] = j('stomach.png', STYLE + "\n" + LREF + "\n"
   "Image: a CLOSE-UP of a seated man's TORSO only, FRONT view, from the collarbone down to the belt: NO head and NO face in the frame (the frame "
   "cuts him off at the base of the neck). He wears the TAN-BROWN CORDUROY jacket with the CREAM fleece collar, open, over a plain BLACK T-shirt; "
   "a brown leather belt and the top of blue jeans at the bottom of the frame. His LEFT hand (on the VIEWER'S RIGHT, coming from the tan corduroy "
   "sleeve on that side) is pressed FLAT on his stomach over the black T-shirt, fingers spread, worried. His RIGHT arm hangs at his side, the hand "
   "out of frame. Warm red-gold restaurant light from one side, soft dark background, the edge of a dark wooden table at the very bottom. Exactly "
   "one person, one visible hand with five fingers." + GROUND + " " + NOTEXT, [LS])
for k in K:
    if 'refs' in K[k]: K[k]['refs'] = [G + r[1:] + '.png' if r.startswith('@') else r for r in K[k]['refs']]
K['logan_blank'] = j('logan_blank.png', STYLE + "\n" + LG + GON_F + CLEAR + "\n" + "The FIRST attached image shows him a moment later in the same seat: keep the SAME man, "
   "the same glasses (thin dark-grey frames, not thick black), the same jacket, the same seat, the same camera angle, framing, background and lighting. The SECOND attached image:" + GLREF + "\n"
   "Image: the same medium close shot (head to chest), FRONT view, Logan seated at the restaurant table, his head a little LEFT of the centre of the "
   "frame. Change ONLY his expression and his hand. He was just told three rules very fast in a dialect he does not understand and NONE of it went "
   "in: a completely BLANK face, eyes wide and empty looking straight ahead, eyebrows slightly raised, the mouth a small flat closed line (lips "
   "together, NOT smiling), frozen polite. His LEFT hand (on the VIEWER'S RIGHT) is NOT giving a thumbs-up now: it rests in a loose fist at chest "
   "height in the lower right-centre of the frame, simply holding " + STICKS + " upright and forgotten, thumb tucked along the fist. His RIGHT arm is "
   "down, out of sight. At the very bottom edge of the frame, the brass rim of a steaming hotpot pot and a warm red glow from below. The top-right "
   "corner of the frame is calm empty background. Exactly one main person, one visible hand with five fingers, exactly two chopsticks." + COL + GROUND + " " + NOTEXT, [G + 'logan_thumb.png', GS])
BATCH = {'a': ['wide', 'boss_arms', 'two_a', 'boss_lean', 'logan_pinch', 'pot', 'boss_tip', 'chop_handoff', 'boss_count', 'logan_thumb'],
         'b': ['pov_food', 'logan_lump', 'logan_eat', 'logan_red', 'logan_drink', 'boss_laugh', 'boss_film', 'wrist', 'stomach']}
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
        exec(open(S + 'scripts/mouths2.py').read()); jobs = patch_jobs(b.split(','), q or 'medium'); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
