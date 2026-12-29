# Ep05 scene 5 ("耳光哥") keys + mouth edits.  usage: mkjobs5.py <batch | key,key | key@newname | tiles> [quality]
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU, DUO) and ep05/ref/scripts/mkjobs.py (EVERYDAY, CLEAN, LUYE).
# Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep05/scene5/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep05/ref/'
ns = {'sys': sys}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, CLEAN, LUYE, DUO = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'CLEAN', 'LUYE', 'DUO'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep05.png'; GS = REF + 'lantern_glasses.png'; LY = REF + 'luye.png'; SY = REF + 'siyu_phone.png'; PR = REF + 'props.png'
CL = REF + 'set_clearing.png'; SP = REF + 'spies_ep05.png'
LG = LOGAN + EVERYDAY + CLEAN + " Healthy normal colour in his face today: not pale, no sweat."
LREF = ("The attached character sheet of the blond man shows Logan exactly (face, hair, brown corduroy jacket with the cream fleece collar, black "
        "t-shirt, brown belt, blue jeans, white sneakers, clean healed face): keep him identical.")
GLREF = (" The attached four-panel glasses sheet shows THE LANTERN GLASSES he wears: copy them exactly: THIN DARK-GREY rectangular frames with "
         "slightly rounded corners (thin dark grey, NOT thick black frames), clear colourless lenses, and exactly ONE addition, a tiny ribbed "
         "matte-GOLD barrel the size of a shirt button clipped on the outside of the wearer's RIGHT temple arm just behind the hinge. Nothing on the "
         "other arm. No lights, no wires, no glow. IGNORE the nose tape and the pink cheek marks on the face in that glasses sheet: his face is clean.")
GON_F = (" He WEARS the Lantern glasses (thin dark-grey frames, not thick black). In this FRONT view the gold module shows only as a tiny ribbed gold "
         "nub just outside the frame corner on the VIEWER'S LEFT (HIS right temple); there is NOTHING gold on the viewer's right. Clear lenses.")
GON_L = (" He WEARS the Lantern glasses (thin dark-grey rectangular frames, not thick black). Because his nose points toward the viewer's LEFT we "
         "see the LEFT side of his head, so the gold module is HIDDEN on the far side: the glasses look completely plain, with NO gold anywhere.")
MATTE = (" Draw Lu Ye with the SAME matte line-and-flat-colour look as Logan's character sheet and the rest of the series: the same line weight, "
         "flat cel shading, muted natural colours; NO glossy highlights, NO shiny plastic sheen on the jacket, no airbrushed glow.")
LYREF = ("The attached character sheet of the young man with bleached silver-white spiky hair shows Lu Ye exactly (face, hair with black roots and "
         "shaved sides, white zip track jacket with mint-green shoulder panels open over a black sleeveless top, mint-green track trousers with one "
         "white side stripe, white trainers, thin silver chain): keep him identical." + MATTE)
SYREF = ("The attached image of the young woman with long chestnut hair shows Siyu exactly (face, hair, camel coat open over the cream cardigan and "
         "white t-shirt, light-blue jeans): keep her identical. IGNORE the background and the way she holds the phone in that image.")
BAM = ("Background, soft focus: a paved clearing in a bamboo grove on a bright morning: tall green bamboo stalks and leaves, dappled sunlight, "
       "grey stone paving underfoot.")
GROUND = " Everything is grounded: hands wrap what they hold, feet on the ground, nothing floats. Correct anatomy, five fingers on every visible hand."
CAP = "a plain bright-YELLOW baseball cap with no logo (the cap on the attached props sheet)"
ASSIST = ("a thin young man in his early twenties in a plain BLACK BUCKET HAT, an oversized plain black T-shirt, black cargo trousers and black "
          "trainers, no glasses")
