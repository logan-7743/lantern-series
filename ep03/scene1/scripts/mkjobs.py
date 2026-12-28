# Ep03 scene 1 ("Friday") keys + mouth edits.  usage: mkjobs.py <batch | key,key | patchkey,patchkey> [quality] [suffix]  -> jobs_<name>.json
import sys, json, os
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep03/scene1/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep03/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_ref("), ns)
STYLE, NOTEXT, LOGAN, EYE3, OUTFIT3, GL_ON, GL_OFF, DASHAN, AGUN, GARAGE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EYE3', 'OUTFIT3', 'GL_ON', 'GL_OFF', 'DASHAN', 'AGUN', 'GARAGE'))
ns1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns1)
SIYU, DUO = ns1['SIYU'], ns1['DUO']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
GROUND = "Everything is grounded: hands wrapping what they hold, nothing floating. Correct anatomy, five fingers on every hand, exactly two arms per person."
OUT3 = OUTFIT3.replace(" No bag, no headphones, no jewellery.", " No headphones, no jewellery.")
LG = LOGAN + EYE3 + OUT3 + GL_ON + " The bruise is on the SKIN; the glasses lens is clear."
LGOFF = LOGAN + EYE3 + OUT3 + GL_OFF
LREF = ("The attached character sheet shows Logan's exact Episode 3 look (face, hair, glasses, faded yellow-green bruise by his left eye, black hoodie, black "
        "sweatpants tucked into grey socks, plain white shoes, NO cap on his head): keep all of it identical.")
PACK = " He carries a plain black BACKPACK slung over his RIGHT shoulder only (one strap, on the VIEWER'S LEFT side of his chest when he faces the camera)."
NOPACK = " He carries NO bag and NO backpack; no strap on either shoulder."
CAPP = "a plain mid-GREY baseball CAP (curved brim, no logo, no writing), exactly the cap shown in the attached cap reference; it is NOT on his head"
REX = ("Character \"Rex\" (an ORIGINAL fictional cartoon character, not any real person): an American fight-league tycoon about 55, huge and broad, a "
       "shaved shiny bald head, a thick neck, a deep tan, a heavy square jaw with no beard, small black rectangular SUNGLASSES that hide his eyes (worn "
       "at night), a very dark navy-black suit with an open-collared black shirt, no tie, a chunky gold signet ring on his right ring finger.")
RREF = "The attached close-up shows Rex's exact design (same bald head, same small black sunglasses, same jaw, same dark suit): keep him identical."
CAR = ("a LONG, low, glossy BLACK luxury saloon car (a generic invented design: NO badge, NO brand shape, NO hood ornament, NO lettering, a completely BLANK "
       "number plate, dark tinted windows)")
GAR = GARAGE + " The attached empty-garage image is the exact place: match its concrete, pillars with yellow-and-black bands, tube lights and cold blue-green night palette."
GARBG = ("Background (soft focus): the same underground parking garage at night as in the attached garage image: raw concrete, a square pillar with a "
         "yellow-and-black band at its base, weak cold blue-green tube light, deep blue shadows.")
BEAM = " He stands in the hard white-gold beam of a car's HEADLIGHTS coming from camera-LEFT: a bright rim of light along the left side of his face and body, deep shadow on the other side."
FAT = ("FAT BRO only (the short chubby one from the attached duo sheet): mid 40s, short and very chubby, round face, buzz cut, a thin little moustache, small "
       "eyes, deadly serious; navy-blue worker overalls over a grey t-shirt, brown work boots, a black over-ear headset with a small boom mic. NO sunflower seeds.")
THIN = ("THIN BRO only (the tall skinny one from the attached duo sheet): early 30s, tall and very skinny, long neck, messy floppy black hair, his own BIG "
        "ROUND WIRE GLASSES on his face, navy-blue worker overalls over a grey t-shirt, a black over-ear headset with a small boom mic.")
LGL = "a pair of FOLDED glasses with thin dark-grey RECTANGULAR frames (Logan's glasses, arms folded shut)"
K = {}
LS = REF + 'logan_ep03.png'; GA = REF + 'garage.png'; CAPR = R + 'ep02/ref/logan_ep02_outfit.png'; RF = R + 'ep01/scene6/gen/rex_face.png'
RC = R + 'ep02/scene3/gen/rex_cold.png'; RA = R + 'ep02/scene3/gen/rex_arms.png'; SPY = R + 'ep01/gen/sheet_spies.png'; SPYN = R + 'ep02/scene3/gen/spies.png'
SY1 = R + 'ep01/scene6/gen/siyu_phone.png'; SY2 = R + 'ep01/scene1/gen/siyu_ring.png'; DS = REF + 'dashan.png'; DZ = REF + 'dashan_size.png'; AG = REF + 'agun.png'

