# Ep04 shared reference sheets.  usage: mkjobs.py <key,key,...> -> jobs_<first>.json   (prompts written to ref/prompts/)
# Method copied from ep03/ref/scripts/mkjobs.py. Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
REF = R + 'ep04/ref/'; P = REF + 'prompts/'
ns = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN = ns['STYLE'], ns['NOTEXT'], ns['LOGAN']
L2 = R + 'ep01/gen/sheet_logan2.png'
L3 = R + 'ep03/ref/logan_ep03.png'
L3H = R + 'ep03/ref/logan_ep03_hurt.png'
ORIG = " An ORIGINAL fictional cartoon character, not based on and not resembling any real person."
GL_ON = (" GLASSES (ON in every figure): simple modern thin-rimmed glasses with slim DARK-GREY rectangular frames with slightly rounded corners, "
         "not oversized, clear lenses, thin straight dark-grey temple arms.")
EVERYDAY = (" EVERYDAY OUTFIT (identical in every figure): a tan-BROWN CORDUROY trucker JACKET with a CREAM sherpa-FLEECE COLLAR, worn open, two chest "
            "pockets with plain flaps and plain dark buttons, sleeves to the wrists; a plain BLACK crew-neck T-SHIRT; a plain brown leather BELT; "
            "mid-BLUE straight JEANS; plain WHITE low-top SNEAKERS with no stripes and no logos. No cap, no hat: bare-headed. No bag, no jewellery.")
HOODIE = (" RUNNING OUTFIT (identical in every figure): a plain BLACK pullover HOODIE (hood down, no logo, no print, no zip, black drawstrings), plain "
          "BLACK SWEATPANTS whose cuffs are TUCKED INTO light-GREY crew SOCKS pulled up to mid-shin, plain WHITE running shoes with no stripes and no "
          "logos. No cap, no hat: bare-headed.")
SHOULDER = (" His RIGHT SHOULDER (on the VIEWER'S LEFT when he faces the camera) is injured and carried clearly LOWER than his left shoulder, the right "
            "arm hanging heavy and held slightly in against his ribs; his left shoulder is at normal height.")
TAPE = ("ONE short strip of plain WHITE medical TAPE stuck flat ACROSS THE BRIDGE OF HIS NOSE, horizontal, about as wide as the nose, sitting just "
        "below the glasses bridge so both are visible (a small plain white rectangle, no print)")
HEAL = (" HEALING INJURIES, four days old (all must be visible but mild, nothing gory, NO blood anywhere): (1) " + TAPE + "; (2) a FAINT PALE-PINK "
        "HANDPRINT on EACH cheek, one on his LEFT cheek and one on his RIGHT cheek, a matching pair: the faded pink shape of a big palm with four finger "
        "stripes only just readable, like a slap mark that has nearly gone, soft pink and NOT red; (3) a thin DARK SCAB, a short dark red-brown line, "
        "on the middle of his LOWER LIP; (4) a last FAINT YELLOW trace of an old bruise on the skin at the OUTER CORNER of his LEFT eye only (the eye "
        "on the VIEWER'S RIGHT when he faces the camera), small and pale yellow, on the skin and not on the lens; his RIGHT eye (viewer's left) has no "
        "bruise at all." + SHOULDER)
FRESH = (" FRESH INJURIES from one hour ago (serious but not gory): a bright RED HANDPRINT slap mark on his LEFT cheek (viewer's right when he faces "
         "the camera) and a matching bright RED HANDPRINT on his RIGHT cheek (viewer's left): on each cheek the red shape of a huge palm and four finger "
         "stripes; a SPLIT LOWER LIP with a small red cut; the faded YELLOW-GREEN bruise under and at the outer corner of his LEFT eye only (viewer's "
         "right), on the skin and not on the lens." + SHOULDER)