BROKEN = ("the BROKEN RING LIGHT exactly as on the attached props sheet (its second object): a grey-white ring-light hoop CRACKED through in two "
          "places and dark (not lit), with a small phone clamp in its middle, on a BENT black tripod stand with folded legs")
K = {}
K['door'] = j('door.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " The THIRD attached image is a props sheet: use its yellow triangular tour FLAG on a thin silver pole and its yellow CAP.\n"
   "Image: the FRONT of a small white public toilet building in a bamboo grove at a panda park, on a bright morning, seen straight on from the "
   "path: a white plastered wall, a grey tiled roof along the top of the frame, and TWO plain dark wooden doorways side by side. The LEFT "
   "doorway's door is shut. The RIGHT doorway's door stands OPEN inward. On the wall just to the RIGHT of the right doorway, at head height, a "
   "small BLANK pale rectangular plate (completely blank). At the foot of the wall under that plate, a small low FLOWER BED with a few flowers, "
   "and planted upright in the soil of the flower bed the yellow triangular tour FLAG on its thin silver pole, as tall as the door. Bamboo at "
   "both edges of the frame. LOGAN has just stepped out and STANDS in the open RIGHT doorway, FACING the camera, FRONT view, seen full-length "
   "from head to shoes, in the CENTRE-RIGHT of the frame and in the UPPER two-thirds of it. He looks relieved and light, upright, a small "
   "embarrassed closed-mouth smile, eyebrows raised, both arms hanging at his sides with empty hands. In the FOREGROUND, across the whole BOTTOM "
   "third of the frame, a crowd seen FROM BEHIND: the BACKS of the heads and shoulders of eight tourists standing in a loose row facing him, "
   "each wearing " + CAP + ", in plain everyday jackets of different muted colours. We see ONLY the backs of their caps, hair and shoulders: NO "
   "faces at all. Five of them have both hands raised above their shoulders, CLAPPING. One of them, a small woman at the LEFT, wears the same "
   "yellow cap and a plain RED windbreaker (the guide), also seen from behind. Nobody in the crowd looks like Logan. Logan has exactly two arms "
   "and two legs." + GROUND + " " + NOTEXT, [LS, GS, PR])
K['flag'] = j('flag.png', STYLE + "\nThe attached props sheet shows the yellow triangular tour FLAG on its thin silver telescopic pole with a "
   "black grip: copy it exactly.\n"
   "Image: a CLOSE-UP insert of TWO HANDS on ONE flagpole, a handover, in front of a soft-focus white wall and green bamboo. The thin silver pole "
   "stands UPRIGHT in the middle of the frame, running from the bottom edge to the top; near the top of the frame the bright YELLOW triangular "
   "pennant hangs from it, pointing right. From the LEFT edge of the frame: a young man's LEFT hand, fair skin, in the cuff of a tan-brown "
   "CORDUROY jacket sleeve, gripping the pole at mid-height, in the act of giving it away. From the RIGHT edge of the frame: a small woman's "
   "hand in the cuff of a plain bright-RED windbreaker sleeve, gripping the same pole a little HIGHER up, taking it. BOTH hands hold the pole at "
   "the same moment. Exactly two hands, five fingers each, one pole, one flag. No faces in the frame. Bright morning light." + GROUND + " " + NOTEXT, [PR])
K['luye_phone'] = j('luye_phone.png', STYLE + "\n" + LUYE + "\n" + LYREF + "\n"
   "Image: a medium shot (head to hips) of Lu Ye striding up TOWARD the camera, FRONT view, in the CENTRE-LEFT of the frame. He has just "
   "recognised the person in front of him: his RIGHT arm (on the VIEWER'S LEFT) is thrust forward toward the camera, and in that hand he holds a "
   "plain black SMARTPHONE upright and JABS it at the camera like a pointing finger: we see the BACK of the phone (plain black, no logo, a small "
   "camera lens), foreshortened, at chest height, clear of his face. His LEFT hand (viewer's right) is in his jacket pocket. His face: eyes wide "
   "with delighted recognition, eyebrows up, a big lopsided closed-mouth grin, mouth CLOSED. The shaved slit is through the tail of HIS LEFT "
   "eyebrow (on the VIEWER'S RIGHT) and the small silver hoop is in HIS LEFT ear (viewer's right). " + BAM + " The RIGHT third of the frame is "
   "calm blurred bamboo with nothing in front of it. Exactly one person, two arms, one phone." + GROUND + " " + NOTEXT, [LY])
