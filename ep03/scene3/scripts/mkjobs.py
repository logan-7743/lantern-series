# Ep03 scene 3 ("大山") key drawings + mouth edits.  usage: mkjobs.py <name> key,key,...  -> jobs_<name>.json   (prompts written to ../prompts/)
# Wording for the shared characters comes from ep01/scripts/mkjobs.py and ep03/ref/scripts/mkjobs.py (the reference-sheet prompts).
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
E1 = R + 'ep01/'; REF = R + 'ep03/ref/'
S = R + 'ep03/scene3/'; G = S + 'gen/'; P = S + 'prompts/'
ns = {}
exec(open(E1 + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, SIYU0, DUO = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'SIYU', 'DUO'))
rs = {}
exec(open(REF + 'scripts/mkjobs.py').read().split('\nK = {}')[0].replace('import sys, json', 'import json'), rs)
EYE3, OUTFIT3, GL_OFF, DASHAN, GARAGE = (rs[k] for k in ('EYE3', 'OUTFIT3', 'GL_OFF', 'DASHAN', 'GARAGE'))
BLOOD = (" FIGHT DAMAGE from a moment ago (clearly visible, anime style, serious but not gory): a NOSEBLEED, a thin line of red running from both nostrils "
         "down over his upper lip to his chin; a SPLIT LOWER LIP with a small red cut.")
ONE = (BLOOD + " ONE bright RED HANDPRINT slap mark on his LEFT cheek ONLY (the same side of his face as the yellow-green bruise): the red shape of a huge "
       "palm and four finger stripes across that cheek. His RIGHT cheek is completely CLEAN: no mark, no handprint, no bruise on that side.")
TWO = (BLOOD + " TWO bright RED HANDPRINT slap marks, one on EACH cheek, a matching pair: the red shape of a huge palm and four finger stripes across his "
       "LEFT cheek (the side with the yellow-green bruise) and the same across his RIGHT cheek.")
SHOULDER = " His RIGHT shoulder is hurt and carried clearly LOWER than his left; he does not lift his right arm high."
LG1 = LOGAN + EYE3 + OUTFIT3 + GL_OFF + ONE + SHOULDER
LG2 = LOGAN + EYE3 + OUTFIT3 + GL_OFF + TWO + SHOULDER
LREF1 = ("The attached character sheet is the exact reference for Logan (same face, hair, black hoodie, black sweatpants tucked into grey socks, white "
         "shoes, no glasses, nosebleed). IMPORTANT DIFFERENCE from the sheet: at this point he has only ONE red handprint, on his LEFT cheek (the bruise "
         "side); his RIGHT cheek is clean.")
LREF2 = ("The attached character sheet is the exact reference for Logan (same face, hair, black hoodie, black sweatpants tucked into grey socks, white "
         "shoes, no glasses, nosebleed, a red handprint on each cheek).")
DREF = "The attached character sheet is the exact reference for Da Shan (same face, buzz cut, giant build, plain maroon tracksuit, chalk-white palms, black canvas shoes)."
GREF = "The attached wide image of the garage is the reference for the place, its cars and its colour palette."
GBG = ("Background: the same underground parking garage at night, in soft focus: raw concrete, a square pillar with a yellow-and-black band at its base, "
       "cold blue-green tube light, deep blue shadows. No orange light.")
NOCAR = " Any car has NO badge, NO brand shape, and a completely blank number plate."
SIYU = SIYU0.split('Travel outfit:')[0] + ("At home at her desk tonight: a cream chunky knit CARDIGAN over a plain white t-shirt, NO coat. Deadpan, sharp marketing "
                                         "genius who films everything.")
SREF = "The attached images are the exact reference for Siyu's face and hair and her cream cardigan (same character). She is NOT wearing the camel coat."
DESK = ("Setting: Siyu's small apartment at night, at her desk: a plain white desk against a pale wall, a warm desk lamp on the left, a slim silver "
        "LAPTOP open in front of her seen from BEHIND (we see the plain back of its lid, no logo), her phone on a small stand beside it, a mug, a ring "
        "light switched off, a window with dark-blue night city lights behind her right shoulder. Warm lamp light on her, cool light from the laptop "
        "screen on her face. She sits on a simple grey swivel office chair.")
