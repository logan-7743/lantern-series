# Ep06 scene 1 (猴子, the gate) key drawings.  usage: mkjobs1.py key,key,...  (key@newname = a retry to a new file)  -> scripts/jobs_<first>.json
# Character wording from ep06/ref/scripts/mkjobs.py and ep01/scripts/mkjobs.py.  Only drawn sheets are attached; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep06/scene1/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep06/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, MACAQUE, LAOLIU, GRANNY = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'MACAQUE', 'LAOLIU', 'GRANNY'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep05.png'; GS = REF + 'lantern_glasses.png'; SP_ = REF + 'siyu_phone.png'; SC_ = REF + 'siyu_cage.png'; SET = REF + 'set_gate.png'
MI = REF + 'minors.png'; PR = REF + 'props.png'; PR5 = REF + 'props_ep05.png'; LY = REF + 'luye.png'; LL = REF + 'laoliu.png'; TR = REF + 'troop.png'; SPY = REF + 'spies_ep05.png'
CLEAN = (" HIS FACE IS COMPLETELY CLEAN: no tape, no marks, no scratches, no redness, no lump, no stubble; eyes open normally, grey-blue.")
LG = LOGAN + EVERYDAY + CLEAN
LREF = ("shows Logan exactly (face, hair, tan-brown corduroy jacket with the cream fleece collar, black t-shirt, brown belt, blue jeans): keep him identical.")
GLREF = (" is the glasses sheet: copy ONLY THE GLASSES from it and IGNORE the tape and pink marks on the face there (his face is clean): THIN DARK-GREY "
         "rectangular frames with slightly rounded corners, NOT thick black frames, clear lenses, and exactly ONE tiny ribbed matte-GOLD barrel clipped on "
         "the outside of the wearer's RIGHT temple arm just behind the hinge. Nothing on the left arm. No lights, no glow.")
GON_F = (" He WEARS these glasses. In a FRONT view the gold barrel shows as a tiny gold nub just outside the frame corner on the VIEWER'S LEFT (HIS right "
         "temple); there is NOTHING gold on the viewer's right.")
SYREF = ("shows Siyu exactly (face, long chestnut hair, camel coat open over the cream cardigan and white t-shirt, light-blue jeans): keep her identical; "
         "IGNORE everything else in that image (background, any jacket or glasses she holds).")
SETREF = ("is THE SET: a misty mountain forecourt of wet grey stone paving; a dark-red wooden GATE ARCH with a grey-tiled roof in the centre; a low rough stone "
          "WALL on the LEFT; a wooden noticeboard on two legs just right of the right-hand gate post; a vendor's stall with a faded blue awning on the far "
          "RIGHT; huge dark cedars and mist. Match its place, materials, light and colours")
GROUND = (" Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every visible hand. The figures are drawn with the "
          "same clean anime line and cel shading as the character sheets.")
PAINTED = (" The animals are PAINTED INTO the scene in its own soft misty light, with fur edges against the real background, their weight on their haunches and "
           "hands, and a contact shadow on the exact thing they sit on.")
LUYE = ("Character \"Lu Ye\": a cocky, fit 25-year-old Chinese fighter and live-streamer, spiky silver-white hair with black shaved sides, a slit in one eyebrow, "
        "a small silver hoop in his LEFT ear, thin silver chain, an open white track jacket with mint-green shoulders over a black tank top, mint-green "
        "track trousers with a white stripe, white sneakers.")
K = {}
K['bus'] = j('bus.png', STYLE + "\n" + LG + GON_F + "\n" + SIYU + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + " The THIRD attached "
   "image " + SYREF + "\nSetting: the edge of a wet grey stone forecourt at the foot of a misty mountain, early morning, huge dark cedars and drifting mist behind.\n"
   "Image: a medium-wide shot of the FRONT DOOR of a plain white tour coach, side-on, filling the right two thirds of the frame; the folding door stands OPEN. "
   "LOGAN is stepping DOWN off the bottom step onto the wet paving, seen full length in FRONT three-quarter view, one white sneaker on the ground and the other "
   "on the step; his LEFT hand (on the VIEWER'S RIGHT) holds the door rail, his RIGHT arm (viewer's left) hangs down; he looks up at the mountain with "
   "cheerful curiosity, mouth closed. BEHIND him, one step up inside the doorway, stands SIYU, seen from the waist up over his shoulder on the VIEWER'S "
   "RIGHT, deadpan, holding a plain black smartphone up in her RIGHT hand, already filming him; the phone covers nobody's face. She wears NO glasses. The coach is plain "
   "white with dark windows: no logo, no number, no writing. The upper LEFT third of the frame is only cedars and mist. Exactly two people; four arms in "
   "total, each on the correct shoulder." + GROUND + " " + NOTEXT, [LS, GS, SC_])
