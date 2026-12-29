# Ep05 scene 1 ("无座", the slow train) keys.  usage: mkjobs1.py <batch | key,key | key@newname> [quality]   -> scripts/jobs_<name>.json
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU, DUO), ep04/ref/scripts/mkjobs.py (EVERYDAY, HEAL) and ep05/ref/scripts/mkjobs.py (ATTENDANT).
# Only drawn sheets are attached as references; never a photo of a real person.  Method copied from ep04/scene5/scripts/mkjobs5.py.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep05/scene1/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep05/ref/'
ns = {}
exec(open(R + 'ep04/ref/scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, HEAL = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'HEAL'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU, DUO = n1['SIYU'], n1['DUO']
n5 = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), n5)
ATTENDANT = n5['ATTENDANT']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep04.png'; GS = REF + 'lantern_glasses.png'; SET = REF + 'set_train.png'; SY = REF + 'siyu_phone.png'; AT = REF + 'attendant.png'; SP = REF + 'spies_ep01.png'
WIDE = G + 'wide.png'
NOSLEEP = (" TONIGHT he has not slept for two days: light blond STUBBLE on his jaw, chin and upper lip, and dark tired BAGS under both eyes. The brown "
           "corduroy jacket is ON. He carries NO bag.")
LG = LOGAN + EVERYDAY + HEAL + NOSLEEP
LREF = ("shows Logan exactly (face, hair, brown corduroy jacket with the cream fleece collar, black t-shirt, blue jeans, white sneakers, the white "
        "tape strip on his nose, the faint pink handprints): keep him identical, and ADD the stubble and the under-eye bags.")
GLREF = (" shows THE LANTERN GLASSES he wears: copy them exactly: THIN DARK-GREY rectangular frames with slightly rounded corners (thin dark-grey "
         "frames, NOT thick black frames), clear colourless lenses, and exactly ONE addition, a tiny ribbed matte-GOLD barrel the size of a shirt "
         "button clipped on the outside of the wearer's RIGHT temple arm just behind the hinge. Nothing on the other arm. No lights, no wires, no glow.")
GON_F = (" He WEARS the Lantern glasses (thin dark-grey frames, not thick black). In this FRONT view the gold module shows only as a tiny ribbed gold "
         "nub just outside the frame corner on the VIEWER'S LEFT (HIS right temple); there is NOTHING gold on the viewer's right. Clear colourless lenses.")
GON_L = (" He WEARS the Lantern glasses (thin dark-grey rectangular frames, not thick black). Because his nose points to the viewer's LEFT, the gold "
         "module is on the far side of his head and is HIDDEN: draw plain thin dark-grey glasses with nothing gold visible. Clear colourless lenses.")
GON_R = (" He WEARS the Lantern glasses (thin dark-grey rectangular frames, not thick black). Because we see the RIGHT side of his head, the small "
         "ribbed matte-gold barrel module is clearly visible on the temple arm between the lens and his ear. Clear colourless lenses.")
INJ_F = (" Clearly visible in this front view: the short white tape strip across the bridge of his nose; a faint pale-pink handprint on his LEFT cheek "
         "(viewer's right) and a faint pale-pink handprint on his RIGHT cheek (viewer's left); the thin dark scab on his lower lip; a last faint yellow "
         "trace on the SKIN at the outer corner of his LEFT eye (viewer's right) only; stubble; under-eye bags. No blood.")
SYREF = ("shows Siyu exactly (face, long straight chestnut hair, camel coat open over the cream chunky cardigan and white t-shirt, light-blue jeans): "
         "keep her identical. IGNORE the building, the steps and the phone she holds up in that image.")
CAR = ("an old Chinese HARD-SEAT train carriage at NIGHT on a slow overnight train: cream-grey walls, dark-BLUE bench seats with white headrest "
       "covers, steel luggage racks crammed with striped bags, sacks and boxes, blue curtains tied back beside BLACK night windows, cold "
       "green-white fluorescent tube light")