GROUND = "Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every hand, exactly two arms per person."
SP = E1 + 'gen/sheet_spies.png'; SR1 = E1 + 'scene1/gen/siyu_ring.png'; SR2 = E1 + 'scene6/gen/siyu_smile.png'
LH = REF + 'logan_ep03_hurt.png'; DS = REF + 'dashan.png'; DZ = REF + 'dashan_size.png'; GA = REF + 'garage.png'; PL = E1 + 'gen/prop_lantern.png'

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
K = {}
# ---------------------------------------------------------------- row 1 / row 9: the palm (impact frames; no contact drawing)
K['palm'] = j('palm.png', STYLE + "\n" + DREF + "\n"
   "Image: an anime IMPACT FRAME. On a PURE FLAT WHITE background, ONE gigantic open RIGHT hand seen from the front, PALM toward the viewer, rushing at "
   "the camera and filling almost the whole frame: the palm is in the centre, the four thick blunt fingers spread and pointing up and slightly to the "
   "upper right, the thumb sticking out on the VIEWER'S RIGHT side. Exactly five fingers. The palm and the insides of the fingers are coated in white "
   "weightlifter's CHALK over tan skin, with heavy black ink shadows, bold thick outlines and strong foreshortening so the palm looks enormous and "
   "close. A short piece of thick wrist and a plain MAROON tracksuit cuff at the bottom edge of the frame. Nothing else in the image: no face, no "
   "body, no second hand, no background objects, plain white everywhere around the hand. " + NOTEXT, [DS])
# ---------------------------------------------------------------- row 2: on car C
K['logan_car'] = j('logan_car.png', STYLE + "\n" + LG1 + "\n" + LREF1 + " " + GREF + "\n"
   "Image: a slap has just thrown Logan across the garage. He lies on his BACK across the BONNET of the BEIGE-TAN older boxy sedan (the car on the right "
   "in the garage image), his head and shoulders resting against the bottom of the car's WINDSCREEN, which is CRACKED in a big white spider-web centred "
   "behind his head. The camera stands in front of the car, a little above bonnet height, looking along the bonnet at him: his head is in the upper "
   "middle of the frame with his face UPRIGHT and turned toward the camera (dazed, eyes half open and unfocused, mouth closed), his body comes toward "
   "the camera along the bonnet, both arms flung out to the sides on the bonnet, his legs hanging off the front of the car toward the bottom of the "
   "frame. Because he faces the camera, his LEFT cheek with the red handprint and the yellow-green bruise is on the VIEWER'S RIGHT; his right cheek "
   "(viewer's left) is clean. The whole car front is in frame: beige-tan paint, square headlights dark. Around the car: the dark concrete garage, a "
   "pillar with a yellow-and-black band, cold blue-green tube light, deep blue shadows, no orange light. A few small bits of glass on the bonnet. "
   "Logan has exactly two arms and two legs." + NOCAR + " " + GROUND + " " + NOTEXT, [LH, GA])
K['logan_touch'] = j('logan_touch.png', STYLE + "\n" + LG1 + "\n" + LREF1 + "\n"
   "Image: a close shot (chest up) of Logan sitting slumped against the cracked spider-webbed WINDSCREEN of a beige-tan car, on its bonnet, facing the "
   "camera, head upright. He has just been slapped and cannot believe it: eyebrows up, eyes wide and offended, MOUTH CLOSED (lips together). His LEFT "
   "hand (on the VIEWER'S RIGHT) is raised with only the FINGERTIPS lightly touching the lower edge of his own LEFT cheek near the jaw, just BELOW the "
   "red handprint, so the whole red handprint on that cheek stays clearly visible above his fingers. His right arm hangs down out of frame, right "
   "shoulder low (viewer's left). His LEFT cheek (viewer's right) has the red handprint and, above it under the eye, the yellow-green bruise; his RIGHT "
   "cheek (viewer's left) is clean. Nosebleed and split lower lip visible. Behind him the white web of cracks in the glass and dark garage beyond, cold "
   "blue-green light. One person, exactly two arms, five fingers on the visible hand. " + GROUND + " " + NOTEXT, [LH])