K['siyu'] = j('siyu.png', STYLE + "\n" + SIYU + "\nThe FIRST attached image " + SYREF + " The SECOND attached image " + SETREF + ".\n"
   "Image: a medium shot (head to hips), FRONT three-quarter view, eye level: SIYU alone, standing on the wet forecourt slightly RIGHT of centre. Her RIGHT hand "
   "(on the VIEWER'S LEFT) holds a plain black smartphone upright at the height of her own chin, about a forearm away from her face and clear of it, its BACK and lenses toward "
   "the camera, its screen toward her: she is filming the camera and presenting to her followers. Her LEFT hand is in her coat pocket. Her face: "
   "deadpan and professional, eyes looking just over the top of the phone at the camera, mouth CLOSED in a small flat line. No glasses. Behind her, "
   "soft: the low stone wall and tall cedars in mist; no gate, no signs. The LEFT third of the frame is calm mist and trees. Exactly one person, two arms, one phone." + GROUND + " " + NOTEXT, [SC_, SET])
K['logan_sign'] = j('logan_sign.png', STYLE + "\n" + LG + GON_F + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + " The THIRD attached image " + SETREF + ".\n"
   "Image: a medium shot (head to hips), FRONT view, eye level: LOGAN stands in the LEFT-CENTRE of the frame facing the camera. His LEFT arm (on the VIEWER'S RIGHT) is stretched "
   "out sideways toward the RIGHT edge of the picture, POINTING with the index finger at a wooden NOTICEBOARD that stands at the right edge, seen at a steep angle "
   "from its side so its face cannot be read (blank). His RIGHT arm (viewer's left) hangs straight down. His eyes look at the camera: firm, virtuous, a man who has read the "
   "rules, eyebrows up, mouth CLOSED. Behind him, soft focus: the dark-red gate post and misty forest. No other people, no animals. Exactly two arms, five fingers." + GROUND + " " + NOTEXT, [LS, GS, SET])
K['board'] = j('board.png', STYLE + "\nThe attached image " + SETREF + ".\nImage: a straight FRONT view, close, of the wooden NOTICEBOARD beside the gate, seen by a person standing "
   "two metres in front of it. The board's cream panel is completely BLANK, a clean flat RECTANGLE filling the centre of the frame (about half the width and two thirds "
   "of the height of the picture), its edges horizontal and vertical, in a dark weathered wooden frame with a tiny shingled ledge on top, on two "
   "wooden legs. Behind it, soft focus: the thick dark-red gate post at the LEFT edge, ferns, misty forest, the corner of a faded blue awning at the RIGHT edge. No people, no animals. " + NOTEXT, [SET])
K['popo_call'] = j('popo_call.png', STYLE + "\n" + GRANNY + "\nThe FIRST attached image shows the granny on the far left and in close-up: keep her identical (IGNORE the man). The SECOND attached "
   "image " + SETREF + ".\nImage: a medium-wide shot, eye level with a seated person: THE STICK GRANNY sits on a tiny low wooden stool on the wet paving in the RIGHT-CENTRE of the frame, in front of her "
   "stall (a plank table with a flat basket of yellow CORN COBS on it, faded blue cloth awning above). FRONT view, whole body in frame. Her RIGHT hand (on the VIEWER'S LEFT) "
   "holds ONE green bamboo stick, a metre long, straight UP above her like a sword, the hand gripping its lower end. Her LEFT hand rests on her knee. A tied BUNDLE of the "
   "same green sticks leans on the table beside her. Both feet on the ground in black cloth slip-on shoes. Her face: a fierce delighted saleswoman, looking straight at the camera, "
   "mouth CLOSED in a wide grin line. The LEFT 40 percent of the frame is calm: paving, mist and forest. No other people, no animals. Exactly two arms, two legs, one raised stick." + GROUND + " " + NOTEXT, [MI, SET])