CROWD = ("The carriage is PACKED: every seat is taken by ordinary Chinese passengers of mixed ages in dark winter jackets, most of them asleep "
         "(heads against the windows, heads down on the little tables, chins on chests), a few eating instant noodles or staring at phones. NOBODY "
         "looks at the camera or at the main characters. None of the passengers is blond, none wears a camel coat, a brown corduroy jacket, navy "
         "overalls or a uniform; none resembles the main characters.")
NEIGH = ("On the same bench beside her: in the MIDDLE seat a young man in a RED hoodie with the hood up, fast asleep with his head tipped back and "
         "his mouth open; in the AISLE seat a middle-aged woman in a PURPLE quilted jacket, asleep with her chin on her chest and her arms folded.")
BIGMAN = ("a VERY LARGE man of about 50 with a completely BALD round head, a soft round clean-shaven face (no beard, no moustache, no cap, no "
          "glasses), a NAVY-BLUE padded coat pulled up to his chin like a blanket")
SOFTBG = ("Background, soft focus: the inside of " + CAR + ", full of sleeping passengers in dark jackets seen only as soft shapes; nobody looks "
          "at him.")
GROUND = " Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every visible hand."
TICKET = "a small rectangular PAPER train ticket, plain pale pink and pale blue, completely BLANK (no printing at all)"
K = {}
K['wide'] = j('wide.png', STYLE + "\n" + LG + GON_F + "\n" + SIYU + "\n" +
   "The FIRST attached image is the SET: an empty train carriage. The SECOND attached image " + LREF + " The THIRD attached image" + GLREF +
   " The FOURTH attached image " + SYREF + "\n"
   "Image: a WIDE shot of the SAME carriage as the set drawing, from exactly the SAME camera position (standing in the aisle, looking down the "
   "carriage to the far end door): the same benches for three on the LEFT of the aisle and benches for two on the RIGHT, the same racks, curtains, "
   "black windows and tube lights, and the same little window table at the lower left with a steel thermos and two instant-noodle cups. It is " + CAR +
   ". " + CROWD + " Striped bags and a sack stand in the aisle further down.\n"
   "LOGAN STANDS in the aisle in the CENTRE of the picture, beside the nearest left-hand bench, FULL BODY from head to white sneakers inside the "
   "frame, FACING the camera. He has nowhere to sit and is ASLEEP ON HIS FEET: both eyes CLOSED, head nodding forward a little, mouth closed, "
   "shoulders slumped, his RIGHT shoulder (viewer's left) lower. His LEFT hand (on the VIEWER'S RIGHT) hangs at his side holding " + TICKET +
   "; his RIGHT hand hangs empty. " + INJ_F.replace("Clearly visible in this front view:", "On his face:") + "\n"
   "SIYU SITS in the WINDOW seat of the nearest left-hand bench, at the far LEFT of the picture right beside the black window, facing the camera, "
   "behind the little table. On that table in front of her a plain black smartphone is held upright by a small clamp TRIPOD, its back toward the "
   "camera; she looks at the phone, deadpan, mouth closed, hands in her lap. " + NEIGH + " On the nearest RIGHT-hand bench across the aisle: a man "
   "in an OLIVE-green padded coat asleep with his arms folded (aisle seat) and a teenage girl in a WHITE puffer jacket with big headphones watching "
   "a phone (window seat). Three rows further down, in an AISLE seat on the RIGHT: " + BIGMAN + ", asleep with his mouth open (small in the "
   "distance). The far end door is closed; its square glass window is dark. Exactly ONE blond man and ONE woman in a camel coat in the whole "
   "picture. Logan has exactly two arms and two legs." + GROUND + " " + NOTEXT, [SET, LS, GS, SY])