K['three'] = j('three.png', STYLE + "\n" + LG + "\n" + SIYU + "\n" + LUYE + "\n"
   "The FIRST attached image is the SET: a round paved clearing walled in by bamboo, a tall pale boulder at the back, a path at the back right "
   "running to a small white toilet building, a wooden bench at the front right. Draw THIS place from the same camera position. The SECOND "
   "attached image: " + LREF + " The THIRD attached image: " + LYREF + " The FOURTH attached image: " + SYREF + " The FIFTH attached image is the "
   "glasses sheet (thin DARK-GREY rectangular frames, not thick black); Logan wears those glasses.\n"
   "Image: a WIDE shot of the clearing with three people standing on the paving, full-length, head to shoes, each about half the height of the "
   "frame. On the LEFT third: LU YE, facing RIGHT (his nose toward the viewer's right), weight on one leg, both hands in his jacket pockets, chin "
   "up, a cocky closed-mouth grin. In the CENTRE: SIYU has just stepped in between the two men; she faces LEFT toward Lu Ye, her RIGHT arm "
   "raised holding a plain black smartphone up at head height pointed at him (she is filming him), her left arm down. On the RIGHT third: LOGAN, "
   "facing LEFT (his nose toward the viewer's left), standing upright, both arms at his sides, hands empty, mouth closed, wary. HEIGHTS: Logan "
   "is clearly the TALLEST; Lu Ye is HALF A HEAD SHORTER than Logan (the top of Lu Ye's spiky hair is level with Logan's eyes); Siyu is "
   "between them in height. In the BACKGROUND at the far LEFT edge of the clearing, small, by the bamboo wall: " + ASSIST + ", standing and "
   "holding up a bent black light stand with a cracked grey ring hanging from it. All four figures share the same matte anime line and flat cel "
   "shading. Logan wears thin dark-grey rectangular glasses with no gold visible from this side. Exactly four people; each has two arms and two "
   "legs." + GROUND + " " + NOTEXT, [CL, LS, LY, SY, GS])
K['siyu_pov'] = j('siyu_pov.png', STYLE + "\n" + SIYU + "\n" + SYREF + "\n"
   "Image: a FIRST-PERSON view at eye level of SIYU standing two steps away, seen from the hips up, in the CENTRE of the frame. Her body and "
   "face are turned in THREE-QUARTER view toward the VIEWER'S LEFT: she is talking to someone who stands out of frame to the left. Her RIGHT "
   "arm (the arm FARTHER from the camera) is raised forward toward the left edge of the frame, holding a plain black SMARTPHONE upright at "
   "shoulder height, its camera lens pointing LEFT at that person: she is filming him. Her LEFT arm (the arm NEARER the camera) is stretched "
   "back toward the camera at waist height, the hand open, PALM UP, presenting the viewer like a product on a shelf. Her face: flat, "
   "businesslike, deadpan, eyebrows level, eyes on the person at the left, mouth CLOSED in a small line. She does NOT smile. She wears NO "
   "glasses. " + BAM + " The UPPER RIGHT quarter of the frame is calm blurred bamboo with nothing in front of it. No red light or dot anywhere. "
   "Exactly one person, two arms, five fingers on each visible hand, one phone." + GROUND + " " + NOTEXT, [SY])