K['logan_crouch'] = j('logan_crouch.png', STYLE + "\n" + LG + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + " The THIRD attached image " + SETREF + ".\n"
   "Image: a medium shot, eye level with a crouching man: LOGAN is CROUCHED on his heels at the vendor's stall, in the LEFT-CENTRE of the frame, his body and face in three-quarter view turned toward "
   "the RIGHT of the picture. His LEFT hand holds ONE green bamboo stick, a metre long, upright in front of him; his RIGHT forearm (nearer the camera) rests across his knee, the hand empty. "
   "He WEARS the glasses; we see his RIGHT temple arm with the one tiny gold barrel. His face: very polite, earnest, a little worried, looking at someone just outside the "
   "RIGHT edge of the frame, mouth CLOSED. At the right edge: the end of the plank table and the tied bundle of bamboo sticks, the blue awning above. Behind him the wet forecourt and misty trees. "
   "No other people. Exactly two arms, two legs." + GROUND + " " + NOTEXT, [LS, GS, SET])
K['popo_shoe'] = j('popo_shoe.png', STYLE + "\n" + GRANNY + "\n" + LG + "\nThe FIRST attached image shows the granny (far left, and the close-up): keep her identical (IGNORE the man). The SECOND attached image " + LREF +
   " The THIRD attached image" + GLREF + "\nSetting: a small wooden stall with a faded blue cloth awning on a wet stone forecourt, misty forest behind; a plank table with a basket of yellow corn, a tied bundle of green bamboo sticks leaning on it.\n"
   "Image: a medium-wide TWO-SHOT, eye level with seated people. On the RIGHT, THE STICK GRANNY on her tiny low stool, three-quarter view turned toward the LEFT, whole body in frame: her LEFT hand holds "
   "one of her own black CLOTH SLIP-ON SHOES raised high above her head by the heel, ready to swat; her RIGHT hand is on her knee, empty. She has taken it off: ONE foot is in "
   "a plain WHITE SOCK flat on the paving, the other foot still wears its black shoe. Her face: instructive and fierce, eyebrows up, mouth CLOSED. On the LEFT, LOGAN crouches on his "
   "heels facing her, three-quarter view turned toward the RIGHT, leaning back from the shoe, eyes wide behind his glasses: his LEFT hand covers his own nose protectively, his RIGHT arm hangs down with the hand by his "
   "knee, empty. The one tiny gold barrel is on his RIGHT temple arm, the side nearest us. There is clear space between them; nobody touches anybody. Exactly two people, four arms, four legs, one raised shoe. Neither holds a stick." + GROUND + " " + NOTEXT, [MI, LS, GS])
K['corn'] = j('corn.png', STYLE + "\nThe FIRST attached image is a prop sheet: use ONLY the CORN COB (top right). The SECOND attached image shows a young woman: use only her sleeve, a camel wool coat cuff with a cream "
   "knitted cuff under it, and her slim pale hand. The THIRD attached image shows a man: use only his sleeve, a tan-brown CORDUROY cuff with a dark button, and his larger hand.\n"
   "Image: a CLOSE-UP INSERT of a hand-over, hands and forearms only, no faces. From the RIGHT edge the woman's hand holds the corn cob by its stalk end; from the LEFT edge the man's LEFT hand closes round the "
   "kernels at the other end, thumb on top. BOTH hands are on the ONE cob at the same moment, in the centre of the frame, the cob lying level. Exactly two hands, two forearms, one cob. Background, soft "
   "focus: wet grey paving and the edge of a wooden table with a bundle of green bamboo sticks." + GROUND + " " + NOTEXT, [PR, SC_, LS])
K['hostage'] = j('hostage.png', STYLE + "\n" + LG + GON_F + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + " The THIRD attached image is a prop sheet: use ONLY the CORN COB (top right).\n"
   "Setting: a wet stone forecourt; behind him, soft: a dark-red wooden gate post, misty cedars.\nImage: a medium shot (head to hips), dead-centre FRONT view: LOGAN stands stiffly in the exact CENTRE facing the "
   "camera, like a man in a hostage video: his LEFT hand (on the VIEWER'S RIGHT) holds ONE corn cob upright in front of the middle of his chest by its stalk, like a candle; his RIGHT arm hangs "
   "straight at his side. Shoulders up, eyes fixed on the lens, a tight unhappy closed mouth. Exactly one person, two arms, one cob." + GROUND + " " + NOTEXT, [LS, GS, PR])
