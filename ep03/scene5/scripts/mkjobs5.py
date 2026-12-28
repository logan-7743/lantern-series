# Ep03 scene 5 ("After") keys + mouth edits.  usage: mkjobs5.py <batch | key,key | patchkey,patchkey> [quality]
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU, DUO) and ep03/ref/scripts/mkjobs.py (EYE3, OUTFIT3, GL_ON, GL_OFF, HURT, DASHAN, GARAGE).
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep03/scene5/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep03/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EYE3, OUTFIT3, GL_ON, GL_OFF, HURT, DASHAN, GARAGE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EYE3', 'OUTFIT3', 'GL_ON', 'GL_OFF', 'HURT', 'DASHAN', 'GARAGE'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU, DUO = n1['SIYU'], n1['DUO']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
HS = REF + 'logan_ep03_hurt.png'; LS = REF + 'logan_ep03.png'; GR = REF + 'garage.png'; DS = REF + 'dashan.png'
SP = R + 'ep01/gen/sheet_spies.png'; SP2 = R + 'ep02/scene3/gen/spies.png'
SY1 = R + 'ep01/scene1/gen/siyu_ring.png'; SY4 = R + 'ep01/scene4/gen/siyu_cage.png'
RF = R + 'ep01/scene6/gen/rex_face.png'; RC = R + 'ep02/scene3/gen/rex_cold.png'; CAPREF = R + 'ep02/ref/logan_ep02_outfit.png'
DRIED = (" The fight is OVER and some minutes have passed: all the blood on his face is now DRIED, dark brown-red and crusted (under the nose, over the "
         "upper lip, on the split lower lip and chin), not wet and not dripping. He is exhausted and sore.")
LH = LOGAN + EYE3 + "\n" + OUTFIT3[1:] + HURT + DRIED
HREF = ("The attached character sheet shows Logan's exact hurt look (face, hair, the faded yellow-green bruise by his LEFT eye, a red handprint on EACH "
        "cheek, the nosebleed, black hoodie, black sweatpants tucked into grey socks, white shoes): keep the character identical.")
GREF2 = " The second attached sheet shows the same character with his GLASSES ON: copy those exact thin dark-grey rectangular glasses."
GON = (" His thin dark-grey rectangular GLASSES are ON (the same glasses as on the second attached sheet); the lenses are clear and colourless, and the "
       "yellow-green bruise is on the SKIN under his LEFT eye (viewer's right), visible below and beside that lens.")
SEAT = ("Logan SITS on the bare concrete floor of the garage with his back slumped against the FRONT WHEEL and front wing of an older boxy BEIGE-TAN "
        "sedan car: the black tyre, the round wheel arch and some dusty beige bodywork are right behind his shoulders (no badge, no brand shape, no "
        "number plate in view).")
GBG = ("Background: the dim underground parking garage at NIGHT in soft focus: raw concrete, weak COLD blue-green fluorescent tube light, deep blue "
       "shadows, completely still. No orange light, no hazard lights, nothing blinking, no glow, no hologram.")
SPIES = DUO.replace(", holding a handful of sunflower seeds", "").replace(", holding a pen and a clipboard notebook", "")
SPREF = "The attached model sheet shows Fat Bro and Thin Bro exactly (faces, hair, navy overalls over grey t-shirts, brown work boots, black headsets): keep them identical."
SCALE = "a plain white square bathroom SCALE (a flat white slab with a small blank grey display window, nothing written on it)"
SIYU5 = (SIYU + " Tonight she also wears a plain rounded WHITE scooter HELMET with no logo, sitting CROOKED on her head, tilted to one side with the chin "
         "strap hanging loose, her long hair coming out under it.")
SYREF = "The attached image(s) of the young woman show Siyu's exact face, hair, camel coat and cream cardigan: keep her identical (add the crooked white helmet)."
REX = ("Character \"Rex\" (an ORIGINAL fictional cartoon character, not any real person): an American fight-league tycoon about 55, huge and broad, a "
       "shaved shiny bald head, a thick neck, a deep tan, a heavy square jaw with no beard, small black rectangular SUNGLASSES that hide his eyes (worn "
       "even at night), a very dark navy-black suit with an open-collared black shirt, no tie, a chunky gold signet ring on his right ring finger.")