K['ramp'] = j('ramp.png', STYLE + "\n" + LG + PACK + "\n" + LREF + " The second attached sheet is ONLY the reference for the grey cap prop.\n" + GAR + "\n"
   "Image: a full-body shot from the FOOT of the garage's concrete entrance RAMP, camera at chest height looking UP the ramp. Logan WALKS DOWN the ramp "
   "toward the camera, mid-step, relaxed. He is in the centre-left of the frame and fills about two thirds of the frame height, head to shoes fully "
   "inside the frame. His LEFT hand (the hand on the VIEWER'S RIGHT) holds a smartphone UP in front of his chest, the screen turned toward his own face "
   "(we see the plain dark BACK of the phone), and he looks at the phone while he walks: he is on a video call. His RIGHT hand (VIEWER'S LEFT) hangs at "
   "his side holding " + CAPP + " by its brim. The black backpack strap crosses his right shoulder (viewer's left). His head is BARE. Behind him the ramp "
   "rises to the street with a steel handrail on one side and a warm orange streetlight glow at the top; in the foreground the garage is dark, cold "
   "blue-green, half the tube lights dead, the corner of a parked car at the left edge. Mouth closed. Logan has exactly two arms and two legs. "
   + GROUND + " " + NOTEXT, [LS, GA, CAPR])
K['siyu_call'] = j('siyu_call.png', STYLE + "\n" + SIYU + "\nUse the attached images as the exact reference for Siyu's face and hair (same character). "
   "Tonight she is indoors at her desk: she wears the CREAM chunky knit CARDIGAN open over a plain WHITE t-shirt, NO coat.\n"
   "Image: a VERTICAL video-call view, as seen by the front camera of a phone standing on a small stand on her desk: Siyu from the chest up, "
   "facing the camera STRAIGHT ON and looking directly into the lens, centred, her head in the upper-middle of the frame with clear space above it and "
   "her shoulders and upper chest filling the lower third. Expression: DEADPAN, flat and unimpressed, eyebrows level, mouth CLOSED in a small straight "
   "line. Her hands are NOT visible. Setting behind her (soft focus): her small work desk corner at NIGHT, an open silver laptop edge at one side, a "
   "warm desk lamp glow from the left, a dark window with a few far city lights, shelves with folders. Warm lamp light on her face, cool dark room. "
   "One person only. " + NOTEXT, [SY1, SY2], size='1024x1536')
K['phone_pov'] = j('phone_pov.png', STYLE + "\n" + GARBG + "\n"
   "Image: a close POINT-OF-VIEW insert: a man's LEFT hand holds a modern smartphone UPRIGHT (vertical) in the centre of the frame, the phone's SCREEN "
   "facing the camera flat-on with no tilt, the phone very large: it fills about 85% of the frame height. The screen is completely BLANK: one flat dark "
   "charcoal-grey rectangle with nothing on it (no icons, no reflections, no notch). Thin black bezel, rounded corners. Because it is his LEFT hand seen "
   "from his own side: the THUMB lies along the LEFT edge of the phone and the four fingertips wrap around the RIGHT edge from behind; the wrist comes up "
   "from the bottom-left with the cuff of a plain BLACK hoodie sleeve. Fair skin, exactly five fingers, natural grip, no finger covers the screen. "
   "Behind the phone the dark garage is out of focus. Cold blue-green night light. One hand only, no other people. " + NOTEXT, [GA])
K['logan_proud'] = j('logan_proud.png', STYLE + "\n" + LG + PACK + "\n" + LREF + "\n" + GARBG + " A little warm orange light from the ramp behind him.\n"
   "Image: a chest-up medium close-up of Logan, body facing the camera, standing at the foot of the garage ramp. His LEFT hand (VIEWER'S RIGHT) holds "
   "a smartphone up at chest height in the lower right of the frame, its screen toward his own face (we see the plain dark BACK of the phone), and he "
   "looks down at the phone. Expression: PROUD and pleased with himself, like a student who knows the answer: chin slightly up, a small confident "
   "closed-mouth smile, eyebrows raised. His mouth is CLOSED. His RIGHT arm hangs straight down out of the bottom of the frame (the right hand is not "
   "visible). The backpack strap is on his right shoulder (viewer's left). His head is BARE (no cap), glasses on, the faded yellow-green bruise under "
   "his LEFT eye (VIEWER'S RIGHT). One person, exactly two arms. " + GROUND + " " + NOTEXT, [LS, GA])