K['luye_wall'] = j('luye_wall.png', STYLE + "\n" + LUYE + "\nThe FIRST attached image shows Lu Ye exactly: keep him identical. The SECOND attached image is a monkey sheet: the monkey here is " + MACAQUE + " use the first figure's build, no scar, "
   "no bald patch. The THIRD attached image: use ONLY the white RING LIGHT on its black tripod at the far left. The FOURTH attached image " + SETREF + ".\n"
   "Image: a medium-wide shot of the low rough STONE WALL on the left of the forecourt, side-on. A big grey-brown MACAQUE sits on top of the wall in the LEFT-CENTRE, in profile facing RIGHT. LU YE crouches on his "
   "heels on the paving to the right of it, in profile facing LEFT, his face level with the monkey's: they stare each other out NOSE TO NOSE, a hand's width apart, not "
   "touching. His forearms rest on his knees; an intense, ridiculous scowl, mouth CLOSED. Behind him on the RIGHT: the lit white ring light on its stand, and his assistant, a thin young man in a "
   "black bucket hat and an oversized plain black t-shirt, arms at his sides, bored. Misty cedars behind. Exactly two people and one monkey." + PAINTED + GROUND + " " + NOTEXT, [LY, TR, PR5, SET])
K['luye_eyes'] = j('luye_eyes.png', STYLE + "\n" + LUYE + "\nThe FIRST attached image shows Lu Ye exactly: keep him identical. The SECOND attached image is a monkey sheet (Tibetan macaques, use the sixth figure, seen from behind). The THIRD "
   "attached image " + SETREF + ".\nImage: a medium shot, FRONT view, someone's point of view: LU YE stands in the CENTRE of the frame, head to hips, facing the camera with a huge cocky grin, mouth CLOSED (lips together); his RIGHT hand (on "
   "the VIEWER'S LEFT) is raised in front of his cheek, index and middle finger spread in a V, both fingertips POINTING AT HIS OWN TWO EYES, the hand not covering his "
   "mouth or eyes; his LEFT hand is on his hip. Behind him on the LEFT, the low stone wall; at its far left a grey-brown macaque has its BACK to us, climbing down off the wall and "
   "leaving, beaten. Behind him on the right, a lit white ring light on a black tripod. The RIGHT third of the frame is calm mist. Exactly one person, two arms, one monkey." + PAINTED + GROUND + " " + NOTEXT, [LY, TR, SET])
K['luye_turn'] = j('luye_turn.png', STYLE + "\n" + LUYE + "\nThe FIRST attached image shows Lu Ye exactly: keep him identical. The SECOND attached image " + SETREF + ".\n"
   "Image: a medium shot (head to hips): LU YE has given up on the camera and turned AWAY: seen from BEHIND in three-quarter back view in the LEFT-CENTRE of the frame, walking off to the LEFT toward a lit white ring light on a "
   "black tripod with a smartphone in its clamp; his face is hidden, we see only the back of his silver-white hair, one ear and cheek. His RIGHT hand is raised beside his "
   "shoulder in a dismissive backward wave; his LEFT arm hangs down. The low stone wall and misty cedars behind. The RIGHT 45 percent of the frame is calm mist and forest. Exactly one person, two arms, no animals." + GROUND + " " + NOTEXT, [LY, SET])
K['logan_frame'] = j('logan_frame.png', STYLE + "\n" + LG + GON_F + "\nThe FIRST attached image " + LREF + " The SECOND attached image" + GLREF + "\nSetting: a wet stone forecourt, misty cedars, a dark-red gate post, soft focus.\n"
   "Image: a HEAD-AND-SHOULDERS close shot, FRONT view, LOGAN in the CENTRE facing the camera. ONE fingertip of his LEFT hand (on the VIEWER'S RIGHT) touches the outer corner of his glasses frame on that side; the other fingers are "
   "curled; the hand covers neither eye nor mouth. His RIGHT arm is down, out of frame. His face: kindly, completely sure of himself, one eyebrow up, correcting a man who is obviously wrong, "
   "mouth CLOSED. Exactly one person, one visible hand with five fingers." + GROUND + " " + NOTEXT, [LS, GS])