K['siyu_seat'] = j('siyu_seat.png', STYLE + "\n" + SIYU + "\n" +
   "The FIRST attached image " + SYREF + " The SECOND attached image is the wide shot of the train carriage she sits in: she is the woman at the far "
   "left by the window; keep her seat, the table, the phone on its tripod and the two passengers next to her the same.\n"
   "Image: a medium shot of SIYU sitting in the WINDOW seat of a blue train bench, seen from across the little window table, FRONT view, from the "
   "waist up, in the CENTRE of the frame. The BLACK night window with a tied blue curtain is at the LEFT of the frame beside her. On the table in "
   "the LEFT foreground a plain black smartphone stands upright in a small clamp TRIPOD, its BACK toward the camera (plain black, no logo); she is "
   "looking at that phone, talking to it. She holds a MANDARIN orange in front of her chest in both hands and is peeling it: the LEFT hand holds "
   "the fruit, the RIGHT hand pulls a strip of peel. Her face: completely deadpan, eyes on the phone, eyebrows level, mouth CLOSED in a small "
   "flat line. On the table also: a steel thermos and two instant-noodle cups (plain, no readable print). At the RIGHT of the frame beside her, "
   "in the middle seat: the young man in the RED hoodie with the hood up, asleep with his head tipped back and his mouth open; beyond him a slice "
   "of the woman in the PURPLE quilted jacket, asleep. Behind them the high blue seat back with white headrest covers and the steel luggage rack. "
   "Cold green-white fluorescent light, night. Siyu has exactly two arms, five fingers on each hand; exactly one mandarin." + GROUND + " " + NOTEXT, [SY, WIDE])
K['logan_ticket'] = j('logan_ticket.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n"
   "Image: a medium shot (head to hips) of Logan STANDING in the aisle of the train carriage, seen from the FRONT and from slightly BELOW (the "
   "viewpoint of someone sitting down in front of him). He is in the CENTRE-LEFT of the frame, facing the viewer, looking down at the viewer. He has "
   "just been jolted awake: bleary, hopeful, eyebrows raised, mouth CLOSED. Mirror rule: the picture is NOT a mirror, so his LEFT arm is on the "
   "VIEWER'S RIGHT side of the picture. That arm, on the VIEWER'S RIGHT, is stretched out and forward toward the viewer, and its hand, in the "
   "RIGHT third of the frame at chest height, holds out " + TICKET + ", pinched between thumb and fingers, showing it: the ticket is clearly "
   "visible in the RIGHT third of the frame. His other arm, on the VIEWER'S LEFT side of the picture, hangs straight down at his side, relaxed, "
   "hand empty and low, and that shoulder sits a little lower. On his face: " + INJ_F + " "
   + SOFTBG + " Exactly one person in focus, exactly two arms, exactly one ticket, held by the hand on the VIEWER'S RIGHT; the hand on the viewer's left is empty." + GROUND + " " + NOTEXT, [LS, GS])
K['pov_ticket'] = j('pov_ticket.png', STYLE + "\n"
   "Image: a FIRST-PERSON view: a young man looks down at his own LEFT hand, which holds a paper train ticket up in front of him. The hand enters "
   "from the LOWER-LEFT corner: fair skin, the cuff of a tan-brown CORDUROY jacket sleeve at the wrist; the thumb lies on the lower-left corner of "
   "the ticket and the four fingers are behind it. The ticket is LARGE, in the CENTRE of the frame, facing the viewer almost flat-on, tilted only a "
   "few degrees: a plain rectangular paper ticket, twice as wide as it is tall, about half the width of the frame, with a pale-PINK upper part and a "
   "pale-BLUE lower band, slightly creased, and COMPLETELY BLANK: no printing, no letters, no numbers, no code, no lines of text, no symbols on it. "
   "Background, strongly out of focus: the aisle of " + CAR + ", the speckled floor, blue seats and the legs of sleeping passengers. "
   "Exactly one hand, five fingers, one ticket." + GROUND + " " + NOTEXT, [])