# ---------------------------------------------------------------- 丝雨 at her desk (REC dot and all screen text are added in code)
K['siyu_shout'] = j('siyu_shout.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + DESK + "\n"
   "Image: a medium shot from the front, the camera just above the laptop lid looking at her: Siyu leans far forward over the desk toward her laptop "
   "screen with BOTH hands gripping the two side edges of the open laptop lid, eyes wide with alarm, eyebrows up, MOUTH CLOSED (lips pressed "
   "together) for this drawing. Her face is in the upper middle of the frame, fully visible, facing the camera. Hair falling forward. Siyu has exactly "
   "two arms, five fingers on each hand. " + GROUND + " " + NOTEXT, [SR1, SR2])
K['siyu_right'] = j('siyu_right.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + DESK + "\n"
   "Image: a medium shot from the front, slightly from the left of her desk: Siyu sits at the desk facing the camera and stabs her RIGHT arm straight "
   "out to HER right side (toward the VIEWER'S LEFT edge of the frame), index finger pointing hard, the arm fully extended at shoulder height; her LEFT "
   "hand is flat on the desk beside the laptop. She stares at the laptop screen in front of her, urgent and frantic, eyebrows down, MOUTH CLOSED "
   "(lips pressed together) for this drawing. Her face is in the middle of the frame, fully visible. Siyu has exactly two arms, five fingers on each "
   "hand. " + GROUND + " " + NOTEXT, [SR1, SR2])
K['siyu_chair'] = j('siyu_chair.png', STYLE + "\n" + SIYU + " Light-blue jeans, white socks, no shoes.\n" + SREF + "\n" + DESK + "\n"
   "Image: a full-body LOW-ANGLE shot from the far side of the desk: Siyu is STANDING UP ON THE SEAT of her grey swivel office chair, both feet on the "
   "seat, knees a little bent for balance, towering over her desk and her open laptop (seen from behind, its lid toward us). She bends forward at the "
   "waist and POINTS straight DOWN at the laptop screen with her RIGHT index finger, her LEFT hand planted on the top of the chair back for balance. "
   "Furious and completely serious, eyebrows down, MOUTH CLOSED (lips pressed together) for this drawing. Her whole body from head to feet is inside "
   "the frame, her face clearly visible and lit by the laptop. Siyu has exactly two arms and two legs, five fingers on each hand. " + GROUND + " "
   + NOTEXT, [SR1, SR2])
# ---------------------------------------------------------------- row 5: 胖哥
K['fat_finger'] = j('fat_finger.png', STYLE + "\n" + DUO.split('THIN BRO')[0] + "He holds nothing in this image (no sunflower seeds).\n"
   "The attached sheet shows Fat Bro exactly (the short chubby one: buzz cut, thin moustache, navy overalls over a grey t-shirt, black headset with a "
   "boom mic, brown work boots). Only Fat Bro is in this image; Thin Bro is NOT in it. " + GREF + "\n"
   "Image: a low shot at floor level in the underground garage at night. FAT BRO lies FLAT ON HIS FRONT on the grey concrete floor, face down, exactly "
   "where he tripped and fell: his body stretched out across the frame with his head toward the left, his cheek and nose pressed on the concrete, his "
   "face turned a little toward the camera so we see one squashed cheek, one small serious eye and the thin moustache, mouth hidden against the floor. "
   "He has not tried to get up. His LEFT arm lies flat on the floor; his RIGHT arm is bent at the elbow with the forearm straight UP and ONE index "
   "finger raised high, like a man politely adding a point in a meeting. Just behind his boots, on the floor, sits a plain WHITE bathroom scale seen "
   "from the side (its top not visible). Cold blue-green tube light, deep blue shadows, a pillar with a yellow-and-black band behind him, no orange "
   "light. One person only, exactly two arms and two legs, five fingers on each hand. " + GROUND + " " + NOTEXT, [SP, GA])