RREF = "The attached images show Rex's exact design (same bald head, same small black sunglasses, same jaw, same dark suit and gold ring): keep him identical."
GROUND = "Everything is grounded: hands wrapping what they hold, nothing floating. Correct anatomy, five fingers on every hand, exactly two arms per person."
FLAT = ("a small FLAT CRUSHED metal DISC about the size of a bottle cap squashed flat: dull dark-gold and black, creased and bent, with a few crushed "
        "ribs, completely DEAD and dark (it does NOT glow, no light comes from it)")
K = {}
K['wide_est'] = j('wide_est.png', STYLE + "\n" + SPIES + "\n" + DASHAN + "\n" + SPREF + " The other attached sheet shows Da Shan. The attached garage image is the exact place.\n"
   "Image: the SAME wide camera view, layout and dim night light as the attached garage image (big pillar in the left foreground, a white hatchback and "
   "a dark-blue sedan at the back left, a pillar, a beige-tan sedan, the ramp rising at the far right with a little warm streetlight at its top). The "
   "garage is quiet and still after a fight: NO hazard lights, nothing blinking, no glow. Five people, all small in this wide view:\n"
   "(1) Da Shan lies ASLEEP FACE-DOWN on the open concrete floor in the centre-left, between the foreground pillar and the dark-blue sedan: a huge "
   "maroon mound, belly on the floor, arms loose, head turned to one side, eyes closed.\n"
   "(2) Fat Bro and Thin Bro STAND beside him, one on each side of his body, both looking DOWN at him, unsure what to do. Fat Bro holds " + SCALE +
   " under one arm. Thin Bro holds a clipboard against his chest with one hand.\n"
   "(3) On the BONNET of the WHITE hatchback at the back left, a lean young man in an olive-green bomber jacket, white t-shirt and black jeans lies on "
   "his BACK, out cold, arms and legs dangling; that car's windscreen is cracked in a spider web; a short grey steel pipe lies on the floor in front of it.\n"
   "(4) At the right, in front of the BEIGE-TAN sedan, a young blond man in a black hoodie and black sweatpants (Logan) SITS on the floor slumped "
   "against that car's front wheel, legs stretched out, head tipped back, exhausted; red slap marks on both cheeks and dried blood under his nose; he "
   "wears NO glasses. The beige sedan's windscreen is also cracked in a spider web.\n"
   "Every car has no badge, no brand shape and a completely blank number plate. Exactly five people; each has two arms and two legs. " + NOTEXT, [GR, SP, DS])
K['logan_nog'] = j('logan_nog.png', STYLE + "\n" + LH + GL_OFF + "\n" + HREF + "\n" + SEAT + "\n"
   "Image: a medium close-up (head to mid-chest), FRONT view, camera at his seated eye level. His head is tipped back a little against the car, eyes "
   "half open and tired, staring at nothing, mouth CLOSED, breathing out. NO glasses on his face. His RIGHT shoulder (viewer's LEFT) hangs clearly "
   "lower than his left. Clearly visible: the faded yellow-green bruise by his LEFT eye (viewer's RIGHT), one red handprint on his LEFT cheek (viewer's "
   "right) and one red handprint on his RIGHT cheek (viewer's left), dried dark blood under both nostrils and on the split lower lip. His hands are out "
   "of frame. " + GBG + " " + NOTEXT, [HS])
K['shou_give'] = j('shou_give.png', STYLE + "\n" + SPIES + "\n" + SPREF + "\n"
   "Image: a LOW camera at the eye level of someone sitting on the floor, looking up at THIN BRO, who is the main subject, centre frame, seen from the "
   "knees up. He bends forward in a small polite BOW toward the camera and HOLDS OUT a folded pair of thin dark-grey RECTANGULAR glasses, lying flat on "
   "BOTH of his open hands, palms up, side by side, like a waiter offering something precious; the glasses are in the lower centre of the frame, "
   "clearly visible. He wears his OWN big round wire glasses on his face, his headset on, and a clipboard is tucked under his LEFT upper arm. His "
   "expression is earnest and respectful, mouth slightly OPEN as he says a few polite words. Thin Bro has exactly two arms, both stretched forward "
   "holding the folded glasses; five fingers on each hand. Behind him on the right, smaller and a little out of focus, FAT BRO stands holding " + SCALE +
   " under his right arm, glancing nervously off to the side. Exactly two people. Nobody else, no other hands in the frame.\n" + GBG + " " + NOTEXT, [SP, SP2])
