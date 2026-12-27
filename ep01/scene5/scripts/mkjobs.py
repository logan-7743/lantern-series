# Scene 5 (ep01 beats 59-89: THE FIGHT) key drawings + face patches.  usage: mkjobs.py <batch> [names...] -> jobs_<batch>.json
# Rules (qc-lessons.md + fight brief): 3-4 keys per action (anticipation -> contact -> follow-through -> reaction); key 1 of an action is drawn
# from the Blender pose reference (mask + line art); keys 2+ are whole-image edits OF key 1 (same camera / background), composited over key 1's
# ORIGINAL background with binary person masks in render.py. Every grappling key: count 2 arms + 2 legs per fighter.
# Logan has a BLACK EYE on his LEFT eye (screen-right when facing camera) from the jab (beat 71) onward, and a purple bruise on his left calf.
import sys, json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G0 = E + 'gen/'; G1 = E + 'scene1/gen/'; G4 = E + 'scene4/gen/'; G = E + 'scene5/gen/'; P = E + 'scene5/prompts/'; PR = E + 'poseref/renders/'
ns = {}
exec(open(E + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, SIYU, LEI, BIAO = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'SIYU', 'LEI', 'BIAO'))
BIAO = BIAO.replace("'head of security' for a tech company", "the star pupil of Boss Lei's MMA gym")
LF = LOGAN + (" Fight outfit: a fitted short-sleeve black rash guard with thin gold trim on the shoulders (no text, no logos), navy-blue MMA fight "
              "shorts, black open-finger 4oz MMA gloves on both hands, barefoot, no glasses.")
BE = (" IMPORTANT: Logan has a fresh BLACK EYE on his LEFT eye (on the right side of the image when he faces the camera): a purple-blue bruise "
      "around that eye socket with slight swelling; his other eye is normal. His irises are the same grey-blue.")
CB = " Logan's LEFT calf has a purple bruise from leg kicks."
SL = G0 + 'sheet_logan2.png'; SB = G0 + 'sheet_biao.png'; SLEI = G0 + 'sheet_lei.png'; LFACE = G1 + 'logan_cash.png'
LCAGE = G1 + 'logan_cage.png'; BCAGE = G1 + 'biao_cage.png'; CAGEW = G1 + 'cage_wide.png'; LEIC = G1 + 'lei_cage.png'
PACK = G4 + 'cage_packed.png'; SCAGE = G4 + 'siyu_cage.png'; REVEAL = G4 + 'logan_reveal.png'; LANT = G0 + 'prop_lantern.png'
CAGESET = ("Setting: INDOORS in the evening inside the Iron Fist MMA gym: an octagonal MMA cage with black chain-link fence and black padded posts, a clean "
           "grey canvas mat, the dim gym around it with warm lights far behind and a packed crowd of gym members in silhouette beyond the fence, hanging "
           "heavy bags and championship belts on a dark wall. A hard white spotlight from above. Match the attached cage key frame's set, colour and "
           "lighting exactly.")
GROUND = ("Everything is grounded: feet on the floor, hands wrapping what they hold, nothing floating. Correct anatomy, five fingers on every hand.")
POSE = ("The FIRST attached image is a 3D mannequin POSE REFERENCE (flat colour mask) and the SECOND is its line art. Blue mannequin = Logan, red "
        "mannequin = A Biao; cyan / orange = their LEFT limbs, navy / maroon = their RIGHT limbs. Render them as the real anime characters in their "
        "outfits (use the attached model sheets), keeping the EXACT pose, limb overlap order, framing and camera angle of the reference. Do not draw "
        "the mannequin colours, the white background or the grey floor block; replace them with the cage setting.")
EDIT1 = ("Edit the FIRST attached image (a frame from an anime fight): keep the SAME camera angle, framing, cage background, lighting, line art, "
         "colouring and the SAME two characters with identical faces, hair, outfits and gloves. Change ONLY their poses as described. ")
LIMBS = " Exactly two arms and two legs per fighter, each attached to the correct shoulder or hip; gloves on all four hands."

