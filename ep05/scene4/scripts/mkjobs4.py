# Ep05 scene 4 ("拉": the run to the toilet) keys.  usage: mkjobs4.py <name> key,key[@outname],...  [quality]  -> jobs_<name>.json
# Character wording from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU) and ep05/ref/scripts/mkjobs.py (EVERYDAY, CLEAN, LUYE, KEEPER).
# Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep05/scene4/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep05/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, CLEAN, LUYE, KEEPER = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'CLEAN', 'LUYE', 'KEEPER'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep05.png'; GS = REF + 'lantern_glasses.png'; SY = REF + 'siyu_phone.png'; LY = REF + 'luye.png'; KP = REF + 'keeper.png'
PR = REF + 'props.png'; CL = REF + 'set_clearing.png'; PA = REF + 'set_panda.png'
SICK = (" THIS MORNING he is unwell: his face is PALE with a faint greenish tinge, and ONE clear bead of sweat sits on his temple. He is desperate "
        "and trying to hide it. The brown corduroy jacket is ON and open over the black t-shirt.")
LG = LOGAN + EVERYDAY + CLEAN + SICK
LREF = ("is Logan's character sheet: it shows him exactly (face, hair, brown corduroy jacket with the cream fleece collar, black t-shirt, brown "
        "belt, blue jeans, white sneakers): keep him identical.")
GLREF = (" is the glasses sheet. It shows THE LANTERN GLASSES he wears: copy the glasses exactly: THIN DARK-GREY rectangular frames with slightly "
         "rounded corners (thin dark-grey frames, NOT thick, NOT black, NOT chunky), clear colourless lenses, and exactly ONE addition: a tiny "
         "ribbed matte-GOLD barrel the size of a shirt button clipped on the outside of HIS RIGHT temple arm just behind the hinge. Nothing on "
         "the other arm. No lights, no wires, no glow. IGNORE the tape on the nose and the pink marks on the cheeks in that sheet: his face is "
         "clean now.")
G_FRONT = (" He WEARS the thin dark-grey Lantern glasses. In this FRONT view the gold module shows only as a tiny ribbed gold nub just outside "
           "the frame corner on the VIEWER'S LEFT (HIS right temple); nothing gold on the viewer's right.")
G_RIGHT = (" He WEARS the thin dark-grey Lantern glasses. We see the RIGHT side of his head, so the small ribbed GOLD module is clearly visible "
           "on the temple arm between the lens and his ear.")
G_LEFT = (" He WEARS the thin dark-grey Lantern glasses. We see the LEFT side of his head, so the gold module is hidden: plain thin dark-grey "
          "temple arm, nothing gold visible.")
SYREF = ("shows Siyu exactly (face, long chestnut hair, camel coat open over the cream cardigan and white t-shirt, light-blue jeans): keep her "
         "identical. IGNORE the background and anything else in that image.")
LYREF = ("is Lu Ye's character sheet: it shows him exactly (bleached silver-white spiky hair with black roots and shaved sides, the slit in HIS "
         "LEFT eyebrow, the small silver hoop in HIS LEFT ear, white track jacket with mint-green shoulder panels open over a black sleeveless "
         "top, mint-green track trousers with one white side stripe, chunky white trainers, thin silver chain): keep him identical. Draw him with "
         "the same line weight and cel shading as the other characters.")
PROPS = ("is a prop sheet with five objects in a row: (1) the ring light standing and lit, (2) the same ring light broken on the ground, "
         "(3) the yellow triangular tour flag on its thin silver pole with a black grip, (4) the plain yellow tour cap, (5) a megaphone. ")
FLAG_L = (" In his LEFT fist he grips the tour guide's FLAG from the prop sheet by the black grip at the bottom of its thin silver pole: a small "
          "plain bright-YELLOW TRIANGULAR pennant at the top of a one-metre pole, completely blank. His RIGHT hand is empty.")
PATH = ("Place: a visitor PATH inside a panda base in Sichuan on a bright cool misty MORNING: flat grey STONE PAVING about three metres wide, "
        "walled in on both sides by very tall dense green BAMBOO, soft shafts of sunlight through the leaves.")
CLR = ("Place: the paved bamboo CLEARING of the attached set drawing, same morning light: round grey stone paving, tall dense green bamboo all "
       "round, the big pale boulder in the centre background.")
CAPS = ("TOUR GROUP: ordinary Chinese adult tourists of mixed ages in plain everyday jackets, EVERY ONE wearing the same plain bright-YELLOW "
        "baseball cap (the cap on the prop sheet), blank, no writing. None of them looks like any main character.")
GROUND = " Everything is grounded: feet on the ground, hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every visible hand."
MARG = " Keep every head and every foot well inside the picture: leave a clear margin of at least one tenth of the image height at the top and at the bottom."
K = {}
# ---- rows 1-4: the railing
K['logan_pale'] = j('logan_pale.png', STYLE + "\n" + LG + G_FRONT + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n"
   "Image: a CLOSE-UP, head and shoulders, FRONT view, camera at eye level. Logan stands very still at a waist-high LOG RAILING at a panda "
   "enclosure (the top of the rough log rail crosses the very bottom of the frame). His head is in the upper-middle of the frame with clear "
   "space above his hair. His face: PALE, a bead of sweat rolling down his temple on the viewer's right, eyes WIDE and sliding sideways toward "
   "the VIEWER'S LEFT (toward someone standing beside him out of frame), eyebrows pinched up in the middle, lips pressed TIGHTLY shut in a thin "
   "wobbly line, jaw clenched: the face of a man whose stomach has just made a decision. Shoulders hunched up. Background, soft focus: other "
   "tourists' shoulders, green bamboo, morning mist. Exactly one person in focus." + GROUND + " " + NOTEXT, [LS, GS])