K['luye_back'] = j('luye_back.png', STYLE + "\n" + LUYE + "\n" + "The FIRST attached image: " + LYREF + " The SECOND attached image is a props sheet.\n"
   "Image: a FIRST-PERSON view at eye level in the bamboo clearing. LU YE stands close, FACING the camera, FRONT view, seen from the hips up, in "
   "the RIGHT half of the frame. Without turning his head he POINTS BEHIND HIM with his RIGHT thumb: his RIGHT arm (on the VIEWER'S LEFT) is "
   "bent, the fist raised beside his shoulder, the thumb jerked back over his shoulder toward the left background. His LEFT hand (viewer's "
   "right) is in his jacket pocket. His face: flat, unamused, one eyebrow up, looking straight at the camera, mouth CLOSED. The eyebrow slit and "
   "the silver hoop are on HIS LEFT (the VIEWER'S RIGHT). In the BACKGROUND in the LEFT half of the frame, several metres behind him, small but "
   "sharp and clear: " + ASSIST + ", standing in front of the bamboo wall, miserable, holding up with both hands " + BROKEN + ": he holds the "
   "bent stand upright by its pole and the cracked ring hangs crooked from the top of it at the height of his head. Tall green bamboo behind "
   "them, grey stone paving, dappled morning light. The TOP RIGHT corner and the area above the assistant are calm bamboo. Exactly two people; "
   "each has two arms; one broken ring light." + GROUND + " " + NOTEXT, [LY, PR])
K['logan_touch'] = j('logan_touch.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n"
   "Image: a medium close-up (head to chest) of Logan, FRONT view, eye level, in the CENTRE-LEFT of the frame. With his LEFT hand (on the "
   "VIEWER'S RIGHT) he touches his own glasses: the tip of his LEFT index finger rests on the outer corner of the frame on the VIEWER'S RIGHT, "
   "the other fingers loosely curled, the elbow out to the side. His RIGHT arm (viewer's left) hangs down out of frame. His face: earnest and a "
   "little defensive, eyebrows raised, looking straight ahead, mouth CLOSED. The hand does not cover his eyes or his mouth. " + BAM +
   " The RIGHT third of the frame is calm blurred bamboo. Exactly one person, one hand visible with five fingers." + GROUND + " " + NOTEXT, [LS, GS])
K['two'] = j('two.png', STYLE + "\n" + LUYE + "\n" + SIYU + "\n" + "The FIRST attached image: " + LYREF + " The SECOND attached image: " + SYREF + "\n"
   "Image: a medium TWO-SHOT (heads to hips), side-on, in the bamboo clearing. On the LEFT half: LU YE in three-quarter view facing RIGHT (his "
   "nose toward the viewer's right), BOTH hands in his jacket pockets, shoulders loose, head tilted a little, an easy regretful look, not "
   "unkind, mouth CLOSED; because we see his right side, the eyebrow slit is in his FAR eyebrow and his earring ear is hidden. On the RIGHT "
   "half: SIYU in three-quarter view facing LEFT toward him (her nose toward the viewer's left), about the same height as he is, her RIGHT arm "
   "raised holding a plain black smartphone up between them at shoulder height, pointed at him, filming; her LEFT arm at her side. Her face: "
   "flat, deadpan, attentive, mouth CLOSED; she does not smile. They stand an arm's length apart; the phone does not cover either face. " + BAM +
   " Both are drawn with the same matte line and flat cel shading. Lu Ye has exactly two arms (both hands in pockets); Siyu has exactly two "
   "arms (right: phone up; left: down). Four arms in total. Exactly two people, one phone." + GROUND + " " + NOTEXT, [LY, SY])
K['logan_close'] = j('logan_close.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's face and shoulders, FRONT view, eye level, his head in the CENTRE of the frame with the top of his hair inside "
   "the frame and his chin a little above the middle of the frame height. He looks straight at the camera: worn out and flat, the look of a man "
   "who has stopped being surprised, eyebrows low and level, eyelids a little heavy, mouth CLOSED in a straight line. The cream fleece collar of "
   "the brown corduroy jacket at his neck, black t-shirt. No hands in the frame. " + BAM + " Exactly one person. " + NOTEXT, [LS, GS])