K['headlights'] = j('headlights.png', STYLE + "\n" + GAR + "\n"
   "Image: the SAME wide view of the garage as the attached image (same camera, same pillars, the same three parked cars along the back wall, the ramp "
   "at the far right). NEW: on the OPEN FLOOR in the centre of the frame stands " + CAR + ", seen exactly SIDE-ON, its nose pointing to the RIGHT toward "
   "the ramp. Its HEADLIGHTS have just snapped ON: two hard white-gold beams cut through the dark from the nose of the car toward the right, lighting "
   "dust in the air and throwing long shadows; red tail-lights glow at its left end; a faint exhaust haze. At the far right, at the foot of the ramp, "
   "caught in the beams, stands a small full-body figure of Logan facing LEFT toward the car: a blond bare-headed young man in a black hoodie and black "
   "sweatpants tucked into grey socks, white shoes, a black backpack on one shoulder, a phone in one hand and a grey cap in the other, glasses. He is "
   "small in the frame (about a quarter of the frame height). Nobody else is visible; the car's windows are black. The cars are generic invented "
   "designs with no badge, no brand shape and completely blank number plates. " + NOTEXT, [GA, LS])
K['rex_window'] = j('rex_window.png', STYLE + "\n" + REX + " A charming, pushy, comedic salesman type with a HUGE wide closed-teeth grin.\n" + RREF + "\n"
   "Image: from outside the car at night in an underground garage: a straight-on medium close-up of the REAR passenger DOOR of " + CAR + ". The rear "
   "side WINDOW is rolled completely DOWN (fully open, NO glass visible in the opening): a wide rectangular opening with rounded corners in the middle "
   "of the frame, the glossy black door below it and the black roof edge above it. Inside, in the BACK SEAT, Rex sits turned toward the open window, "
   "his head and big suit shoulders filling the opening, leaning slightly toward us, GRINNING hugely at the camera with his mouth closed over his teeth "
   "(lips together in a wide smile), sunglasses on. His hands are NOT visible. Dark leather seat behind him. Cold blue-green garage light on the car's "
   "black paint with soft reflections of tube lights; a hard white glow at the right edge of the frame from the car's own headlights further along. "
   "The door has a plain handle, no badge, no lettering. One person only. " + NOTEXT, [RF, RA])
K['logan_stand'] = j('logan_stand.png', STYLE + "\n" + LG + PACK + "\n" + LREF + " The second attached sheet is ONLY the reference for the grey cap prop.\n" + GARBG + BEAM + "\n"
   "Image: a medium shot of Logan from the thighs up, standing still, his body and face turned THREE-QUARTERS toward camera-LEFT (his nose points to "
   "the viewer's left, so we see the LEFT side of his face with the faded yellow-green bruise under his left eye), looking at someone off-screen to "
   "the left at his own eye level. Expression: flat, calm, unimpressed, mouth CLOSED in a straight line. His head and shoulders are in the upper "
   "half of the frame with empty garage above. His LEFT hand holds a smartphone at his chest, screen against his hoodie. His RIGHT arm hangs at his "
   "side and, at the very bottom of the frame, his RIGHT hand holds " + CAPP + " by its brim. The backpack strap is on his right shoulder. Head BARE, "
   "glasses on. One person, exactly two arms. " + GROUND + " " + NOTEXT, [LS, GA, CAPR])
K['cap_out'] = j('cap_out.png', STYLE + "\n" + REX + "\n" + RREF + " The attached Logan sheet and cap sheet are the references for Logan's clothes and hair and for the grey cap.\n"
   "Image: an OVER-THE-SHOULDER shot from BEHIND Logan at night in the underground garage. FOREGROUND RIGHT: Logan seen from BEHIND (the back of his "
   "short dark-blond head, bare, NO cap on his head; the back of his black hoodie; a black backpack strap on his right shoulder), dark and slightly "
   "out of focus. His RIGHT ARM is stretched straight out in front of him toward the car, and his right hand holds a plain mid-GREY baseball CAP "
   "(curved brim, no logo) out by its crown, offering it through the open rear window. MIDDLE: the glossy black rear door of " + CAR + ", its rear "
   "window fully open (no glass). Inside the window Rex sits in the back seat, sunglasses on; his huge grin is FADING into a puzzled half-open mouth "
   "as he looks at the cap held in front of him. Rex's hands are not visible. Arms: Logan has exactly two arms: the right one extended holding the cap, "
   "the left one hidden in front of his body. Exactly ONE cap in the image. Cold blue-green garage light, a white headlight glow at the right edge. "
   + GROUND + " " + NOTEXT, [RF, LS, CAPR])