SHEETBG = "a CHARACTER REFERENCE SHEET on a plain flat light-grey background with soft contact shadows under the feet"
COUNT = " Each full-body figure has exactly two arms and two legs and five fingers on each hand. "
THREE = ("with THREE drawings of the same character side by side, well spaced. LEFT: a full-body FRONT view facing the camera, head to shoes inside the "
         "frame. MIDDLE: a full-body THREE-QUARTER view, body turned toward camera-left, head to shoes inside the frame, the same height as the left "
         "figure. RIGHT: a large HEAD-AND-SHOULDERS CLOSE-UP, front view, filling the right third of the sheet, mouth closed. The face, hair, clothes "
         "and colours are identical in all three.")
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.prompt.txt'), 'w').write(prompt)
    d = {'out': REF + out, 'prompt': '@' + P + out.replace('.png', '.prompt.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d

DOCTOR = ("Character \"the ER doctor\": a Chinese woman of about 55, an emergency-room doctor on a night shift who has seen everything." + ORIG +
          " About 160 cm, sturdy, slightly rounded shoulders. Hair: black going GREY at the temples, pulled straight back into a low tight BUN, a few "
          "loose strands. Face: long and tired, heavy-lidded unimpressed dark eyes with bags under them, thin straight mouth, faint lines beside the "
          "mouth, flat expression. A pale-blue SURGICAL MASK pulled DOWN and sitting UNDER HER CHIN, its loops still round her ears, her whole face "
          "visible. A pair of small READING GLASSES hanging on her chest from a thin beaded CORD round her neck (not on her face). Clothes: a plain "
          "knee-length WHITE doctor's COAT worn open, one pen in the breast pocket, over a plain TEAL-GREEN scrub top and matching teal-green scrub "
          "trousers; plain white clogs. Bare hands on this sheet. No name badge, no stethoscope, no logos, no writing on the coat.")
ZHENG = ("Character \"Coach Zheng\": a Chinese man of about 50, owner and coach of a small clean grappling gym, a decent family man." + ORIG +
         " About 172 cm, stocky and solid, an old wrestler gone slightly soft. Both EARS are thick, lumpy CAULIFLOWER EARS, clearly swollen and "
         "misshapen. Hair: a short neat CREW CUT, dark grey with silver at the sides, a full hairline (NOT bald). Clean-shaven, NO beard and NO "
         "moustache. Face: broad and weathered, kind tired eyes with crow's feet, a nose that has been broken once and sits slightly crooked, a calm "
         "half-apologetic expression. Clothes: a plain MID-GREY ZIP FLEECE jacket with a short stand collar, zipped to the chest, over a plain "
         "navy-blue t-shirt; plain black track trousers with no stripes; plain black rubber slide sandals over white socks. A plain wedding band on "
         "his left ring finger. No hat, no chain, no logos.")
OWNER7 = ("Character \"the seventh gym owner\": a HUGE Chinese man of about 40, owner of a rough striking gym." + ORIG + " About 190 cm, very wide, a "
          "heavy power-lifter build with a thick hard belly, a bull neck, enormous upper arms and thick forearms. A full short BLACK BEARD, squared "
          "off and dense, with a moustache joined to it. A plain light-GREY baseball CAP with a curved brim WORN LOW on his head, the brim down over "
          "his brows so his eyes sit in its shadow; short black hair shows at the sides under the cap. A hard, bored scowl. Clothes: a plain BLACK "
          "VEST TOP (a sleeveless tank top with wide shoulder straps, no print), loose plain black knee-length training shorts, BAREFOOT. No tattoos, "
          "no jewellery, no logos, nothing printed on the cap.")
GRANNY = ("Character \"Grandma He\": a TINY Chinese grandmother of about 70 who runs a one-ring boxing gym." + ORIG + " Only about 148 cm tall, thin, "
          "light and upright, with wiry forearms. Hair: pure WHITE, pulled back into a small tight BUN on top of the back of her head. Face: small, "
          "deeply wrinkled, tanned, with sharp bright black eyes, thin white eyebrows, sunken cheeks and a small firm mouth; kind but tough. BOTH HANDS "
          "are wrapped in worn faded-RED cloth boxing HAND WRAPS, wound round the knuckles, palm and wrist, the fingertips bare. Clothes: an old "
          "faded-BLUE zip-up track jacket with a small stand collar, zipped to the neck, sleeves pushed up to mid-forearm, no stripes; loose plain "
          "black cotton trousers; flat black cloth shoes with white soles. No glasses, no jewellery, no logos.")
MUM = ("Character \"Logan's Mum\": a white American woman of about 58 from a Midwestern farm town, warm and practical." + ORIG + " About 165 cm, a soft "
       "medium build. Hair: shoulder-length wavy ASH-BLONDE hair going silver-grey, parted at the side and tucked behind one ear. Face: round and "
       "kind, grey-blue eyes, laugh lines at the eyes and mouth, light freckles across the nose, rosy cheeks, a warm closed-mouth smile. Clothes: a "
       "SAGE-GREEN QUILTED VEST (sleeveless padded gilet with diamond stitching, zipped halfway) over a soft dark-red and cream PLAID flannel shirt "
       "with the sleeves rolled to the elbow; plain mid-blue jeans; brown leather ankle boots. A plain gold wedding band. No glasses, no hat, no "
       "necklace, no logos.")
K = {}
K['logan_ep04'] = j('logan_ep04.png', STYLE + "\n" + LOGAN + GL_ON + EVERYDAY + HEAL + "\n"
   "The FIRST attached image is Logan's original character sheet: copy his face, hair, build, glasses and the EVERYDAY outfit from its LEFT figures "
   "(brown corduroy jacket with cream fleece collar, black t-shirt, brown belt, blue jeans, white sneakers) exactly; IGNORE its right-hand figures "
   "in the black training top and shorts. The SECOND attached image is his sheet from four days ago with fresh injuries: use it ONLY to see WHERE "
   "the handprints, the lip cut and the bruise sit; they are now nearly healed, there is NO blood, and he wears his glasses and the brown jacket, "
   "not the hoodie.\n"
   "Image: " + SHEETBG + " with THREE drawings of Logan side by side, well spaced. LEFT: a full-body FRONT view facing the camera, head to shoes "
   "inside the frame, standing tired, both arms hanging at his sides with the hands visible and empty, his RIGHT shoulder (VIEWER'S LEFT) drooping "
   "clearly lower than the other. MIDDLE: a full-body THREE-QUARTER view, his body and nose turned toward camera-left so we see more of HIS LEFT "
   "cheek (the faint pink handprint and the yellow trace by his left eye are on the cheek nearest the camera), right shoulder low, arms at his "
   "sides. RIGHT: a large HEAD-AND-SHOULDERS CLOSE-UP, front view facing the camera, filling the right third of the sheet: glasses ON; the white "
   "tape strip across the bridge of his nose; a faint pink handprint on his LEFT cheek (viewer's right) and a faint pink handprint on his RIGHT "
   "cheek (viewer's left); the thin dark scab on his lower lip; the faint yellow trace at the outer corner of his LEFT eye (viewer's right) only; "
   "clean-shaven; tired but stubborn, mouth closed; the cream fleece collar at his neck." + COUNT + NOTEXT, [L2, L3H])
K['logan_ep04_hospital'] = j('logan_ep04_hospital.png', STYLE + "\n" + LOGAN + GL_ON + HOODIE + FRESH + "\n"
   "The FIRST attached image is Logan's sheet from tonight with his fresh injuries (same face, hair, black hoodie, handprints: keep him identical) "
   "but there his glasses are off. The SECOND attached image shows the same outfit with his glasses ON: he wears those glasses in every drawing "
   "here.\n"
   "Image: " + SHEETBG + " with THREE drawings of Logan side by side, well spaced, showing TWO STATES of the same night. LEFT (state A, before "
   "treatment): a full-body FRONT view facing the camera, head to shoes inside the frame, black hoodie, black sweatpants tucked into grey socks, "
   "white shoes, glasses ON, right shoulder (viewer's LEFT) low, arms hanging, hands empty; a red handprint on each cheek; DRIED dark-red BLOOD "
   "under his nose, a crusted smear from both nostrils down to the upper lip (dried, not running); split lower lip; NO tape on his nose. MIDDLE "
   "(state A, before treatment): a large HEAD-AND-SHOULDERS CLOSE-UP, front view: glasses ON, the dried dark blood under his nose, the split lower "
   "lip, a red handprint on his LEFT cheek (viewer's right) and a red handprint on his RIGHT cheek (viewer's left), the yellow-green bruise by his "
   "LEFT eye (viewer's right) only, NO tape. RIGHT (state B, after treatment): the SAME head-and-shoulders close-up, front view, the same size: "
   "glasses ON, the blood under his nose is completely WIPED AWAY and the skin there is clean, and " + TAPE + "; the two red handprints, the split "
   "lip and the yellow-green bruise by his left eye are unchanged. The only differences between the middle and right heads are: blood gone, tape "
   "added." + COUNT + NOTEXT, [L3H, L3])
GLASS = ("THE LANTERN GLASSES (a prop design sheet; the design must be simple and identical in every panel): Logan's own ordinary glasses, thin "
         "DARK-GREY rectangular frames with slightly rounded corners, clear lenses, thin straight dark-grey temple arms, with exactly ONE addition: a "
         "small GOLD MODULE on the RIGHT TEMPLE ARM only (the arm that sits by the wearer's RIGHT ear). The module is a tiny matte-GOLD barrel the "
         "size of a SHIRT BUTTON, about 1 cm, with fine VERTICAL RIBS like the side of a paper lantern, clipped onto the outside of the right temple "
         "arm just behind the hinge, close to the lens. It is the only gold thing on the glasses. The LEFT temple arm is completely plain and bare. "
         "No lights, no wires, no camera, no screen, no glow, no gold on the lenses, no second module.")
K['lantern_glasses'] = j('lantern_glasses.png', STYLE + "\n" + GLASS + "\n"
   "The attached image is the first version of this four-panel prop sheet. KEEP the layout, the drawing style, Logan's face, hair, jacket, nose "
   "tape and faint pink cheek marks, and KEEP the TOP-RIGHT panel (his right-side profile with the small ribbed gold module on the temple arm just "
   "behind the hinge) and the BOTTOM-LEFT panel (the folded glasses in a hand) exactly as they are. Make exactly these corrections:\n"
   "1. TOP-LEFT panel (front view of his face): add the module. It must be visible from the front as a tiny ribbed GOLD nub sticking out sideways "
   "just beyond the outer corner of the frame on the VIEWER'S LEFT side of the picture (that is HIS RIGHT temple), between the frame corner and "
   "his ear. Nothing gold on the viewer's right side.\n"
   "2. BOTTOM-RIGHT panel: redraw the glasses lying open on the dark wooden table seen from BEHIND, from the wearer's side: both temple arm tips "
   "point TOWARD the camera at the bottom of the panel and the lenses are at the far side facing away. The temple arm on the VIEWER'S RIGHT "
   "carries the one small ribbed gold module, close to its hinge at the far end; the temple arm on the VIEWER'S LEFT is completely plain. The "
   "frames here are the SAME THIN slim dark-grey frames as in the other panels, not thick, not chunky.\n"
   "In all four panels the glasses are the same pair: thin dark-grey rectangular frames, exactly ONE small ribbed gold module, on the wearer's "
   "RIGHT temple arm. " + NOTEXT, [REF + 'rejected/lantern_glasses_try1_table_wrong_arm.png'])
for key, desc, extra in [
   ('doctor', DOCTOR, "In the front view her hands are in her coat pockets; in the three-quarter view she holds a plain clipboard against her hip in one hand, the other hand hanging open."),
   ('zheng', ZHENG, "In both full-body views his arms hang relaxed at his sides with open hands. The three-quarter view and the close-up show one cauliflower ear clearly."),
   ('owner7', OWNER7, "In the front view his thick arms are FOLDED across his chest; in the three-quarter view his arms hang at his sides, fists loose. The grey cap is on his head, worn low, in all three drawings."),
   ('he_nainai', GRANNY, "In the front view her wrapped hands rest on her hips; in the three-quarter view both wrapped fists are raised in a neat small boxing guard. She is drawn clearly small: leave empty space above her head."),
   ('mum', MUM, "In the front view one hand is raised in a small wave and the other holds a plain white coffee mug; in the three-quarter view her arms are loosely folded."),
]:
    K[key] = j(key + '.png', STYLE + "\n" + desc + "\nImage: " + SHEETBG + " " + THREE + " " + extra + COUNT + NOTEXT)
K['set_hospital'] = j('set_hospital.png', STYLE + "\n"
   "Setting: a small EMERGENCY TREATMENT ROOM in an ordinary Chinese public hospital, late at NIGHT. Hard flat WHITE fluorescent ceiling light, pale "
   "green-white walls with a darker pale-green painted band on the lower half, speckled grey vinyl floor, a little worn.\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the empty room, NO people at all, camera at standing eye height just inside the door looking at the back "
   "wall. LAYOUT (exactly this): in the CENTRE, side-on to the camera, a simple steel-framed EXAM BED with a thin dark-green mattress, a strip of "
   "white PAPER sheet along it and a flat white PAPER-covered PILLOW at its LEFT end; its long side faces the camera so a patient can sit on the "
   "edge facing us. To the RIGHT of the bed, against the right wall, one plain ORANGE moulded PLASTIC CHAIR. To the LEFT of the bed, a small "
   "wheeled stainless-STEEL TROLLEY with a steel TRAY on top holding a roll of white tape, cotton swabs and a kidney dish. On the back wall above "
   "the bed, a plain blank light-box for X-rays (dark, blank) and a plain wall clock WITHOUT numerals. Far LEFT, a pale-blue privacy CURTAIN on a "
   "ceiling rail, half drawn. Far RIGHT background, an open doorway to a bright corridor with a row of empty waiting seats. A steel pedal bin "
   "under the trolley. No signs, no posters, no notices, no labels, no red cross, no writing anywhere. Cold clean white-green palette. " + NOTEXT)
K['set_noodle'] = j('set_noodle.png', STYLE + "\n"
   "The attached image is the noodle stall from Episodes 1 and 2. REDRAW EXACTLY THE SAME PLACE from the same camera position, with the same "
   "layout, colours and light: the open kitchen window on the left with its steaming pot and shelves, the big BLANK plain red signboard above it "
   "(keep it completely blank and plain red), the red paper lanterns, the folding tables and blue plastic stools on the wet paving, the parked "
   "electric scooter at the right, the neon city skyline at night behind.\n"
   "CHANGES: there are NO PEOPLE at all. Remove the blond man, the woman and the cook in the kitchen. The table they sat at, in the centre of the "
   "picture, is EMPTY apart from a small bottle of dark vinegar and a pot of chopsticks: no bowls, no phone, no tripod. The two blue stools at "
   "that table are empty and standing upright. The kitchen is lit and steaming but nobody is in it.\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the empty noodle stall at night, no people. " + NOTEXT, [R + 'ep01/scene2/gen/n_wide.png'], fid='high')
APT = ("Setting: Logan's tiny one-room rented apartment in a Chinese city (the same room as the attached drawings: keep the furniture, layout and "
       "colours identical). LAYOUT: on the LEFT against the left wall, a small dark WOODEN DESK with a black angle-poise DESK LAMP at its left end, "
       "a stack of three instant-noodle cups (plain orange-and-white pattern, no writing) behind the lamp, a wire waste basket full of crumpled "
       "paper under the desk, and a dark metal FOLDING CHAIR in front of it. In the back wall, centre-left, a narrow shelf unit and a small kitchen "
       "counter with a pan; in the back wall, centre-right, the FRONT DOOR. On the RIGHT wall a WINDOW with curtains and tower blocks outside. In "
       "the RIGHT FOREGROUND the corner of an unmade BED with a dark duvet and a plastic laundry basket beside it. Dark wooden floor.")
K['set_apartment_night'] = j('set_apartment_night.png', STYLE + "\n" + APT + "\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the empty apartment at NIGHT, NO people at all (remove the bald man in the suit and the man at the door). "
   "The front door is CLOSED. The only light is the desk lamp, ON, a warm pool of light on the desk, and cold blue city light from the window, the "
   "tower blocks outside dotted with lit windows. ON THE DESK, clearly visible in the lamp light and nothing else: a CLOSED grey laptop in the "
   "middle; to its right a small flat crushed dull-gold metal disc about 6 cm across; and a smartphone in a plain PINK case lying face-down. No "
   "envelope, no glowing lantern lamp, no cap. The folding chair is pulled a little way out from the desk, empty. " + NOTEXT,
   [R + 'ep02/scene3/gen/apt_in.png', R + 'ep01/scene6/gen/apt_desk.png'])
K['set_apartment_morning'] = j('set_apartment_morning.png', STYLE + "\n" + APT + "\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the same empty apartment on a bright MORNING, NO people at all (remove the bald man in the suit and the "
   "man at the door). Soft warm daylight comes through the window on the right, curtains open, pale sky and tower blocks outside; the desk lamp is "
   "OFF. The FRONT DOOR in the back wall stands OPEN inward, showing a plain grey apartment corridor outside, empty. On the floor just inside the "
   "door, a pair of plain GREY felt HOUSE SLIPPERS side by side (two slippers, no pattern). On the desk: the grey laptop closed, a small "
   "soldering iron on a stand, a small screwdriver and a small desk clamp (a little bench vice), a few tiny screws; no glowing lantern lamp, no "
   "envelope, no cap. The folding chair is pulled out from the desk, empty. The bed in the right foreground is still made: nobody slept in it. "
   + NOTEXT, [R + 'ep02/scene3/gen/apt_in.png', R + 'ep02/scene1/gen/wide_sleep.png'])
K['crushed_puck'] = j('crushed_puck.png', STYLE + "\n"
   "The attached image shows, in the open left palm, a small crushed dull-gold disc: copy that object exactly (size, colour, dents).\n"
   "Image: a PROP REFERENCE SHEET on a plain flat light-grey background with soft contact shadows, NO hands and NO people: the crushed Lantern "
   "puck shown THREE times, well spaced, at the same scale. It is a small device that was once a palm-sized ribbed gold lantern and has been "
   "squashed completely FLAT between a giant's finger and thumb: now a rough round DISC about 6 cm across and half a centimetre thick, dull "
   "dark-gold metal with a darker bronze rim, its surface dented and creased, with the flattened remains of fine parallel RIBS around the edge and "
   "a small cracked dark glass lens in the centre. No glow, no light, dead. LEFT: seen straight from ABOVE, a round disc. MIDDLE: seen at "
   "three-quarters lying flat on the ground. RIGHT: seen exactly EDGE-ON, a thin flat sliver, slightly bent. The same object, the same dents, in "
   "all three views. " + NOTEXT, [R + 'ep03/scene5/gen/hands_pov.png'], size='1536x1024')
keys = sys.argv[1].split(',')
json.dump([K[k] for k in keys], open(REF + 'scripts/jobs_' + keys[0] + '.json', 'w'), indent=1, ensure_ascii=False)
print('jobs_' + keys[0] + '.json', len(keys))