K['logan_on'] = j('logan_on.png', STYLE + "\n" + LH + GON + "\n" + HREF + GREF2 + "\n" + SEAT + "\n"
   "Image: a medium close-up (head to mid-chest), FRONT view, camera at his seated eye level, the same framing as a portrait. He has JUST put his "
   "glasses back on: his LEFT hand (on the VIEWER'S RIGHT) is raised beside his face, fingertips still on the LEFT temple arm of the glasses, settling "
   "them. His RIGHT arm (viewer's left) hangs low and limp, the RIGHT shoulder clearly lower than the left. His eyes look up at someone standing in "
   "front of him, polite and a bit dazed; his mouth is CLOSED in a small tired line. Clearly visible: the faded yellow-green bruise by his LEFT eye "
   "(viewer's RIGHT), one red handprint on EACH cheek, dried dark blood under both nostrils and on the split lower lip. Exactly one raised hand with "
   "five fingers. " + GBG + " " + NOTEXT, [HS, LS])
K['shou_thumb'] = j('shou_thumb.png', STYLE + "\n" + SPIES + "\n" + SPREF + "\n"
   "Image: a medium shot (waist up) of the two men. THIN BRO stands on the LEFT half of the frame, facing the camera, giving a proud THUMBS-UP with "
   "his RIGHT hand raised beside his chest (fist closed, thumb straight up), a small pleased teacher's smile with his mouth slightly open, eyes on "
   "someone sitting below the camera; his LEFT arm holds a clipboard flat against his chest. He wears his round wire glasses and headset. FAT BRO is "
   "on the RIGHT half of the frame, slightly behind him, in a PANIC: eyes wide, mouth wide OPEN shouting, his body already turning away toward the "
   "right edge of the frame; his LEFT hand has GRABBED the back of Thin Bro's overall COLLAR at the neck and is yanking it, bunching the fabric; his "
   "RIGHT arm clamps " + SCALE + " against his side, fingers hooked over its edge. Thin Bro has exactly two arms (right: thumbs-up; left: clipboard). "
   "Fat Bro has exactly two arms (left: gripping Thin Bro's collar; right: carrying the scale). Four arms in total, each attached to the correct "
   "shoulder, five fingers on each hand. Exactly two people.\n" + GBG + " " + NOTEXT, [SP, SP2])
K['ramp_run'] = j('ramp_run.png', STYLE + "\n" + DASHAN + "\n" + SPIES + "\nThe attached sheets show Da Shan and the two men in navy overalls; the attached garage image is the exact place (its ramp is at the far right).\n"
   "Image: a wide shot from a LOW camera near the concrete floor of the garage, looking toward the exit RAMP. LEFT and CENTRE FOREGROUND, large: Da "
   "Shan lies ASLEEP FACE-DOWN on the concrete, a huge maroon mound seen from the side, his cheek squashed on the floor facing the camera, eyes closed, "
   "mouth slightly open, one enormous chalk-white hand lying palm-down near his head. RIGHT BACKGROUND, small: the concrete ramp with a steel handrail "
   "rises away to the street, a little warm orange streetlight at its top; halfway up it, seen from BEHIND, the two men in navy overalls are RUNNING "
   "AWAY up the ramp: the short chubby one in front dragging the tall thin one along by the collar, a white bathroom scale under the chubby one's arm, "
   "the thin one's arms flailing with a clipboard. Nobody else in the frame, no cars in the frame. The garage is dim and still: cold blue-green tube "
   "light, deep blue shadows, NO hazard lights, nothing blinking. Exactly three people, each with two arms and two legs. " + NOTEXT, [GR, DS, SP])
K['pocket'] = j('pocket.png', STYLE + "\n" + DASHAN + "\nThe attached sheet shows Da Shan and his plain maroon tracksuit.\n"
   "Image: a CLOSE-UP at floor level of the side of Da Shan's body as he lies ASLEEP FACE-DOWN on the concrete: we see his broad back and hip in the "
   "plain maroon track jacket filling the lower two thirds of the frame (his head is out of frame to the left). In the SIDE POCKET of the track jacket "
   "a plain black SMARTPHONE is half sticking out, its screen LIT and glowing cold white-blue (the screen is a plain blank glow: no text, no icons, "
   "no picture), lighting the maroon fabric around it. From the upper right, ONE hand reaches in: a young man's LEFT hand in the cuff of a plain BLACK "
   "hoodie sleeve, thumb and two fingers pinching the top edge of the phone and starting to pull it out of the pocket, carefully, the way you would "
   "take something from a sleeping bear. Exactly ONE hand in the frame, five fingers. " + GBG + " " + NOTEXT, [DS])