K['wheel'] = j('wheel.png', STYLE + "\n"
   "Image: a FLOOR-LEVEL close-up insert in the aisle of an old train carriage at night (speckled grey terrazzo floor, the bases of blue bench "
   "seats at the edges, cold fluorescent light). A man stands FACING the camera; we see only his two feet and shins: plain WHITE low-top "
   "sneakers (no stripes, no logos) and the hems of mid-blue jeans, toes pointing toward the camera. From the front, a small steel CASTER WHEEL "
   "with a black rubber tyre, on the corner leg of a stainless-steel trolley, has rolled UP ONTO THE TOE of the sneaker on the VIEWER'S LEFT (his "
   "RIGHT foot): the wheel sits squarely on top of the toe cap and squashes it flat. The other sneaker (viewer's right) is untouched, flat on "
   "the floor. Only the bottom corner of the trolley is in frame: the steel leg, the wheel fork and the wheel, large in the foreground. Exactly "
   "two feet, exactly one wheel on one toe. No blood. No motion lines, no stars (they are added later)." + GROUND + " " + NOTEXT, [])
K['tape'] = j('tape.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n"
   "Image: an EXTREME CLOSE-UP, FRONT view: the middle of Logan's face fills the whole frame, from his eyebrows at the top to just above his mouth "
   "at the bottom (the mouth is out of frame): both eyes behind the glasses, the nose in the centre, both cheeks. His glasses sit perfectly LEVEL "
   "and straight on his nose; nobody touches them. Exactly TWO digits enter from the LOWER-LEFT corner of the frame: a slim young woman's THUMB and "
   "FOREFINGER, seen only to the second knuckle, with the edge of a cream knitted cuff; no palm and no other fingers are visible. They PINCH the "
   "end of the short white medical TAPE strip on the bridge of his nose (the end on the viewer's left) and are RIPPING it off sideways in one go: "
   "half of the strip is already peeled up and stretched toward the lower left, the other end still stuck to his nose, the skin of his nose pulled "
   "a little with it and pink underneath. His eyes are HUGE and round with tiny pupils, eyebrows shot up in shock. A faint pale-pink handprint on "
   "each cheek, a faint yellow trace on the skin at the outer corner of his LEFT eye (viewer's right) only, dark bags under both eyes, light "
   "stubble. Background: a soft blur of blue train seats. No blood. No motion lines, no stars (they are added later). Exactly one face, exactly "
   "one thumb and one forefinger, one strip of tape. " + NOTEXT, [LS, GS])
K['cheek'] = j('cheek.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n"
   "Image: a CLOSE-UP of Logan (head and shoulders), FRONT view, his head in the CENTRE of the frame and in the upper two-thirds of it. He is "
   "leaning in to read a phone that someone holds below the frame at the lower left: his eyes look DOWN and to the viewer's LEFT. His LEFT hand "
   "(on the VIEWER'S RIGHT) is raised and its fingertips TOUCH the faint pink handprint on his LEFT cheek (viewer's right), gingerly. His face: "
   "dismayed, slowly realising something, eyebrows pinched up in the middle, mouth CLOSED in a small crooked line. " + INJ_F +
   " The cream fleece collar of the brown corduroy jacket at his neck; the corduroy sleeve runs to the wrist of the raised hand. His RIGHT arm is "
   "down, out of frame. " + SOFTBG + " Exactly one person, exactly one hand visible, five fingers." + GROUND + " " + NOTEXT, [LS, GS])