def pr(pose, camn):
    return [PR + f'{pose}/{pose}__{camn}__mask.png', PR + f'{pose}/{pose}__{camn}__line.png']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high', mask=None):
    open(P + out.replace('.png', '.txt').split('/')[-1], 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt').split('/')[-1], 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    if mask: d['mask'] = mask
    return d
B = {}
H = STYLE + "\n"
# ------------------------------------------------------------------ batch a: key 1 of every action + the cage-side faces
B['a'] = [
 j('cage_bell.png', H + LF + "\n" + BIAO + "\n" + LEI + "\n" + SIYU + "\nUse the attached frames for the cage set, Siyu and her filming setup, and the "
   "attached sheets for the fighters.\n" + CAGESET + "\n"
   "Image: a HIGH OVERHEAD WIDE shot looking down into the octagon cage at the start of the fight. On the grey canvas, Logan (black rash guard, navy "
   "shorts) at frame left and A Biao (shirtless, black-and-red shorts, shin guards) at frame right face each other in fighting stances, gloves up, "
   "full figures, feet on the canvas, small in frame. Outside the fence the gym is PACKED with standing gym members, many holding up phones. Just "
   "outside the fence at the bottom-left, Boss Lei stands at the fence hugging a big striped bucket of popcorn. At the bottom-right just outside the "
   "fence: Siyu in her camel coat beside a black tripod with a glowing white ring light, and a small folding table next to it with an open laptop "
   "whose screen glows gold. Nobody floats; everyone stands on the floor. " + GROUND + " " + NOTEXT, [PACK, CAGEW, SB, SL]),
 j('lei_pop.png', H + LEI + "\nUse the attached frame and sheet as the exact reference for Boss Lei.\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) of Boss Lei standing just OUTSIDE the cage fence, three-quarters toward frame left, watching the fight with "
   "intense delight. His LEFT arm cradles a big red-and-white striped paper bucket of popcorn against his belly (popcorn heaped over the rim); his "
   "RIGHT hand grips the black chain-link fence beside him, fingers through the mesh. Eyes wide and glittering, a huge eager grin with the mouth "
   "CLOSED. Exactly two arms. " + GROUND + " " + NOTEXT, [LEIC, SLEI]),
 j('lei_yes.png', H + LEI + "\nUse the attached frames as the exact reference for Boss Lei, his popcorn bucket and the set.\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) of Boss Lei outside the cage fence, three-quarters toward frame left, ERUPTING with excitement: his LEFT arm "
   "still holds the striped popcorn bucket against his side but it is tipping and popcorn is spilling out of it into the air; his RIGHT arm is "
   "thrown up high in a clenched-fist pump. Eyes blazing, eyebrows up, and his mouth CLOSED in a huge clenched grin. Exactly two arms. "
   + GROUND + " " + NOTEXT, [G + 'lei_pop.png', LEIC, SLEI]),
 j('lei_dance.png', H + LEI + "\nUse the attached frames as the exact reference for Boss Lei, his popcorn bucket and the set.\n" + CAGESET + "\n"
   "Image: a medium close-up (chest up) of Boss Lei outside the cage fence, three-quarters toward frame left, FROZEN mid-snack: his RIGHT hand holds "
   "a single piece of popcorn halfway to his mouth, stopped in the air; his LEFT arm hugs the striped popcorn bucket. A blank, baffled deadpan stare "
   "at something off frame left, eyebrows slightly raised, mouth CLOSED. Exactly two arms. " + GROUND + " " + NOTEXT, [G + 'lei_pop.png', SLEI]),
 j('siyu_lantern.png', H + SIYU + "\nUse the attached images as the exact reference for Siyu, her ring-light tripod, the cage and the Lantern device.\n"
   + CAGESET + "\n"
   "Image: a medium shot (waist up) of Siyu standing just outside the cage fence, three-quarters toward frame right, leaning toward a small black "
   "folding table at frame left on which sits an OPEN LAPTOP (screen facing her, glowing gold, we see it from the side) and, plugged into the laptop "
   "with a black cable, the LANTERN device from the attached image: a small glowing ribbed frosted-glass cylinder on a black base, shining warm gold "
   "light. Her black ring-light tripod with a phone stands just behind the table. Her RIGHT index finger points at the laptop screen; her LEFT hand "
   "rests on the table edge. Sharp, focused expression, eyes on the fighters off frame right, mouth closed. Golden light from the lantern on her "
   "face. Exactly two arms. " + GROUND + " " + NOTEXT, [SCAGE, LANT, PACK]),
 j('siyu_yell.png', H + SIYU + "\nUse the attached frame as the exact reference for Siyu, the folding table, laptop, Lantern and tripod.\n" + CAGESET + "\n"
   "Image: the same medium shot of Siyu beside the folding table with the laptop and glowing lantern, but she has LOST IT: she leans toward the "
   "cage, both hands cupped around her mouth like a megaphone (two arms, both raised to her face, five fingers each), screaming at the top of her "
   "lungs with the mouth WIDE open from corner to corner, eyebrows furious, a vein popping on her temple, hair flying. Her phone lies dropped on "
   "the table. " + GROUND + " " + NOTEXT, [G + 'siyu_lantern.png']),
 j('kick_impact.png', H + LF + CB.replace('has a purple bruise from leg kicks', 'is being kicked') + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a side-on full-figure shot inside the cage: A Biao (frame right) lands a hard low CALF KICK. His RIGHT shin slams into the outside-back "
   "of Logan's LEAD (LEFT) calf; Biao pivots on his left foot, his right arm swinging back. Logan (frame left) in an orthodox stance, gloves up at "
   "his face, grimacing on impact, his left knee starting to bend. Both fighters full figure, feet on the canvas (except Biao's kicking leg)."
   + LIMBS + " " + GROUND + " " + NOTEXT, pr('calf_kick', 'side_front') + [SL, SB, CAGEW]),
 j('logan_limp.png', H + LF + CB + "\nUse the attached frames and sheet as the exact reference for Logan in his fight gear and the cage.\n" + CAGESET + "\n"
   "Image: a medium-full shot (from the knees up) of Logan alone inside the cage, LIMPING sideways in a slow circle: gloves up in a loose guard, his "
   "weight shifted off his left leg, the left knee bent and the foot barely touching the canvas, the bruised left calf visible. A pained, deeply "
   "annoyed grimace, one eye squinting, teeth clenched behind CLOSED lips. Exactly two arms and two legs. " + GROUND + " " + NOTEXT,
   [LCAGE, SL, REVEAL]),
 j('logan_shell.png', H + LF + CB + "\nUse the attached frames and sheet as the exact reference for Logan and the cage.\n" + CAGESET + "\n"
   "Image: a heroic medium shot (from the thighs up) of Logan alone inside the cage dropping into a PHILLY SHELL defence, side-on to frame right: "
   "bladed orthodox stance, LEFT shoulder raised high up to his chin, LEFT forearm folded across his belly, RIGHT glove tucked against his right "
   "cheek and chin, chin tucked, eyes sharp over his shoulder toward frame right, a confident smirk, mouth closed. The spotlight rims him. Exactly "
   "two arms. " + GROUND + " " + NOTEXT, [LCAGE, SL, REVEAL]),
 j('philly_roll.png', H + LF + CB + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a side-on shot (from the knees up) inside the cage: A Biao (frame right) throws a hard RIGHT straight punch; his right glove glances "
   "OVER Logan's raised LEFT shoulder and slips past his head. Logan (frame left) is in the Philly shell, leaning back and to his right, rolling the "
   "punch off his shoulder: left shoulder up at his chin, left forearm across his belly, right glove at his chin, eyes calm. Biao's face is "
   "surprised." + LIMBS + " " + GROUND + " " + NOTEXT, pr('philly_shell', 'side_front') + [SL, SB, CAGEW]),
 j('logan_talk.png', H + LF + CB + "\n" + BIAO + "\nUse the attached frames and sheets as the exact reference for both fighters and the cage.\n" + CAGESET + "\n"
   "Image: a medium close-up of Logan inside the cage, gloves up in his guard but his head turned toward frame left (toward the crowd outside the "
   "fence), distracted, in the middle of saying something casual: mouth open mid-word, eyebrows raised, eyes looking away. A Biao is visible "
   "behind his right shoulder at frame right, out of focus, cocking his left jab. Logan's face is unbruised. Exactly two arms each. "
   + GROUND + " " + NOTEXT, [LCAGE, SL, SB]),
 j('logan_confused.png', H + LF + BE + "\nUse the attached frames and sheet as the exact reference for Logan and the cage.\n" + CAGESET + "\n"
   "Image: a medium close-up (chest up) of Logan inside the cage, gloves loosely up, turning his head toward frame left as if listening to someone "
   "shouting from outside the fence. Utterly confused: head tilted, one eyebrow up, the bruised eye half-squinting, mouth closed. Sweat on his "
   "forehead. Exactly two arms. " + GROUND + " " + NOTEXT, [LCAGE, SL, REVEAL]),
 j('dance1.png', H + LF + BE + CB + "\n" + BIAO + "\nUse the attached frames and sheets as the exact reference for both fighters and the cage.\n" + CAGESET + "\n"
   "Image: a side-on medium-full shot inside the cage: Logan has wrapped A Biao in a big upright BEAR HUG, chest to chest, and is walking BACKWARD "
   "with him, like a slow dance. Logan (frame left) faces frame right, his two arms wrapped around Biao's upper back, gloves clasped behind Biao's "
   "shoulder blades, a serene, focused face. Biao (frame right) faces frame left, upright and baffled, his two arms held stiffly out to the sides "
   "above Logan's arms, gloves open in confusion. Their feet shuffle on the canvas, Logan's left foot stepping back. Exactly two arms and two legs "
   "per fighter. " + GROUND + " " + NOTEXT, [LCAGE, BCAGE, SL, SB]),
 j('dance_close.png', H + LF + BE + "\n" + BIAO + "\nUse the attached frames as the exact reference for both fighters and the cage.\n" + CAGESET + "\n"
   "Image: a close two-shot over A Biao's shoulder during a standing bear hug: Biao's bare back, the back of his spiky red-tipped head and his left "
   "shoulder fill frame left, seen from behind. Logan's head and shoulders are over Biao's shoulder, facing the camera, his two gloved hands "
   "visible clasped on Biao's back. Logan's face is SHOCKED and turned toward frame right (toward the crowd): eyes wide, eyebrows shot up, mouth "
   "CLOSED tight. Exactly two arms visible for Logan. " + GROUND + " " + NOTEXT, [G + 'dance1.png', SL, SB]),
 j('double_leg.png', H + LF + BE + CB + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a side-on full-figure shot inside the cage: Logan shoots a DOUBLE-LEG takedown. His LEFT knee is down on the canvas between Biao's feet, "
   "his RIGHT leg drives back on the ball of the foot, his head pressed to the side of Biao's right hip, both of his arms wrapped around the backs "
   "of Biao's thighs, gloves clasped behind Biao's knees. Biao (standing, upright, up on his toes) is caught by surprise, his two gloved hands on "
   "Logan's back." + LIMBS + " " + GROUND + " " + NOTEXT, pr('double_leg', 'side_right') + [SL, SB, CAGEW]),
 j('logan_top.png', H + LF + BE + CB + "\n" + BIAO + "\nUse the attached frames and sheets as the exact reference for both fighters and the cage.\n"
   + CAGESET + "\n"
   "Image: a medium-full shot inside the cage just after a slam: A Biao lies flat on his back on the canvas, dazed with swirly eyes, arms splayed. "
   "Logan kneels on top of him in side control, his LEFT glove planted on Biao's chest, and his RIGHT arm thrust straight up with the index finger "
   "pointing at the sky (glove fingers open) in triumph, chin up, a huge proud grin with the mouth CLOSED. Dust and sweat in the spotlight. Exactly "
   "two arms and two legs per fighter. " + GROUND + " " + NOTEXT, [LCAGE, BCAGE, SL, SB]),
 j('fly_step.png', H + LF + BE + CB + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a side-on full-figure shot inside the cage, the FLYING TRIANGLE entry: A Biao stands on his left leg with his RIGHT knee raised high. "
   "Logan is AIRBORNE: his LEFT foot is planted on top of Biao's raised right thigh as a step, his RIGHT leg swings up over Biao's LEFT shoulder "
   "toward the back of his neck, both of his gloved hands wrapped around the back of Biao's neck. Biao's eyes go wide." + LIMBS + " " + GROUND +
   " " + NOTEXT, pr('flying_triangle_entry', 'side_right') + [SL, SB, CAGEW]),
 j('fly_freeze.png', H + LF + BE + CB + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: the HERO SHOT. A dramatic LOW ANGLE looking up at the two fighters frozen in mid-air inside the cage under the spotlight: the flying "
   "triangle. Logan is airborne, wrapped around A Biao's head and shoulders: his RIGHT leg swinging over Biao's LEFT shoulder behind his neck, his "
   "LEFT foot on Biao's raised right thigh, both gloved hands pulling the back of Biao's neck, hair and shorts fluttering, a fierce focused face. "
   "Biao, standing on his left leg with his right knee up, staggers in shock. Cage lights flaring behind them." + LIMBS + " " + NOTEXT,
   pr('flying_triangle_entry', 'low_dramatic') + [SL, SB, CAGEW]),
 j('tri_locked.png', H + LF + BE + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a TIGHT close shot on the mat: Logan lies on his upper back, hips up, locking a TRIANGLE CHOKE on A Biao, who kneels in his guard with "
   "his posture broken. Biao's RIGHT arm is trapped INSIDE the triangle, pinned across his own neck and face; his LEFT arm is OUTSIDE, free, its "
   "gloved hand slapping (tapping) the outside of Logan's right thigh. Logan's RIGHT shin is across the back of Biao's neck and Logan's right ankle "
   "is hooked behind his LEFT knee (a closed figure-four). Logan's two gloved hands pull down on the back of Biao's head. Biao's face is red and "
   "strained; Logan's face (black eye) is calm and focused. Exactly two arms and two legs per person; four arms and four legs in total." + " "
   + NOTEXT, pr('triangle_locked', 'right_high') + [SL, SB, CAGEW]),
 j('biao_ecu.png', H + BIAO + "\nUse the attached sheet as the exact reference for A Biao's face.\n"
   "Image: an extreme close-up of A Biao's face, caught in a triangle choke: Logan's muscular thigh (navy shorts) presses against the side of his "
   "neck at frame left and Logan's shin crosses behind his head. Biao's face is bright RED and veiny, eyes bulging and watering, sweat flying, "
   "teeth clenched, mouth CLOSED in a tight grimace. Dim cage lights behind. " + NOTEXT, [SB, BCAGE]),
 j('logan_shake.png', H + LF + BE + "\n" + BIAO + "\nUse the attached frame as the exact reference for the triangle position and both fighters.\n"
   + CAGESET + "\n"
   "Image: a close shot from Logan's side: Logan on his back on the canvas with his legs locked in the triangle around A Biao's head and trapped "
   "arm (Biao's red face squashed between Logan's thighs at frame right). Logan has let go with his RIGHT hand and politely holds it out toward the "
   "camera for a HANDSHAKE, glove open, while his LEFT glove still holds Biao's head down. Logan's face: a polite, friendly smile, mouth closed, "
   "eyebrows raised, as if meeting someone at a party. Exactly two arms each. " + NOTEXT, [G + 'tri_locked.png', SL, SB]),
 j('release.png', H + LF + BE + CB + "\n" + BIAO + "\nUse the attached frames and sheets as the exact reference for both fighters and the cage.\n"
   + CAGESET + "\n"
   "Image: a medium-full shot inside the cage just after the tap: A Biao rolls away onto his side on the canvas, coughing and gasping, one gloved "
   "hand at his throat. Logan sits up on the canvas behind him, both gloves raised apologetically, sweaty, the black eye visible, a sheepish "
   "worried face, mouth closed. Exactly two arms and two legs per fighter. " + GROUND + " " + NOTEXT, [LCAGE, BCAGE, SL, SB]),
 j('bro_hug.png', H + LF + BE + "\n" + BIAO + "\nUse the attached frames and sheets as the exact reference for both fighters and the cage.\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) inside the cage: Logan and A Biao, both standing, sweaty, in a big BRO HUG: Logan (frame left, facing the "
   "camera three-quarters) has his RIGHT arm around Biao's shoulders and his LEFT glove patting Biao's back; Biao (frame right, dazed, swirly-eyed, "
   "face still flushed) hugs back with his LEFT arm around Logan's back, his RIGHT arm hanging limp. Logan has a big friendly sheepish grin, mouth "
   "closed. Exactly two arms each, four arms in total. " + GROUND + " " + NOTEXT, [LCAGE, BCAGE, SL, SB]),
 j('chibi_leg.png', H + "Image: a cute super-deformed CHIBI gag drawing on a plain soft pastel-pink background: a single human LEFT LEG (bare, "
   "with a tiny navy shorts hem at the top and a big purple bruise on the calf) sitting by itself on the floor in a corner, hugging its own knee, "
   "with a tiny cartoon face on the calf CRYING big streams of anime tears, a small ice pack on its head. Thick clean outlines, flat colours. "
   + NOTEXT, size='1024x1024', q='low'),
]
# ------------------------------------------------------------------ batch b: keys 2+ of each action, edits OF key 1 (same camera)
B['b'] = [
 j('kick_chamber.png', H + EDIT1 + "\nNew poses (ANTICIPATION, a split second BEFORE the kick lands): A Biao has his RIGHT knee chambered up and "
   "turned in, his right shin cocked back ready to swing, weight on his left foot, his right arm starting to swing back. Logan in his orthodox "
   "stance, gloves up at his face, both feet flat on the canvas, eyes narrowed, unaware of the low kick." + LIMBS + " " + NOTEXT,
   [G + 'kick_impact.png', SB, SL]),
 j('kick_buckle.png', H + EDIT1 + "\nNew poses (REACTION just AFTER the kick): Logan's LEFT leg buckles, the knee bending inward and dipping toward "
   "the canvas, he lurches forward wincing in pain, one glove dropping. A Biao has retracted his right leg and is back in his stance, bouncing, "
   "with a cocky grin." + LIMBS + " " + NOTEXT, [G + 'kick_impact.png', SB, SL]),
 j('hook_pivot.png', H + EDIT1 + "\nNew poses (the COUNTER winding up, a split second after the roll): Logan comes back up out of the shoulder roll, "
   "pivoting on his left foot and turning his hips, his LEFT arm whipping around in a bent hook toward Biao's jaw, his right glove still at his "
   "chin. A Biao is over-extended, his right arm still out past Logan's shoulder, off balance." + LIMBS + " " + NOTEXT,
   [G + 'philly_roll.png', SB, SL]),
 j('hook_impact.png', H + EDIT1 + "\nNew poses (IMPACT): Logan's LEFT HOOK lands flush on A Biao's jaw: Logan's left glove connects with the side of "
   "Biao's face, Logan's hips fully turned. Biao's head snaps sideways away from the punch, sweat spraying, eyes rolling, his right arm still "
   "extended past Logan. A strong sense of impact." + LIMBS + " " + NOTEXT, [G + 'philly_roll.png', SB, SL]),
 j('jab_impact.png', H + EDIT1 + "\nNew moment, a slapstick comedy beat in a sports anime: A Biao's quick light JAB lands with a comic 'bonk' on "
   "Logan's face; Biao's black glove enters from frame right and touches Logan's LEFT eye (the eye on the right side of the image). Logan's head "
   "tips back, eyes squeezed shut in a comical wince, mouth open in a surprised 'oof', a few sweat drops flying. Cartoonish, funny, not violent, "
   "no blood. Exactly two arms each." + " " + NOTEXT, [G + 'logan_talk.png', SB, SL]),
 j('dance2.png', H + EDIT1 + "\nNew poses (the next step of the slow dance): still in the same upright bear hug, the pair has turned a little and "
   "Logan is stepping back with his RIGHT foot now; A Biao's arms are still held stiffly out to the sides but now drooping, his face even more "
   "baffled, sweat drop on his temple. Logan sways serenely, eyes half-closed." + LIMBS + BE + " " + NOTEXT, [G + 'dance1.png', SB, SL]),
 j('level_change.png', H + EDIT1 + "\nNew poses (ANTICIPATION, just before the shot): Logan, standing in front of A Biao, DROPS his level: knees "
   "deeply bent, hips low, back straight, head up, eyes locked on Biao's hips, gloves low and forward, about to shoot. Biao stands upright with "
   "gloves up at his face, unaware." + LIMBS + BE + " " + NOTEXT, [G + 'double_leg.png', SB, SL]),
 j('lift.png', H + EDIT1 + "\nNew poses (the LIFT, follow-through): Logan has come up from the double leg and LIFTED A Biao completely OFF the "
   "canvas: Biao is horizontal in the air across Logan's right shoulder, legs kicking up, arms flailing, a shocked face. Logan, back straight, "
   "drives through with both legs, both arms locked around Biao's thighs. A huge feat of farm-boy strength." + LIMBS + BE + " " + NOTEXT,
   [G + 'double_leg.png', SB, SL]),
 j('knee_rise.png', H + EDIT1 + "\nNew poses (ANTICIPATION): both fighters standing again. A Biao, scrambling, drives his RIGHT KNEE up toward "
   "Logan; Logan, close in front of him, plants his weight and reaches both gloved hands up toward the back of Biao's neck, eyes on the knee, about "
   "to jump." + LIMBS + BE + " " + NOTEXT, [G + 'fly_step.png', SB, SL]),
 j('tri_tap2.png', H + EDIT1 + "\nChange ONLY A Biao's free LEFT arm: his gloved left hand is now lifted about a hand's width up OFF Logan's "
   "thigh, mid-tap, fingers spread. Everything else (the triangle, both faces, every other limb) stays identical." + LIMBS + " " + NOTEXT,
   [G + 'tri_locked.png']),
]
# ------------------------------------------------------------------ face patches (medium quality, crisp, whole-mouth)
OPENS = {}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same "
        "line art, colours, lighting and skin tone; crisp clean lines, no blur. ")