K['luye_point'] = j('luye_point.png', STYLE + "\n" + LUYE + "\n" + LYREF + "\n"
   "Image: a medium shot (head to waist) of Lu Ye in the bamboo clearing, in THREE-QUARTER view facing RIGHT (his nose toward the viewer's "
   "right), in the LEFT-CENTRE of the frame. His RIGHT arm (the arm nearer the camera) is stretched out toward the RIGHT edge of the frame at "
   "chest height, the index finger POINTING at the chest of someone who stands just out of frame on the right; the other fingers curled. His "
   "LEFT hand is in his jacket pocket. Chin up, a big cocky lopsided GRIN with the mouth CLOSED (lips together, one corner pulled up), eyes "
   "narrowed and pleased with himself. Because we see his right side, the eyebrow slit is in his FAR eyebrow and his earring ear is hidden. " +
   BAM + " The UPPER RIGHT of the frame is calm blurred bamboo. Exactly one person, two arms, five fingers on the pointing hand." + GROUND + " " + NOTEXT, [LY])
K['logan_fist'] = j('logan_fist.png', STYLE + "\n" + LG + GON_L + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n"
   "Image: a medium shot (head to hips) of Logan standing in the CENTRE of the frame, his chest toward the camera and his HEAD turned in "
   "three-quarter view to look toward the viewer's LEFT. He punches ONE fist straight up in the air like a man volunteering for a war: the "
   "raised arm is the arm on the VIEWER'S RIGHT side of his body (his own LEFT arm): its elbow is bent, and the clenched fist is high in the "
   "UPPER RIGHT of the frame, to the RIGHT of his head, knuckles up. The arm on the VIEWER'S LEFT side of his body (his own RIGHT arm, the one "
   "nearer the direction he looks) is NOT raised: it hangs straight down at his side, relaxed, hand empty and open. Nothing is raised on the left "
   "side of the picture. Chest out, jaw set, eyebrows down, eyes blazing, completely sincere; his mouth is CLOSED, lips pressed in a firm "
   "determined line. " + BAM + " The LEFT third of the frame is calm blurred bamboo with nothing in it. "
   "Exactly one person, exactly two arms (viewer's right: fist raised high; viewer's left: hanging down)." + GROUND + " " + NOTEXT, [LS, GS])
K['caps_stop'] = j('caps_stop.png', STYLE + "\nThe attached props sheet shows the yellow CAP and the yellow triangular tour FLAG on its silver pole: copy them.\n"
   "Image: a WIDE shot of a grey stone path curving away to the right round a wall of tall green bamboo, on a bright morning. A tour group is "
   "walking AWAY from the camera along the path and has just STOPPED DEAD in mid-step: seven adults seen from BEHIND, full-length, small in the "
   "frame, in the MIDDLE DISTANCE, each wearing " + CAP + " and a plain everyday jacket (different muted colours). At the head of the line, "
   "furthest away at the bend, a small woman in a yellow cap and a plain RED windbreaker holds the yellow triangular FLAG up on its pole. All "
   "seven have frozen; the last THREE in the line have turned their heads to look back over their shoulders toward the camera: tiny simple "
   "faces under the cap brims with round shocked eyes and small open mouths. Their bodies still face away. The LEFT third of the frame is the "
   "empty path and bamboo. Nobody looks like any other character: plain middle-aged tourists. Everyone has two arms and two legs; feet on the "
   "ground." + GROUND + " " + NOTEXT, [PR])