K['trolley'] = j('trolley.png', STYLE + "\n" + ATTENDANT + "\n" +
   "The FIRST attached image is her character sheet: keep her face, bun, cap, navy uniform, red neck scarf and her steel two-shelf snack trolley "
   "identical. The SECOND attached image is the carriage set.\n"
   "Image: a medium shot looking along the aisle of " + CAR + ". THE TRAIN ATTENDANT comes TOWARD the camera pushing her narrow stainless-steel "
   "two-shelf TROLLEY, which FILLS the aisle from seat to seat: the trolley is in the lower half of the frame, loaded with plain unlabelled snack "
   "packets, drink cans, water bottles and paper cups of instant noodles (no readable print on anything). She is behind it in the CENTRE of the "
   "frame, FRONT view, seen from the hips up, both hands on the push handle. Her face: utterly bored, eyes half shut, looking at nobody, mouth "
   "CLOSED in a flat line. On both sides of the aisle, blue bench seats with white headrest covers full of sleeping passengers in dark jackets; "
   "luggage racks above. The upper LEFT of the frame is calm (cream wall and rack). Exactly one attendant, two arms, five fingers on each hand, "
   "one trolley with four wheels." + GROUND + " " + NOTEXT, [AT, SET])
K['spies'] = j('spies.png', STYLE + "\n" + DUO + "\n" +
   "The attached image is the model sheet of these two men: keep both faces, builds, hair, Thin Bro's big round wire glasses, Fat Bro's thin "
   "moustache and their navy-blue overalls over grey t-shirts exactly. CHANGES: they wear NO headsets (bare heads, bare ears), and FAT BRO has a "
   "small white PLASTER strip across the bridge of his nose.\n"
   "Image: the far END DOOR of a train carriage at night, seen straight on from the aisle: a grey steel door filling the frame, with a large "
   "SQUARE GLASS WINDOW in its upper centre that takes up the middle HALF of the picture; the steel door around it is plain, with a door handle "
   "at the right. A small pale-blue curtain hangs gathered at the LEFT edge inside the glass. THROUGH THE GLASS we look into the next carriage, a "
   "warm-lit SOFT-SLEEPER compartment: two bunks with thick WHITE quilts and white pillows, one along the left wall and one along the right wall, "
   "a small table and a black night window at the back. FAT BRO lies comfortably on the LEFT bunk, propped on his left elbow, facing the camera, "
   "grinning, and WAVES hello at the camera with his RIGHT hand raised high holding a half-eaten roast CHICKEN DRUMSTICK. THIN BRO sits on the "
   "edge of the RIGHT bunk, leaning across toward him, alarmed, looking straight at the camera with wide eyes, mouth CLOSED: his RIGHT hand has "
   "grabbed Fat Bro's raised forearm to pull it down, and his LEFT hand is stretched up to the edge of the glass, reaching for the curtain. A "
   "steel THERMOS flask stands on the right bunk beside him. Fat Bro has exactly two arms (left: elbow on the bunk; right: raised with the "
   "drumstick); Thin Bro has exactly two arms (right: on Fat Bro's forearm; left: up at the curtain). Four arms in total, each attached to the "
   "correct shoulder. Exactly two people, one drumstick, one thermos. The lower corners of the frame, outside the door, are dark out-of-focus "
   "blue seat backs." + GROUND + " " + NOTEXT, [SP])
# ---- second batch: these attach wide.png so the carriage and its passengers stay the same
WREF = (" The LAST attached image is the wide shot of this carriage: keep the same carriage and the same passengers in the same seats (the "
        "young man in the RED hoodie, the woman in the PURPLE quilted jacket, the man in the OLIVE coat, the girl in the WHITE puffer jacket with "
        "headphones, the very large BALD man under a navy coat).")