WHOLE = (" The open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
         "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. Same head, same size.")
def mouth(shape): return "Change only the mouth: " + shape + WHOLE
OPENS.update({
 'leipop_open': mouth("he is shouting excitedly, mouth WIDE open in a big 'ah' shape, teeth and tongue visible."),
 'leiyes_open': mouth("he is roaring with joy, mouth WIDE open in a huge 'ah' shape, teeth visible."),
 'leidance_open': mouth("he is asking a baffled question, mouth open in a medium 'eh' shape, teeth visible."),
 'siyul_open': mouth("she is shouting urgently, mouth open in a clear 'ah' shape, upper teeth visible."),
 'siyell_mid': ("Change only the mouth: her screaming mouth is now only HALF open, a medium 'eh' shape, upper teeth visible, still spanning the "
                "full width between the same two mouth corners. Same head, same size."),
 'conf_open': mouth("he is asking a puzzled question, mouth open in a medium 'ah' shape, upper teeth visible."),
 'dclose_open': mouth("he is yelling in disbelief, mouth WIDE open in a big 'ah' shape, teeth visible."),
 'top_open': mouth("he is shouting a triumphant announcement, mouth WIDE open in a big 'ah' shape, teeth visible."),
 'becu_open': mouth("his mouth is open in a wide 'ah' shape, upper and lower teeth showing, like a cartoon character yelling 'aaah!'."),
 'shake_open': mouth("he is chatting politely, mouth open in a friendly medium 'ah' shape, upper teeth visible."),
 'hug_open': mouth("he is talking cheerfully, mouth open in a big friendly 'ah' shape, upper teeth visible."),
 'd1_eye': ("Change only the skin around the eye: REMOVE the bruise completely, so the eye socket and cheek are clean, normal, unbruised skin "
            "with the same skin tone and shading as the rest of his face; keep the same eye, eyelid, eyebrow and line art. Same head, same size."),
 'd2_eye': ("Change only the skin around the eye: REMOVE the bruise completely, so the eye socket and cheek are clean, normal, unbruised skin "
            "with the same skin tone and shading as the rest of his face; keep the same closed eye, eyelid, eyebrow and line art. Same head, same size."),
 'tri3_eye': ("Change only the skin around the eye: REMOVE the bruise completely, so the eye socket and cheek are clean, normal, unbruised skin "
              "with the same skin tone and shading as the rest of his face; keep the same eye, eyelid, eyebrow and line art. Same head, same size."),
 'shake3_eye': ("Change only the skin around the eye: REMOVE the bruise completely, so the eye socket and cheek are clean, normal, unbruised skin "
                "with the same skin tone and shading as the rest of his face; keep the same eye, eyelid, eyebrow and line art. Same head, same size."),
 'dclose_eye': ("Change only the skin around the two eyes: the purple-blue BLACK EYE bruise must be around the eye on the RIGHT side of the image, "
                "and the eye on the LEFT side of the image must be clean, normal skin with no bruise. Keep both eyes, eyelids, irises, eyebrows and "
                "line art exactly the same. Same head, same size."),
 'shake3_open': mouth("he is saying a friendly hello, mouth open in a medium 'ah' shape, upper teeth visible."),
 'calm_open': mouth("he is talking calmly and politely, mouth open in a medium 'ah' shape, upper teeth visible."),
 'hand_open': mouth("he is saying a friendly hello, mouth only slightly open in a small relaxed 'eh' shape, upper teeth visible."),
 'limp_grit': ("Change only the face's expression: he now grits his teeth in an exasperated grimace, lips pulled back showing clenched teeth "
               "across the FULL width of the mouth, both eyes squeezed narrower, brows knitted. Same grey-blue irises. Same head, same size."),
})
if sys.argv[1] in ('patches', 'patches2'):
    sys.path.insert(0, E + 'scene5/scripts')
    from prep_crops import CROPS
    B[sys.argv[1]] = []
    for k, txt in OPENS.items():
        if sys.argv[2:] and k not in sys.argv[2:]: continue
        if k not in CROPS: continue
        B[sys.argv[1]].append(j(k + '.png', STYLE + "\n" + EDIT + txt + " No text.", [G + f'crops/{k}_base.png'], size='1024x1024', q='medium',
                                mask=G + f'crops/{k}_mask.png'))
        B[sys.argv[1]][-1]['out'] = G + f'crops/{k}.png'