K['logan_phone'] = j('logan_phone.png', STYLE + "\n" + LH + GON + "\n" + HREF + GREF2 + "\n" + SEAT + "\n"
   "Image: a medium shot (head to waist), FRONT view, camera at his seated eye level. He holds a plain BLACK SMARTPHONE lying flat on his open LEFT "
   "palm (the hand on the VIEWER'S RIGHT) in front of his chest like a small tray, on speakerphone: the phone's screen faces UP toward his face, so we "
   "see only its dark back and thin edge and a faint cold glow on his chin (no screen content visible). His RIGHT arm (viewer's left) lies limp in his "
   "lap, the RIGHT shoulder clearly lower than the left. He looks down at the phone with a flat, deadpan, unimpressed face, eyelids half lowered, mouth "
   "CLOSED. Glasses ON. Clearly visible: the faded yellow-green bruise by his LEFT eye (viewer's RIGHT), one red handprint on EACH cheek, dried dark "
   "blood under both nostrils and on the split lower lip. Exactly two arms, five fingers on each hand, one phone. " + GBG + " " + NOTEXT, [HS, LS])
K['rex_car'] = j('rex_car.png', STYLE + "\n" + REX + "\n" + RREF + " The third attached sheet is ONLY a reference for a plain mid-grey baseball cap (the prop); do not draw that young man.\n"
   "Image: the back seat of a long black luxury car MOVING through a city at night, seen from the front of the cabin looking back. Rex sits alone in "
   "the middle-right of the wide black leather back seat, medium shot (head to knees), facing the camera. He holds a plain black SMARTPHONE to his "
   "LEFT ear with his LEFT hand (the hand on the VIEWER'S RIGHT). His RIGHT hand (viewer's left) rests on his knee, the gold signet ring on its ring "
   "finger. He is NOT smiling: his mouth is a flat, cold, CLOSED line, jaw set, calm and finished with the conversation; small black sunglasses on. On "
   "the empty seat beside him, on the VIEWER'S LEFT, lies a plain mid-GREY baseball CAP (curved brim, no logo, no writing), sitting on the leather by "
   "itself, clearly visible and lit by a passing streetlight. Through the rear and side windows: blurred streaks of warm and cold city lights sliding "
   "past (motion blur), no readable signs. Dark, expensive interior, cool blue shadows. Exactly one person, two arms, five fingers on each hand, one "
   "phone, one cap. " + NOTEXT, [RF, RC, CAPREF])
K['siyu_scooter'] = j('siyu_scooter.png', STYLE + "\n" + SIYU5 + "\n" + SYREF + " The attached garage image is the place: she is on its exit ramp.\n"
   "Image: Siyu comes DOWN the concrete garage ramp toward the camera riding a small shared sit-down ELECTRIC SCOOTER (a little rounded retro moped: "
   "plain pale MINT-GREEN body, a round headlight, two small round mirrors on thin stalks, a black seat, small wheels), with NO logo, NO brand marks, "
   "NO writing, NO number plate and NO code sticker anywhere, and BRAKES hard at the bottom: the front dips, the rear tyre skids a little. She sits on "
   "the seat with both feet coming off the footboard to catch the ground, coat tails and hair flying forward. Her LEFT hand grips the left handlebar. "
   "Her RIGHT hand holds her smartphone UP at head height, at arm's length, its back and camera lenses pointing toward us: she is FILMING as she "
   "arrives (we see the back of the phone, not its screen). Her white helmet sits crooked. "
   "Her face is in vlogger mode: bright eyes, mouth OPEN mid-sentence, talking to her camera. Whole rider and scooter, helmet to wheels, inside the frame, she fills "
   "about two thirds of the frame height, centre-left. Behind her the ramp rises to the street with a steel handrail and warm orange streetlight at the "
   "top; the garage around her is dim cold blue-green. Exactly one person, two arms, two legs, five fingers on each hand. " + GROUND + " " + NOTEXT, [SY1, SY4, GR])
K['siyu_see'] = j('siyu_see.png', STYLE + "\n" + SIYU5 + "\n" + SYREF + "\n"
   "Image: a medium close-up (head to waist) of Siyu standing still at the bottom of the garage ramp, FRONT three-quarter view. She has just SEEN "
   "something that stopped her: the vlogger smile is gone, her eyes are wide and fixed on something low in front of her (below the camera), eyebrows "
   "drawn up, lips slightly parted, the breath caught. Her RIGHT arm has dropped: her RIGHT hand hangs at her hip holding her smartphone LOWERED, "
   "pointing at the floor, forgotten, its dark screen turned against her coat (no screen content visible). Her LEFT hand is half raised toward her "
   "chest. The white helmet still sits crooked on her head. Behind her, soft focus: the foot of the concrete ramp, a steel handrail, the handlebar of "
   "a mint-green scooter leaning at the frame edge, a little warm orange light from the street above, the rest dim cold blue-green. No red light or dot "
   "anywhere. Exactly one person, two arms, five fingers on each hand, one phone. " + NOTEXT, [SY1, SY4])
