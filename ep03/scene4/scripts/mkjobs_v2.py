# Ep03 scene 4, v2 rework (Dec 28): candidates for the three holds, the choke sequence, and single-subject fight inserts.
# usage: mkjobs_v2.py <name> key,key,...  -> jobs_<name>.json   (prompts written to prompts/v2_<key>.txt).  Technique: ../technique.md
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep03/scene4/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep03/ref/'; PR = S + 'poseref/renders/'; V1 = G + 'v1_replaced/'
ns = {'sys': type('x', (), {'argv': ['x', 'dashan']})()}
exec(open(REF + 'scripts/mkjobs.py').read().split('\nK = {}')[0].replace('import sys, json', 'import json'), ns)
STYLE, NOTEXT, LOGAN, EYE3, OUTFIT3, GL_OFF, HURT, DASHAN, GARAGE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EYE3', 'OUTFIT3', 'GL_OFF', 'HURT', 'DASHAN', 'GARAGE'))
LH = REF + 'logan_ep03_hurt.png'; DS = REF + 'dashan.png'; SZ = REF + 'dashan_size.png'; GA = REF + 'garage.png'
LG = LOGAN + EYE3 + "\n" + OUTFIT3[1:] + GL_OFF + HURT
LREF = ("The attached Logan sheet shows his exact look tonight (face, dark-blond hair, NO glasses, nosebleed, a red handprint on each cheek, faded yellow-green "
        "bruise by his left eye, black hoodie, black sweatpants tucked into grey socks, plain white shoes): keep him identical.")
DREF = ("The attached Da Shan sheet shows his exact design (buzz cut, heavy calm face, enormous barrel build, plain maroon zip tracksuit, flat black "
        "shoes, huge chalk-white palms): keep him identical.")
SCALE = (" SCALE: Da Shan is a giant (about 211 cm) and Logan is 178 cm: the top of Logan's head reaches only Da Shan's collarbone when both stand; "
         "Da Shan is about twice as wide as Logan and each of his hands is bigger than Logan's face.")
BG = ("Setting: an underground parking garage at night: raw concrete, a low ceiling with pipes, weak COLD blue-green tube light, deep blue shadows. "
      "NO orange light, no glow of any gold colour.")
BGP = BG + (" Behind the figures, a few metres back and in soft focus, a big square raw-concrete PILLAR with a yellow-and-black diagonal band round its base, dark wall beyond. No cars.")
MAN = (" The LAST attached image is a simple 3D mannequin POSE GUIDE: the BLUE mannequin is Logan and the RED mannequin is Da Shan; lighter limbs (cyan / orange / pink / "
       "periwinkle) are LEFT limbs, darker limbs (navy / maroon / purple / crimson) are RIGHT limbs. Take ONLY the pose and camera angle from it. Do NOT copy its colours, "
       "thin doll proportions or blank faces: draw the two real characters from their sheets.")
END = " No glasses on anyone. No hologram, no glowing device, no screens. " + NOTEXT
SAME = ("Redraw it with the SAME two characters, same faces, same clothes, same injuries on the blond man (nosebleed, a red handprint on each cheek, yellow-green old bruise by the "
        "eye on the viewer's right of his face), same garage background. The other attached images are the two character sheets, for likeness only.")