K['rail_back'] = j('rail_back.png', STYLE + "\n" + LG + "\n" + SIYU + "\nThe FIRST attached image " + LREF + " The SECOND attached image " + SYREF +
   " The THIRD attached image is the panda yard seen from the visitor path: use it as the place (grey stone paving, the waist-high log railing, "
   "the grassy yard and bamboo beyond); do not draw any panda.\n"
   "Image: a medium-wide shot from BEHIND, the camera on the visitor path at waist height. Two people stand side by side at the log railing with "
   "their BACKS to the camera, looking into the yard. LOGAN is on the LEFT half of the picture, full figure from his hair to his white sneakers: "
   "seen from behind, he stands stiff and slightly hunched with his KNEES PRESSED TIGHTLY TOGETHER and his feet apart, toes turned in, like a "
   "man holding something in. His LEFT elbow is bent and sticks out to the left because his LEFT hand is pressed flat on his stomach in front "
   "of him (the hand itself is hidden by his body). His RIGHT arm hangs straight at his side, hand empty. His HEAD is turned to HIS RIGHT, "
   "toward her, so we see his face in profile from behind, nose pointing to the RIGHT of the picture; he is whispering out of the corner of "
   "his mouth, lips barely parted. He wears thin dark-grey rectangular glasses (thin frames, not thick, not black) with one tiny gold barrel "
   "on the temple arm on this side. SIYU is on the RIGHT half, one full step away from him, full figure, also seen from behind in back "
   "three-quarter view, a little shorter than he is: her head is BOWED over the smartphone she holds in her RIGHT hand at chest height, "
   "reading its screen; she does NOT look at him; her long chestnut hair falls forward and hides her mouth. Her left hand is in her coat "
   "pocket. Beyond the railing: the grassy yard, a low log platform, bamboo, soft and misty. No panda visible. Logan has exactly two arms "
   "and two legs; Siyu has exactly two arms and two legs; exactly two people in the foreground." + MARG + GROUND + " " + NOTEXT, [LS, SY, PA])
K['logan_shout'] = j('logan_shout.png', STYLE + "\n" + LG + G_FRONT + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n"
   "Image: a MEDIUM shot, head to belt, FRONT view from inside the panda yard looking back at the visitor railing, camera at chest height. "
   "Logan stands behind a waist-high LOG RAILING (the rail crosses the bottom of the frame) and is SHOUTING a correction at someone standing "
   "just out of frame on the VIEWER'S LEFT: his head is turned a little toward the viewer's left, eyes glaring that way, eyebrows down, face "
   "pale and outraged, MOUTH WIDE OPEN mid-shout (upper teeth and tongue visible). His LEFT arm (on the VIEWER'S RIGHT) is raised to head "
   "height with the hand held FLAT, palm DOWN, fingers together, slicing a dead-level horizontal line through the air, like a teacher "
   "drawing a flat line. His RIGHT arm (viewer's left) hangs down at his side and is not raised. His head is in the upper-middle of the "
   "frame with clear space above his hair. Background, soft focus: three or four other tourists behind him along the path, turning their "
   "heads to stare at him (plain small faces, nobody who looks like a main character), tall green bamboo, morning mist. Exactly two arms on "
   "Logan." + GROUND + " " + NOTEXT, [LS, GS])
K['pov_siyu'] = j('pov_siyu.png', STYLE + "\n" + SIYU + "\nThe FIRST attached image " + SYREF + " The SECOND attached image is the panda yard seen from "
   "the visitor path: use its materials (log railing, grey stone paving, bamboo).\n"
   "Image: a FIRST-PERSON view (we are a man standing at the railing; none of his body is in the picture), looking along the log railing at "
   "eye level. SIYU stands at the railing one full step away, in the LEFT-CENTRE of the frame, seen from the hips up, turned to face the "
   "camera. She has just looked up from her phone: the smartphone is LOWERED in her RIGHT hand (on the VIEWER'S LEFT) at hip height, screen "
   "dark; her left hand rests on the top of the log rail. Her face: completely deadpan, eyebrows level, eyes half-lidded, looking straight "
   "into the camera, mouth CLOSED in a small flat line. She is leaning very slightly AWAY from the camera. She wears NO glasses. The log "
   "railing runs along the LEFT edge of the picture behind her. Behind her, further along the path and small: three tourists (a grey-haired "
   "man, a woman with a sun visor, a teenager) who have turned their heads to stare toward the camera. The RIGHT third of the picture is calm "
   "soft-focus green bamboo with nothing in it. Top of her head a little below the top edge. Exactly two arms on her." + GROUND + " " + NOTEXT, [SY, PA])
K['pov_path'] = j('pov_path.png', STYLE + "\n" + PATH + "\n"
   "Image: a FIRST-PERSON view at standing eye height looking straight down the EMPTY path: the stone paving runs dead straight away from the "
   "camera for about forty metres, then bends out of sight to the RIGHT round a corner of bamboo. A waist-high rough LOG RAILING runs along "
   "the LEFT side of the path for the first few metres and ends. Nobody on the path. No signs, no signposts, no buildings. The paving in the "
   "lower half of the picture is plain and evenly lit. " + NOTEXT)