K['seat5'] = j('seat5.png', STYLE + "\n" + LG + GON_R + "\n" + "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF + WREF + "\n"
   "Image: a medium-wide shot in the aisle of " + CAR + ", the camera in the aisle looking down the carriage; the blue RIGHT-hand benches run "
   "along the right half of the frame. In the AISLE seat of a right-hand bench, in the RIGHT-CENTRE of the frame, facing the camera, sits " + BIGMAN +
   ": he is FAST ASLEEP, both eyes closed, his mouth hanging open, filling the whole seat. Directly ABOVE his seat, fixed to the front edge of "
   "the steel luggage rack, is ONE small rectangular white enamel number PLATE about the size of a hand, clearly visible and COMPLETELY BLANK "
   "(plain white, nothing on it). LOGAN stands in the aisle at the LEFT-CENTRE of the frame, seen from the knees up, turned toward the man: his "
   "body and nose point to the VIEWER'S RIGHT, so we see the RIGHT side of his face in three-quarter view. He is wide awake now, beaming, "
   "delighted to have found his seat, eyebrows up, mouth CLOSED in a big confident smile. With his LEFT arm (the FAR arm) he reaches across and "
   "TAPS the sleeping man's shoulder with the edge of " + TICKET + " held in his LEFT hand. His RIGHT arm (the near arm) hangs low at his side, "
   "the near shoulder sagging. On his face from this side: the end of the white tape strip on his nose, a faint pale-pink handprint on his RIGHT "
   "cheek (the cheek we see), stubble, a dark bag under his eye; NO yellow bruise on this side. Beside the big man, in the window seat, a thin old "
   "man in a grey jacket sleeps against the black window. Other sleeping passengers behind. Logan has exactly two arms; the ticket is in his LEFT "
   "hand only. Exactly one blond man." + GROUND + " " + NOTEXT, [LS, GS, WIDE])
K['man_eye'] = j('man_eye.png', STYLE + "\n"
   "The attached image shows a very large bald man asleep in a train seat under a navy padded coat, with a blond man tapping his shoulder: keep "
   "the big man's face, bald head, coat and seat identical.\n"
   "Image: a CLOSE-UP of the big man's head and shoulders, FRONT view, filling the frame: " + BIGMAN + ", slumped in the blue train seat with the "
   "white headrest cover behind his head. He has just been tapped awake and is NOT pleased: ONE eye is OPEN (the eye on the VIEWER'S LEFT), a "
   "small dark flat unimpressed eye looking sideways toward the viewer's left; the OTHER eye (viewer's right) stays firmly CLOSED. His mouth "
   "hangs a little open, slack. At the LEFT edge of the frame, the corner of a pale paper ticket held by fair fingers in a brown corduroy cuff "
   "rests against his shoulder. Cold fluorescent light, night. Exactly one face, exactly two eyes (one open, one closed). " + NOTEXT, [G + 'seat5.png'])
K['reads'] = j('reads.png', STYLE + "\n" + LG + GON_R + "\n" + ATTENDANT + "\n" +
   "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF + " The THIRD attached image is the train attendant's character "
   "sheet: keep her face, bun, cap, navy uniform, red neck scarf and steel snack trolley identical.\n"
   "Image: a medium TWO-SHOT, SIDE-ON, in the aisle of " + CAR + "; behind them a blue bench seat in which " + BIGMAN + " sleeps with his mouth "
   "open. LOGAN stands on the LEFT half of the frame in PROFILE facing the RIGHT of the frame: his nose points to the viewer's RIGHT, so we see "
   "the RIGHT side of his head. THE ATTENDANT stands on the RIGHT half of the frame facing LEFT toward him, shorter than he is, with her steel "
   "snack TROLLEY in front of her between them (plain unlabelled packets and cans), BOTH of her hands resting on its push handle. Logan holds "
   + TICKET + " UP between them at the height of her face, in his LEFT hand (the FAR hand, raised in front of his chest); the ticket faces her. "
   "She leans her head forward a few centimetres and READS the ticket with half-closed bored eyes, WITHOUT touching it; her mouth is CLOSED in a "
   "flat line. Logan watches her with a hopeful closed-mouth smile; his RIGHT arm (the near arm) hangs low at his side, the near shoulder "
   "sagging. On Logan from this side: the end of the white tape strip on his nose, a faint pale-pink handprint on his RIGHT cheek (the cheek we "
   "see), stubble, a dark bag under his eye; NO yellow bruise on this side. Logan has exactly two arms (left: holding the ticket up; right: "
   "down); the attendant has exactly two arms (both on the trolley handle). Four arms in total, each attached to the correct shoulder. Exactly "
   "one ticket, in Logan's left hand; she does not hold it." + GROUND + " " + NOTEXT, [LS, GS, AT])