K['siyu_shut'] = j('siyu_shut.png', STYLE + "\n" + SIYU + "\n" + SYREF + "\n"
   "Image: a CLOSE-UP of Siyu's face and shoulders, FRONT view, eye level, her head in the CENTRE-LEFT of the frame with the top of her hair "
   "inside the frame and her chin a little above the middle of the frame height. Her EYES ARE SHUT: both eyelids closed, eyebrows pinched "
   "together, the patient pained look of a teacher who has heard the worst possible mistake. Her mouth is CLOSED in a small flat line. Her "
   "RIGHT hand (on the VIEWER'S LEFT) still holds a plain black smartphone up beside her shoulder at the left edge of the frame, its back toward "
   "the camera; the phone does not cover her face. She wears NO glasses. " + BAM + " The RIGHT third of the frame is calm blurred bamboo. No "
   "red light or dot anywhere. Exactly one person." + GROUND + " " + NOTEXT, [SY])
K['shoulder'] = j('shoulder.png', STYLE + "\n" + LG + "\n" + LREF + "\n"
   "Image: a CLOSE-UP insert of a friendly SLAP landing on a shoulder. Logan stands FACING the camera; the frame shows only his jaw and chin at "
   "the top edge (no eyes), his neck, the cream fleece collar and his shoulders and upper chest in the tan-brown corduroy jacket over the black "
   "t-shirt. An arm in a WHITE zip track-jacket sleeve with a ribbed white cuff comes in from the LEFT edge of the frame, and its OPEN HAND has "
   "just landed FLAT on top of Logan's RIGHT shoulder, which is the shoulder on the VIEWER'S LEFT side of the picture: palm down, fingers spread "
   "over the corduroy, pressing the shoulder down so that it sits LOWER than his other shoulder. The corduroy bunches under the hand. The "
   "shoulder on the viewer's right is untouched. Exactly ONE hand in the picture, five fingers, and it is on the viewer's-left shoulder. " +
   BAM + " No motion lines, no stars (they are added later)." + GROUND + " " + NOTEXT, [LS])
K['logan_dip'] = j('logan_dip.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n"
   "Image: a medium-wide shot (head to knees) of Logan, FRONT view, standing in the CENTRE of the frame. An arm in a WHITE zip track-jacket "
   "sleeve comes in from the LEFT edge of the frame and its open hand rests heavily on top of Logan's RIGHT shoulder (the shoulder on the "
   "VIEWER'S LEFT). It HURTS and he is hiding it: his KNEES are bent and dipping, his body sagging down under the hand, that shoulder pushed "
   "lower than the other; his eyes are WATERING, wide and shiny with a tear welling at the corner of each eye; and his mouth is locked in a "
   "wide FIXED polite smile with the teeth CLENCHED together (upper and lower teeth showing, shut tight). Both of his own arms hang stiff at "
   "his sides, hands empty, fingers splayed. The owner of the white-sleeved arm is out of frame: only the forearm and hand are visible. " + BAM +
   " The RIGHT third of the frame is calm blurred bamboo. Logan has exactly two arms; plus the one white-sleeved arm from the left edge: three "
   "arms in the picture in total. Exactly one face." + GROUND + " " + NOTEXT, [LS, GS])
K['walkoff'] = j('walkoff.png', STYLE + "\n" + LUYE + "\n" + "The FIRST attached image: " + LYREF + " The SECOND attached image is a props sheet.\n"
   "Image: a WIDE shot from behind: two men WALKING AWAY from the camera across a grey stone paved clearing toward a wall of tall green bamboo, "
   "on a bright morning, both seen full-length from BEHIND in the CENTRE-LEFT of the frame. On the left: LU YE from behind: bleached "
   "silver-white spiky hair with shaved dark sides, the back of the white track jacket with mint-green shoulder panels, mint-green track "
   "trousers with a white side stripe, white trainers; he strolls with one hand raised in a lazy backward wave without looking round. Beside "
   "him on the right, a step behind: " + ASSIST + ", from behind, carrying over his shoulder " + BROKEN + ", the cracked ring hanging down "
   "behind his back toward the camera. No faces visible. The RIGHT third of the frame is empty paving and bamboo. Exactly two people, two arms "
   "and two legs each, one broken ring light." + GROUND + " " + NOTEXT, [LY, PR])