# ---- rows 5-11: the path
K['run_side'] = j('run_side.png', STYLE + "\n" + LG + G_RIGHT + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\n" + PATH + "\n"
   "Image: a WIDE shot, exactly SIDE-ON, camera at hip height. LOGAN SPRINTS from left to right along the path, full figure, placed in the "
   "RIGHT-CENTRE of the frame with empty path behind him on the left. He faces the RIGHT of the picture (nose to the right), so we see the "
   "RIGHT side of his body. An urgent, UNDIGNIFIED run, not athletic: his body bent well FORWARD from the hips, his KNEES kept CLOSE TOGETHER, "
   "taking tiny fast steps, one white sneaker just off the ground; his LEFT hand clamped on his stomach, his RIGHT arm pumping, elbow bent; "
   "the open corduroy jacket and its fleece collar FLYING out behind him; hair blown back; face pale, eyes wide, cheeks puffed, mouth shut "
   "tight. The bamboo behind him is streaked sideways with motion blur. He has exactly two arms and two legs." + MARG + GROUND + " " + NOTEXT, [LS, GS])
K['feet'] = j('feet.png', STYLE + "\n"
   "Image: a LOW CLOSE-UP, exactly side-on, of a running man's LEGS from the knees down on flat grey STONE PAVING: straight mid-BLUE JEANS "
   "and plain WHITE low-top SNEAKERS (no stripes, no logos). He runs from left to right in tiny frantic steps with his KNEES PRESSED "
   "TOGETHER: the two knees touch at the top of the frame, the shins splay apart below, one sneaker flat on the stone, the other just lifted "
   "with a small puff of dust behind it. Exactly two legs, two feet. Background: green bamboo stalks streaked sideways by motion blur. " + NOTEXT)
K['pov_group'] = j('pov_group.png', STYLE + "\n" + PATH + "\n" + CAPS + "\nThe attached image " + PROPS + "Use objects (3) and (4).\n"
   "Image: a FIRST-PERSON view at eye height looking down the path, which is BLOCKED WALL TO WALL, a few metres ahead, by the BACKS of a "
   "slow-walking tour group: a solid wall of people from behind, shoulder to shoulder across the whole width of the path and several rows "
   "deep, all walking AWAY from the camera. We see only backs of heads, yellow caps, shoulders, coats, small backpacks. NOT ONE FACE is "
   "visible: nobody looks back. About nine backs in the nearest row, more yellow caps bobbing beyond them. At the head of the group, "
   "rising above all the caps in the upper middle of the picture, the guide's small bright-YELLOW TRIANGULAR FLAG on its thin silver pole, "
   "held up by a hand whose owner is hidden by the crowd. There is NO gap to walk through. " + NOTEXT, [PR])
K['squeeze'] = j('squeeze.png', STYLE + "\n" + LG + "\n" + CAPS + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " The THIRD attached image " + PROPS + "Use object (4), the yellow cap.\n" + PATH + "\n"
   "Image: a tight MEDIUM shot from in front and slightly above, in the middle of the tour group. LOGAN is forcing his way SIDEWAYS between "
   "the tourists toward the camera, LEFT SHOULDER FIRST: his body is turned sideways with his LEFT shoulder leading toward the camera and "
   "his chest toward the left of the picture, his head turned to look ahead past the camera. He is in the CENTRE, seen from the hips up. "
   "His face: pale, sweating, eyebrows up in frantic apology, MOUTH OPEN calling out. He wears the thin dark-grey rectangular glasses. Both "
   "his arms are squeezed in against his body, hands empty; he holds nothing and wears NO cap. Packed tightly around him: FIVE tourists in "
   "yellow caps, two on the left of the picture, three on the right, all seen from BEHIND or from the side with their faces turned away or "
   "hidden under the cap brims, shoved aside by his shoulders, off balance; two of the yellow caps are knocked CROOKED and one cap is "
   "tipping off a head. Shoulders and coats fill the edges of the frame. Logan has exactly two arms." + GROUND + " " + NOTEXT, [LS, GS, PR])
K['out_flag'] = j('out_flag.png', STYLE + "\n" + LG + G_FRONT + "\n" + CAPS + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " The THIRD attached image " + PROPS + "Use objects (3) and (4).\n" + PATH + "\n"
   "Image: a medium-wide shot from in front, camera at chest height. LOGAN has just burst out of the front of the tour group and is RUNNING "
   "toward the camera, in the RIGHT-CENTRE of the frame, seen from the knees up, bent forward, knees together, face pale and wild-eyed, "
   "mouth shut tight, jacket flying." + FLAG_L + " His LEFT fist is on the VIEWER'S RIGHT, held out from his body at chest height, the pole "
   "upright, the yellow pennant streaming back above his shoulder. He has not noticed he is holding it. His RIGHT arm (viewer's left) is "
   "bent, pumping, hand empty. BEHIND him on the LEFT of the picture, smaller, three metres back: the tour GUIDE, a small Chinese woman of "
   "about 30 in a yellow cap and a plain RED windbreaker, standing still with one arm still raised and her hand CLOSED ON NOTHING, exactly "
   "where the flagpole was a second ago, staring at her own empty fist with her mouth a small round o. Behind her, the front edge of the "
   "group: a few yellow caps and shoulders, blurred. There is exactly ONE flag in the picture and it is in Logan's LEFT fist. Logan has "
   "exactly two arms." + GROUND + " " + NOTEXT, [LS, GS, PR])