HEAD2 = STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF
K = {}
def j(key, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + 'v2_' + key + '.txt', 'w').write(prompt)
    d = {'out': G + 'cand/' + key + '.png', 'prompt': '@' + P + 'v2_' + key + '.txt', 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    K[key] = d

# ================================================================ REAR NAKED CHOKE (technique.md section 3)
ELBOW = ("THE STRANGLING ARM: the blond man's black-sleeved arm comes from behind over the big man's shoulder on the LEFT of the picture and wraps the neck. It is bent into a tight V "
         "whose POINT, the ELBOW, is exactly on the centre line of the picture's neck area, directly BELOW THE MIDDLE OF THE BIG MAN'S CHIN, pointing straight down the middle of his "
         "chest toward the camera. The upper arm (biceps) closes one side of the neck (left of the picture) and the forearm closes the other side (right of the picture): the neck is "
         "pinched between the two halves of the arm from both SIDES. NO forearm lies flat across the front of the throat. The sleeve is under the jaw; chin, mouth and face are uncovered. ")
GRIP = ("THE GRIP: the hand of that arm ends beside the big man's shoulder on the RIGHT of the picture and grips the blond man's OWN other upper arm (his biceps) over the black sleeve. ")
SUPP = ("THE SUPPORT HAND: the blond man's other arm is folded behind the big man's head, and that hand is pressed flat on the BACK of the big man's skull at EAR height, BEHIND the head. "
        "It is NOT on top of the head: there are NO fingers on the crown or the top of the buzz cut, and no hand on the forehead or face. From this front view that hand is almost "
        "entirely hidden behind the head; at most two fingertips show behind the big man's ear on the left of the picture. ")
HEADS = ("THE HEADS: the blond man's head is jammed tight against the big man's head on the RIGHT of the picture, cheek to ear, chin down over his own gripping hand, no gap between "
         "the two heads; his chest is glued to the big man's back. His face: teeth gritted with blood on them, eyes narrowed and fierce, straining. ")
WIDEH = "The big man's own two arms are flung out wide, elbows bent, huge chalk-white hands clawing at the air. "
DEF = ("THE DEFENCE: the big man has tucked his chin down and BOTH of his huge chalk-white hands are clamped on the black sleeve at his neck, one on the forearm near the wrist on the "
       "right of the picture and one on the forearm near the elbow, thick fingers hooked over the sleeve, trying to drag the arm DOWN off his neck. His elbows point down in front of his chest. ")
CNT = ("COUNT: exactly two people, four arms, four hands, four legs; the blond man's two bare hands (one gripping his own sleeve, one hidden behind the head) and the big man's two "
       "huge chalk-white hands. No extra hands. ")
j('rnc_B', STYLE + "\nThe FIRST attached image is an almost-finished drawing of a sport-grappling hold (a rear naked choke, as in judo). " + SAME + " Same camera, same framing, same legs "
  "and white shoes round the waist.\nCORRECT THE HOLD in two places and add strain:\n" + ELBOW + "\n" + GRIP + "\n" + SUPP + "\n" + HEADS + "\n" + WIDEH + "The big man's face is dark red, "
  "veins on his forehead, eyes wide, teeth clenched.\n" + CNT + END, [G + 'rnc.png', DS, LH])
j('rnc_C', STYLE + "\nThe FIRST attached image is an almost-finished drawing of a sport-grappling hold (a rear naked choke, as in judo). " + SAME + " Same camera, same framing, same legs "
  "and white shoes round the waist.\nCORRECT THE HOLD and show the big man DEFENDING:\n" + ELBOW + "\n" + GRIP + "\n" + SUPP + "\n" + HEADS + "\n" + DEF + "His face is dark red, veins on "
  "his forehead, eyes squeezed, teeth clenched.\n" + CNT + END, [G + 'rnc.png', DS, LH])
j('rnc_D', HEAD2 + "\n" + BGP + "\nImage: a sport-grappling hold (a rear naked choke, as in judo and wrestling), framed from Da Shan's WAIST up to just above the two heads, camera in front "
  "of Da Shan and slightly to the viewer's left, at the height of his chin (a front three-quarter view). Da Shan STANDS, chest toward the camera, head tipped slightly back. Logan (the "
  "blond man) is on Da Shan's BACK, chest glued to the big man's upper back; only his head, shoulders and two arms show above and around Da Shan's shoulders.\n" + ELBOW + "\n" + GRIP + "\n"
  + SUPP + "\n" + HEADS + "The yellow-green bruise is by the eye on the viewer's right of his face.\n" + DEF + "Da Shan's face is going dark red, veins on his forehead, eyes bulging.\n"
  "COUNT: two people; the blond man's two black-sleeved arms (one round the neck, one folded behind the head) and two bare hands; the big man's two maroon arms and two chalk-white hands. "
  "No extra hands. " + END, [DS, LH, PR + 'rnc2/rnc2__close_front__mask.png'])
SIDE = ("Image: the same sport-grappling hold (a rear naked choke, as in judo) seen exactly from the SIDE, framed from Da Shan's chest up to above the two heads. Da Shan STANDS in PROFILE "
        "facing the viewer's RIGHT; we see the RIGHT side of his head and body. Logan (the blond man) is on Da Shan's back, behind him, on the LEFT of the picture, his chest glued to the "
        "big man's back.\n"
        "NEAR ARM (strangle): Logan's near arm, in a black hoodie sleeve, comes over Da Shan's near shoulder and wraps round the FRONT of the neck. Its ELBOW is directly UNDER Da Shan's "
        "CHIN, the point of the elbow aiming to the viewer's right, in line with his nose and breastbone; the upper arm presses the near side of the neck and the forearm disappears round "
        "the far side of the neck. The sleeve is under the jaw line, the chin rests on top of the bend of the elbow, the face is uncovered.\n"
        "SUPPORT HAND (the point of this picture): BEHIND Da Shan's head, Logan's other hand lies FLAT against the BACK of Da Shan's skull, palm on the buzz cut at ear height, fingers "
        "together pointing up, pushing the head FORWARD into the bend of the strangling arm. That hand's forearm (black sleeve) comes from the far side behind the head. The hand is "
        "on the BACK of the head, not on the top, not on the face.\n"
        "LOGAN'S HEAD is just behind and beyond Da Shan's head, forehead pressed against the back of his own support hand and the far side of Da Shan's head; we see Logan's face in "
        "profile to three-quarter, nose toward the viewer's right, so the cheek toward us is his RIGHT cheek: a red handprint on it, NO bruise on this side, blood from his nose, "
        "teeth gritted with blood on them, eyes screwed up with effort, NO glasses.\n"
        "DA SHAN: his face in profile is dark red going purple, eye bulging, mouth open gasping, veins on the temple; his near hand, huge and chalk-white, is clamped on the black "
        "sleeve under his chin, pulling down.\n"
        "COUNT: two people. Logan: two black-sleeved arms (one round the neck, one with its hand flat behind the head), two bare hands. Da Shan: one near maroon arm with a chalk-white "
        "hand on the sleeve (his far arm is hidden). No extra hands. ")
j('rnc_E', HEAD2 + MAN + "\n" + BG + " Blurred dark concrete behind.\n" + SIDE + END, [DS, LH, PR + 'rnc2/rnc2__side_right__mask.png'])
j('rnc_F', HEAD2 + "\n" + BG + " Blurred dark concrete behind.\n" + SIDE.replace("framed from Da Shan's chest up to above the two heads", "a CLOSE shot framed from Da Shan's collarbone "
  "up, the two heads filling the frame") + END, [DS, LH])

# ================================================================ the choke as a sequence: hand fight -> arm slides under the chin
j('seq_fight', HEAD2 + "\n" + BG + " Blurred dark concrete behind.\nImage: a close front view of Da Shan from the chest up, his face and chest toward the camera, still standing. Logan (the blond "
  "man) is on his back; we see Logan's head beside Da Shan's head on the RIGHT of the picture and one of Logan's arms. This is a HAND FIGHT, before any choke: Logan's black-sleeved arm "
  "has come over Da Shan's shoulder on the LEFT of the picture and lies across Da Shan's upper CHEST and collarbone, the bare hand reaching toward the right of the picture. It is NOT on "
  "the neck yet. Da Shan has TUCKED HIS CHIN hard down onto his chest (double chin squashed, jaw hiding his neck completely), shoulders shrugged up to his ears, and BOTH of his huge "
  "chalk-white hands are clamped on Logan's forearm and wrist, two hands on one arm, dragging it DOWN and away from his neck; chalk dust puffs off the grip. Da Shan's eyes look down "
  "at the arm, brows low: for the first time he looks worried. Logan's face: bruise by the eye on the viewer's right, a red handprint on each cheek, nosebleed, teeth gritted, eyes on "
  "the gap under the chin. COUNT: one black-sleeved arm of Logan's visible with one bare hand; two maroon arms of Da Shan's with two chalk-white hands, both on that sleeve. No other "
  "hands. " + END, [DS, LH])
j('seq_slide', HEAD2 + "\n" + BG + " Blurred dark background.\nImage: an extreme close-up, front three-quarter view, of Da Shan's jaw and neck, from his nose down to his collar. From behind him, "
  "a bare hand (Logan's, the blond man's, normal-sized, with a black hoodie cuff) is pressed flat on Da Shan's FOREHEAD at the top edge of the frame and has levered the big head BACK, "
  "so the chin has lifted and a gap has opened under the jaw. Into that gap, from the LEFT of the picture, slides Logan's other arm: the bony edge of the wrist and the black-sleeved "
  "forearm knifing in UNDER the chin, across the neck toward the right of the picture, skin of the jaw pushed up by it. One of Da Shan's huge chalk-white hands still claws at that "
  "sleeve from below but is slipping, leaving white chalk streaks on the black cloth. Da Shan's mouth is open in alarm, teeth showing; sweat. Behind his ear on the right of the picture, "
  "a little of Logan's dark-blond hair. COUNT: two bare normal-sized hands of Logan's at most (one on the forehead, one at the end of the sliding arm), one huge chalk-white hand. "
  "No extra hands. " + END, [DS, LH])

# ================================================================ single-subject fight inserts
j('ins_grit', STYLE + "\n" + LG + "\n" + LREF + "\n" + BG + "\nImage: an extreme CLOSE-UP of Logan's face, front view, filling the frame, straining with everything he has. His left cheek (on the "
  "viewer's right) is crushed against the back of a huge black buzz-cut head that fills the left edge of the frame (we see only the back of that head and a strip of maroon collar). "
  "Logan's teeth are GRITTED and bared, RED BLOOD on his teeth and gums, blood from both nostrils, split lower lip; eyes narrowed to fierce slits, blue irises, brows knotted, a vein "
  "on his temple, sweat. NO glasses. A red handprint on each cheek; the faded yellow-green bruise under HIS left eye (viewer's right). Black hoodie collar at the bottom. One face only. "
  + END, [LH])
j('ins_eyes', STYLE + "\n" + DASHAN + "\n" + DREF + "\n" + BG + "\nImage: an extreme CLOSE-UP, letterbox-wide, of Da Shan's EYES and heavy brow only, front view, filling the frame from temple to "
  "temple. His small sleepy eyes have snapped WIDE OPEN for the first time tonight: pupils tiny, looking sideways toward the viewer's right as far as they can, at something on his own "
  "back; one eyebrow up; a bead of sweat on the temple. Buzz-cut hairline at the top. No hands, no other person. " + END, [DS])
j('ins_feet', STYLE + "\n" + BG + "\nImage: a low floor-level close-up of two ENORMOUS feet in flat BLACK canvas slip-on shoes with thin white soles, below baggy MAROON tracksuit cuffs, "
  "running BACKWARDS at full tilt across stained concrete: seen side-on, the heels lead toward the viewer's LEFT, one foot planted hard and skidding with grey dust and grit bursting "
  "from under the sole, the other foot off the floor mid-stride. Hairline cracks in the concrete under the planted foot. Strong sense of weight and speed; the background garage is a "
  "streaked motion blur. Only the two feet and shins of one person; no other people. " + END, [DS])
j('ins_hook', STYLE + "\n" + BG + "\nImage: a close front view of a huge man's waist and upper thighs in a plain MAROON tracksuit (no face in frame, belly at the top, knees at the bottom). "
  "From behind him, a smaller man's two legs in plain BLACK sweatpants are clamped round his waist: on each side of the picture a black-clad thigh comes round the hip, the shin angles "
  "inward and down, and the foot (light-grey sock, plain WHITE running shoe, no stripes) is hooked with its HEEL dug into the INSIDE of the big man's thigh on that side, toes turned out. "
  "The two white shoes are APART, one inside each maroon thigh, NOT crossed and not touching. The maroon cloth is pulled into tight folds where the heels dig in; the big man's legs "
  "are staggering. Exactly two white shoes, two black legs; the big man's two maroon thighs. No hands. " + END, [DS, LH])
j('ins_grip', STYLE + "\n" + BG + "\nImage: an extreme close-up on the centre of a huge man's chest in a plain MAROON zip tracksuit (no faces in frame). Two normal-sized bare hands belonging "
  "to a man behind him are CLASPED TOGETHER palm to palm on the chest, fingers wrapped tight round each other, knuckles white, wrists in plain BLACK hoodie cuffs: one black sleeve comes "
  "down from the top-left corner (over the shoulder) and one comes up from the bottom-right corner (from under the armpit), like a car seatbelt. ONE enormous chalk-white hand, twice "
  "the size of the clasped hands, has grabbed the top wrist and is trying to tear the grip apart, thick fingers digging in, white chalk dust smearing onto the black cuff. The grip "
  "holds. Exactly three hands: two small clasped, one huge chalky. " + END, [DS, LH])
j('ins_run', HEAD2 + "\n" + BG + "\nImage: a WIDE shot seen exactly SIDE-ON, both figures full-length. At the far LEFT edge of the frame stands a big square raw-concrete PILLAR with a "
  "yellow-and-black band round its base. Da Shan, in profile FACING THE VIEWER'S RIGHT, is running BACKWARDS toward that pillar (moving to the left, back first), leaning back, one "
  "huge black shoe planted and the other off the floor, dust kicked up behind his heels, his back about two metres from the pillar. Logan rides on Da Shan's BACK like a backpack, "
  "between Da Shan and the pillar, also facing right: his near arm in a black sleeve over Da Shan's near shoulder and across the chest, his near leg in black sweatpants round Da "
  "Shan's waist with the white shoe in front of the near thigh, his head tucked tight beside and behind Da Shan's head, face turned down and braced, eyes shut, NO glasses, red "
  "handprint on the cheek toward us. Da Shan's near arm swings, huge chalk-white hand open. Cold tube light, the open concrete floor stretching to the right. COUNT: two people; "
  "Logan's one near arm and one near leg visible (far limbs hidden); Da Shan's two legs and near arm. No extra limbs. " + END, [DS, LH, SZ])
j('ins_duck', HEAD2 + "\n" + BGP + "\nImage: a dynamic medium shot of Logan alone in frame, DUCKING under a giant open-hand slap. Logan is low: knees bent deep, hips dropped, back flat, head "
  "pulled down between his shoulders, stepping forward toward the viewer's RIGHT; his body in three-quarter view with his nose toward the viewer's right, eyes up and locked on his "
  "target off-screen right, mouth shut, NO glasses, red handprint on the cheek toward us (his RIGHT cheek, no bruise on this side), nosebleed. Both of his hands are open, reaching "
  "forward and up toward the right. ABOVE his head, crossing the whole top of the frame from right to left, sweeps an ENORMOUS forearm in a maroon sleeve ending in a huge open "
  "CHALK-WHITE palm that has just missed the top of his hair by a finger-width; a trail of white chalk dust and bold motion streaks follow the hand; a few strands of his hair are "
  "blown flat by it. Only that one giant arm of the other man is in frame. Exactly one whole person (Logan: two arms, two legs) plus one giant arm. " + END, [DS, LH])

# ================================================================ ARM DRAG (technique.md section 1)
DRAG = ("Image: a full-body two-person wrestling moment (an ARM DRAG), both figures head to shoes inside the frame, camera at chest height in FRONT of Da Shan.\n"
        "DA SHAN stands a little right of centre, chest FACING THE CAMERA. He has thrown a huge open-hand slap with his RIGHT arm (the arm attached to the shoulder on the VIEWER'S LEFT) "
        "and MISSED: that arm has swung across the front of his own chest toward the viewer's right, elbow bent, the huge chalk-white palm ending past his far shoulder in empty air with "
        "a puff of chalk. He is pulled off balance, tipping forward and toward the viewer's left, his head turning to look for Logan, surprised. His LEFT arm (viewer's right) is out for balance.\n"
        "LOGAN has CHANGED LEVEL: he is LOW, knees bent deep, hips under him, his head at the height of Da Shan's RIBS, well BELOW Da Shan's armpit, tucked tight against the back of Da "
        "Shan's right shoulder blade. He is at Da Shan's RIGHT side (the VIEWER'S LEFT of Da Shan) and already half BEHIND him. Logan is in profile, nose toward the viewer's right.\n"
        "Logan's RIGHT hand (his near hand) is CUPPED round the BACK of Da Shan's right upper arm just above the elbow (the triceps), fingers hooked over the maroon sleeve, PULLING that "
        "arm across and past himself. Logan's LEFT arm reaches round BEHIND Da Shan's waist (it disappears behind the maroon jacket at the small of the back; its hand is hidden). "
        "Logan's outside foot has stepped deep behind Da Shan's right heel; his other foot drives off the floor. We see the RIGHT side of Logan's face: red handprint on the cheek, "
        "nosebleed, NO bruise on this side, NO glasses, jaw set.\n"
        "COUNT: exactly two people. Da Shan: TWO arms (right arm across his own chest with ONE of Logan's hands on the back of it; left arm out). Logan: TWO arms (right hand on the "
        "triceps, left arm round behind the waist). FOUR legs, all feet on the floor. No extra hands. Everything grounded. ")
j('drag_B', HEAD2 + " The third attached image shows the two of them side by side for scale." + MAN + "\n" + BGP + "\n" + DRAG + END, [DS, LH, SZ, PR + 'arm_drag2/arm_drag2__front__mask.png'])
j('drag_C', HEAD2 + " The third attached image shows the two of them side by side for scale.\n" + BGP + "\n" + DRAG.replace("camera at chest height in FRONT of Da Shan",
  "camera LOW at knee height in front of Da Shan and a little to the viewer's left, looking up, so the giant towers and Logan's bent knees are in the foreground") + END, [DS, LH, SZ])
j('drag_D', STYLE + "\nThe FIRST attached image is a drawing of a wrestling arm drag. " + SAME.replace("by the eye on the viewer's right of his face", "(he is in profile here, so only the red handprint "
  "and nosebleed show)") + " Same camera, same giant, same giant's arms (one swung across his chest with the chalk puff, one out), same pillar and floor.\nCHANGE ONLY THE BLOND MAN so the technique reads as "
  "a real arm drag with a LEVEL CHANGE: he is now much LOWER, knees bent deep, hips dropped, his head at the height of the giant's RIBS and tucked against the back of the giant's "
  "shoulder blade on the left of the picture; he has stepped half BEHIND the giant. ONE of his hands (the near one) is cupped round the back of the giant's upper arm just above the "
  "elbow, pulling it across; his OTHER arm reaches round behind the giant's waist and its hand is hidden behind the maroon jacket. His front foot is planted deep behind the giant's "
  "heel. COUNT: the blond man has exactly two arms and two legs; the giant exactly two arms and two legs. " + END, [G + 'arm_drag.png', DS, LH])

# ================================================================ BACK TAKE (technique.md section 2)
j('back_B', STYLE + "\nThe FIRST attached image is a drawing of a wrestling back take (the blond man rides on the giant's back like a backpack, seatbelt grip, both legs hooked round the waist). "
  + SAME + " Same camera, same full-body framing, same pillar. KEEP EXACTLY the blond man's two arms (one black sleeve over the giant's shoulder on the left of the picture, one under "
  "the armpit on the right, two hands clasped palm to palm on the chest), his two legs and white shoes (one in front of each thigh, apart, not crossed) and his head beside the giant's "
  "head on the right of the picture.\nCHANGE THE ENERGY ONLY: the giant is now STAGGERING and fighting: his knees buckle a little under the weight, his body twists, his low hand (left of "
  "the picture) has come up and GRABBED the clasped hands on his chest with its huge chalk-white fingers, trying to break the grip; his other arm still reaches back overhead. His face: "
  "eyes wide, teeth showing, the first real alarm. The blond man's face: teeth gritted with blood on them, eyes fierce, cheek jammed against the giant's head, clinging on with "
  "everything. Dust at the giant's shuffling feet. COUNT: four arms, four hands, four legs, no extras. " + END, [G + 'back_take.png', DS, LH])
j('back_C', HEAD2 + " The third attached image shows the two of them side by side for scale.\n" + BGP + "\nImage: a full-body two-person wrestling moment seen from BEHIND and to one side (a rear "
  "three-quarter view): we look at the BACKS of both men. DA SHAN stands with his broad back toward the camera, feet wide, staggering. LOGAN is climbing onto Da Shan's back like a "
  "BACKPACK, his own back toward the camera, chest glued to Da Shan's upper back, hips tight to the big man's lower back. Logan's two arms go round Da Shan's upper body: one over a "
  "shoulder, one under the other armpit (the hands are out of sight in front). Logan's two legs wrap round Da Shan's waist from behind, knees wide, the shins disappearing round the "
  "front of the hips (hooks in); the white soles are not visible from here. Logan's head is tucked tight beside Da Shan's head on the right of the picture, low, hidden from slaps. "
  "Da Shan's two huge arms flail: one reaches back over his own shoulder groping for Logan with a chalk-white hand, the other swings wide. Da Shan's head is turned in profile toward "
  "the right of the picture, eye wide. Dust at his feet. COUNT: two people, four arms, four legs (Logan's two legs round the waist, Da Shan's two legs standing). No extras. " + END, [DS, LH, SZ])
j('back_D', HEAD2 + " The third attached image shows the two of them side by side for scale." + MAN + "\n" + BGP + "\nImage: a full-body two-person wrestling moment, camera in FRONT of Da Shan and "
  "slightly to the viewer's left, both figures inside the frame from above the heads to Da Shan's shoes. This is the instant Logan gets his HOOKS IN. DA SHAN stands, chest to the camera, "
  "bent a little forward under the weight, knees flexed, feet wide. LOGAN is on his back like a backpack, chest glued to Da Shan's upper back.\n"
  "SEATBELT: Logan's RIGHT arm comes OVER the top of Da Shan's RIGHT shoulder (the shoulder on the VIEWER'S LEFT) and runs diagonally down the chest; Logan's LEFT arm comes UNDER Da "
  "Shan's LEFT armpit (VIEWER'S RIGHT), across the ribs; the two hands are locked palm to palm in the centre of the chest. To leave the armpit open, Da Shan's left arm (viewer's right) "
  "is raised, elbow high, hand reaching back over his head for Logan.\nHOOKS: Logan's two legs in black sweatpants come round Da Shan's waist from behind; each white shoe is hooked "
  "with its heel inside Da Shan's thigh on the same side; the feet are apart, NOT crossed.\nHEADS: Logan's head is tight beside Da Shan's head on the VIEWER'S RIGHT (Da Shan's left "
  "side, the under-arm side), cheek to ear, teeth gritted, blood on them, bruise by the eye on the viewer's right of his face, handprint on each cheek, NO glasses. Da Shan's eyes are "
  "wide, looking sideways at him, mouth open. Da Shan's right hand (viewer's left) claws at the clasped hands on his chest.\nCOUNT: two people, FOUR arms, FOUR hands, FOUR legs, each "
  "attached to the correct body; no extras. " + END, [DS, LH, SZ, PR + 'back_take/back_take__front_right__mask.png'])

# ================================================================ second pass: fix ONE thing per edit of the previous try (skill lesson)
C_ = G + 'cand/'
K['rnc_E2'] = dict(K['rnc_E'], out=C_ + 'rnc_E2.png')                       # first try was refused by the input filter; identical text passed as rnc_F
j('rnc_G', STYLE + "\nThe FIRST attached image is an almost-finished drawing of a sport-grappling hold (a rear naked choke, as in judo). " + SAME + " Same camera, same framing, same two heads, "
  "same blond man's gripping hand on the right of the picture, same fingertips behind the big man's ear on the left.\nCHANGE ONLY THE BIG MAN'S TWO HANDS so that the bend of the black-sleeved "
  "arm under his chin can be seen: BOTH of his huge chalk-white hands now grip the black sleeve on the RIGHT half of the picture only (one near the blond man's wrist, one beside it), "
  "pulling it down. The CENTRE of the picture under the big man's chin is now uncovered and shows the black sleeve bent in a tight V: the point of the ELBOW sits exactly under the "
  "middle of his chin, aimed at the camera and down his breastbone; the sleeve hugs both sides of his neck. Also: the big man's face is flushed DARK RED, a vein on his forehead, eyes "
  "wide. COUNT: two huge chalk-white hands, one bare normal hand of the blond man gripping at the right, fingertips of his other hand behind the ear at the left. No extra hands. " + END,
  [C_ + 'rnc_D.png', DS, LH])
j('rnc_H', STYLE + "\nThe FIRST attached image is an almost-finished side-view drawing of a sport-grappling hold (a rear naked choke, as in judo). " + SAME.replace("yellow-green old bruise by the eye on the "
  "viewer's right of his face", "no bruise visible on this side") + " Same camera, same framing, same faces, same black-sleeved arm under the big man's chin, same big chalk-white hand pulling at it.\n"
  "CHANGE ONLY THE HAND ON THE BACK OF THE BIG MAN'S HEAD: move it LOWER. The bare hand now lies flat on the BACK of the skull at EAR height, the heel of the palm near the nape of "
  "the neck and the fingertips ending below the top of the head, so the whole crown of the buzz cut is uncovered. Its wrist goes into a black sleeve that comes from BEHIND the big "
  "man's head, from the far side (a separate forearm from the arm under the chin). The blond man's forehead presses against the back of that hand. Exactly five fingers. COUNT: the "
  "blond man's two black-sleeved arms (one under the chin, one behind the head) and one visible bare hand; one huge chalk-white hand. " + END, [C_ + 'rnc_F.png', DS, LH])
j('seq_slide2', STYLE + "\nThe FIRST attached image is a close-up from a wrestling scene. Redraw it exactly: same big man's face tipped back with his mouth open, same maroon jacket, same black-sleeved "
  "forearm sliding in under his chin from the lower left, same huge chalk-white hand clawing at that sleeve, same lighting, same tuft of dark-blond hair behind his shoulder on the "
  "right.\nCHANGE ONLY THE HAND ON HIS FOREHEAD: it now comes from the RIGHT side of the picture. The bare hand lies flat across his forehead with the fingers pointing to the LEFT "
  "of the picture, and its wrist and black sleeve run off to the RIGHT, passing just above the tuft of blond hair, as if the blond man behind him is reaching round the far side "
  "of the head. There is NO arm or sleeve in the upper-left of the picture any more: that corner shows only the dark garage ceiling. Exactly five fingers. " + END, [C_ + 'seq_slide.png', DS])
j('ins_run2', STYLE + "\nThe FIRST attached image is a wide side-on drawing: a giant in a maroon tracksuit with a blond man in black riding on his back like a backpack, beside a concrete pillar at the "
  "left edge. Redraw it exactly: same garage, same pillar at the left edge, same two characters, same riding position, same arms.\nCHANGE ONLY THE GIANT'S LEGS AND LEAN so he is "
  "clearly running BACKWARDS toward the pillar on the left: his whole body LEANS BACK toward the left (shoulders further left than his hips), his chin up; his REAR leg (the one nearer "
  "the pillar) reaches back to the left with the HEEL about to strike the floor, his front leg pushes off on its toes at the right; dust and grit are kicked forward to the RIGHT of his "
  "feet, and a few motion streaks trail to the RIGHT of his body. His back and the man on it are now only one stride from the pillar. COUNT: the giant's two legs, the blond man's "
  "one visible leg round the waist. " + END, [C_ + 'ins_run.png', DS])

# ---- third pass (owner's note on H): the support forearm lies HORIZONTAL behind the head, hand flat, fingers pointing ACROSS, never up
SAMEH = ("\nThe FIRST attached image is an almost-finished side-view drawing of a sport-grappling hold (a rear naked choke, as in judo). Redraw it exactly: same camera, same framing, "
         "same two characters and faces, same black-sleeved arm under the big man's chin, same big chalk-white hand pulling at that sleeve, same garage. No bruise visible on this side.\n")
HORIZ = ("In the first image the blond man's bare hand on the back of the big man's head stands UPRIGHT with the fingers pointing UP. That is wrong. REMOVE that upright hand completely. ")
j('rnc_I', STYLE + SAMEH + "CHANGE ONLY THE HAND BEHIND THE BIG MAN'S HEAD. " + HORIZ +
  "Instead draw the blond man's second forearm lying HORIZONTAL, level with the big man's ear: a black sleeve that enters from the LEFT of the picture, passes in front of the blond "
  "man's mouth and chin, and runs straight to the RIGHT across the back of the big man's skull. At the end of that sleeve his bare hand lies FLAT on the back of the skull, palm on "
  "the head, the FINGERS HORIZONTAL and pointing to the RIGHT of the picture, the fingertips ending just behind the big man's ear; the thumb lies along the top edge of the hand. "
  "The back of the hand faces the blond man, whose forehead and nose press down onto his own wrist. No finger points upward, nothing touches the top of the head: the whole crown "
  "of the buzz cut is bare. Exactly five fingers. COUNT: the blond man's two black-sleeved forearms, both horizontal and parallel (one under the chin, one behind the head at ear "
  "height) and one visible bare hand; one huge chalk-white hand. " + END, [C_ + 'rnc_H.png', DS, LH])
j('rnc_J', STYLE + SAMEH + "CHANGE ONLY THE HAND BEHIND THE BIG MAN'S HEAD. " + HORIZ +
  "Instead the blond man's second arm crosses BEHIND the big man's head from the far side toward the camera: only its end shows. His bare hand lies flat across the BACK of the big "
  "man's skull at ear height like a horizontal blade: we see the back of the hand, knuckles in a level row, the four fingers lying side by side HORIZONTALLY and wrapping round the "
  "curve of the skull toward the camera, the fingertips ending just behind the big man's near ear. A short piece of black sleeve at the wrist disappears behind the head. The blond "
  "man's forehead is pressed hard against the back of that hand, his face tucked down behind it, eyes shut with effort. No finger points upward; nothing is on top of the head. "
  "Exactly four fingers and a thumb. COUNT: one bare hand of the blond man (horizontal, behind the head), one black sleeve under the chin, one huge chalk-white hand. " + END,
  [C_ + 'rnc_H.png', DS, LH])
j('rnc_K', STYLE + "\nImage: a sport-grappling hold (a rear naked choke, as in judo) seen from BEHIND AND ABOVE, a rear three-quarter view over the big man's RIGHT shoulder, framed from the "
  "shoulders up. The FIRST attached image is the big man (Da Shan: huge, buzz cut, maroon tracksuit); the SECOND is the blond man (black hoodie, no glasses, nosebleed, a red handprint "
  "on his cheek). The big man stands with his back three-quarters to us, his face turned away to the upper right so we see the back of his buzz-cut head, his right ear and a sliver of "
  "his dark red cheek. The blond man clings to his back, his head pressed tight against the LEFT side of the big man's head (the far side, toward the left of the picture), teeth "
  "gritted.\nTHE ARMS, two black sleeves: (1) the blond man's RIGHT arm goes over the big man's right shoulder (the near one) and disappears round the FRONT of the neck under the chin. "
  "(2) His LEFT forearm lies HORIZONTAL across the BACK of the big man's head at ear height: the sleeve enters from the LEFT of the picture and runs to the right, and the bare hand "
  "at its end lies FLAT on the back of the skull, FINGERS HORIZONTAL pointing to the RIGHT of the picture toward the big man's right ear, thumb along the top edge. The left elbow "
  "sticks out to the left at ear height. No finger points upward and nothing is on top of the head. One huge chalk-white hand of the big man reaches up and claws at the sleeve under "
  "his own chin. Dim underground garage, cold blue light, sweat. COUNT: the blond man's two arms and ONE visible bare hand (five fingers); one chalk-white hand. " + END, [DS, LH])

j('knees_B', STYLE + "\nThe FIRST attached image is a finished drawing: a huge man in a maroon tracksuit sinking, eyes closing, with a blond man in a black hoodie on his back holding a "
  "sport-grappling hold (a rear naked choke, as in judo). Redraw it exactly: same camera, same framing, same garage and light, same two faces and expressions, same injuries on the "
  "blond man (nosebleed, red handprint on his cheek), same position of the two heads.\nCHANGE ONLY THE BLOND MAN'S ARMS so the hold is the same one as in the earlier shots: "
  "ONE black-sleeved arm wraps the front of the big man's neck, bent in a tight V with the point of the ELBOW exactly under the middle of the big man's chin; its hand ends on the "
  "RIGHT of the picture gripping the blond man's own other upper arm (black sleeve). His OTHER forearm is folded BEHIND the big man's head, horizontal, so it is hidden by the head: "
  "all that shows of it is four fingertips, side by side, coming round from behind the big man's ear on the LEFT of the picture. There are NO clasped hands in front of the collar "
  "any more and no hand on the chest. The big man's own arms hang down, limp. COUNT: one black sleeve V under the chin, one bare hand of the blond man gripping his own sleeve at "
  "the right, four fingertips behind the ear at the left. No other hands. " + END, [G + 'knees.png', DS, LH])

if __name__ == '__main__':
    name, keys = sys.argv[1], sys.argv[2].split(',')
    q = sys.argv[3] if len(sys.argv) > 3 else None
    jobs = [dict(K[k], **({'quality': q} if q else {})) for k in (K if keys == ['all'] else keys)]
    json.dump(jobs, open(S + 'scripts/jobs_' + name + '.json', 'w'), indent=1, ensure_ascii=False)
    print('jobs_' + name + '.json', len(jobs))