K['flat'] = j('flat.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " The THIRD attached image is the train attendant's character sheet with her steel snack trolley: keep the trolley identical.\n"
   "Image: a medium shot (head to knees), FRONT view, in the narrow aisle of " + CAR + ". LOGAN is FLATTENED back against the tall blue end of "
   "a bench seat, in the CENTRE of the frame, making himself as thin as possible to let a trolley pass: back and head pressed against the seat, "
   "chin lifted, both arms squeezed up against his chest, standing on ONE leg: he stands on his LEFT leg (on the VIEWER'S RIGHT) and his RIGHT "
   "knee (on the VIEWER'S LEFT) is pulled up high, the hurt RIGHT foot dangling. His LEFT hand (viewer's right) still clutches " + TICKET +
   " against his chest. His face: eyes squeezed shut, tears at the corners, mouth WIDE OPEN in a howl of pain. " + INJ_F +
   " In the FOREGROUND, crossing the bottom of the frame just under his chin and chest, the top shelf of a stainless-steel snack TROLLEY rolls "
   "past, loaded with plain unlabelled snack packets, cans and paper noodle cups; at the RIGHT edge of the frame, the navy uniform sleeve and "
   "hand of the attendant pushing it by its handle (her face is out of frame). Sleeping passengers in dark jackets in the seats behind; nobody "
   "looks. Logan has exactly two arms and two legs. No blood. No motion lines (added later)." + GROUND + " " + NOTEXT, [LS, GS, AT])
K['logan_rest'] = j('logan_rest.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n"
   "Image: a medium close shot (head to waist) of Logan STANDING in the aisle of the train carriage, FRONT view, in the CENTRE of the frame, "
   "looking DOWN toward someone sitting out of frame at the lower LEFT. His LEFT hand (on the VIEWER'S RIGHT) grips the top corner of a tall "
   "dark-blue bench seat back with a white headrest cover that stands at the RIGHT edge of the frame: he is holding on to it to stay upright on "
   "the swaying train; the arm is bent, the corduroy sleeve reaches the wrist. His RIGHT arm (viewer's left) hangs low at his side, the right "
   "shoulder lower than the left. His face: outraged and exhausted, eyebrows drawn down, mouth CLOSED tight. " + INJ_F + " " + SOFTBG +
   " Exactly one person in focus, exactly two arms, nothing in his hands except the seat back." + GROUND + " " + NOTEXT, [LS, GS])
K['beckon'] = j('beckon.png', STYLE + "\n" + SIYU + "\n" +
   "The FIRST attached image " + SYREF + " The SECOND attached image is an earlier drawing of her in her train seat: keep the seat, the black "
   "window, the table with the thermos and noodle cups, the phone on its tripod and the sleeping young man in the RED hoodie beside her exactly "
   "the same.\n"
   "Image: the same medium shot of SIYU in the WINDOW seat, from the waist up, in the CENTRE of the frame, but now her head is turned toward the "
   "VIEWER'S RIGHT and tilted up: she looks UP at someone standing in the aisle out of frame at the upper right. Her RIGHT hand is raised beside "
   "her shoulder, palm up, and BECKONS with ONE finger: the index finger curled toward herself in a 'come here' hook, the other fingers folded. "
   "Her LEFT hand rests on the table holding the half-eaten peeled MANDARIN. She is CHEWING: her mouth is CLOSED and one cheek bulges a little. "
   "Her face: flat, businesslike, eyebrows level, not smiling. The young man in the RED hoodie still sleeps at the right of the frame. Cold "
   "green-white fluorescent light, night. Siyu has exactly two arms, five fingers on each hand; exactly one mandarin." + GROUND + " " + NOTEXT,
   [SY, G + 'siyu_seat.png'])