K['caps_chase'] = j('caps_chase.png', STYLE + "\n" + LG + G_FRONT + "\n" + CAPS + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " The THIRD attached image " + PROPS + "Use objects (3) and (4).\n" + PATH + "\n"
   "Image: a shot from IN FRONT and a little ABOVE, the camera retreating down the path ahead of him. LOGAN is LARGE in the foreground, "
   "LEFT-CENTRE, seen from the waist up, sprinting at the camera, bent forward, face pale, sweating, eyes wide, teeth gritted (mouth closed)." +
   FLAG_L + " His LEFT fist is on the VIEWER'S RIGHT, raised to shoulder height with the pole upright and the yellow pennant flapping above "
   "his head. His RIGHT arm (viewer's left) pumps, hand empty. BEHIND him, filling the whole width of the path: the tour group RUNNING "
   "after the flag in a tight block, about six metres back. The front row is FOUR people drawn simply as small running figures in yellow "
   "caps (an older man, two middle-aged women, a young man), earnest, arms pumping, eyes fixed on the flag; behind them the rest of the "
   "group is just a dense field of bobbing bright-YELLOW CAPS, no faces, receding down the path. There is exactly ONE flag in the picture. "
   "Logan has exactly two arms." + GROUND + " " + NOTEXT, [LS, GS, PR])
K['keeper_stop'] = j('keeper_stop.png', STYLE + "\n" + KEEPER + "\nThe attached image is the keeper's character sheet: keep her identical (olive sun hat, "
   "black bob, forest-green short-sleeved work shirt, khaki cargo trousers tucked into tall black rubber boots, grey work gloves, the white "
   "megaphone with a dark grip).\n" + PATH + "\n"
   "Image: a FIRST-PERSON view from a man running down the path at speed (none of his body is in the picture). THE KEEPER stands planted in "
   "the MIDDLE of the path four metres ahead, FACING the camera, full figure from her hat to her boots, blocking the way, in the CENTRE of "
   "the frame. With her RIGHT hand (on the VIEWER'S LEFT) she holds the white MEGAPHONE up at her mouth, its bell pointing at the camera and "
   "covering her mouth and chin. Her LEFT arm (on the VIEWER'S RIGHT) is thrust straight out toward the camera with the grey-gloved PALM "
   "flat and open, fingers up, like a traffic policeman's STOP. Flat furious eyes over the megaphone. There is exactly ONE megaphone and it "
   "is in her hand at her mouth; nothing hangs at her hip. Beside her, on the right of the picture, a green metal WHEELBARROW piled high "
   "with cut bamboo stalks stands on the paving. She has exactly two arms and two legs." + MARG + GROUND + " " + NOTEXT, [KP])
K['past_keeper'] = j('past_keeper.png', STYLE + "\n" + LG + G_LEFT + "\n" + KEEPER + "\n" + CAPS + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " The THIRD attached image is the keeper's character sheet: keep her identical. The FOURTH attached image " + PROPS + "Use objects (3) and (4).\n" + PATH + "\n"
   "Image: a medium-wide shot, the camera ahead of him on the path. LOGAN is in the FOREGROUND on the LEFT half, seen from the thighs up, "
   "running TOWARD the camera at full speed and already PAST the keeper. His head and shoulders are twisted round to look BACK over his "
   "LEFT shoulder at her, so his face is in profile with his nose pointing to the RIGHT of the picture; eyebrows up, MOUTH OPEN shouting "
   "one cheerful word back at her; he does not slow down." + FLAG_L + " The flag is held out to the viewer's right, pole upright, pennant "
   "streaming. BEHIND him in the middle distance, on the RIGHT half: THE KEEPER, full figure, small, standing in the middle of the path "
   "beside a green wheelbarrow of cut bamboo, turned to glare after him, the white megaphone lowered in her right hand, her other gloved "
   "hand still half raised. Around her, a stream of tourists in bright-YELLOW CAPS is running past on BOTH sides of her, parting round "
   "her like water round a rock: small figures, mostly caps and shoulders, no detailed faces. Exactly ONE flag, in Logan's LEFT fist. "
   "Logan has exactly two arms; the keeper has exactly two arms; one megaphone." + GROUND + " " + NOTEXT, [LS, GS, KP, PR])
K['pov_bamboo'] = j('pov_bamboo.png', STYLE + "\n" + PATH + "\n"
   "Image: a FIRST-PERSON view at running eye height. The stone path CURVES AWAY to the RIGHT and leaves the picture at the right edge. "
   "STRAIGHT AHEAD, filling the centre and left of the picture, where the path turns: a solid WALL OF BAMBOO, hundreds of tall green stalks "
   "packed close with a thick skirt of leaves at the bottom, bright morning light glowing through it from behind (there is open space on "
   "the other side). No gap, no gate, no path through it. Nobody in the picture. No signs. " + NOTEXT)