K['spies'] = j('spies.png', STYLE + "\n" + DUO.replace("and black over-ear headsets with a small boom mic", "with NO headsets") + "\n"
   "The attached image is the model sheet of these two men in their panda-park disguise; its RIGHT-HAND drawing (both crouched in bamboo) is the "
   "layout of this picture: keep both faces, builds, hair, Thin Bro's big round wire glasses, Fat Bro's thin moustache and the white PLASTER "
   "strip across the bridge of Fat Bro's nose exactly, the navy overalls over grey t-shirts, the fluffy black PANDA-EAR HEADBAND on each head, "
   "and the plain black camera on a neck strap on each (no logo, no markings on the cameras).\n"
   "Image: a medium shot of the two men CROUCHED side by side, hiding among tall green BAMBOO stalks and leaves, peering out, seen from the "
   "chest up, FRONT view. FAT BRO on the LEFT half of the frame: with his RIGHT hand (on the VIEWER'S LEFT) he holds up near his chin a white "
   "steamed BUN shaped like a panda's face with one bite taken out; his cheeks are FULL, his lips CLOSED, deadly serious, looking sideways at "
   "Thin Bro's phone. THIN BRO on the RIGHT half of the frame: with his LEFT hand (on the VIEWER'S RIGHT) he holds a plain black SMARTPHONE to "
   "his LEFT ear (the ear on the viewer's right), and with his RIGHT hand (viewer's left) he holds a PEN with its tip on a black CLIPBOARD "
   "notebook that rests on his raised knee, low in the frame; he looks straight ahead, eager and nervous, mouth CLOSED. Their two heads are "
   "close together, level, in the UPPER half of the frame, with the panda ears sticking up among the leaves. Bamboo leaves cross the bottom "
   "edge of the frame in front of them. Fat Bro has exactly two arms (one holding the bun, the other out of sight in the leaves); Thin Bro has "
   "exactly two arms (left: phone at ear; right: pen). Exactly two people, one phone, one bun." + GROUND + " " + NOTEXT, [SP])
K['board'] = j('board.png', STYLE + "\n"
   "Image: a first-person view, straight on at eye level, of a big rustic wooden NOTICEBOARD standing at the gate of a panda park under tall "
   "green bamboo, on a bright morning. The noticeboard FILLS most of the frame: a wide flat back panel of pale smooth sanded WOODEN PLANKS, "
   "perfectly flat and facing the camera square-on (no perspective tilt), completely EMPTY: nothing is pinned or painted on it, no paper, no "
   "poster, no sign, no frame lines, just bare clean planks. It has a thick dark timber frame round it, two stout timber posts at the left and "
   "right edges, and a small grey-tiled roof ridge along the very top edge of the frame. Below the board, a strip of grey stone paving and "
   "low ferns across the bottom fifth of the frame. Bamboo stalks and leaves at the far left and right edges. No people, no animals. " + NOTEXT)
K['siyu_board'] = j('siyu_board.png', STYLE + "\n" + SIYU + "\n" + "The FIRST attached image: " + SYREF + " The SECOND attached image is the wooden "
   "noticeboard she stands beside: draw the same pale plank board with its dark timber frame, EMPTY (no paper, no poster, no sign on it).\n"
   "Image: a FIRST-PERSON view at eye level. The pale wooden plank noticeboard fills the LEFT two-thirds of the background, flat and square-on "
   "and completely empty. SIYU stands at the RIGHT side of the frame in front of the board's right edge, seen from the hips up, her body turned "
   "toward the camera. Her LEFT arm (on the VIEWER'S RIGHT side of her body) reaches ACROSS toward the left, and the tip of her LEFT index "
   "finger is pressed FLAT against the bare planks of the board in the CENTRE of the frame, at shoulder height: she is pointing at something on "
   "the board. Her RIGHT hand (on the VIEWER'S LEFT side of her body) holds a plain black SMARTPHONE up beside her face at cheek height, its "
   "BACK and camera lens pointed straight at us: she is FILMING the viewer. The phone does not cover her face. Her face: deadpan but with bright "
   "greedy eyes, eyebrows up, mouth CLOSED; she does NOT smile. She wears NO glasses. Bamboo at the right edge, morning light. No red light or "
   "dot anywhere. The LEFT third of the frame is empty board. Exactly one person, two arms, five fingers on each hand, one phone." + GROUND + " " + NOTEXT, [SY, G + 'board.png'])
