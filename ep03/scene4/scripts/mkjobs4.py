# Ep03 scene 4 ("Just wrestling") keys + mouth edits.  usage: mkjobs4.py <name> key,key,...  -> jobs_<name>.json  (prompts written to prompts/)
# Character wording comes from ep03/ref/scripts/mkjobs.py (the shared reference sheets); pose guides from this scene's poseref/ (Blender mannequins).
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep03/scene4/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep03/ref/'; PR = S + 'poseref/renders/'
ns = {'sys': type('x', (), {'argv': ['x', 'dashan']})()}
src = open(REF + 'scripts/mkjobs.py').read().split('\nK = {}')[0].replace('import sys, json', 'import json')
exec(src, ns)
STYLE, NOTEXT, LOGAN, EYE3, OUTFIT3, GL_OFF, HURT, DASHAN, AGUN, GARAGE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EYE3', 'OUTFIT3', 'GL_OFF', 'HURT', 'DASHAN', 'AGUN', 'GARAGE'))
ns1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns1)
DUO = ns1.get('DUO', '')
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high', name=None):
    pn = (name or out).replace('.png', '.txt')
    open(P + pn, 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + pn, 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LH = REF + 'logan_ep03_hurt.png'; DS = REF + 'dashan.png'; SZ = REF + 'dashan_size.png'; GA = REF + 'garage.png'; AG = REF + 'agun.png'
SP = R + 'ep01/gen/sheet_spies.png'
LG = LOGAN + EYE3 + "\n" + OUTFIT3[1:] + GL_OFF + HURT
LREF = ("The attached Logan sheet shows his exact look tonight (face, hair, NO glasses, nosebleed, a red handprint on each cheek, faded yellow-green bruise by "
        "his left eye, black hoodie, black sweatpants tucked into grey socks, plain white shoes): keep him identical.")
DREF = ("The attached Da Shan sheet shows his exact design (buzz cut, heavy calm face, enormous barrel build, plain maroon zip tracksuit, flat black "
        "shoes, huge chalk-white palms): keep him identical.")
SCALE = (" SCALE: Da Shan is a giant (about 211 cm) and Logan is 178 cm: standing side by side, the top of Logan's head reaches only Da Shan's collarbone; "
         "Da Shan is about twice as wide as Logan and each of his hands is bigger than Logan's face.")
BG = ("Setting: the underground parking garage from the attached garage image, at night: raw concrete, a low ceiling with pipes, weak COLD blue-green "
      "tube light, deep blue shadows. It is DIM and STILL: NO orange light, NO blinking lights, no glow of any gold colour.")
BGP = BG + (" Behind the figures, a few metres back and in soft focus, stands the big square raw-concrete PILLAR with the yellow-and-black diagonal band "
            "around its base, with dark concrete wall beyond it. No cars in this shot.")
MAN = (" The LAST attached image is a simple 3D mannequin POSE GUIDE for this exact moment: the BLUE mannequin is Logan and the RED mannequin is Da Shan; "
       "on each mannequin the lighter limbs (cyan / orange / pink / periwinkle) are LEFT limbs and the darker limbs (navy / maroon / purple / crimson) are "
       "RIGHT limbs. Take ONLY the pose from it: where each limb goes, which limb is in front, and the camera angle. Do NOT copy its colours, its thin "
       "doll proportions or its blank faces: draw the two real characters from their sheets, with Da Shan's enormous bulk and Logan's normal build.")
GROUND = "Everything is grounded: feet flat on the concrete, hands pressing or gripping what they touch, nothing floating. Correct anatomy, exactly five fingers on every visible hand."
NOGOLD = " No glasses on anyone. No hologram, no glowing device, no screens."
K = {}
# ---------------------------------------------------------------- row 1
K['disc'] = j('disc.png', STYLE + "\n" + BG + "\n"
   "Image: a low close-up insert, camera a hand's width above the stained concrete floor. In the centre of the frame lies a small CRUSHED gadget: a "
   "palm-sized gold disc that used to be a little ribbed paper-lantern-shaped device, now squashed completely FLAT like a stepped-on bottle cap, its "
   "thin gold ribs splayed and bent outward, its small black cap cracked, a few tiny gold fragments beside it. It is DEAD: no glow, no light, dull "
   "gold under the cold light, a small hard shadow under it. Around it: wet grey concrete, an oil stain, a faded plain yellow painted line. In the "
   "blurred background, far away, the dark shapes of the garage. No people, no hands, no feet. " + NOTEXT, [R + 'ep01/gen/prop_lantern.png', GA])
K['phone'] = j('phone.png', STYLE + "\n" + BG + "\n"
   "Image: a low close-up insert at floor level. A plain black SMARTPHONE lies flat on its back on the stained concrete floor beside the bottom of a "
   "dark-blue car's front TYRE (only the lower part of the black rubber tyre and a little dark-blue bodywork are in frame, at the right edge; no wheel "
   "emblem, no badge). The phone's screen is DEAD and completely BLACK, smashed: a web of white cracks spreading from a heel-shaped dent near the "
   "middle of the glass, a few tiny glass crumbs on the concrete. Nothing is displayed on the screen, no light from it. Cold dim light, a small hard "
   "shadow. The phone is a generic invented design with no logo. No people, no hands, no feet. " + NOTEXT, [GA])
K['wipe'] = j('wipe.png', STYLE + "\n" + LG + "\n" + LREF + "\n" + BG + " Background in soft focus: dark concrete wall and floor only, no cars.\n"
   "Image: a medium close shot (chest up) of Logan getting up off the garage floor: he is on one knee, body turned three-quarters toward the viewer's "
   "LEFT (his nose points to the viewer's left), eyes locked on someone much taller off-screen to the left, looking UP at them, jaw set, tired but done "
   "being scared. He is WIPING the blood off his mouth with the BACK of his LEFT hand: his left forearm is raised across in front of his chin, the back "
   "of the left hand dragging across his lower lip, leaving a red SMEAR across the back of the hand and along his jaw. His RIGHT arm hangs down, the "
   "right shoulder clearly lower than the left. Face: NO glasses; nosebleed from both nostrils; split lower lip; the red handprint and the faded "
   "yellow-green bruise on his LEFT cheek and eye (the side toward the camera); the edge of the second red handprint just visible on the far right "
   "cheek. Mouth closed. Exactly one person, exactly two arms, five fingers on the visible hand. " + NOGOLD + " " + NOTEXT, [LH, GA])
K['stance'] = j('stance.png', STYLE + "\n" + LG + "\n" + LREF + "\n" + BG + " Behind him in soft focus: the beige-tan boxy sedan parked nose-out with its "
   "windscreen cracked in a web (no badge, no brand shape, completely blank number plate) and dark concrete wall.\n"
   "Image: a full-body shot of Logan alone, head to shoes inside the frame, standing on the open concrete floor on the RIGHT half of the frame, his body "
   "turned three-quarters toward the viewer's LEFT (nose pointing to the viewer's left), facing an opponent who is off-screen to the left. He is in a low "
   "WRESTLING STANCE: feet a little wider than his shoulders and staggered, KNEES BENT, hips back, back flat and leaning slightly forward, head up, both "
   "HANDS OPEN and held LOW in front of his thighs, palms half turned in, fingers relaxed, elbows in close to his ribs. His RIGHT shoulder is injured and "
   "sits clearly LOWER than his left, the right arm a little closer to his body. Expression: calm, focused, eyes up under his brows. Face: NO glasses, "
   "nosebleed, split lower lip, red handprint and faded yellow-green bruise on his LEFT cheek (toward the camera), blood smeared along his jaw. The grey "
   "socks over the tucked-in black pant cuffs are visible. The left half of the frame is empty dim garage floor. Exactly one person, two arms, two legs. "
   + GROUND + NOGOLD + " " + NOTEXT, [LH, GA])
# ---------------------------------------------------------------- row 2
K['windup'] = j('windup.png', STYLE + "\n" + DASHAN + "\n" + DREF + "\n" + BG + " Behind him in soft focus: the big square concrete pillar with the "
   "yellow-and-black band at its base and dark concrete wall. No cars.\n"
   "Image: a dramatic LOW-ANGLE shot (camera near the floor looking up) of Da Shan alone, from the knees up, filling the frame. His body faces "
   "three-quarters toward the viewer's RIGHT, where his opponent stands off-screen. He is WINDING UP the biggest open-hand SLAP of his life: his RIGHT "
   "arm (the arm nearer the camera, on the viewer's left) is drawn ALL THE WAY BACK behind him and high, elbow bent, the enormous RIGHT hand wide OPEN "
   "at the far left of the frame, palm facing forward toward the viewer's right, fingers spread, the palm and fingers WHITE with chalk and a thin trail "
   "of white chalk dust hanging in the air behind it. His torso is twisted back with the wind-up, his LEFT arm (far side) reaching forward for balance, "
   "left hand open. His weight is on his back foot. His face is CALM and patient, eyes half closed, looking down toward the right at his small "
   "opponent, mouth closed: he is not angry. Exactly one person, exactly two arms, five thick fingers on each hand. " + NOGOLD + " " + NOTEXT, [DS, GA])
# ---------------------------------------------------------------- row 3: arm drag (entry frame)
ARMDRAG = (
   "Image: a full-body two-person wrestling moment, both figures head to shoes inside the frame, camera at chest height straight in FRONT of Da Shan.\n"
   "DA SHAN stands a little right of centre with his body FACING THE CAMERA. He has just thrown a huge open-hand slap with his RIGHT arm (the arm that "
   "starts at the shoulder on the VIEWER'S LEFT) and MISSED. That right arm has swung all the way ACROSS the front of his own chest toward the viewer's "
   "right: upper arm pointing forward and across, elbow bent, the forearm and the huge open chalk-white palm ending at the far right of his chest, the "
   "palm hitting only EMPTY AIR, with a small puff of white chalk dust. His LEFT arm (viewer's right) hangs out from his side for balance, hand open. "
   "His face is turned to the front, surprised, eyebrows up, looking at the empty place where Logan was a moment ago.\n"
   "LOGAN has DUCKED UNDER that swinging arm and now stands close at Da Shan's RIGHT side, which is the VIEWER'S LEFT of Da Shan, slightly BEHIND Da "
   "Shan's right shoulder. Logan is seen in PROFILE facing the viewer's RIGHT (toward Da Shan's flank), knees bent in a low wrestler's stance, back "
   "foot driving. BOTH of Logan's arms reach up and forward, and BOTH of Logan's HANDS are planted flat, one beside the other, on the BACK of Da Shan's "
   "RIGHT UPPER ARM (the triceps, the stretch of maroon sleeve between Da Shan's right shoulder and right elbow), PUSHING that arm across Da Shan's own "
   "chest. Logan's two forearms are roughly parallel, elbows bent, shoulders driving in. Because Logan is in profile with his nose to the viewer's "
   "right, we see the RIGHT side of his face: the red handprint on his right cheek, blood under his nose and on his lip, eyes focused on the arm, NO "
   "glasses, mouth closed. His right shoulder (the near one) sits low.\n"
   "COUNT EVERY LIMB: exactly two people. Da Shan has exactly TWO arms: (1) his RIGHT arm, swung across his own chest, with Logan's two hands on the "
   "back of its upper part; (2) his LEFT arm, out at his other side. Logan has exactly TWO arms, both reaching to Da Shan's right upper arm, each ending "
   "in exactly one hand that lies on the maroon sleeve. FOUR arms and FOUR hands in total, every arm attached to the correct shoulder, no extra hands. "
   "FOUR legs in total, all four feet on the concrete floor: Da Shan's two legs standing wide, Logan's two legs bent beside Da Shan's right leg.")
K['arm_drag'] = j('arm_drag.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + " The third attached image shows the two of them "
   "side by side for scale." + MAN + "\n" + BGP + "\n" + ARMDRAG + " " + GROUND + NOGOLD + " " + NOTEXT, [DS, LH, SZ, PR + 'arm_drag/arm_drag__front__mask.png'])
# ---------------------------------------------------------------- row 4: back take (seatbelt, hooks in)
BACKTAKE = (
   "Image: a full-body two-person wrestling moment, both figures inside the frame from Da Shan's head to his shoes, camera at chest height in FRONT of "
   "Da Shan and slightly to the viewer's left of him (a three-quarter front view).\n"
   "DA SHAN STANDS upright in the centre, feet wide apart, knees slightly bent under the extra weight, his chest and belly FACING THE CAMERA.\n"
   "LOGAN is riding on Da Shan's BACK like a BACKPACK (the wrestling position called a back take), his chest glued to Da Shan's upper back. Most of "
   "Logan's body is hidden behind Da Shan's huge torso; what we see of Logan is his head, his two arms on Da Shan's chest and his two legs round Da "
   "Shan's waist.\n"
   "SEATBELT GRIP (arms): Logan's RIGHT arm comes from behind OVER THE TOP of Da Shan's RIGHT shoulder (the shoulder on the VIEWER'S LEFT) and runs "
   "diagonally DOWN across Da Shan's chest. Logan's LEFT arm comes from behind UNDER Da Shan's LEFT ARMPIT (on the VIEWER'S RIGHT) and runs diagonally "
   "UP across the chest. Logan's two hands meet and are CLASPED TOGETHER, palm to palm, in the CENTRE of Da Shan's chest on the maroon jacket, like a "
   "car seatbelt running from the right shoulder to the left ribs. Black hoodie sleeves on both arms.\n"
   "HOOKS (legs): BOTH of Logan's legs wrap around Da Shan's waist from behind. Logan's RIGHT thigh comes round Da Shan's right hip (viewer's left) and "
   "Logan's LEFT thigh comes round Da Shan's left hip (viewer's right). Each shin then turns inward and downward in front of Da Shan's hip, and each foot "
   "(grey sock, white shoe) is tucked with its HEEL HOOKED against the INSIDE of Da Shan's thigh on that same side: right heel inside the right thigh, "
   "left heel inside the left thigh. The two feet are APART, one inside each thigh, with Da Shan's body between them: the feet and ankles are NOT "
   "crossed and do NOT touch each other.\n"
   "HEADS: Logan's head is tight beside Da Shan's head on Da Shan's RIGHT side (viewer's left), his chin over Da Shan's right shoulder, face toward the "
   "camera, determined, NO glasses, nosebleed, split lip, a red handprint on each cheek, faded yellow-green bruise by his left eye (viewer's right side "
   "of his face). Da Shan has turned his head to look BACK over his own RIGHT shoulder (toward the viewer's left) at Logan: surprised, eyebrows raised, "
   "mouth a little open, still not angry.\n"
   "DA SHAN'S ARMS: his RIGHT arm (viewer's left) is bent with the big chalky hand raised open near the clasped hands on his chest, fingers spread, not "
   "yet gripping anything; his LEFT arm (viewer's right) is out to the side, hand open, confused.\n"
   "COUNT EVERY LIMB: exactly two people. Logan has exactly TWO arms (right arm over Da Shan's right shoulder, left arm under Da Shan's left armpit, "
   "ending in two clasped hands on the chest) and exactly TWO legs (one round each side of Da Shan's waist, one white shoe inside each of Da Shan's "
   "thighs). Da Shan has exactly TWO arms and exactly TWO legs, both of his feet flat on the floor. FOUR arms and FOUR legs in total, each attached to "
   "the correct body, no extra hands or feet.")
K['back_take'] = j('back_take.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + " The third attached image shows the two of "
   "them side by side for scale." + MAN + "\n" + BGP + "\n" + BACKTAKE + " " + NOGOLD + " " + NOTEXT, [DS, LH, SZ, PR + 'back_take/back_take__front__mask.png'])
# ---------------------------------------------------------------- row 5: the pillar
K['pillar'] = j('pillar.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + "\n" + BG + "\n"
   "Image: seen exactly SIDE-ON (a profile view), from the knees up. At the LEFT edge of the frame is the flat face of the big square raw-concrete PILLAR "
   "(yellow-and-black band low at its base, mostly out of frame). Da Shan has run BACKWARDS and SLAMMED the man on his back into it.\n"
   "From left to right: the pillar; then LOGAN, his BACK flat against the concrete, which has CRACKED in a spider-web of fracture lines radiating from "
   "behind his shoulders, with grey concrete DUST and small chips bursting out around him; then DA SHAN, whose broad BACK is pressed against Logan's "
   "chest, crushing him against the pillar. Both men face the viewer's RIGHT, in profile. Da Shan stands leaning back into the pillar, feet braced "
   "out in front of him.\n"
   "Logan is STILL ATTACHED like a backpack: his near (RIGHT) arm, in its black hoodie sleeve, still comes over Da Shan's near (right) shoulder and down "
   "across Da Shan's chest, and his near (RIGHT) leg is still wrapped round Da Shan's waist with the white shoe hooked in front of Da Shan's near thigh. "
   "His far arm and far leg are hidden behind Da Shan's body. Logan's head is beside and behind Da Shan's head, tipped back against the concrete, face "
   "in profile (nose to the viewer's right, so we see his RIGHT cheek with its red handprint): eyes squeezed shut in PAIN, teeth clenched and bared, "
   "BLOOD ON HIS TEETH and running from his nose, NO glasses. He has not let go.\n"
   "Da Shan's face, in profile, is calm with effort; his near (right) arm is bent, his huge chalky hand pulling at the black sleeve on his chest.\n"
   "COUNT: exactly two people. Visible: Logan's one near arm and one near leg, Da Shan's near arm (and his far arm partly visible beyond his chest) and "
   "his two standing legs. No extra limbs, no third hand. " + NOGOLD + " " + NOTEXT, [DS, LH, SZ, GA])
# ---------------------------------------------------------------- row 6: rear naked choke (locked frame)
RNC = (
   "Image: a two-person wrestling moment framed from Da Shan's KNEES up to above his head, camera in FRONT of Da Shan at about his chest height, a "
   "front view with Da Shan's face and chest toward the camera.\n"
   "DA SHAN is still STANDING, feet wide (his lower legs leave the bottom of the frame). LOGAN is still on Da Shan's BACK like a backpack, with BOTH LEGS "
   "wrapped round Da Shan's waist from behind and each white shoe hooked with its heel on the INSIDE of Da Shan's thigh on the same side (right foot "
   "inside the right thigh on the viewer's left, left foot inside the left thigh on the viewer's right); the two feet are apart and NOT crossed.\n"
   "THE HOLD is a REAR NAKED CHOKE (a standard sport-grappling submission hold used in judo and wrestling), fully locked:\n"
   "1. Logan's RIGHT arm is wrapped round the FRONT of Da Shan's NECK from behind. The CROOK of Logan's right ELBOW (the inside of the bend) sits "
   "directly UNDER Da Shan's CHIN, at the centre of his throat, so the arm makes a V round the neck: Logan's right UPPER arm lies along the RIGHT side "
   "of Da Shan's neck (viewer's left) and Logan's right FOREARM lies along the LEFT side of Da Shan's neck (viewer's right). The black sleeve is on the "
   "NECK only, below the jaw line: it does NOT cover the chin, the jaw, the mouth or any part of the face.\n"
   "2. Logan's RIGHT HAND comes out beside Da Shan's LEFT shoulder (viewer's right) and GRIPS LOGAN'S OWN LEFT BICEPS (his own left upper arm), fingers "
   "closed over the black sleeve.\n"
   "3. Logan's LEFT arm is bent sharply at the elbow: its upper arm points forward beside the left side of Da Shan's neck (this is the arm the right "
   "hand is gripping), the elbow is beside Da Shan's left ear (viewer's right), and the forearm folds back BEHIND Da Shan's head. Logan's LEFT HAND is "
   "pressed FLAT, palm against the BACK of Da Shan's HEAD, its fingertips just visible over the top-back of the buzz cut.\n"
   "4. Logan's HEAD is pressed tight against the side of Da Shan's head on Da Shan's RIGHT side (viewer's left), temple to temple, so Logan's face is "
   "visible beside Da Shan's right ear: calm, eyes narrowed, NO glasses, nosebleed, blood on his teeth, a red handprint on each cheek.\n"
   "5. NO hand is on Da Shan's face. Da Shan's whole face is visible above the black sleeve: turning dark red, eyes wide, teeth clenched, veins on his "
   "forehead. Da Shan's own two arms are flung OUT WIDE to both sides, away from his neck, elbows bent, huge chalky hands open and grabbing at air.\n"
   "COUNT EVERY LIMB: exactly two people. Logan has exactly TWO arms: the RIGHT one round the neck with its hand on his own left biceps; the LEFT one "
   "bent with its hand flat behind Da Shan's head. Logan has exactly TWO legs, one round each side of the waist. Da Shan has exactly TWO arms, both out "
   "wide, and TWO legs. FOUR arms, FOUR hands, FOUR legs in total, each attached to the correct body. No extra hands anywhere near the neck.")
K['rnc'] = j('rnc.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + " The third attached image shows the two of them side by "
   "side for scale." + MAN + "\n" + BGP + "\n" + RNC + " " + NOGOLD + " " + NOTEXT, [DS, LH, SZ, PR + 'rnc/rnc__front__mask.png'])
# ---------------------------------------------------------------- rows 7 and 8: the two close shots
K['dashan_face'] = j('dashan_face.png', STYLE + "\n" + DASHAN + "\n" + DREF + "\n" + BG + " Background: dark, out of focus.\n"
   "Image: an extreme CLOSE-UP of Da Shan's face, filling the frame, front view. He is caught in a wrestling hold from behind (a sport-grappling rear "
   "hold): a man's arm in a plain BLACK hoodie sleeve is wrapped round the front of his thick NECK below the jaw, the bend of the elbow under the centre "
   "of his chin, at the bottom of the frame. The sleeve touches the neck only; his chin, mouth and whole face are uncovered. His face has gone "
   "PURPLE-RED like a beetroot, cheeks puffed, veins standing out on his forehead and temple, a drop of sweat. His small eyes are ROLLING UPWARD, "
   "half-lidded and unfocused, going sleepy. His mouth is open a little, teeth showing, forcing out one word at a time. Behind his RIGHT ear (on the "
   "viewer's LEFT edge of the frame) is a little of the dark-blond hair and forehead of the smaller man holding him, out of focus. NO hand is on Da "
   "Shan's face. One visible arm only (the black sleeve). Comedic anime exaggeration, not gory. " + NOGOLD + " " + NOTEXT, [DS, GA])
K['logan_close'] = j('logan_close.png', STYLE + "\n" + LG + "\n" + LREF + "\n" + BG + " Background: dark, out of focus.\n"
   "Image: a tight CLOSE-UP of Logan's face, front three-quarter view. He is pressed against the back and right side of a giant man's head: the RIGHT "
   "half of the frame is filled by the out-of-focus BACK of Da Shan's head and his big RIGHT EAR in the foreground (black buzz cut, thick neck, maroon "
   "collar), turned away from us; Logan's face is in sharp focus on the LEFT half of the frame, tucked just BEHIND that ear, cheek to skull, his chin "
   "over the big maroon shoulder. Logan's own black-sleeved right shoulder and upper arm disappear forward round the giant's neck at the bottom of the "
   "frame. Logan faces the camera: NO glasses; nosebleed over his upper lip to his chin; split lower lip; blood smeared along his jaw; a red handprint "
   "on EACH cheek; the faded yellow-green bruise by his LEFT eye (on the viewer's right side of his face); a few strands of sweaty hair on his "
   "forehead. Expression: completely CALM, heavy-lidded, almost bored, a tiny one-sided smile, mouth CLOSED. No hands in the frame. " + NOGOLD + " "
   + NOTEXT, [LH, DS])
# ---------------------------------------------------------------- row 9
K['knees'] = j('knees.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + "\n" + BG + " Behind them in soft focus: the cracked "
   "concrete pillar with the yellow-and-black band and dark wall. No cars.\n"
   "Image: a full-figure shot seen from the front three-quarter, camera low. DA SHAN has sunk down onto BOTH KNEES on the concrete floor, his body "
   "upright but sagging, facing the camera and slightly to the viewer's right. His EYES are SHUT, his face slack and peaceful and still flushed dark "
   "red, mouth hanging a little open, head tipping forward: he is going to sleep. BOTH of his arms hang straight down, limp, the backs of his huge "
   "chalky hands resting on the floor beside his knees.\n"
   "LOGAN is STILL on his back like a backpack and has not let go: Logan's RIGHT arm in its black sleeve is still wrapped round the front of Da Shan's "
   "neck under the chin; Logan's head is still tight beside Da Shan's head on Da Shan's RIGHT side (viewer's left), face toward the camera, calm, NO "
   "glasses, nosebleed, blood on his teeth, a red handprint on each cheek. Logan's two legs are still wrapped round Da Shan's waist, one shin and one "
   "white shoe visible in front of each of Da Shan's hips, feet apart, not crossed. Logan's left arm is hidden behind Da Shan's head.\n"
   "COUNT: exactly two people. Da Shan: two limp arms hanging down, two legs kneeling. Logan: one visible arm round the neck, two legs round the waist. "
   "No extra limbs. " + NOGOLD + " " + NOTEXT, [DS, LH, SZ, GA])
K['down'] = j('down.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + "\n" + BG + "\n"
   "Image: a HIGH-ANGLE shot looking down at the stained concrete floor from about three metres up, both figures completely inside the frame, lying "
   "SIDE BY SIDE and NOT touching, with a clear gap of floor between them.\n"
   "DA SHAN lies FACE-DOWN on his belly across the left two-thirds of the frame, fast ASLEEP like a felled tree: his head toward the top of the frame, "
   "turned so one cheek is squashed on the concrete, eyes closed, mouth open, peaceful; both huge arms lying loose along his sides with the chalky "
   "palms up; legs straight, toes of the black shoes pointing out. His maroon back is toward us.\n"
   "LOGAN lies flat on his BACK on the right third of the frame, beside Da Shan and parallel to him, having just rolled off: arms flopped out from his "
   "sides, palms up, legs loose, chest heaving, mouth open gulping air, eyes half open staring up at the ceiling (at the camera). Logan is much smaller "
   "than Da Shan. Face: NO glasses, nosebleed, blood on his teeth, split lip, a red handprint on each cheek, faded yellow-green bruise by his LEFT eye. "
   "Grey socks over the tucked-in black pant cuffs, white shoes.\n"
   "COUNT: exactly two people, each with exactly two arms and two legs, eight limbs in total, none overlapping the other person. " + NOGOLD + " "
   + NOTEXT, [DS, LH, SZ, GA])
# ---------------------------------------------------------------- row 10: the wide
K['wide'] = j('wide.png', STYLE + "\n" + GARAGE + "\n" + DASHAN + "\n" + AGUN + "\n"
   "The FIRST attached image is the garage itself: keep exactly this camera position, layout, cars, pillars, ramp and cold lighting, and ADD the "
   "aftermath of a fight as listed. The other attached images are the character sheets for the people (Da Shan, A Gun, Logan, and the two men in "
   "navy overalls).\n"
   "Image: the same WIDE view of the whole garage, quiet and still, dim cold blue-green light, NO orange light and NO blinking lights. Everybody is "
   "small in this wide shot. ADD exactly these things:\n"
   "1. On the open concrete floor in the centre of the frame, under the working tube light: the giant DA SHAN lying FACE-DOWN on his belly, fast "
   "asleep, arms loose at his sides, maroon tracksuit, the biggest thing on the floor.\n"
   "2. Right beside him: LOGAN (small blond man, black hoodie, black sweatpants, grey socks, white shoes) lying flat on his BACK, arms flopped out.\n"
   "3. On the WHITE hatchback at the left of the back row: its WINDSCREEN is cracked in a white spider-web, and A GUN (olive bomber jacket, black "
   "jeans) lies knocked out on his BACK across its bonnet, arms and legs dangling.\n"
   "4. On the floor in front of the white car: one short grey STEEL PIPE lying flat.\n"
   "5. On the open floor nearer the camera: one plain white BATHROOM SCALE (a flat white square with a small blank grey display window) lying flat.\n"
   "6. On the floor near Da Shan: a tiny flat crushed GOLD disc, dull, not glowing.\n"
   "7. The BEIGE-TAN car's WINDSCREEN is also cracked in a web. The DARK-BLUE car is undamaged.\n"
   "8. The big foreground pillar on the left has a spider-web CRACK and a little concrete dust on its right-hand face, at chest height.\n"
   "9. Far in the background at the foot of the ramp on the right, very small: two men in identical NAVY-BLUE overalls standing frozen side by side, "
   "staring at the scene, one short and very chubby, one tall and very thin.\n"
   "Nothing else changes. All cars have NO badge, NO brand shape and completely BLANK number plates. Exactly five people in the whole image, each with "
   "two arms and two legs; nobody floating; every object flat on a surface. " + NOGOLD + " " + NOTEXT, [GA, DS, AG, LH, SP])
# ---------------------------------------------------------------- second tries (try 1 kept beside them; see review.md)
# back take, try 2: try 1 came out mirrored (over-arm on Da Shan's LEFT shoulder) with the other arm round the OUTSIDE of his upper arm. The mannequin
# hides Logan's arms behind the big body, so this try drops it and says where each sleeve is in PICTURE terms.
BACKTAKE2 = (
   "Image: a full-body two-person wrestling moment, both figures inside the frame from Da Shan's head to his shoes, camera at chest height straight in "
   "FRONT of Da Shan.\n"
   "DA SHAN STANDS upright in the centre, feet wide apart, knees slightly bent under the extra weight, his chest and belly FACING THE CAMERA.\n"
   "LOGAN is riding on Da Shan's BACK like a BACKPACK (the wrestling position called a back take), chest glued to Da Shan's upper back. Most of Logan's "
   "body is hidden behind Da Shan's huge torso; we see Logan's head, his two forearms on Da Shan's chest and his two legs round Da Shan's waist.\n"
   "THE GRIP is a SEATBELT, drawn exactly like the diagonal belt of a car seat, running from the TOP-LEFT of the picture to the LOWER-RIGHT:\n"
   "(a) On the LEFT side of the picture, one black hoodie sleeve comes from behind OVER THE TOP of Da Shan's shoulder, right beside his neck, and runs "
   "diagonally down across the upper chest to the centre of the chest. (This is Logan's right arm over Da Shan's right shoulder.)\n"
   "(b) On the RIGHT side of the picture, Da Shan's arm is LIFTED out sideways away from his body, so his ARMPIT is wide open, and Logan's other black "
   "sleeve comes from behind THROUGH THAT GAP, UNDER the armpit, between Da Shan's lifted arm and his ribs, hugging the side of his chest, and runs "
   "diagonally up to the centre of the chest. Da Shan's lifted upper arm is ABOVE this sleeve; the sleeve does NOT go over or around the outside of "
   "Da Shan's arm. (This is Logan's left arm under Da Shan's left armpit.)\n"
   "(c) Logan's two bare hands meet and are CLASPED TOGETHER, palm to palm, in the CENTRE of Da Shan's chest on the maroon jacket.\n"
   "So: NO black sleeve over the shoulder on the right side of the picture, and NO black sleeve under the armpit on the left side of the picture.\n"
   "HOOKS (legs): BOTH of Logan's legs wrap around Da Shan's waist from behind, one thigh round each hip. Each shin turns inward and downward in front "
   "of Da Shan's hip and each foot (grey sock, white shoe) is tucked with its HEEL HOOKED against the INSIDE of Da Shan's thigh on that same side. The "
   "two feet are APART, one inside each thigh: feet and ankles are NOT crossed and do NOT touch each other.\n"
   "HEADS: Logan's head peeks out beside Da Shan's head on the RIGHT side of the picture (above the lifted arm), face toward the camera, determined, NO "
   "glasses, nosebleed, split lip, a red handprint on each cheek, faded yellow-green bruise by his left eye (viewer's right side of his face). Da Shan "
   "has turned his head toward the RIGHT side of the picture to look back at Logan: surprised, eyebrows raised, mouth a little open, still not angry.\n"
   "DA SHAN'S ARMS: both arms are held out away from his body, hands open and empty, palms chalk-white, confused; neither hand touches Logan. His arm on "
   "the left of the picture hangs out low; his arm on the right of the picture is lifted to shoulder height (the open armpit).\n"
   "COUNT EVERY LIMB: exactly two people. Logan has exactly TWO arms (one sleeve over the shoulder on the picture's left, one sleeve under the armpit "
   "on the picture's right, ending in two clasped hands) and exactly TWO legs (one white shoe inside each of Da Shan's thighs). Da Shan has exactly TWO "
   "arms and TWO legs, both feet flat on the floor. FOUR arms and FOUR legs in total, each attached to the correct body, no extra hands or feet.")
K['back_take_t2'] = j('back_take_t2.png', STYLE + "\n" + DASHAN + "\n" + LG + SCALE + "\n" + DREF + " " + LREF + " The third attached image shows the "
   "two of them side by side for scale.\n" + BGP + "\n" + BACKTAKE2 + " " + NOGOLD + " " + NOTEXT, [DS, LH, SZ])
# choke, try 2: try 1 had every hand in the right place but the choking elbow sat beside the jaw with the forearm flat across the front of the throat.
# This try edits try 1 and changes only the arm round the neck.
K['rnc_t2'] = j('rnc_t2.png', STYLE + "\n"
   "The FIRST attached image is an almost-finished drawing of a sport-grappling hold (a rear naked choke, as in judo). Redraw it with the SAME two "
   "characters, same faces, same clothes, same injuries on the blond man (nosebleed, red handprint on each cheek, yellow-green old bruise by the eye on "
   "the viewer's right), same camera, same framing, same background, same legs and white shoes, same big chalky open hands flung wide. The second and "
   "third attached images are the two character sheets, for likeness only.\n"
   "CHANGE ONLY THE ARM AROUND THE NECK so the hold is technically correct:\n"
   "The black-sleeved arm wrapped round the big man's neck must be bent into a tight V whose POINT, the ELBOW, is exactly in the CENTRE of the picture's "
   "neck area, directly BELOW THE MIDDLE OF THE BIG MAN'S CHIN, pointing straight at the camera. The upper arm goes back along one side of his neck (the "
   "left side of the picture) and the forearm goes back along the other side of his neck (the right side of the picture), so the neck is squeezed "
   "between the two halves of the arm from both SIDES. There is NO forearm lying flat across the front of the throat. The sleeve stays on the neck, "
   "below the jaw: chin, mouth and face uncovered.\n"
   "Keep as in the first image: the hand of that arm ends beside the big man's shoulder on the right of the picture and GRIPS the blond man's OWN other "
   "upper arm (his biceps) over the black sleeve; the blond man's other forearm goes behind the big man's head with that hand flat on the BACK of the "
   "head, fingertips just visible over the top of the buzz cut on the left of the picture; the blond man's head pressed tight against the big man's "
   "head on the right of the picture. No hand on the big man's face.\n"
   "COUNT: exactly two people, four arms, four hands (two bare hands of the blond man: one gripping his own sleeve, one behind the head; two huge "
   "chalk-white hands of the big man out wide), four legs. No extra hands near the neck. " + NOGOLD + " " + NOTEXT, [G + 'rnc.png', DS, LH])
# close-up, try 2: try 1 (my prompt's fault) showed the BACK of Da Shan's head beside Logan's front-on face, which puts Logan in front of him.
# Both men face the same way, so the camera that sees Logan's face also sees the front of Da Shan's cheek and ear.
K['logan_close_t2'] = j('logan_close_t2.png', STYLE + "\n" + LG + "\n" + LREF + "\n" + BG + " Background: dark, out of focus.\n"
   "Image: a tight CLOSE-UP of two heads side by side, cheek to cheek, BOTH FACING THE CAMERA (the blond man is riding on the giant's back, so they "
   "look the same way). The camera is in front of them and a little to the viewer's right.\n"
   "LEFT third of the frame, cropped by the left edge and slightly soft: part of DA SHAN'S big face seen from the FRONT: only his cheek, the corner of "
   "his mouth, his jaw and his big left EAR (the ear nearest the centre of the frame), black buzz cut above. His skin is flushed dark PURPLE-RED, a "
   "drop of sweat on it; his one visible eye is half shut. We do NOT see the back of his head. A thick maroon track-jacket collar and huge maroon "
   "shoulder run along the bottom of the frame.\n"
   "CENTRE and RIGHT of the frame, in sharp focus: LOGAN'S face, front three-quarter view, pressed tight against the side of Da Shan's head just "
   "beside that ear, temple to temple, his chin over the big maroon shoulder. Logan's black hoodie shoulder is behind. A black-sleeved arm wraps "
   "forward round the giant's thick neck under the jaw at the bottom-left of the frame. Logan: NO glasses; nosebleed over his upper lip to his chin; "
   "split lower lip; a red handprint on EACH cheek; the faded yellow-green bruise by his LEFT eye (on the viewer's right side of his face); a few "
   "strands of sweaty hair on his forehead. Expression: completely CALM, heavy-lidded, almost bored, a tiny one-sided smile, mouth CLOSED. No hands in "
   "the frame. Exactly two people. " + NOGOLD + " " + NOTEXT, [LH, DS])
# back take, try 3 (HIGH quality: the key failed twice). Try 2 fixed the mirror (over-arm on Da Shan's right shoulder) but Logan's other sleeve still
# crossed the OUTSIDE of Da Shan's lifted arm. This try edits try 2 and lifts that arm straight up so the only way round is under the armpit.
K['back_take_t3'] = j('back_take_t3.png', STYLE + "\n"
   "The FIRST attached image is an almost-finished drawing of a wrestling position (a back take: the blond man rides on the giant's back like a "
   "backpack). Redraw it with the SAME two characters, same faces, same clothes, same injuries on the blond man (nosebleed, a red handprint on each "
   "cheek, yellow-green old bruise by the eye on the viewer's right), same camera, same full-body framing, same garage background and pillar, same "
   "legs (the blond man's two legs round the giant's waist, one white shoe in front of each thigh, feet apart, NOT crossed), same giant's legs and "
   "black shoes, same giant's low open hand on the left of the picture. The second and third attached images are the character sheets, for likeness.\n"
   "KEEP EXACTLY: on the LEFT of the picture the blond man's black sleeve comes OVER THE TOP of the giant's shoulder beside his neck and runs down to "
   "the two clasped hands in the centre of the chest.\n"
   "CHANGE ONLY THE RIGHT SIDE OF THE PICTURE, two things:\n"
   "1. The giant's arm on the right of the picture is now raised STRAIGHT UP and bent back over his own head: his elbow points at the ceiling and his "
   "huge chalk-white hand reaches back over his shoulder, groping for the man on his back but not touching him. His whole ARMPIT and the side of his "
   "ribs are therefore open and facing us.\n"
   "2. The blond man's second black sleeve comes from behind, BELOW that raised arm, across the giant's RIBS just under the open armpit, at the "
   "height of the giant's chest, and runs to the clasped hands in the centre of the chest. Above this sleeve we see the maroon armpit and the raised "
   "maroon arm; the sleeve never crosses the shoulder or the arm. It is the LOW strap of a car seatbelt: one strap over the shoulder on the left, one "
   "strap round the ribs under the armpit on the right, meeting at the clasped hands.\n"
   "The blond man's head stays beside the giant's head on the right of the picture, below the raised arm, face to camera. The giant's head stays "
   "turned a little toward him, surprised, mouth a little open.\n"
   "COUNT: exactly two people. The blond man: two black-sleeved arms (one over the shoulder on the left, one under the armpit on the right), two bare "
   "hands clasped together, two legs. The giant: two arms (one low and open on the left, one raised overhead on the right), two chalk-white hands, two "
   "legs with both feet flat on the floor. FOUR arms, FOUR hands, FOUR legs, no extras. " + NOGOLD + " " + NOTEXT, [G + 'back_take_t2.png', DS, LH], q='high')
# ---------------------------------------------------------------- mouth patch for row 8 (masked edit of a square crop; aligned by prep_patches.py)
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
K['lcl_open'] = {'out': G + 'crops/lcl_open.png', 'prompt': '@' + P + 'lcl_open.txt', 'size': '1024x1024', 'quality': 'medium',
                 'refs': [G + 'crops/lcl_open_base.png'], 'mask': G + 'crops/lcl_open_mask.png', 'fidelity': 'high'}
open(P + 'lcl_open.txt', 'w').write(STYLE + "\n" + EDIT + "Change only the mouth: his mouth is now OPEN mid-word, speaking calmly and quietly: lips parted "
   "about a finger-width, a dark mouth interior, the edge of his upper teeth just visible with a little RED BLOOD on them. The two lines of nosebleed "
   "blood still run down from the nostrils over the upper lip, and continue below the lower lip to the chin, exactly where they are now; the small "
   "red split on the lower lip stays. The open mouth spans the FULL width of the original closed mouth line, both corners exactly where the closed "
   "mouth's corners are, symmetrical. The whole open mouth including the lower-lip outline sits well inside the editable area. There is exactly ONE "
   "mouth; nothing of the old closed mouth line remains. Same head position, same size. No text.")
if __name__ == '__main__':
    name, keys = sys.argv[1], sys.argv[2].split(',')
    q = sys.argv[3] if len(sys.argv) > 3 else None
    jobs = [dict(K[k], **({'quality': q} if q else {})) for k in keys]
    json.dump(jobs, open(S + 'scripts/jobs_' + name + '.json', 'w'), indent=1, ensure_ascii=False)
    print('jobs_' + name + '.json', len(jobs))