K['cap_lap'] = j('cap_lap.png', STYLE + "\n" + REX + "\n" + RREF + " The attached cold-faced image shows him WITHOUT the grin. The attached cap sheet is the reference for the grey cap.\n"
   "Image: INSIDE the back of a dark luxury car at night, camera in front of Rex at chest height looking slightly down. Rex sits in the black leather "
   "back seat, seen from the head to the knees. A plain mid-GREY baseball CAP (curved brim, no logo, no writing) has just landed in his LAP and lies "
   "there on his dark suit trousers, crown up. Rex's bald head is tilted DOWN, looking at the cap through his sunglasses. The GRIN IS GONE: his mouth "
   "is a flat, closed, slightly down-turned line. His two big hands rest open on his knees on either side of the cap, not touching it; the gold signet "
   "ring is on his RIGHT ring finger (the hand on the VIEWER'S LEFT). The open window beside him (at the right edge of the frame) lets in cold "
   "blue-green garage light. Exactly ONE cap. One person, exactly two arms, five fingers on each hand. " + NOTEXT, [RF, RC, CAPR])
K['rex_close'] = j('rex_close.png', STYLE + "\n" + REX + "\n" + RREF + " The attached cold-faced image shows him WITHOUT the grin: use that mouth.\n"
   "Image: from outside the car at night in an underground garage: a tight straight-on CLOSE-UP of the open REAR WINDOW of " + CAR + ". The window "
   "opening (fully open, NO glass visible) fills almost the whole frame: the glossy black top edge of the door runs straight across the bottom of the "
   "frame and the black roof edge across the top. Inside, Rex's big bald head and suit shoulders fill the opening, facing the camera. NO grin at all: "
   "his face is COLD and still, mouth CLOSED in a hard flat line, jaw set, sunglasses on, a cold blue-green light on one side of his face, the dark "
   "leather seat behind him. His hands are NOT visible and there is NO cap in the picture. Menacing and quiet. One person only. " + NOTEXT, [RF, RC])
K['four'] = j('four.png', STYLE + "\n" + DASHAN + "\n" + AGUN + "\n" + DUO.replace("holding a handful of sunflower seeds", "NO sunflower seeds") + "\n"
   "The attached sheets show Da Shan, A Gun and the duo (Fat Bro and Thin Bro): keep all four identical to their sheets. " + GAR + "\n"
   "Image: the SAME wide view of the garage as the attached empty-garage image (same camera, same pillars, the same three parked cars along the back "
   "wall, the ramp at the far right). There is NO black car any more. On the OPEN FLOOR in the centre, under the one working tube light, stand exactly "
   "FOUR men, full bodies, facing the camera, half in shadow, threatening and a little absurd. FRONT ROW, three men side by side with space between "
   "them, from LEFT to RIGHT: (1) A GUN, lean, olive bomber jacket, undercut, holding ONE short steel pipe in his RIGHT hand and tapping its other end "
   "into his open LEFT palm, sneering; (2) FAT BRO, short and very chubby, navy overalls, headset, dead serious, carrying a plain WHITE flat square "
   "BATHROOM SCALE tucked under his LEFT arm like a book; (3) THIN BRO, tall and skinny, navy overalls, headset, big round wire glasses, hugging a "
   "CLIPBOARD to his chest with both hands, a pen behind his ear. BACK ROW, directly BEHIND the gap between Fat Bro and Thin Bro: (4) DA SHAN, the giant "
   "in the plain maroon tracksuit, standing calm with his arms hanging, his huge chalk-white hands open: he is ENORMOUS, his head and shoulders rise "
   "clear above the three men in front, and he is a full HEAD TALLER than the roofs of the parked cars behind him, his head close to the ceiling pipes. "
   "Exactly four people, no one else; each has exactly two arms and two legs. The parked cars are generic with no badge and completely blank plates. "
   + NOTEXT, [GA, DS, AG, SPY, DZ])