# ---------------------------------------------------------------- row 6: 大山 winds up the other hand (the gold ghost and HUD are code)
K['dashan_loom'] = j('dashan_loom.png', STYLE + "\n" + DASHAN + "\n" + DREF + " " + GREF + "\n"
   "Image: a LOW-ANGLE shot from the eye level of a man he has just knocked down, looking up at DA SHAN standing in the garage, facing the camera, "
   "his whole body from head to shoes inside the frame, in the middle of the frame, enormous under the low concrete ceiling. He is calm and unhurried. "
   "His RIGHT arm (on the VIEWER'S LEFT) hangs relaxed at his side. His LEFT arm (on the VIEWER'S RIGHT) is drawn far BACK and OUT to his left side at "
   "shoulder height, elbow slightly bent, the huge chalk-white LEFT palm open and turned forward, fingers spread: winding up a slow, enormous open-hand "
   "slap. Mouth closed, sleepy eyes looking down at the camera. Behind him the dark garage: concrete pillars with yellow-and-black bands, one cold "
   "blue-green tube light above and behind his head, deep blue shadows, the parked cars small and far behind him. No orange light. Da Shan has "
   "exactly two arms and two legs, five fingers on each hand." + NOCAR + " " + GROUND + " " + NOTEXT, [DS, GA])
# ---------------------------------------------------------------- row 8: which one makes an L
K['logan_thumbs'] = j('logan_thumbs.png', STYLE + "\n" + LG1 + "\n" + LREF1 + "\n" + GBG + "\n"
   "Image: a medium close shot (waist up) of Logan standing, facing the camera, in a panic. He holds BOTH hands up in front of his chest at chin "
   "height with the PALMS facing the camera, doing the schoolchild trick for telling left from right: on EACH hand the INDEX finger points straight UP "
   "and the THUMB sticks straight out sideways at a right angle, the two thumbs pointing INWARD toward each other, and the other three fingers (middle, "
   "ring, little) are CURLED down into the palm. So each hand makes an L shape from one index finger and one thumb. Each hand has exactly five "
   "fingers: one index up, one thumb out, three curled. His right hand (viewer's left) is held a little lower than his left because that shoulder is "
   "hurt. He stares down at his own two hands, eyes darting, eyebrows knotted, MOUTH CLOSED (lips together), a bead of sweat. Facing the camera: his "
   "LEFT cheek with the red handprint and the yellow-green bruise is on the VIEWER'S RIGHT; his right cheek (viewer's left) is clean. The hands do not "
   "cover his face. One person, exactly two arms. " + GROUND + " " + NOTEXT, [LH])
# ---------------------------------------------------------------- row 9: sitting on the concrete (stars are code)
K['logan_sit'] = j('logan_sit.png', STYLE + "\n" + LG2 + "\n" + LREF2 + " " + GREF + "\n"
   "Image: a full-body shot at floor level in the garage. Logan has been slapped a second time and now SITS on the concrete floor facing the camera, "
   "legs stretched out in front of him toward the camera and a little apart, leaning back on his LEFT hand (viewer's right) planted on the floor "
   "behind him, his right arm limp in his lap, right shoulder low. His head lolls slightly to one side; he is DIZZY: eyes unfocused and half-lidded, "
   "looking at nothing, mouth closed in a small wobbly line. Facing the camera, BOTH cheeks show a bright red handprint, a matching pair, plus the "
   "nosebleed, the split lower lip and the yellow-green bruise under his LEFT eye (viewer's right). There is clear empty dark space above his head. "
   "Behind him: the grey concrete floor with a faded yellow line, a pillar with a yellow-and-black band, a bare concrete wall, dark garage, cold "
   "blue-green tube light, no orange light. NO cars anywhere in the frame. Head to shoes inside the frame, grey socks over the tucked-in pant cuffs visible. Exactly two arms and two legs. " + GROUND + " "
   + NOTEXT, [LH, GA])
# ---------------------------------------------------------------- row 12: shouting at the phone
K['logan_yell'] = j('logan_yell.png', STYLE + "\n" + LG2 + "\n" + LREF2 + "\n"
   "Image: a low shot at floor level in the garage. On the RIGHT side of the frame, in the foreground, a SMARTPHONE stands on the concrete floor "
   "leaning against the front TYRE of a DARK-BLUE sedan, its screen facing left and toward the camera; the phone's SCREEN is a plain flat BRIGHT GREEN "
   "rectangle (pure chroma-key green, completely blank, no picture, no reflection, no icons). On the LEFT and centre, Logan is on the floor, propped up "
   "on his LEFT elbow and forearm, his upper body twisted toward the phone, his head turned so his nose points to the VIEWER'S RIGHT toward the phone, "
   "leaning in to argue with it, outraged, eyebrows down, MOUTH CLOSED (lips pressed together) for this drawing. In this three-quarter view we see "
   "mainly his RIGHT cheek, which carries a bright red handprint; the nosebleed and split lower lip show; the yellow-green bruise is on the far side "
   "by his left eye and is mostly hidden. His right arm lies low along his body, the right hand resting on the floor. His legs trail off to the left. "
   "Dark concrete, cold blue-green light, deep blue shadows, no orange light. One person, exactly two arms and two legs, one phone." + NOCAR + " "
   + GROUND + " " + NOTEXT, [LH])