# ---- rows 12-15: the clearing
K['luye_jab'] = j('luye_jab.png', STYLE + "\n" + LUYE + "\nThe FIRST attached image " + LYREF + " The SECOND attached image is the clearing, EMPTY: keep its "
   "layout exactly (solid bamboo wall on the LEFT, the pale boulder in the centre background, the path to the small white toilet building at "
   "the back RIGHT, the wooden bench in the right foreground). The THIRD attached image " + PROPS + "Use object (1), the ring light standing and LIT.\n"
   "Image: the SAME wide view of the clearing, now set up as a small video shoot. In the CENTRE, in front of the boulder, full figure: LU YE, "
   "bouncing on his toes in a light kickboxing stance, turned toward the RIGHT-FOREGROUND, throwing a fast straight JAB with his LEFT fist "
   "toward a camera there, his right fist by his chin, a huge cocky grin, MOUTH OPEN talking to his audience. At the LEFT edge of the "
   "picture, just in front of the bamboo wall: the white RING LIGHT on its tall thin black stand, switched ON and glowing, facing him. In "
   "the RIGHT FOREGROUND beside the bench: a small plain black video CAMERA on a black tripod, seen from behind, pointing at him (no logos, "
   "no writing). At the far RIGHT, behind the tripod: his ASSISTANT, a thin young man of about 22 in a black bucket hat, oversized black "
   "t-shirt, black cargo trousers and black trainers, no glasses, holding a large round SILVER REFLECTOR disc up with both hands, small and "
   "unimportant. Lu Ye has exactly two arms and two legs, both feet on the paving." + MARG + GROUND + " " + NOTEXT, [LY, CL, PR])
K['burst'] = j('burst.png', STYLE + "\n" + LG + G_RIGHT + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " The THIRD attached image " + PROPS + "Use object (1), the ring light standing and LIT, and object (3), the flag.\n"
   "Place: the edge of a paved clearing: grey stone paving underfoot, a solid WALL OF BAMBOO filling the left half of the background.\n"
   "Image: a dynamic medium-wide shot, SIDE-ON. LOGAN EXPLODES out of the bamboo wall at full sprint, heading to the RIGHT, full figure, in "
   "the LEFT-CENTRE of the frame, both feet off the ground mid-stride, torn LEAVES and snapped twigs flying all round him, broken stalks "
   "bending aside behind him. He faces the RIGHT of the picture (nose to the right), so we see the RIGHT side of his body. His LEFT arm is "
   "stretched out IN FRONT of him and in its fist is the tour FLAG, pole first like a lance, the small yellow triangular pennant streaming "
   "back; his RIGHT arm is thrown back behind him, hand empty. Leaves in his hair. His eyes are WIDE: he has just seen what is in front of "
   "him. DIRECTLY in front of his chest, one arm's length to the RIGHT, in the right-centre of the frame: the white RING LIGHT on its tall "
   "thin black stand, switched ON and glowing bright white, upright, intact, NOT yet touched: a clear gap of air between the tip of the "
   "flagpole and the ring. Nothing else in the picture: no other people. Logan has exactly two arms and two legs; exactly one flag." + MARG + " " + NOTEXT, [LS, GS, PR])
K['light_broken'] = j('light_broken.png', STYLE + "\nThe attached image " + PROPS + "Use object (2), the BROKEN ring light: copy it exactly (the same dull grey "
   "ring cracked right through in two places with dark gaps, the same phone clip, the same bent black stand).\n"
   "Image: a close shot looking DOWN at an angle at grey round STONE PAVING in dappled morning sunlight. The BROKEN RING LIGHT lies on its "
   "side on the paving in the CENTRE of the picture, exactly as on the prop sheet: switched off, dull grey, cracked through, its thin black "
   "stand bent double under it. A few fresh green bamboo LEAVES lie on the stones round it and two are still falling. One small white shard "
   "of plastic beside the ring. No people, no hands, no feet in the picture. " + NOTEXT, [PR])
K['pov_spin'] = j('pov_spin.png', STYLE + "\n" + LUYE + "\nThe FIRST attached image " + LYREF + " The SECOND attached image is the clearing: use it as the "
   "background (the pale boulder and bamboo behind him).\n"
   "Image: a FIRST-PERSON view at eye height (we are a man standing at the left side of the clearing; none of his body is in the picture). "
   "LU YE, three metres away, has just SPUN round on reflex to FACE the camera: full figure from hair to trainers, in the LEFT-CENTRE of the "
   "frame, body square to the camera. He is at the very START of a kick: all his weight is on his RIGHT leg (on the VIEWER'S LEFT), which is "
   "planted, knee slightly bent; his LEFT foot (on the VIEWER'S RIGHT) has only just left the ground, the left knee beginning to lift, the "
   "foot still BELOW his own knee height. His hips are starting to turn. Both hands are up in a guard near his chin. His face: no grin now, "
   "eyes sharp and locked on the camera, mouth closed. The RIGHT HALF of the picture, beside him, is empty: bamboo and paving only. He has "
   "exactly two arms and two legs. No other people." + MARG + GROUND + " " + NOTEXT, [LY, CL])