K['fat_scale'] = j('fat_scale.png', STYLE + "\n" + FAT + "\nThe attached sheets show him: keep him identical (the second image shows him in dark night light).\n" + GARBG + "\n"
   "Image: a chest-up medium close-up of FAT BRO alone, facing the camera, standing in the dark garage. He carries a plain WHITE flat square BATHROOM "
   "SCALE (a thin white slab with a small blank grey display window, no numbers, no writing) tucked under his LEFT arm (the VIEWER'S RIGHT), held "
   "against his side like a book, his left hand gripping its lower edge. His right arm hangs at his side. Expression: DEAD SERIOUS and official, like "
   "a customs officer: brows down, staring straight into the camera, mouth CLOSED in a firm line under the thin moustache. Headset on, boom mic by his "
   "cheek (the mic does not cover his mouth). Cold blue-green light from above, deep shadows. One person, exactly two arms, exactly ONE scale. "
   + GROUND + " " + NOTEXT, [SPY, SPYN, GA])
K['scale_down'] = j('scale_down.png', STYLE + "\n" + GARBG + "\n"
   "Image: a LOW close insert at floor level in the dark garage: a plain WHITE flat square BATHROOM SCALE (a thin white slab with rounded corners and a "
   "small blank grey display window at its top edge: NO numbers, NO writing, NO logo) lies FLAT on the stained grey concrete floor in the centre of the "
   "frame, just set down, perfectly flat with a thin contact shadow all around. Directly behind it stand two short thick legs in NAVY-BLUE worker "
   "overalls and scuffed BROWN WORK BOOTS, seen only from the knees down, toes pointing at the camera: its owner is waiting. A faded yellow parking "
   "line crosses the floor. Cold blue-green tube light, a soft reflection on the damp concrete. No hands, no faces. " + NOTEXT, [GA, SPY])
K['glasses_hold'] = j('glasses_hold.png', STYLE + "\n" + LGOFF + NOPACK + "\n" + LREF + " (In THIS image his glasses are OFF his face and in his hand.)\n" + GAR + "\n"
   "Image: a WIDE medium shot in the garage. Logan stands on the RIGHT third of the frame, seen from the knees up, body and face toward the camera, "
   "staring straight ahead past the camera with a calm, focused, ready-to-fight look, mouth closed. His face is BARE: NO glasses on his face; the faded "
   "yellow-green bruise under his LEFT eye (VIEWER'S RIGHT). WITHOUT LOOKING, he holds his RIGHT arm (the arm on the VIEWER'S LEFT) straight out to his "
   "side at shoulder height, pointing toward the LEFT of the frame, and in that right hand, between thumb and fingers, he holds out " + LGL + ", as if "
   "handing them to someone standing beside him. But NOBODY is there: the whole LEFT two thirds of the frame is EMPTY garage: bare concrete floor, a "
   "pillar with a yellow-and-black band far back, cold tube light, nothing and no one near his outstretched hand. His LEFT hand (VIEWER'S RIGHT) hangs "
   "at his side holding a dark smartphone. Exactly ONE person in the image, exactly two arms, exactly ONE pair of glasses (in his right hand, not on "
   "his face). " + GROUND + " " + NOTEXT, [LS, GA])
K['thin_take'] = j('thin_take.png', STYLE + "\n" + THIN + "\nThe attached sheets show him: keep him identical (the second image shows him in dark night light).\n" + GARBG + "\n"
   "Image: a medium close-up handoff insert. THIN BRO stands in the centre-left, seen from the waist up, turned slightly toward camera-right, bending "
   "forward a little, eager and very careful, looking down at what he is receiving, his mouth slightly open as he speaks softly. He has tucked his "
   "CLIPBOARD under his LEFT upper arm. With BOTH of his hands cupped together in front of his chest, palms up, he is taking " + LGL + " as gently as "
   "if they were a baby bird. From the RIGHT edge of the frame a third hand reaches in at the same height: another man's RIGHT hand with the cuff of a "
   "plain BLACK hoodie sleeve, still pinching one end of the folded glasses as it lets go into Thin Bro's cupped hands. So: exactly THREE hands in the "
   "image (Thin Bro's two cupped hands plus the one hand from the right edge) and exactly TWO pairs of glasses: Thin Bro's own BIG ROUND wire glasses "
   "on his face, and the small folded RECTANGULAR dark-grey pair in the hands. The owner of the third hand is otherwise out of frame. Thin Bro has "
   "exactly two arms. Five fingers on every hand. Cold blue-green light. " + NOTEXT, [SPY, SPYN, GA])