# ------------------------------------------------------------------ batch tri: triangle redo (coordinator QC: the first tri_locked was a tangle)
# Technique checklist (from written BJJ breakdowns; studied only, no photos used): choking leg's knee pit / calf across the BACK of the neck,
# the other leg's knee pit locked over that ankle (figure-four), knees pinched, ONE arm inside pushed across his own throat, the other arm
# outside, head pulled down, attacker angled off centre. Gloves: both fighters wear black open-finger MMA gloves (as in the cold open, scene 4
# cage keys and every scene 5 key).
TRI = ("THE TRIANGLE CHOKE, drawn exactly like this (count every limb):\n"
       "- Logan lies on his UPPER BACK on the mat, hips lifted, his body angled about 35 degrees off to one side of A Biao (not straight under him).\n"
       "- A Biao kneels in front of him, posture BROKEN: his chest low, his head pulled DOWN toward Logan's hips; his back is arched over.\n"
       "- Logan's RIGHT leg goes over Biao's LEFT shoulder: Logan's right THIGH presses the left side of Biao's neck and his right CALF lies "
       "horizontally across the BACK of Biao's neck.\n"
       "- Logan's right foot/ankle is tucked into the bend behind his own LEFT KNEE; his left leg folds down over it, making a closed '4' shape "
       "around Biao's head. Logan's two knees squeeze together.\n"
       "- Biao's RIGHT arm is trapped INSIDE the legs: his right upper arm is pressed against the right side of his own face, forearm across under "
       "his chin.\n"
       "- Biao's LEFT arm is OUTSIDE the legs, FREE: his gloved left hand slaps the outside of Logan's right thigh (tapping).\n"
       "- Logan's two gloved hands hold the back of Biao's head, pulling it down.\n"
       "- Logan has exactly two arms and two legs, Biao has exactly two arms and two legs; both fighters wear black open-finger MMA gloves on "
       "both hands; both barefoot. No extra feet, no extra hands.")