KICK = ("Image: a FROZEN MOMENT, drawn SIDE-ON like a diagram, wide enough to show both men from head to feet, camera at chest height. "
   "TWO men face each other. "
   "ON THE LEFT HALF OF THE PICTURE: LOGAN. He stands bolt upright and RIGID, like a soldier at attention, FACING THE RIGHT of the picture "
   "(his nose points right), so we see the RIGHT side of his head and body. Both his feet are flat on the paving, together. His LEFT arm "
   "hangs straight down at his side and its fist grips the tour FLAG (a thin silver pole with a small yellow triangular pennant, held "
   "upright beside his leg). His RIGHT arm is bent at the elbow with the hand STOPPED in mid-air at chest height, halfway up toward his "
   "glasses, fingers loose, frozen. His hair is blown sideways toward the LEFT of the picture by the wind of the kick. His face: pale, a bead "
   "of sweat, eyes wide and staring straight ahead, mouth shut tight. He has NOT flinched or leaned away. "
   "ON THE RIGHT HALF OF THE PICTURE: LU YE, clearly SMALLER than Logan, about half a head shorter. He FACES THE LEFT of the picture, toward "
   "Logan. He is holding a HIGH ROUNDHOUSE KICK frozen in the air: he STANDS ON HIS RIGHT LEG ONLY (the leg farther from the camera), the "
   "right foot flat on the paving and turned out, the knee slightly bent; his LEFT LEG (the leg NEARER the camera) is extended almost "
   "straight out toward Logan at HEAD HEIGHT, knee slightly bent, toes pointed, hips turned over, body leaning back a little for balance. "
   "His LEFT arm is swung back behind him for balance; his RIGHT fist is up by his chin. His face: sharp, focused, a little surprised. "
   "THE KEY DETAIL: the top (instep) of Lu Ye's white LEFT trainer has STOPPED in the air right beside the side of Logan's head at the level "
   "of his glasses, just in front of the small GOLD module on the temple arm: a thin clear GAP of air between the shoe and the glasses. THE "
   "SHOE TOUCHES NOTHING: not the glasses, not his head, not his hair. Logan's eye, nose and mouth are all still visible; the gold module "
   "is visible between the shoe and his ear. "
   "COUNT: two people; Logan two arms and two legs; Lu Ye two arms and two legs; FOUR arms, FOUR legs in total; exactly THREE feet on the "
   "ground (both of Logan's, and Lu Ye's right) and ONE foot in the air (Lu Ye's left). Each limb is attached to the correct body: the "
   "raised leg wears a MINT-GREEN trouser leg and a chunky white trainer and belongs to Lu Ye. Exactly one flag, in Logan's left fist. "
   "Background, simple and calm: round grey stone paving, a wall of green bamboo, soft morning light; a few bamboo leaves hanging in the "
   "air between them. No other people.")
KICKHEAD = (STYLE + "\n" + LG + G_RIGHT + "\n" + LUYE + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " Its TOP-RIGHT panel shows exactly how the glasses and the gold module look from HIS right side. The THIRD attached image " + LYREF + "\n")
K['kick_a'] = j('kick_a.png', KICKHEAD + KICK + MARG + GROUND + " " + NOTEXT, [LS, GS, LY])
K['kick_b'] = j('kick_b.png', KICKHEAD + KICK + " Composition: the two men stand about one leg-length apart; Logan's head is at the left third "
   "of the frame, Lu Ye's standing foot at the right third; the raised leg runs horizontally across the middle of the picture at the "
   "height of Logan's glasses." + MARG + GROUND + " " + NOTEXT, [LS, GS, LY])
K['kick_c'] = j('kick_c.png', KICKHEAD + KICK + " Composition: the camera is a little LOWER (waist height) and a few degrees round toward "
   "Logan's front, so the side of his head, his glasses, the gold module and the stopped shoe beside them are all clearly separated; "
   "Lu Ye's supporting RIGHT foot has pivoted so its heel points toward Logan, as in a real roundhouse kick." + MARG + GROUND + " " + NOTEXT, [LS, GS, LY])
# ---- rows 16-20
K['luye_close'] = j('luye_close.png', STYLE + "\n" + LUYE + "\nThe attached image " + LYREF + "\n"
   "Image: a CLOSE-UP of LU YE, head and shoulders, in three-quarter view FACING THE LEFT of the picture (his nose points left), camera at "
   "his eye level. He is still holding a high kick: in the LOWER LEFT foreground, out of focus, his own raised LEFT thigh and knee in the "
   "mint-green trouser leg cross the bottom-left corner of the frame, pointing toward the left edge. His right fist is up by his chin at the "
   "bottom right. His face is in the RIGHT-CENTRE of the frame: the cocky grin is GONE; eyebrows slightly raised, eyes fixed on something "
   "just past the left edge, puzzled and a little impressed, mouth CLOSED in a small straight line. The slit in his LEFT eyebrow and the "
   "silver hoop in his LEFT ear are on the side toward the camera. The LEFT third of the picture is soft-focus green bamboo with nothing in "
   "it. Clear space above his hair. Exactly one person." + " " + NOTEXT, [LY])
K['logan_rigid'] = j('logan_rigid.png', STYLE + "\n" + LG + G_RIGHT + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF +
   " Its TOP-RIGHT panel shows exactly how the glasses and the gold module look from HIS right side. The THIRD attached image is another "
   "character's sheet: use ONLY his chunky plain WHITE TRAINER and the cuff of his MINT-GREEN track trousers.\n"
   "Image: a CLOSE-UP of LOGAN's head and shoulders in three-quarter view from HIS right side: he FACES THE RIGHT of the picture (nose to "
   "the right), head in the LEFT-CENTRE of the frame, standing absolutely RIGID. His face: pale, a bead of sweat running down his temple, "
   "eyes wide and fixed straight ahead (he does not dare look sideways), eyebrows pinched, speaking THROUGH CLENCHED TEETH: lips drawn "
   "slightly apart, both rows of teeth shut together, jaw locked. His hair is blown sideways toward the left. In the picture with him: "
   "someone else's FOOT, held perfectly still in the air right beside the side of his head, a kick that stopped: a chunky plain WHITE "
   "TRAINER and the elastic cuff of a MINT-GREEN trouser leg come in from the RIGHT edge of the frame at the height of his glasses, the top "
   "of the shoe stopping a finger's width from the small GOLD module on his temple arm. A thin clear gap of air: the shoe does NOT touch "
   "the glasses, his head or his hair. His eye, nose and mouth are all visible, not covered by the shoe. Only the shoe and ankle of the "
   "other person are in the picture. Background: soft-focus green bamboo. Clear space above his hair." + " " + NOTEXT, [LS, GS, LY])