K['logan_look'] = j('logan_look.png', STYLE + "\n" + LGOFF + NOPACK + "\n" + LREF + " (In THIS image his glasses are OFF: bare face.)\n" + GARBG + "\n"
   "Image: a head-and-shoulders close-up of Logan. His shoulders face the camera but his HEAD is turned to HIS RIGHT, toward the LEFT side of the frame "
   "(his nose points to the VIEWER'S LEFT, so we see the LEFT side of his face with the faded yellow-green bruise under his left eye): he has finally "
   "LOOKED at who took his glasses. Expression: a slow deadpan double-take, eyebrows slightly raised, eyes wide and blank, puzzled, his mouth SLIGHTLY "
   "OPEN in a small hesitant shape as he quietly says one word. NO glasses on his face. Bare head, no cap. His hands are not visible. One person. "
   + NOTEXT, [LS, GA])
K['thin_hold'] = j('thin_hold.png', STYLE + "\n" + THIN + "\nThe attached sheets show him: keep him identical (the second image shows him in dark night light).\n" + GARBG + "\n"
   "Image: a chest-up medium close-up of THIN BRO alone, facing the camera, standing in the dark garage. He holds " + LGL + " carefully in his LEFT hand "
   "(the VIEWER'S RIGHT) in front of his chest, pinched gently by the bridge, and with his RIGHT arm he hugs his CLIPBOARD against his side. He gives "
   "a SMALL POLITE NOD: head dipped slightly forward, a mild, sincere, friendly little smile with his mouth slightly open as he says a polite word, "
   "eyes kind behind his own BIG ROUND wire glasses. Exactly TWO pairs of glasses in the image: his own round ones on his face and the folded "
   "RECTANGULAR dark-grey pair in his left hand. One person, exactly two arms, five fingers on each hand. Cold blue-green light. "
   + GROUND + " " + NOTEXT, [SPY, SPYN, GA])
BATCH = {'a': ['ramp', 'siyu_call', 'phone_pov', 'logan_proud', 'headlights', 'rex_window', 'logan_stand', 'cap_out', 'cap_lap'],
         'b': ['rex_close', 'four', 'fat_scale', 'scale_down', 'glasses_hold', 'thin_take', 'logan_look', 'thin_hold']}
# ---------------------------------------------------------------- mouth edits (crops made by prep_crops.py)
MOUTH = ("Edit ONLY the mouth inside the editable area: the same character now has the mouth OPEN in a natural mid-speech shape (talking calmly, not "
         "shouting, not a grin): lips parted, a dark mouth interior, a hint of the upper teeth. The open mouth spans the FULL WIDTH of the closed mouth "
         "line; both mouth corners stay exactly where they are; the whole open mouth including the lower lip sits well INSIDE the editable area with skin "
         "below it. Exactly ONE mouth. Keep the same line art, colours, lighting, skin tone and everything else in the image pixel-identical. ")
PM = {'siyu_open': MOUTH + "A young woman's small mouth, deadpan.", 'proud_open': MOUTH + "A young man; his glasses and everything outside the area are unchanged.",
      'stand_open': MOUTH + "A young man seen three-quarters from his left; a small firm open mouth.", 'win_open': MOUTH.replace("(talking calmly, not shouting, not a grin)", "(a big salesman's talking grin, upper teeth showing)") + "A big bald man in sunglasses.",
      'close_open': MOUTH + "A big bald man in sunglasses, cold, talking quietly through a barely open mouth.", 'fat_open': MOUTH + "A chubby man with a thin moustache, dead serious; the moustache stays unchanged."}
def patch(k):
    open(P + k + '.txt', 'w').write(PM[k])
    return {'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium', 'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'}
if __name__ == '__main__':
    a = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'; suf = sys.argv[3] if len(sys.argv) > 3 else ''
    keys = BATCH.get(a) or a.split(',')
    jobs = []
    for k in keys:
        d = dict(K[k]) if k in K else patch(k)
        d['quality'] = q
        if suf: d['out'] = d['out'].replace('.png', suf + '.png')
        jobs.append(d)
    nm = 'jobs_' + (a if a in BATCH else keys[0] + suf) + '.json'
    json.dump(jobs, open(S + 'scripts/' + nm, 'w'), indent=1, ensure_ascii=False); print(nm, len(jobs))