# ---------------------------------------------------------------- row 14: the kick (comic, nothing graphic)
K['kick'] = j('kick.png', STYLE + "\n" + DASHAN + "\n" + LOGAN.split('Short dark-golden')[0] + "Short dark-golden honey-blond hair. " + OUTFIT3 + "\n"
   + DREF + " The second attached image shows how big Da Shan is next to Logan: keep that scale.\n"
   "Image: a COMIC anime shot from a very LOW angle, the camera on the garage floor just behind Logan's head, looking up. In the FOREGROUND at the "
   "bottom of the frame Logan lies flat on his BACK on the concrete with his head nearest the camera, so we see the TOP and back of his blond head, "
   "his shoulders in the black hoodie and both arms flat on the floor (his face is NOT visible). He has kicked straight up: his LEFT leg is perfectly "
   "STRAIGHT and VERTICAL like a flagpole, black sweatpants tucked into a grey sock, the white shoe at the top, the sole of the shoe pressed up "
   "between Da Shan's legs just below the tracksuit jacket's hem. His right leg lies flat on the floor. DA SHAN stands over him facing the camera, "
   "feet planted wide apart on either side of Logan's hips, towering to the top of the frame, both HANDS ON HIS HIPS, elbows out, completely UNMOVED "
   "and unbothered: back straight, a calm, patient, slightly bored face looking straight ahead over the camera, mouth closed. Nothing graphic, no pain, "
   "no impact marks: the joke is that nothing happens. Behind them the dark garage ceiling with pipes and one cold blue-green tube light, deep blue "
   "shadows, no orange light. Two people. Logan has exactly two arms and two legs; Da Shan has exactly two arms and two legs; each hand has five "
   "fingers. " + GROUND + " " + NOTEXT, [DS, DZ])
K['dashan_hips'] = j('dashan_hips.png', STYLE + "\n" + DASHAN + "\n" + DREF + "\n" + GBG + "\n"
   "Image: a medium LOW-ANGLE shot (thighs up) of DA SHAN standing with both HANDS ON HIS HIPS, elbows out, chest broad, facing the camera. He has "
   "slowly tipped his head DOWN to look at something on the floor at his feet (toward the bottom of the frame), chin tucked into his thick neck, eyes "
   "lowered, with quiet, modest, calm PRIDE: the smallest satisfied closed-mouth smile, MOUTH CLOSED (lips together). His whole face is clearly visible "
   "and well lit from below-front. Chalk dust on the backs of his fingers where they rest on his hips. One person, exactly two arms, five fingers on "
   "each hand. " + GROUND + " " + NOTEXT, [DS])
K['logan_flat'] = j('logan_flat.png', STYLE + "\n" + LG2 + "\n" + LREF2 + "\n"
   "Image: a TOP-DOWN shot, the camera directly above, looking straight down at Logan lying FLAT ON HIS BACK on the grey concrete garage floor, arms "
   "out at his sides, palms up, completely defeated. His head is at the top-centre of the frame and his face is UPRIGHT in the frame (chin toward the "
   "bottom), seen straight on from the chest up. Deadpan: eyes open, flat and tired, staring straight up at the camera, MOUTH CLOSED in a flat line. "
   "Both cheeks carry a bright red handprint (a matching pair); nosebleed, split lower lip; the yellow-green bruise is under his LEFT eye, which is "
   "on the VIEWER'S RIGHT. A faded yellow parking line and a small oil stain on the concrete beside him, cold blue-green light, no orange light. "
   "One person, exactly two arms, five fingers on each hand. " + GROUND + " " + NOTEXT, [LH])