B['tri'] = [
 j('tri_locked2.png', H + LF + BE + "\n" + BIAO + " Biao wears black open-finger MMA gloves, black-and-red fight shorts and black shin guards.\n" + POSE + "\n"
   + CAGESET + "\n" + TRI + "\nFraming: medium shot, slightly high three-quarter view, from Logan's head and shoulders (lower left) to Biao's arched "
   "back (upper right); Biao's lower legs may be cropped. Biao's face is bright RED, strained, eyes squeezed, teeth gritted; Logan's face (black eye) "
   "is calm. " + NOTEXT, pr('triangle_locked_v2', 'lock_wide') + [SL, SB, CAGEW]),
 j('tri_locked3.png', H + EDIT1 + "\nChange ONLY these things, keep everything else identical:\n"
   "1. A Biao's LEFT arm (the arm on the far right side of the picture, coming down from his big left shoulder) now hangs down OUTSIDE Logan's legs and "
   "his black-gloved LEFT hand is slapping flat against the outside of Logan's thigh that goes up beside Biao's head, fingers spread (he is tapping). "
   "Add small white motion arcs by that hand.\n"
   "2. Logan's two gloved hands are both on the BACK of Biao's head, pulling it down (move the hand that was on Biao's hip up to the back of his head).\n"
   "3. Behind Biao's neck, Logan's RIGHT shin lies horizontally across the back of Biao's neck, and Logan's right foot is tucked under Logan's left knee.\n"
   "Biao's trapped RIGHT arm stays pinned against his own face inside Logan's legs. Logan has exactly two arms and two legs; Biao has exactly two "
   "arms and two legs; gloves on all four hands. " + NOTEXT, [G + 'tri_locked2.png', SB, SL]),
 j('shake3.png', H + EDIT1 + "\nChange ONLY Logan's RIGHT arm (the arm nearest the camera): he takes that gloved hand off Biao's head and holds it out "
   "toward the camera at chest height, open, offering a friendly HANDSHAKE, palm sideways, thumb up. His other gloved hand stays on the back of Biao's "
   "head. Logan's face: a polite, friendly smile, eyebrows raised, mouth closed. Everything else (Biao's tapping hand, the legs, the triangle, the "
   "background) stays identical. Logan has exactly two arms and two legs; Biao has exactly two arms and two legs. " + NOTEXT,
   [G + 'tri_locked3.png', SL]),
 j('tap_insert.png', H + BIAO + " " + LF + "\nUse the attached sheets for the two fighters' skin tones, gloves and shorts.\n"
   "Image: an anime INSERT CLOSE-UP on the mat: Logan's bare right thigh and knee (navy-blue fight shorts) fills the upper half of the frame, lying "
   "across from left to right. A Biao's LEFT forearm comes in from the bottom right and his black open-finger MMA glove slaps flat against the "
   "outside of Logan's thigh, fingers spread: TAP. Only these two body parts are in frame: one thigh, one forearm with its gloved hand. Grey canvas mat "
   "below, dim warm cage lights blurred behind. Small motion arcs above the hand. " + NOTEXT, [SB, SL]),
]