K['wide_end'] = j('wide_end.png', STYLE + "\n" + LG + GON_F + "\n" + SIYU + "\n" +
   "The FIRST attached image is the wide shot of this carriage from a minute ago: REDRAW THE SAME PICTURE from the same camera position with the "
   "same carriage, the same seats, the same table and phone tripod and the SAME passengers in the same seats and clothes. The SECOND attached "
   "image " + LREF + " The THIRD attached image" + GLREF + "\n"
   "CHANGES, and only these: (1) LOGAN, standing in the aisle in the centre, full body, facing the camera, is now wide awake and HOWLING: head "
   "thrown back a little, eyes squeezed shut, mouth WIDE OPEN in a yell, knees bent, both fists clenched at his sides (hands empty, no ticket). "
   "The white tape is GONE from his nose: his nose is BARE, with a pink rectangle of sore skin across the bridge where the tape was. His glasses "
   "(thin dark-grey frames) are still on, level. (2) SIYU, in the window seat at the far left, holds up her RIGHT hand with the short white TAPE "
   "strip stuck to the tip of her index finger and looks at it, deadpan, mouth closed. (3) EVERY passenger in the carriage is now AWAKE and has "
   "turned to STARE at Logan: the young man in the red hoodie, the woman in the purple jacket, the man in the olive coat, the girl in the white "
   "puffer jacket (headphones pulled down), the very large bald man three rows down, and heads popping up over seat backs all along the "
   "carriage, eyes wide. Nobody else has changed seats. The far end door stays closed. Exactly one blond man, one woman in a camel coat; Logan "
   "has exactly two arms and two legs." + GROUND + " " + NOTEXT, [WIDE, LS, GS])
K['hop'] = j('hop.png', STYLE + "\n" + LG + GON_F + "\n" +
   "The FIRST attached image is the wide shot of this carriage: keep the same carriage and camera position and the same sleeping passengers. The "
   "SECOND attached image " + LREF + " The THIRD attached image is the train attendant's sheet with her steel snack trolley.\n"
   "Image: a WIDE shot down the aisle of the packed night carriage. In the DISTANCE, near the far end door, the attendant in navy, seen from "
   "BEHIND (her bun and cap, her back), pushes her steel snack trolley away from the camera. In the MIDDLE of the aisle, coming TOWARD the "
   "camera, LOGAN HOPS on ONE leg: he hops on his LEFT foot (on the VIEWER'S RIGHT) and holds his RIGHT foot (viewer's left) up off the floor "
   "behind him, right knee bent; his arms are out for balance, the pale blank paper ticket in his LEFT hand (viewer's right); his face is "
   "scrunched in pain, mouth closed, teeth gritted. Full body, head to sneaker. He wears his glasses (thin dark-grey frames) and the white tape "
   "on his nose. EVERY passenger is still asleep or staring at a phone: NOBODY looks up. Exactly one blond man, two arms, two legs; exactly one "
   "attendant and one trolley, far away." + GROUND + " " + NOTEXT, [WIDE, LS, AT])
BATCH = {'a': ['wide', 'pov_ticket', 'wheel', 'tape', 'cheek', 'trolley', 'spies', 'logan_ticket', 'logan_rest', 'reads'],
         'b': ['siyu_seat', 'seat5', 'flat', 'wide_end'], 'c': ['man_eye', 'beckon'], 'd': ['hop']}
if __name__ == '__main__':
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else None
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    else:
        jobs = []
        for k in b.split(','):
            kk, _, nn = k.partition('@'); d = dict(K[kk])
            if q: d['quality'] = q
            if nn: d['out'] = G + nn + '.png'
            jobs.append(d)
        name = 'redo'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