# ---------------------------------------------------------------- rows 17-19: the puck (hologram, glow and HUD are code)
PUCKD = ("the Lantern device from the second attached image: a small ribbed GOLD paper-lantern-shaped puck with a black cap and base")
K['puck_hand'] = j('puck_hand.png', STYLE + "\n" + DREF + " The second attached image shows the Lantern device.\n"
   "Image: a close shot looking down at the smooth DARK-BLUE BONNET of a parked sedan in the dark garage. In the middle of the bonnet sits " + PUCKD +
   ", glowing softly warm gold, standing upright, TINY. Right beside it, resting flat on the bonnet palm DOWN, is Da Shan's enormous LEFT hand coming "
   "in from the right edge of the frame with a thick wrist and a plain maroon tracksuit cuff: the hand is gigantic next to the device, the device is "
   "no bigger than the NAIL of his thumb. Thick blunt fingers, exactly five, white chalk dust on the fingertips and along the edge of the palm, a "
   "faint chalk smudge on the paint. The hand is NOT touching the device yet: there is a small gap between the thumb and the device. A soft gold "
   "reflection of the device on the blue paint. Cold blue-green light, deep blue shadows, no orange light. One hand only. " + GROUND + " " + NOTEXT, [DS, PL])
K['puck_pinch'] = j('puck_pinch.png', STYLE + "\n" + DREF + " The second attached image shows the Lantern device.\n"
   "Image: an extreme close shot, side-on, just above the smooth DARK-BLUE BONNET of a parked sedan in the dark garage. Da Shan's enormous LEFT hand "
   "comes in from the upper right with a plain maroon tracksuit cuff. Between the tip of his huge THUMB (below) and the tip of his huge INDEX finger "
   "(above) he holds " + PUCKD + ", lifted a few centimetres above the bonnet, the way one holds a bottle cap: the device is TINY between the two "
   "fingertips, clearly smaller than the last joint of his thumb, still whole and undamaged, glowing softly warm gold. His other three fingers are "
   "loosely curled behind. Exactly five fingers on the hand, white chalk dust on the fingertips. Empty dark space in the upper left of the frame. "
   "Cold blue-green light, deep blue shadows, no orange light. One hand only. " + GROUND + " " + NOTEXT, [DS, PL])
K['disc_palm'] = j('disc_palm.png', STYLE + "\n" + DREF + "\n"
   "Image: a close shot looking down into Da Shan's enormous open LEFT hand, held out flat, PALM UP, filling most of the frame, fingers together "
   "pointing to the upper left, thumb on the upper right, exactly five fingers, the palm and the insides of the fingers white with weightlifter's "
   "chalk, a plain maroon tracksuit cuff at the bottom right. In the exact middle of the huge palm lies one TINY FLAT crumpled GOLD DISC, like a "
   "squashed gold bottle cap with fine ribs pressed flat and a bent black rim: a small gadget that has been crushed completely flat. It does NOT "
   "glow: dull dead gold, no light, a tiny curl of grey smoke above it. The disc is no bigger than a coin on that palm. Behind the hand, out of "
   "focus, the dark concrete floor of the garage, cold blue-green light, deep blue shadows, no orange light. One hand only. " + GROUND + " " + NOTEXT, [DS])
K['dashan_look'] = j('dashan_look.png', STYLE + "\n" + DASHAN + "\n" + DREF + "\n" + GBG + " No cars in the frame.\n"
   "Image: a medium shot (waist up) of DA SHAN standing in the garage, turned three-quarters toward the camera. He holds his enormous LEFT hand up "
   "flat in front of his chest, PALM UP, and stares down into it. In the middle of the chalk-white palm lies one TINY flat crumpled dull-GOLD disc, "
   "like a squashed bottle cap, no glow. His RIGHT hand hangs at his side out of frame. His expression is that of an enormous child who has just "
   "broken a vase: eyebrows lifted in the middle, small eyes wide and worried, lips pressed together in a small guilty line, MOUTH CLOSED. His whole "
   "face is clearly visible and well lit. Empty dark space on the left side of the frame. One person, exactly two arms, five fingers on the visible "
   "hand. " + GROUND + " " + NOTEXT, [DS])