K['siyu_tissue'] = j('siyu_tissue.png', STYLE + "\n" + SIYU5 + "\n" + LH + GON + "\n" +
   "The FIRST attached image shows Siyu (face, hair, camel coat, cream cardigan). The SECOND attached sheet shows Logan's exact hurt look. The THIRD shows his glasses.\n" + SEAT + "\n"
   "Image: a medium two-shot at floor level. LOGAN sits on the LEFT half of the frame, facing the camera (front view), slumped against the car wheel, "
   "glasses ON. SIYU KNEELS on the concrete on the RIGHT half of the frame, right beside him at HIS LEFT side, her body turned toward him so we see "
   "her in three-quarter profile facing the left of the frame; the crooked white helmet still on her head. With her LEFT hand she holds a folded white "
   "TISSUE gently under his NOSE (the tissue covers his nostrils only; his mouth stays visible). Her RIGHT hand rests on her own knee, holding her "
   "smartphone face-down, dark and forgotten. Her face is close to his, worried and gentle, no smile, mouth CLOSED. Logan looks at her sideways through "
   "his glasses, tired, mouth CLOSED; his RIGHT shoulder (viewer's LEFT) hangs low and both of his hands lie in his lap. On Logan: the faded "
   "yellow-green bruise by his LEFT eye (viewer's RIGHT, the side nearer to her), one red handprint on EACH cheek, dried dark blood on his upper lip "
   "and split lower lip. Siyu has exactly two arms (left: tissue at his nose; right: phone on her knee). Logan has exactly two arms (both resting in "
   "his lap). Four arms in total, each attached to the correct shoulder, five fingers on each hand. Exactly two people.\n" + GBG + " " + NOTEXT, [SY4, HS, LS])
K['logan_tissue'] = j('logan_tissue.png', STYLE + "\n" + LH + GON + "\n" + HREF + GREF2 + "\n" + SEAT + "\n"
   "Image: a CLOSE-UP of Logan's face and shoulders, FRONT view, camera at his seated eye level, his head in the centre-left of the frame. Glasses ON. "
   "From the RIGHT edge of the frame (his LEFT side) a slim young woman's hand reaches in, wearing the cuff of a cream chunky-knit cardigan under a "
   "camel wool coat sleeve, and holds a folded white TISSUE gently against the underside of his NOSE: the tissue covers only his nostrils and the top "
   "of his upper lip. His whole MOUTH and chin are clearly visible BELOW the tissue, the mouth CLOSED, the split lower lip with a dark dried cut. His "
   "eyes look toward the right of the frame at the person holding the tissue, sad and worn out, eyebrows low. His RIGHT shoulder (viewer's LEFT) is "
   "lower than the left. Clearly visible: the faded yellow-green bruise by his LEFT eye (viewer's RIGHT), one red handprint on EACH cheek, dried dark "
   "blood on his chin. Only ONE hand in the frame (hers, five fingers); only her forearm is seen, not the rest of her. " + GBG + " " + NOTEXT, [HS, LS])
K['hands_pov'] = j('hands_pov.png', STYLE + "\nThe attached sheet shows the young man's thin dark-grey rectangular glasses and his black hoodie sleeves: copy the glasses exactly.\n"
   "Image: a first-person POV looking straight DOWN at a seated young man's own two hands in his lap. He wears plain BLACK sweatpants (his thighs "
   "fill the bottom of the frame) and a plain BLACK hoodie (the cuffs of both sleeves at the wrists). His hands are fair-skinned with scraped "
   "knuckles.\n"
   "LEFT half of the frame: his LEFT hand, open, PALM UP, thumb pointing to the left edge of the frame, resting on his left thigh; lying in the middle "
   "of the palm is " + FLAT + ".\n"
   "RIGHT half of the frame: his RIGHT hand, resting low on his right thigh, loosely holding a pair of thin dark-grey RECTANGULAR glasses by one temple "
   "arm; the glasses are open and unfolded, tilted so BOTH lenses face up toward the viewer; the two lenses are clean, clear and EMPTY, showing only a "
   "faint dull grey reflection of the ceiling, with a large calm blank area on each lens (no picture, no light, no glow on them).\n"
   "The two hands are well apart with dark empty lap between them. Dim cold blue-green garage light from above, grey concrete floor at the very edges. "
   "Nothing glows anywhere in the image. Exactly two hands, five fingers on each, one disc, one pair of glasses. " + NOTEXT, [LS])