K['luye_face'] = j('luye_face.png', STYLE + "\n" + LUYE + "\nThe attached image " + LYREF + "\n"
   "Image: an EXTREME CLOSE-UP of LU YE's face only, from his eyebrows to his chin plus a little spiky silver hair, three-quarter view "
   "FACING THE LEFT of the picture. His expression changes as he understands what he has just been told: eyes going WIDE, eyebrows shooting "
   "up, nostrils pinched, the corners of his closed mouth pulled DOWN and back in disgust, head pulling slightly away. Mouth CLOSED. The "
   "slit in his LEFT eyebrow and the silver hoop in his LEFT ear are on the side toward the camera. Background: plain soft-focus green. "
   "No hands, no body, no other people. " + NOTEXT, [LY])
K['luye_point'] = j('luye_point.png', STYLE + "\n" + LUYE + "\nThe FIRST attached image " + LYREF + " The SECOND attached image is the clearing, EMPTY: keep "
   "its layout (the pale boulder in the centre background, the path running back to the small white toilet building at the back RIGHT, the "
   "bench in the right foreground).\n"
   "Image: a medium-wide shot in the clearing. LU YE stands in the LEFT-CENTRE of the frame, full figure, BOTH FEET flat on the paving, "
   "feet apart, leaning back AWAY from the left edge of the picture as if from a bad smell. He looks toward the left edge (toward a man "
   "out of frame) with his chin tucked and his mouth open saying two short words. His RIGHT arm is flung out to full length, pointing with "
   "the whole arm and index finger toward the BACK RIGHT of the picture, straight down the paved path at the small white toilet building. "
   "His LEFT hand is raised in front of his chest, palm out: keep back. In the RIGHT part of the picture, small: his ASSISTANT (a thin "
   "young man in a black bucket hat and black clothes, no glasses) hiding behind a large round SILVER REFLECTOR disc that he holds up "
   "like a shield, only his hat, eyes and fingers showing over its rim. Lu Ye has exactly two arms and two legs; both his feet are on the "
   "ground." + MARG + GROUND + " " + NOTEXT, [LY, CL])
K['run_toilet'] = j('run_toilet.png', STYLE + "\n" + LG + "\nThe FIRST attached image " + LREF + " The SECOND attached image is the clearing: this picture "
   "looks down the paved PATH at its back right toward the small white toilet building with the grey tiled roof. The THIRD attached image " +
   PROPS + "Use object (3), the flag.\n"
   "Image: a WIDE shot looking straight down the paved path from the edge of the clearing, bamboo on both sides, the small white TOILET "
   "BUILDING with its grey tiled roof and two dark doorways at the END of the path, about twenty metres away, in the upper-middle of the "
   "picture. LOGAN is ALREADY ten metres down the path, seen from BEHIND, full figure, medium-small, in the CENTRE: sprinting AWAY from the "
   "camera toward the building, bent forward, knees close together, tiny fast steps, the brown corduroy jacket flapping. His LEFT arm (on "
   "the LEFT of the picture, because we see his back) is raised straight UP above his head, and in that fist is the tour FLAG: the thin "
   "silver pole upright, the small yellow triangular pennant flying at the top. His RIGHT arm is bent at his side, hand empty. We see the "
   "back of his blond head; no face. Small puffs of dust at his heels. No other people. He has exactly two arms and two legs; exactly one "
   "flag. The upper LEFT corner of the picture is plain bamboo with nothing in it." + GROUND + " " + NOTEXT, [LS, CL, PR])
K['toilet_a'] = j('toilet_a.png', STYLE + "\nThe FIRST attached image is the clearing: the small white building at the END of its path (white walls, grey "
   "tiled roof, two doorways) is the building in this picture. The SECOND attached image " + PROPS + "Use object (3), the flag.\n"
   "Image: the small public TOILET BUILDING seen from the path, closer now, camera at eye height, about eight metres away, three-quarter "
   "view: plain white walls, a grey tiled roof, TWO doorways side by side in the front wall, each with a plain dark-brown wooden DOOR, both "
   "doors CLOSED. Beside EACH door, on the white wall at head height, a small BLANK pale-grey rectangular plate (nothing on it). The "
   "building stands in the LEFT-CENTRE of the picture; the grey stone-paved path runs from the bottom RIGHT of the picture to the doors. "
   "Directly beside the RIGHT-hand door, at the foot of the wall, a small FLOWER BED edged with stones, full of low white and pink "
   "flowers, and PLANTED upright in the middle of the flower bed like an explorer's flag: the tour FLAG, its thin silver pole stuck in "
   "the soil, the small bright-yellow triangular pennant at the top. Tall green bamboo behind and around the building, morning sunlight. "
   "The paved area on the RIGHT half of the picture is EMPTY. NO people anywhere. " + NOTEXT, [CL, PR])