# ---------------------------------------------------------------- row 20: the heel on the phone (her face and the cracks are code, on the green screen)
K['heel_phone'] = j('heel_phone.png', STYLE + "\n"
   "Image: an extreme close shot at floor level in a dark underground garage at night. A SMARTPHONE lies FLAT on the grey concrete floor, face up, "
   "seen from above at a slight angle so its screen is a large clear shape in the middle of the frame, its long side running left to right. The "
   "phone's SCREEN is a plain flat BRIGHT GREEN rectangle (pure chroma-key green, completely blank: no picture, no reflection, no icons, no cracks). "
   "The HEEL of an enormous black canvas slip-on shoe with a thin white sole has just come down on the RIGHT END of the phone, covering only the "
   "right quarter of it; the rest of the green screen is fully visible. Above the shoe, a thick ankle and the plain elastic cuff of MAROON tracksuit "
   "trousers. The shoe comes in from the right edge of the frame; the toe points away to the upper right. Behind, out of focus, the bottom of a "
   "dark car tyre and a dark-blue car sill. Cold blue-green light, deep blue shadows, no orange light. One shoe, one phone. " + NOTEXT, [DS])

# ---------------------------------------------------------------- mouth edits (aligned masked edits of the keys; crops made by prep_crops.py)
C = G + 'crops/'
def mouth(k, who, how):
    return {'out': C + k + '.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium', 'refs': [C + k + '_base.png'], 'mask': C + k + '_mask.png', 'fidelity': 'high'}, (
        "Edit ONLY the mouth inside the editable area of this anime drawing; everything else stays pixel-identical (same face, skin, nose, eyes, "
        "injuries, lighting, line style). " + who + " now has the MOUTH OPEN, " + how + " The open mouth spans the FULL width of the original closed "
        "mouth line, from the left corner all the way to the right corner; both corners stay exactly where the closed mouth's corners are; the opening "
        "is symmetrical, not shifted to one side. The whole open mouth, including the full lower-lip outline, sits well inside the editable area with "
        "clear skin below it. Exactly one mouth; no trace of the old closed line. Same thin coloured line art and cel shading. No text.")
MOUTHS = {
    'touch_open': ("The young blond man", "speaking in outraged disbelief: a medium-open mouth, upper teeth showing, dark inside. Keep the red nosebleed line over the upper lip and the small red cut on the lower lip."),
    'thumbs_open': ("The young blond man", "speaking in a panic: a medium-open mouth, upper teeth showing, dark inside. Keep the red nosebleed line over the upper lip and the small red cut on the lower lip."),
    'yell_open': ("The young blond man", "SHOUTING angrily: a wide-open mouth, upper teeth showing, dark inside, seen in three-quarter view. Keep the red nosebleed line over the upper lip and the small red cut on the lower lip."),
    'shout_open': ("The young woman", "SHOUTING in alarm: a wide-open mouth, upper teeth showing, dark inside with a little pink tongue."),
    'right_open': ("The young woman", "SHOUTING urgently: a wide-open mouth, upper teeth showing, dark inside with a little pink tongue."),
    'chair_open': ("The young woman", "SHOUTING furiously: a wide-open mouth, upper teeth showing, dark inside."),
    'look_open': ("The giant man", "saying one quiet, worried word: a small half-open mouth, a hint of upper teeth, dark inside; his worried, guilty expression stays the same."),
    'fat_open': ("The heavy man with the thin moustache", "speaking in a low, grave voice: a small half-open mouth under the moustache, a hint of teeth, dark inside. Keep the moustache and the small chin beard exactly as they are."),
    'hips_open': ("The giant man", "speaking calmly and slowly: a small relaxed half-open mouth, a hint of upper teeth, dark inside; his expression stays calm and modest."),
}
if __name__ == '__main__':
    name, keys = sys.argv[1], sys.argv[2].split(',')
    jobs = []
    for k in keys:
        if k in K: jobs.append(K[k])
        else:
            jb, pr = mouth(k, *MOUTHS[k]); open(P + k + '.txt', 'w').write(pr); jobs.append(jb)
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), ensure_ascii=False, indent=1)
    print(len(jobs), 'jobs ->', f'jobs_{name}.json')