# ------------------------------------------------------------------ batch ins: simple inserts for the locked triangle (no interlocked bodies drawn)
B['ins'] = [
 j('tap_mat.png', H + "Use the attached sheet only for skin tone and the glove.\n"
   "Image: an anime INSERT CLOSE-UP, camera low near the floor: a muscular tanned forearm wearing a black open-finger 4oz MMA glove SLAPS flat onto "
   "the grey canvas mat of an MMA cage, fingers spread wide: tapping out. White comic motion arcs above the hand, a small puff of dust and sweat "
   "drops bouncing off the canvas. ONLY the one hand and a short piece of its forearm are in frame (entering from the top right); nothing else, no "
   "other body parts, no faces. The canvas fills the frame, the black cage fence base and warm lights soft and blurred in the far background. "
   + NOTEXT, [SB]),
 j('logan_calm.png', H + LF + BE + "\nUse the attached sheets as the exact reference for Logan's face and outfit.\n"
   "Image: a TIGHT close-up from directly above: Logan lies on his back on the grey canvas mat of an MMA cage, head and shoulders only, his face "
   "upright in the frame, looking up at the camera with a calm, polite little smile, relaxed eyebrows, mouth closed. Sweat on his face, hair messy. "
   "The purple-blue black eye is on HIS LEFT eye, which is on the RIGHT side of the image. The black rash guard collar at the bottom of the frame. "
   "Nobody else in frame; no arms, no legs. Hard white spotlight from above. " + NOTEXT, [SL, LFACE]),
]
B['ins2'] = [
 j('logan_hand.png', H + EDIT1 + "\nChange ONLY this: Logan raises his RIGHT hand, in its black open-finger MMA glove, up into the frame at the "
   "lower RIGHT, open and offered toward the camera for a friendly HANDSHAKE (palm sideways, thumb up). His face now smiles a bit wider, friendly "
   "and polite, eyebrows raised, mouth closed. Same camera, same framing, same black eye on the right side of the image. Exactly one hand in frame. "
   + NOTEXT, [G + 'logan_calm.png', SL]),
]