K['toilet_q'] = j('toilet_q.png', STYLE + "\n" + SIYU + "\n" + CAPS + "\nThe FIRST attached image is the picture to EDIT: keep the toilet building, both "
   "closed doors, the blank plates, the flower bed, the planted yellow flag, the bamboo and the paving EXACTLY as they are. The SECOND "
   "attached image " + SYREF + " The THIRD attached image " + PROPS + "Use object (4), the yellow cap.\n"
   "ADD people, and change nothing else: (1) A neat single-file QUEUE of tourists, seen SIDE-ON, standing patiently on the paving. The queue "
   "starts just to the right of the planted flag (the FLAG is at the front of the queue; nobody stands in front of the doors) and runs away "
   "to the RIGHT edge of the picture and out of frame: EIGHT people visible, all facing LEFT toward the flag, all in the same plain "
   "bright-YELLOW caps, mixed ages, plain jackets, small and simple, hands folded or holding bag straps; first in the queue is a small "
   "woman in a yellow cap and a plain RED windbreaker (the guide), her hands empty. They wait as if this were completely normal. The right "
   "hand DOOR and the plate beside it stay fully visible, not covered by anyone. (2) SIYU, in the LEFT FOREGROUND, larger, seen from the "
   "hips up from behind in back three-quarter view, has just walked into the picture: she holds her smartphone up in her RIGHT hand, "
   "FILMING the queue, her face in profile, deadpan, mouth closed. She has exactly two arms. " + GROUND + " " + NOTEXT, [G + 'toilet_a.png', SY, PR])
K['kick_d'] = j('kick_d.png', STYLE + "\nThe FIRST attached image is the picture to EDIT: keep both men, their positions, the raised leg, the white "
   "shoe stopped beside the head, the paving, the bamboo, the light, the framing and the drawing style EXACTLY as they are. The SECOND attached image "
   + PROPS + "Use object (3), the flag. The THIRD attached image" + GLREF + "\n"
   "Change ONLY the blond man on the left (Logan), and only these things: (1) HIS ARMS. The arm NEAREST the camera is his RIGHT arm: it is "
   "EMPTY-HANDED and has STOPPED HALFWAY UP toward his glasses: elbow bent, open hand frozen at chest height in front of his jacket, fingers "
   "spread, not touching his face or glasses. The arm on the FAR side of his body is his LEFT arm: his LEFT fist, down at hip height on the far "
   "side of his body, grips the black handle of the tour guide's FLAG; the thin silver pole rises straight up BEHIND his far shoulder and the "
   "small bright-YELLOW triangular pennant flies at the top of the pole, above and behind his head, blown toward the LEFT. One flag only, right "
   "way up, pennant at the TOP of the pole. (2) HIS HAIR is blown sideways toward the LEFT by the wind of the kick. (3) His glasses are THIN "
   "dark-grey rectangular frames, not thick black, with the small ribbed GOLD module on the temple arm beside his ear, just next to the stopped "
   "shoe. Nothing touches: a clear gap of air between the shoe and his head. Exactly two arms and two legs on each man; three feet on the "
   "ground in total. " + NOTEXT, [G + 'kick_b.png', PR, GS])
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including "
       "the full lower-lip outline, sits well inside the editable area with clear skin below it. There is exactly ONE mouth; nothing of the old closed "
       "mouth line remains.")
MOUTH = {
 'shout_closed': "!Change only the mouth: the wide-open shouting mouth becomes a CLOSED mouth, lips pressed firmly together in one tense, slightly "
                 "downturned line, jaw closed, the area where the open mouth was filled with his normal skin and chin. No teeth, no tongue, no dark "
                 "opening remains. Same head position, same size.",
 'sqz_closed': "!Change only the mouth: the open shouting mouth becomes a CLOSED mouth, lips pressed together in one tense line, jaw closed; the "
               "area where the open mouth was is filled with his normal skin and chin. No teeth, no tongue, no dark opening remains. Same head position, same size.",
 'point_closed': "!Change only the mouth: the open mouth becomes a CLOSED mouth: one short firm dark line, slightly downturned; the area where the open "
                 "mouth was is filled with his normal skin. No teeth, no dark opening remains. Same head position, same size.",
 'siyu_open': "her closed mouth becomes a small OPEN mouth, speaking calmly: lips parted, a small dark opening with a hint of the upper teeth",
 'lclose_open': "his closed mouth becomes a small OPEN mouth, speaking quietly: lips parted a little, a narrow dark opening, no grin",
}
def patch_job(k, q='medium'):
    body = MOUTH[k]
    txt = STYLE + "\n" + EDIT + (body[1:] if body.startswith("!") else "Change only the mouth: " + body + "." + SYM + " Same head position, same size.") + " No text."
    open(P + k + '.txt', 'w').write(txt)
    return {'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
            'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'}
if __name__ == '__main__':
    name = sys.argv[1]; q = sys.argv[3] if len(sys.argv) > 3 else None; jobs = []
    for k in sys.argv[2].split(','):
        k, _, new = k.partition('@'); d = patch_job(k) if k in MOUTH else dict(K[k])
        if new: d['out'] = G + new + '.png'
        if q: d['quality'] = q
        jobs.append(d)
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), ensure_ascii=False, indent=1); print(len(jobs), 'jobs')