K['troop_a'] = j('troop_a.png', STYLE + "\nThe FIRST attached image " + SETREF + ", keep this gate, board, wall and stall in the same places. The SECOND attached image is the TROOP sheet and the THIRD is the sheet of the BOSS, one bigger male with a pale "
   "diagonal SCAR across his nose and a ragged pink BALD PATCH on top of his head. Every monkey is " + MACAQUE + "\n"
   "Image: the same gate seen from CLOSER and slightly BELOW, so that the tiled gate roof fills the upper half of the picture and the arch, with the bridge small beyond it, the lower half; the low stone wall at the LEFT edge, the BLANK cream "
   "noticeboard clearly visible right of the right-hand post. NO people. Exactly SIX monkeys drawn large and clear, each SITTING and about ONE FIFTH of the picture height, well spaced, each looking a DIFFERENT way, minding its own business, "
   "NONE looking at the camera, but with the face and BOTH eyes visible in three-quarter view: (1) THE BOSS, a third bigger than the rest, on the middle of the top roof ridge, gazing off to the LEFT; (2) one on the lower roof on the LEFT, looking LEFT; (3) one on "
   "the lower roof on the RIGHT, looking RIGHT; (4) one on top of the NOTICEBOARD, looking DOWN to the left; (5) one on the stone wall at the lower LEFT, looking RIGHT; (6) a fat old one sitting on the paving under the arch, scratching, looking RIGHT. Further back, five or six much smaller monkey shapes sit along "
   "the railings of the bridge and in the trees. Only the boss has a scar and a bald patch. Each has one head, two arms, two legs, a stub of a tail; the feet and hands rest on tile, wood or stone." + PAINTED + GROUND + " " + NOTEXT, [SET, TR, LL])
K['troop_b'] = j('troop_b.png', STYLE + "\nEdit the FIRST attached image. Keep the camera, the gate, the roof, the board (still BLANK), the wall, the trees, the light and every monkey's place, size and body EXACTLY as they are. Change ONE thing: every monkey has now TURNED ITS HEAD and "
   "stares STRAIGHT INTO THE CAMERA, full front view of the face, both eyes open and level, hostile, mouths shut. All six large monkeys, and the small ones on the bridge in the distance, face the viewer. The big one on the top ridge keeps his pale diagonal nose scar and the pink bald patch on "
   "his head (see the SECOND attached image for his face); no other monkey has them. No people. " + NOTEXT, [G + 'troop_a.png', LL])
K['liu'] = j('liu.png', STYLE + "\n" + LAOLIU + "\nThe FIRST attached image is his sheet: keep him identical; he wears NO glasses here. The SECOND attached image " + SETREF + ".\n"
   "Image: a close shot, slightly from BELOW: NUMBER SIX crouches on the RIDGE of the grey-tiled gate roof in the CENTRE of the frame, head, shoulders and both hands gripping the ridge tiles, FRONT view, "
   "staring straight DOWN INTO THE CAMERA. His upper LIP is LIFTING off his long yellow canine teeth in a silent snarl, the jaw still shut. Heavy brow, both amber eyes clearly visible and level. The pale diagonal scar crosses the bridge of his nose; the bald patch shows on top of his head. "
   "Upturned roof corner and misty mountain behind. Exactly one monkey, no people." + PAINTED + " " + NOTEXT, [LL, SET])
K['spies'] = j('spies.png', STYLE + "\nThe FIRST attached image shows two men exactly: a SHORT VERY FAT one (buzz cut, thin moustache, white plaster across his nose) and a TALL SKINNY one (messy black hair, round thin wire glasses), both in NAVY-BLUE overalls with a black camera on a neck strap and a "
   "black fluffy PANDA-EAR HEADBAND: keep them identical, but WITHOUT the panda bun, the clipboard and the pen. The SECOND attached image is a prop sheet: use ONLY the green LANDING NET on its silver pole (top left). The THIRD attached image " + SETREF + ".\n"
   "Image: a medium TWO-SHOT from the waist up BEHIND the vendor's stall: the two men hide behind the plank table under the faded blue awning, crouched close together, seen from the front. LEFT: the TALL SKINNY one, leaning toward the other to whisper, eyes sideways toward the gate, the long net pole resting on "
   "his RIGHT shoulder (viewer's left), held by his RIGHT hand, the green net bag behind him; his LEFT hand down behind the table; mouth CLOSED. RIGHT: the SHORT FAT one, facing us, a BUNCH of yellow bananas hugged in his LEFT arm (viewer's right) and one half-eaten peeled banana in his RIGHT hand at chest height, cheeks bulging "
   "full, mouth CLOSED, sulking. Both pairs of panda ears are complete and fully visible against the background, below the awning. A basket of corn on the table in front. Exactly two men, four arms, each on the correct shoulder." + GROUND + " " + NOTEXT, [SPY, PR, SET])
if __name__ == '__main__':
    jobs = []
    for k in sys.argv[1].split(','):
        kk, _, nn = k.partition('@'); d = dict(K[kk])
        if nn: d['out'] = G + nn + '.png'
        jobs.append(d)
    n = S + 'scripts/jobs_' + sys.argv[1].split(',')[0].replace('@', '_') + '.json'
    json.dump(jobs, open(n, 'w'), indent=1, ensure_ascii=False); print(n, len(jobs))