# ------------------------------------------------------------------ batch fixA: calf kick from Logan's LEFT-rear (outside of the lead calf visible) + double leg kept IN FRONT
B['fixA'] = [
 j('kick_impact_v2.png', H + LF + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a LOW camera BEHIND Logan, over his LEFT hip, looking past him at A Biao who FACES the camera. Logan (frame right, foreground, seen "
   "from behind and his left side: the back of his blond head, his black rash guard back, his navy shorts) stands in an orthodox stance with his "
   "LEFT leg forward, gloves up at his face. A Biao (frame left, mid-ground, facing the camera and Logan, his face and chest visible, a cocky "
   "snarl) lands a hard low CALF KICK: his RIGHT leg swings round from frame left and his shin (black shin guard) SLAMS into the OUTSIDE of "
   "Logan's LEFT calf, the outer side of the lower leg just below the knee, the side facing frame left and the camera. Biao pivots on his left "
   "foot, his right arm swinging back for balance. Logan's left calf flexes from the blow, his left knee starting to buckle. Biao's kicking shin "
   "is in FRONT of Logan's left calf (nearer the camera), wrapping round the outer side of it, NOT between Logan's legs."
   + LIMBS + " " + GROUND + " " + NOTEXT, pr('calf_kick', 'behind_A_low') + [SL, SB, CAGEW]),
 j('double_leg_v2.png', H + LF + BE + CB + "\n" + BIAO + "\n" + POSE + "\n" + CAGESET + "\n"
   "Image: a side-on full-figure shot inside the cage. A Biao (frame LEFT) FACES FRAME RIGHT, toward Logan: we see the FRONT of his body in "
   "profile (his chest, abs, face and the front of his shorts); his back is NOT toward Logan. Logan (frame RIGHT) faces FRAME LEFT and shoots a "
   "DOUBLE-LEG takedown INTO THE FRONT of Biao: his LEFT knee down on the canvas between Biao's feet, his RIGHT leg driving back on the ball of the "
   "foot, the side of his head pressed against the FRONT of Biao's hip and belly (his face toward Biao's stomach), both of his arms wrapped around "
   "the BACKS of Biao's thighs, gloves clasped together behind Biao's knees. Biao, upright and caught by surprise, his heels coming up off the "
   "canvas, looks DOWN at Logan in front of him, his two gloved hands pushing on the top of Logan's shoulders. The two fighters are FACE TO FACE, "
   "chest to head." + LIMBS + " " + GROUND + " " + NOTEXT, pr('double_leg', 'side_right') + [SL, SB, CAGEW]),
]
B['fixA2'] = [
 j('kick_chamber_v2.png', H + EDIT1 + "\nNew poses (ANTICIPATION, a split second BEFORE the kick lands): A Biao has his RIGHT knee chambered up, "
   "his right shin cocked back out to frame left ready to swing round, weight on his left foot. Logan in his orthodox stance (left leg forward), "
   "gloves up, both feet flat on the canvas. Biao's shin is NOT touching Logan yet." + LIMBS + " " + NOTEXT,
   [G + 'kick_impact_v4.png', SB, SL]),
 j('kick_buckle_v2.png', H + EDIT1 + "\nNew poses (REACTION just AFTER the kick): Logan's LEFT knee buckles and dips toward the canvas, his weight "
   "lurching onto his right leg, one glove dropping. A Biao has pulled his right leg back and stands in his stance, both feet on the canvas, a cocky "
   "grin." + LIMBS + " " + NOTEXT, [G + 'kick_impact_v4.png', SB, SL]),
 j('level_change_v2.png', H + EDIT1 + "\nNew poses (ANTICIPATION, just before the shot): the two fighters stand FACE TO FACE about a metre apart. "
   "A Biao (frame left) stands upright FACING FRAME RIGHT toward Logan, gloves up at his face, unaware; we see the front of his body in profile, "
   "NOT his back. Logan (frame right) FACING FRAME LEFT toward Biao DROPS his level: knees deeply bent, hips low, back straight, head up, eyes "
   "locked on Biao's hips, gloves low and forward, about to shoot in." + LIMBS + BE + " " + NOTEXT, [G + 'double_leg_v2.png', SB, SL]),
 j('lift_v2.png', H + EDIT1 + "\nNew poses (the LIFT): Logan has driven FORWARD through the double leg and LIFTED A Biao OFF the canvas, still "
   "IN FRONT of him: Logan (frame right) stands with knees bent, facing frame LEFT, both arms locked around the backs of Biao's thighs, the side of "
   "his head pressed into Biao's belly, driving him toward frame left. Biao's feet are off the canvas and his legs are pinned together against "
   "Logan's chest; his upper body tips BACKWARD AWAY from Logan toward frame left, his back toward the canvas, arms flailing, face shocked, about "
   "to be slammed down onto his back. Biao is NOT over Logan's shoulder and NOT behind Logan; Logan is in front of him, face to belly."
   + LIMBS + BE + " " + NOTEXT, [G + 'double_leg_v2.png', SB, SL]),
]
# ------------------------------------------------------------------ batch triB: hero triangle, NO pose reference (let the model's prior draw it)
TRI_CHAR = ("Logan, the attacker: a blond American man in his mid-20s, short messy blond hair, grey-blue eyes, a fresh purple black eye on HIS "
            "LEFT eye, black short-sleeve rash guard with thin gold trim, navy-blue fight shorts, black open-finger MMA gloves, barefoot; calm, "
            "focused face. A Biao, the opponent: a muscular Chinese fighter in his 20s, shirtless, spiky dark hair with dark-red tips, "
            "black-and-red fight shorts, black open-finger MMA gloves, black shin guards; face flushed red, teeth gritted, eyes bulging.")
TRI_SET = ("Inside an octagonal MMA cage: grey canvas mat, black chain-link fence, warm dim gym lights and a crowd in silhouette behind, one hard "
           "white spotlight from above. Polished modern TV-anime style, clean line art, cel shading with soft gradients, dramatic warm lighting.")
TRI_PLAIN = ("Logan lies on his back on the mat with his hips turned a little to one side. A Biao kneels over him, bent forward, and his HEAD and "
             "ONE ARM are caught between Logan's legs. Logan's one leg goes over the back of Biao's neck: that shin lies across the BACK of Biao's "
             "neck, and its foot is tucked and locked behind the bend of Logan's OTHER knee, so his legs make a number 4 shape around Biao's head "
             "and arm. Biao's trapped arm is squeezed against his own neck inside the legs. Biao's OTHER arm is outside the legs, his gloved "
             "hand planted flat on the mat. Logan's two hands hold the back of Biao's head, pulling it down. Logan's knees squeeze together.")
TRI_BJJ = ("A textbook BJJ TRIANGLE CHOKE (sankaku-jime) from closed guard, fully locked: Logan (bottom, on his back, hips angled off to the side) "
           "has A Biao's head and one arm trapped between his legs, the other arm out. Logan's choking leg's shin crosses the back of Biao's neck "
           "and that ankle is locked in the crook of his other knee (figure-four lock); knees pinched, Biao's posture broken, head pulled down. "
           "Biao's free outside hand is planted on the mat. Logan's hands cup the back of Biao's head.")
TRI_RULES = (" Exactly two arms and two legs for each fighter, every limb attached to the correct shoulder or hip, both of Logan's legs the SAME "
             "length, natural human proportions, no extra hands or feet, four gloved hands in total. " )
TRI_ANG = {
 'top': "Camera: HIGH, looking down at a three-quarter angle from slightly above and to the side of the two fighters, both full figures in frame.",
 'side': "Camera: LOW at mat level, a side view of the two fighters, both full figures in frame, the locked legs clearly readable in silhouette.",
 'back': ("Camera: from BEHIND A Biao, high, looking down over his back at Logan's calm face through the lock: Biao's bare back and the back of his "
          "spiky head fill the lower foreground, Logan's shin lies across the back of Biao's neck and its foot is hooked behind Logan's other "
          "knee, clearly visible on top of Biao's back; Logan's face looks up between the legs."),
}
B['triB'] = []
for a in ('top', 'side', 'back'):
    for v, txt in (('p', TRI_PLAIN), ('j', TRI_BJJ)):
        for r in ('n', 's'):
            pr_ = H + TRI_CHAR + "\n" + TRI_SET + "\nImage: " + txt + "\n" + TRI_ANG[a] + TRI_RULES + NOTEXT
            if r == 's': pr_ = pr_.replace(H, H + "Use the attached model sheets ONLY for the two characters' faces, hair and outfits (not for pose).\n", 1)
            B['triB'].append(j(f'trihero_{a}_{v}{r}.png', pr_, [SL, SB] if r == 's' else (), q='high'))

KFIX = ("A Biao FACES the camera, so HIS RIGHT side is on the LEFT of the image. He STANDS on his LEFT leg, which is planted under the "
        "right-hand side of his hips in the image (the side nearer Logan). His KICKING leg is his RIGHT leg: it leaves the LEFT-hand side of his "
        "hips in the image (the outer side, away from Logan) and swings round toward the right of the image, so that his right shin (black shin "
        "guard) slams into the OUTSIDE of Logan's LEFT calf (the side of Logan's front leg that faces the left of the image). The kicking thigh "
        "does NOT cross over his standing leg.")
B['kfix'] = [
 j('kick_impact_v3.png', H + EDIT1 + "\nChange ONLY A Biao's legs and hips. " + KFIX + " His upper body, face and arms stay as they are. Logan "
   "stays exactly the same." + LIMBS + " " + NOTEXT, [G + 'kick_impact_v2.png', SB]),
 j('kick_impact_v4.png', open(P + 'kick_impact_v2.txt').read().replace("Biao pivots on his left foot, his right arm swinging back for balance.",
   KFIX + " Biao pivots on his left foot, his right arm swinging back for balance."), pr('calf_kick', 'behind_A_low') + [SL, SB, CAGEW]),
]

TRI_EDIT = ("Edit the attached anime image: keep EVERYTHING identical (camera, framing, both characters, faces, outfits, lighting, background, "
            "line art, colouring, every limb's position) except the change described. ")
LOOSE = ("The FIRST attached image is a rough 3D mannequin LINE-ART sketch of the lock, to be used only as a LOOSE guide for how the legs and arms "
         "interlock (which limb goes over which); do not copy its style, the white background or its stiff proportions. ")
B['triC'] = [
 j('trihero_A1.png', H + TRI_EDIT + "Change ONLY this: the red wrist cuff on A Biao's glove (the gloved hand squeezed against his own face, inside "
   "Logan's legs) becomes plain BLACK like all the other gloves. Nothing else changes." + NOTEXT, [G + 'trihero_side_pn.png'], q='high'),
 j('trihero_A2.png', H + TRI_EDIT + "Change ONLY these two things: (1) the red wrist cuff on A Biao's glove (the hand squeezed against his own face) "
   "becomes plain BLACK like the other gloves; (2) Logan's raised leg that goes over A Biao is pulled in tighter, so that its SHIN lies across the "
   "BACK of A Biao's NECK, right behind his head, instead of across his upper back, and its ankle stays hooked behind the bend of Logan's other knee. "
   "Logan's two legs stay the same length as each other." + NOTEXT, [G + 'trihero_side_pn.png'], q='high'),
 j('trihero_G1.png', H + LOOSE + "Use the other attached model sheets for the two characters.\n" + TRI_CHAR + "\n" + TRI_SET + "\nImage: " + TRI_PLAIN
   + "\n" + TRI_ANG['top'] + TRI_RULES + NOTEXT, [PR + 'triangle_locked/triangle_locked__front_left_high__line.png', SL, SB], q='high'),
 j('trihero_G2.png', H + LOOSE + "The SECOND attached image is an anime drawing of the same two characters in this lock: match its look.\n" + TRI_CHAR
   + "\n" + TRI_SET + "\nImage: " + TRI_BJJ + "\n" + TRI_ANG['top'] + TRI_RULES + NOTEXT,
   [PR + 'triangle_locked/triangle_locked__front_left_high__line.png', G + 'trihero_top_ps.png'], q='high'),
]

B['kb3'] = [
 j('kick_buckle_v3.png', H + EDIT1 + "\nNew poses (REACTION just AFTER the kick). LOGAN, the blond man in the black rash guard and navy shorts seen from "
   "BEHIND on the RIGHT of the image, is the one who is hurt: his LEFT knee (the leg on the left side of his body, nearer the left of the image) "
   "BUCKLES and bends, dipping toward the canvas, his weight lurching onto his right leg, his left glove dropping from his face. A BIAO, the "
   "shirtless fighter with spiky red-tipped hair on the LEFT of the image, is NOT hurt: he stands upright in his fighting stance on BOTH feet, "
   "gloves up, his right leg pulled back, with a cocky grin." + LIMBS + " " + NOTEXT, [G + 'kick_impact_v4.png', SB, SL]),
]

B['triD'] = [
 j('trihero_A3.png', H + TRI_EDIT + "Change ONLY the length of Logan's SHIN on the leg that goes over A Biao (from the knee right behind A Biao's head to "
   "the ankle): make that shin about 25% SHORTER so it is the same length as Logan's thigh, natural human proportions. The ankle stays tucked "
   "behind the bend of Logan's other knee, the knee stays behind A Biao's head. Nothing else changes." + NOTEXT, [G + 'trihero_A2.png'], q='high'),
]

b = sys.argv[1]
if sys.argv[2:] and b not in ('patches', 'patches2'): B[b] = [x for x in B[b] if x['out'].split('/')[-1][:-4] in sys.argv[2:]]
json.dump(B[b], open(E + f'scene5/scripts/jobs_{b}.json', 'w'), indent=1)
print(b, len(B[b]), 'jobs')