K['logan_push'] = j('logan_push.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's face, FRONT view, eye level, his head filling the CENTRE of the frame, the top of his hair inside the frame. "
   "He is PUSHING HIS GLASSES UP his nose with ONE finger: his LEFT hand (coming up from the bottom of the frame, on the VIEWER'S RIGHT of "
   "centre) is raised in front of his chin, and the tip of its extended INDEX finger presses on the BRIDGE of the glasses between the two "
   "lenses; the other fingers are curled; the hand and wrist hide his mouth and chin. His eyes, seen clearly through the clear lenses, are "
   "flat, tired and resigned, looking straight at the camera, eyebrows low. The tiny ribbed gold module is clearly visible just outside the "
   "frame corner on the VIEWER'S LEFT. Brown corduroy cuff at the wrist. Background, soft focus: green bamboo and a pale wooden noticeboard, "
   "morning light. Exactly one person, one hand with five fingers, one finger on the bridge of the glasses." + GROUND + " " + NOTEXT, [LS, GS])
BATCH = {'a': ['luye_phone', 'logan_close', 'siyu_pov', 'board', 'spies', 'flag'],
         'b': ['door', 'three', 'luye_back', 'logan_touch', 'two', 'luye_point', 'logan_fist'],
         'c': ['caps_stop', 'siyu_shut', 'shoulder', 'logan_dip', 'walkoff', 'logan_push'],
         'd': ['siyu_board']}
EDIT = ("Edit ONLY the transparent masked areas of the attached image. Everything outside the masks must stay pixel-identical. Same characters, "
        "same line art, colours, lighting and skin tones. ")
SYM = (" In every panel: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right "
       "corner; both corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side; the whole open "
       "mouth, including the full lower-lip outline, sits well inside the editable area with clear skin below it. Exactly ONE mouth per face; "
       "nothing of the old closed mouth line remains. Same head positions, same sizes. Do not change eyes, noses, glasses, hair or anything else.")
def tile_job(name, descs, q='medium'):
    """a 2x2 sheet of four mouth crops (gen/crops/<name>_base.png + _mask.png from prep_crops.py): one edit call opens all four mouths."""
    pos = ('TOP-LEFT', 'TOP-RIGHT', 'BOTTOM-LEFT', 'BOTTOM-RIGHT')
    txt = (STYLE + "\n" + EDIT + "The attached image is a 2x2 grid of FOUR separate close-up panels of four different drawings; treat each panel "
           "on its own and keep the panels exactly where they are. In EACH panel change ONLY the mouth, inside that panel's small masked ellipse: "
           + " ".join(f"{p} panel: {d}." for p, d in zip(pos, descs)) + SYM + " No text.")
    open(P + name + '.txt', 'w').write(txt)
    return {'out': G + f'crops/{name}.png', 'prompt': '@' + P + name + '.txt', 'size': '1024x1024', 'quality': q,
            'refs': [G + f'crops/{name}_base.png'], 'mask': G + f'crops/{name}_mask.png', 'fidelity': 'high'}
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
        sys.path.insert(0, S + "scripts"); from prep_crops import TILES, TILE_DESC
        jobs = [tile_job(n, TILE_DESC[n], q or 'medium') for n in b.split(',')]; name = 'tiles'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