K['stand'] = j('stand.png', STYLE + "\n" + SIYU5 + "\n" + LH + GON + "\n" +
   "The FIRST attached image shows Siyu (face, hair, camel coat, cream cardigan). The SECOND attached sheet shows Logan's exact hurt look. The THIRD shows his glasses.\n"
   "Image: a medium two-shot (heads to hips), FRONT view: the two of them STANDING side by side in the garage, facing the camera, about to walk. "
   "LOGAN is on the LEFT half of the frame; SIYU is on the RIGHT half, standing at HIS LEFT side, a head shorter than he is, helping her injured "
   "friend walk, the way a teammate helps a hurt player off the field. LOGAN's LEFT arm (the arm on the viewer's right) rests over BOTH her shoulders, "
   "his left hand hanging relaxed in front of her far shoulder at the right side of the frame. SIYU's LEFT hand reaches up and steadies that hand; her "
   "RIGHT arm is behind his back, out of sight. LOGAN's RIGHT arm (viewer's left) hangs straight down at his side, and his RIGHT "
   "shoulder (viewer's LEFT) is clearly lower than his left; he leans his weight on her. Glasses ON. Her crooked white helmet still on. SIYU looks "
   "straight ahead, businesslike and tender at once, mouth slightly OPEN, saying something practical. LOGAN turns his eyes sideways toward her with a "
   "TINY crooked grin, mouth closed, one corner up, through the split lip. On Logan: the faded yellow-green bruise by his LEFT eye (viewer's RIGHT, the "
   "side nearer to her), one red handprint on EACH cheek, dried dark blood under his nose and on his split lower lip. Siyu has exactly two arms; Logan "
   "has exactly two arms; four arms in total, each attached to the correct shoulder, five fingers on each visible hand. Exactly two people.\n" + GBG + " " + NOTEXT, [SY4, HS, LS])
K['ramp_backs'] = j('ramp_backs.png', STYLE + "\nThe attached garage image is the exact place: its exit ramp at the far right, rising to the street.\n"
   "Image: a long shot from the garage floor looking UP the concrete exit ramp (steel handrail on the right wall, a warm orange streetlight and dark "
   "night sky at the top). Two people seen from BEHIND walk slowly up the ramp, away from the camera, small in the middle of the frame, dark figures "
   "rim-lit by the warm light from above, their long shadows falling back down the ramp toward us. On the LEFT: a slim young woman in a long camel "
   "coat, long chestnut hair down her back under a plain white helmet that sits crooked. On the RIGHT: a taller blond young man in a black hoodie and "
   "black sweatpants tucked into grey socks, white shoes, limping. HIS LEFT arm (the arm nearer to her) lies across her shoulders and she carries part "
   "of his weight, her right arm around his back; his RIGHT arm (on the right side of the frame) hangs straight down and his right shoulder is lower "
   "than the left. Their heads lean slightly toward each other. At the foot of the ramp, in the lower left corner, a small plain pale mint-green "
   "sit-down electric moped scooter with round mirrors is parked on its stand (no logo, no writing, no plate). The garage in the foreground is dim cold blue-green and still; no hazard "
   "lights, nothing blinking. Exactly two people, each with two arms and two legs. " + NOTEXT, [GR])
BATCH = {'a': ['logan_nog', 'logan_on', 'logan_phone', 'logan_tissue', 'hands_pov', 'rex_car', 'pocket', 'siyu_see'],
         'b': ['wide_est', 'shou_give', 'shou_thumb', 'ramp_run', 'siyu_scooter', 'siyu_tissue', 'stand', 'ramp_backs']}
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
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k.split('@')[0] in K for k in b.split(',')):   # key or key@newname (a retry written to a new file)
        jobs = []
        for k in b.split(','):
            kk, _, nn = k.partition('@'); d = dict(K[kk], quality=q)
            if nn: d['out'] = G + nn + '.png'
            jobs.append(d)
        name = 'redo'
    else:
        exec(open(S + 'scripts/mouths5.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
