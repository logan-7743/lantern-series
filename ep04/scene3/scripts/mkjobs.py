# Ep04 scene 3 ("九 / 酒", the noodle shop at night) keys + mouth edits.  usage: mkjobs.py <batch | key,key[@newname] | patchkey,patchkey> [quality]
# Character wording: ep01/scripts/mkjobs.py (STYLE, NOTEXT, LOGAN, SIYU), ep04/ref/scripts/mkjobs.py (GL_ON, EVERYDAY, HEAL), ep02/scene2/scripts/mkjobs.py (OWNER, NIGHT).
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep04/scene3/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep04/ref/'
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
STYLE, NOTEXT, LOGAN, SIYU = n1['STYLE'], n1['NOTEXT'], n1['LOGAN'], n1['SIYU']
ns = {'__name__': 'ref'}
_src = open(REF + 'scripts/mkjobs.py').read()
exec(_src[_src.index('ORIG = '):_src.index('SHEETBG = ')], ns)
GL_ON, EVERYDAY, HEAL = ns['GL_ON'].replace('(ON in every figure)', '(ON)'), ns['EVERYDAY'].replace(' (identical in every figure)', ''), ns['HEAL']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep04.png'; SET = REF + 'set_noodle.png'
SY = R + 'ep02/scene2/gen/s_talk.png'; SY2 = R + 'ep01/scene4/gen/siyu_cage.png'
OW = R + 'ep01/scene2/gen/n_owner.png'; OW2 = R + 'ep02/scene2/gen/o_flat.png'; LSEAT = R + 'ep01/scene2/gen/n_thank.png'
LH = LOGAN.split(' Everyday look:')[0] + GL_ON + " They are plain thin dark-grey glasses, nothing attached to them." + EVERYDAY + HEAL
LREF = ("The FIRST attached image is Logan's character sheet for this episode: copy his face, hair, glasses, the white tape on his nose, the faint pink "
        "handprint on EACH cheek, the lip scab, the faint yellow trace by HIS LEFT eye, and the brown corduroy jacket with the cream fleece collar over "
        "the black t-shirt, exactly.")
LFACE = (" On his face, clearly visible: the short WHITE tape strip across the bridge of his nose just under the glasses bridge; a FAINT PINK handprint "
         "(pale finger stripes) on HIS LEFT cheek (viewer's RIGHT) and another on HIS RIGHT cheek (viewer's LEFT); the thin dark scab on his lower lip; a "
         "small faint YELLOW trace on the skin at the outer corner of HIS LEFT eye only (viewer's RIGHT), on the skin, the lens is clear and colourless. "
         "NO blood anywhere. His RIGHT shoulder (viewer's LEFT) hangs clearly lower than his left.")
OWNER = ("Character \"the noodle-shop owner\": a fictional Chinese man about 50, big and broad with a round belly and thick strong forearms, a round "
         "face with ruddy cheeks, a thick black moustache, a short black buzz cut going grey at the temples, small bright eyes and bushy "
         "eyebrows. Outfit: a faded white sleeveless undershirt under a dark-navy canvas work apron, a white towel draped around his neck, bare arms.")
OREF = "The attached image of the owner is the exact reference for him (same man, same face, moustache, undershirt, apron, towel) and for the shop behind him."
NIGHT = ("Setting: NIGHT on a sidewalk in a gleaming high-tech Chinese city, the tiny family noodle stall from the attached set image: an open front "
         "with a warm yellow-lit kitchen counter and a big steaming soup pot, a glowing red sign board that is completely blank (no characters), round "
         "red paper lanterns. Out front on the wet pavement: small square folding tables with scuffed dark-wood tops and blue plastic stools. Behind and "
         "above: enormous glass skyscrapers with cool blue and magenta neon light strips (no lettering), a parked e-scooter. Warm tungsten light from "
         "the shop against the cool neon night. Match the reference's set, palette and lighting exactly.")
LBG = ("Background, soft focus, the same as in the attached picture of him at this table: he sits at the folding table outside the noodle stall at NIGHT; "
       "behind him on the LEFT of the frame the warm yellow-lit open kitchen with its steaming pot and red paper lanterns, on the RIGHT the wet pavement, "
       "a parked e-scooter and the blue and magenta neon towers. No readable signs.")
SBG = ("Background, soft focus, the same as in the attached picture of her at this table: NIGHT at the noodle stall, behind her on the left the warm "
       "kitchen window and red paper lanterns, on the right the wet pavement, the parked e-scooter and the blue and magenta neon towers. No readable signs.")
SREF = ("The attached image of the young woman at the noodle-stall table is the exact reference for Siyu's face, hair, camel coat open over the cream "
        "cardigan, and for the background behind her. (Ignore what her hands do there and ignore the upright phone in it.)")
GROUND = ("Everything is grounded: stool legs on the pavement, bowls flat on the table, hands wrapping what they hold, nothing floating. Correct anatomy, "
          "five fingers on every hand, exactly two arms per person.")
BOWL = "a big white ceramic bowl of beef noodle soup (wide noodles, sliced beef, green scallions, a slick of red chili oil)"
EGGB = BOWL[:-1] + ", and one halved soy-braised EGG lying on top, golden yolk up)"
PHONE_DOWN = ("Siyu's own smartphone lies FLAT and FACE-DOWN on the table top beside a small dark glass VINEGAR BOTTLE: we see only the phone's plain "
              "dark-graphite BACK with a small camera-lens block in one corner (no logo, no writing); its screen is against the wood. It is NOT standing "
              "up, NOT leaning on anything, and there is NO tripod.")
GBOT = ("a SMALL squat bottle of clear GREEN glass with a short neck and a plain metal screw cap, with ONE plain rectangular WHITE paper LABEL on its "
        "front that is completely BLANK (pure white, nothing printed or written on it)")
CUP = "tiny plain white porcelain THIMBLE CUP (a shot-sized liquor cup, no handle, about 3 cm tall)"
PINKP = ("a smartphone in a plain PINK case; we see only the BACK of the phone: plain pastel pink with a small camera-lens block in the top corner and "
         "ONE small round cartoon CAT-FACE STICKER (a simple white cat head with two dot eyes) stuck on the lower half; no logo, no writing")
K = {}
K['est'] = j('est.png', STYLE + "\n" + LH + "\n" + SIYU + "\n" + OWNER + "\n" + NIGHT + "\n"
   "The FIRST attached image is the SET: redraw EXACTLY the same place from the same camera position (kitchen window and blank red signboard on the "
   "left, red lanterns, folding tables and blue stools on wet paving, the scooter at the right, the neon skyline). The SECOND image is Logan's character "
   "sheet (brown corduroy jacket with cream fleece collar, glasses, white tape on his nose). The THIRD shows Siyu (camel coat over cream cardigan, long "
   "chestnut hair). The FOURTH shows the owner.\n"
   "Image: a WIDE establishing shot, the same framing as the set image, figures medium-small. At the CENTRE folding table: LOGAN sits on the blue "
   "stool on the LEFT side of the table, facing right toward Siyu, shoulders slumped, both forearms on the table edge, head a little down, tired; he "
   "wears the brown corduroy jacket, blue jeans and white sneakers, glasses on, a small white tape strip on his nose. SIYU sits on the blue stool on the "
   "RIGHT side of the table, facing left toward him, upright in her camel coat, hands in her lap, quiet and tired, NOT filming. The OWNER stands "
   "behind the table on its far side, between the two of them, leaning forward and SETTING DOWN two big steaming white bowls of beef noodle soup at "
   "the same time, one in each hand, one bowl in front of Logan and one in front of Siyu; he looks down at Logan, silent, mouth closed. On the table "
   "top: a small dark glass vinegar bottle and a pot of chopsticks in the middle; a stainless-steel FORK lying beside Logan's bowl; Siyu's smartphone "
   "lying FLAT, face-down, beside the vinegar bottle. There is NO tripod and no phone standing up. At the folding table on the FAR LEFT, small, a lone "
   "ordinary middle-aged man in a grey jacket sits on a stool eating noodles from a bowl. Nobody is in the kitchen. Exactly four people. Logan, Siyu "
   "and the owner each have exactly two arms. " + GROUND + " " + NOTEXT, [SET, LS, SY, OW])
K['egg'] = j('egg.png', STYLE + "\n" + OWNER + "\nThe attached image shows the owner and the noodle-stall table at night: match its table, bowls, light and palette.\n"
   "Image: a CLOSE-UP of the scuffed dark-wood folding table top at night, seen from above at about 45 degrees, warm lantern light, no faces in frame.\n"
   "LEFT third of the frame: " + PHONE_DOWN + " The phone and the vinegar bottle are large and clearly drawn, with clear empty table around them.\n"
   "RIGHT two thirds of the frame: " + BOWL + ", steaming, sitting flat on the table with a pair of wooden chopsticks resting across its rim. From the "
   "TOP RIGHT corner the owner's thick bare right forearm and hand reach in holding a steel soup LADLE by its handle; in the ladle's bowl sits ONE "
   "halved soy-braised EGG (brown outside, golden yolk), tipped and just about to slide into the soup. Exactly ONE hand in the frame, five fingers, "
   "wrapped around the ladle handle; the forearm is bare (no sleeve), a strip of dark-navy apron at the frame edge. No other person. Soft-focus wet "
   "pavement and neon reflections beyond the table edge at the top left. " + NOTEXT, [OW2])
K['lph'] = j('lph.png', STYLE + "\n" + LH + "\n" + LREF + " The SECOND attached image shows him at this same table in an earlier episode: use it ONLY for the seat, table and background (there he has no injuries and holds a spoon: ignore that).\n" + LBG + "\n"
   "Image: a medium shot (head to waist), FRONT view, camera across the table from him. Logan sits at the folding table and holds " + PINKP + " up in "
   "front of his chest in his LEFT hand (the hand on the VIEWER'S RIGHT), the screen toward his own face and the pink back toward us. He STARES at "
   "the screen in flat disbelief: eyebrows drawn together and up, eyes wide behind the glasses, jaw set, mouth CLOSED in a tight line. His RIGHT arm "
   "(viewer's left) rests heavy on the table edge. In front of him on the table: " + EGGB + ", untouched, with a stainless-steel FORK lying beside it. "
   "No green bottle, no cups." + LFACE + " Exactly two arms, five fingers on each hand, one phone. " + GROUND + " " + NOTEXT, [LS, LSEAT])
K['sarm'] = j('sarm.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + SBG + "\n"
   "Image: a medium shot (head to waist), FRONT view, camera across the table from her. Siyu sits at the folding table and has thrown her RIGHT arm "
   "(the arm on the VIEWER'S LEFT) STRAIGHT UP above her head, hand open, calling for the owner like a regular WITHOUT turning round: her head and "
   "shoulders still face the camera, eyes half-lidded and fixed flatly ahead, deadpan and fed up, her mouth OPEN wide in a shout. Her LEFT hand "
   "(viewer's right) lies flat on the table. On the table in front of her: " + EGGB + " with wooden chopsticks resting across the rim. On the table at "
   "the VIEWER'S RIGHT: " + PHONE_DOWN + " No green bottle, no cups yet. Siyu has exactly two arms (right: raised overhead; left: on the table), five "
   "fingers on each hand. " + GROUND + " " + NOTEXT, [SY])
K['lpuz'] = j('lpuz.png', STYLE + "\n" + LH + "\n" + LREF + " The SECOND attached image shows him at this same table in an earlier episode: use it ONLY for the seat and background.\n" + LBG + "\n"
   "Image: a medium close-up (head to mid-chest), FRONT view, camera across the table from him. Logan is honestly PUZZLED: his head is turned just a "
   "little toward the LEFT of the frame and his EYES glance sideways toward the kitchen behind him at the left, one eyebrow raised, the other low, "
   "mouth CLOSED in a small confused line, as if asking how the cook could possibly know. His LEFT hand (viewer's right) is half raised beside his "
   "chest with the index finger pointing back over his shoulder toward the kitchen; his right arm is down, out of frame. His whole mouth is clearly "
   "visible and nothing overlaps it." + LFACE + " Exactly one hand visible, five fingers. " + NOTEXT, [LS, LSEAT])
K['stalk'] = j('stalk.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + SBG + "\n"
   "Image: a CLOSE-UP (head and shoulders only), FRONT view, Siyu sitting at the noodle stall at night, her head in the centre of the frame, looking "
   "at the person across the table (just beside the camera). She is flat, tired and dry, explaining something obvious without any smile: eyelids a "
   "little lowered, eyebrows level, mouth CLOSED in a small neutral line. Camel coat collar and cream cardigan at her shoulders. Her hands and the "
   "table top are OUT of frame (the frame ends at her upper chest). Her whole mouth is clearly visible. " + NOTEXT, [SY, SY2])
K['bottle'] = j('bottle.png', STYLE + "\n" + OWNER + "\nThe attached image shows the owner and the noodle-stall table at night: match its table, light and palette.\n"
   "Image: a CLOSE-UP of the scuffed dark-wood folding table top at night, camera at table height looking straight across it, warm lantern light, "
   "soft-focus neon night behind. In the CENTRE of the frame the owner's thick bare RIGHT hand and forearm come down from the top of the frame and "
   "SET DOWN " + GBOT + ". His fingers are wrapped round the bottle's NECK and shoulder only, so the whole white label on the bottle's body is fully "
   "visible, flat-on to the camera, large and empty. The bottle is full of clear liquor and stands upright on the wood. Beside the bottle on the "
   "RIGHT stand TWO " + CUP + "S, empty, side by side. The LEFT third of the frame is calm dark background. Exactly ONE hand in the frame, five "
   "fingers; bare forearm, no sleeve. No faces. No other objects. " + NOTEXT, [OW2])
K['lcup'] = j('lcup.png', STYLE + "\n" + LH + "\n" + LREF + " The SECOND attached image shows him at this same table in an earlier episode: use it ONLY for the seat, table and background.\n" + LBG + "\n"
   "Image: a medium shot (head to waist), FRONT view, camera across the table from him. Logan leans forward with BOTH ELBOWS on the table. His LEFT hand "
   "(the hand on the VIEWER'S RIGHT) holds one " + CUP + " between thumb and two fingertips in front of his chin: the cup looks absurdly TINY in his "
   "big hand. His RIGHT forearm (viewer's left) lies flat on the table, hand relaxed. He looks across the table at the person opposite (just beside the "
   "camera), worn out and low, eyebrows slightly raised in the middle, mouth CLOSED. His whole mouth is clearly visible above the cup; the cup and hand do "
   "NOT cover his mouth or chin. On the table at the VIEWER'S RIGHT edge stands a small squat green glass bottle with a blank white label; his noodle "
   "bowl with a fork in it is pushed to the viewer's left." + LFACE + " Exactly two arms, five fingers on each hand, one cup. " + GROUND + " " + NOTEXT, [LS, LSEAT])
K['pour'] = j('pour.png', STYLE + "\nThe attached image shows the noodle-stall table at night: match its table, light and palette.\n"
   "Image: an extreme CLOSE-UP at table height, warm lantern light, soft-focus red lanterns and neon behind. Exactly TWO hands.\n"
   "From the LEFT edge of the frame: a young man's LEFT hand in the cuff of a tan-brown CORDUROY jacket sleeve holds one " + CUP + " standing on the "
   "dark-wood table, steadying it with thumb and two fingers.\n"
   "From the RIGHT edge of the frame: a young woman's slim RIGHT hand, in the cuff of a cream chunky-knit cardigan under a camel wool coat sleeve, holds "
   "a small squat GREEN glass bottle tilted, and POURS a thin stream of clear liquor from its mouth into the cup. The bottle's label is turned away from "
   "the camera: we see only plain green glass. The cup is FULL TO THE VERY BRIM, the clear liquid bulging above the rim, one drop running down its side "
   "onto the wood. Exactly two hands, five fingers each, one cup, one bottle. No faces. " + NOTEXT, [OW2])
K['clink'] = j('clink.png', STYLE + "\nThe attached image shows the noodle-stall table at night: match its light and palette.\n"
   "Image: an extreme CLOSE-UP, warm lantern light, soft-focus red paper lanterns and blue neon bokeh behind. Exactly TWO hands meet in the CENTRE of the "
   "frame above a dark-wood table, each holding one " + CUP + " full of clear liquor, and the two cups TOUCH rim to rim in a toast.\n"
   "From the LEFT edge: a young man's LEFT hand in the cuff of a tan-brown CORDUROY jacket sleeve, the tiny cup pinched between his thumb and two "
   "fingers. From the RIGHT edge: a young woman's slim RIGHT hand in the cuff of a cream chunky-knit cardigan under a camel wool coat sleeve, holding "
   "her cup the same way, held a little LOWER than his (the polite way). A drop of liquor jumps where the rims meet. Exactly two hands, five fingers "
   "each, two cups. No faces. " + NOTEXT, [OW2])
K['lred'] = j('lred.png', STYLE + "\n" + LH + "\n" + SIYU + "\n" + NIGHT + "\n"
   "The FIRST attached image is Logan's character sheet. The SECOND shows Siyu at this table. The THIRD is the set.\n"
   "Image: a medium TWO-SHOT at the folding table at night, both seen from the chest up, FRONT view of both (they sit at two adjacent sides of the small "
   "table and both face roughly toward the camera). LOGAN is on the LEFT half of the frame; SIYU is on the RIGHT half.\n"
   "LOGAN has just swallowed a full cup of strong grain liquor: his WHOLE FACE is flushed bright RED right up to the hairline and the ears, his eyes "
   "squeezed half shut and WATERING, a tear at each corner, his mouth clamped shut in a wobbly line, shoulders hunched, fighting not to cough. His LEFT "
   "hand (viewer's right) holds his EMPTY " + CUP + " down on the table. His glasses are ON, the white tape strip is on his nose, brown corduroy jacket "
   "with the cream fleece collar. (No steam or smoke: leave the air above his head empty.)\n"
   "SIYU is completely unbothered: her own cup is already empty and she is calmly POURING herself another from a small squat green glass bottle held "
   "in her RIGHT hand (viewer's left of her body), tilted over her tiny cup, which her LEFT hand steadies on the table; her eyes are on the pour, face "
   "flat and normal in colour, mouth closed. The bottle's label is turned away from the camera (plain green glass only). On the table between them: two "
   "noodle bowls pushed aside, a fork by Logan's bowl, a small dark vinegar bottle with her phone lying flat and face-down beside it.\n"
   "Logan has exactly two arms; Siyu has exactly two arms; four arms in total, each attached to the correct shoulder, five fingers on each hand. Exactly "
   "two people. " + GROUND + " " + NOTEXT, [LS, SY, SET])
K['sdrink'] = j('sdrink.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + SBG + "\n"
   "Image: a medium shot (head to table), FRONT view, camera across the table from her and slightly above the table top, so the table fills the bottom "
   "third of the frame. Siyu DRINKS: her head tipped back a little, eyes closed, a " + CUP + " at her lips in her RIGHT hand (the hand on the VIEWER'S "
   "LEFT), swallowing it in one go, no expression. Her LEFT arm (viewer's right) is stretched down to the table and its fingertips still rest on top of "
   "her smartphone, which she has just put back down. In the LOWER RIGHT foreground of the frame, large and clearly drawn: " + PHONE_DOWN + " Near the "
   "lower left on the table: a small squat green glass bottle (its label turned away, plain green glass only) and her noodle bowl. Siyu has exactly two "
   "arms (right: cup at her lips; left: fingertips on the phone), five fingers on each hand. " + GROUND + " " + NOTEXT, [SY])
K['lsick'] = j('lsick.png', STYLE + "\n" + LH + "\n" + LREF + " The SECOND attached image shows him at this same table in an earlier episode: use it ONLY for the seat, table and background.\n" + LBG + "\n"
   "Image: a medium shot (head to waist), FRONT view, camera across the table from him. Logan is about to be SICK from the liquor: his face has gone "
   "a pale GREY-GREEN, sweat on his forehead, his eyes wide and glassy behind the glasses, eyebrows up in alarm. His LEFT hand (the hand on the VIEWER'S "
   "RIGHT) is CLAMPED flat over his mouth, cheeks puffed out behind it; his body leans and sways to one side. His RIGHT hand (viewer's left) grips the "
   "edge of the table. On the table in front of him: TWO empty " + CUP + "S, one fallen on its side, and a small squat green glass bottle (label turned "
   "away, plain green glass only); his noodle bowl with a fork pushed aside. Glasses ON; the white tape strip on his nose; brown corduroy jacket with "
   "the cream fleece collar. Visible above his hand: the faint pink finger stripes high on each cheek and the small faint yellow trace at the outer "
   "corner of HIS LEFT eye (viewer's RIGHT) only. NO blood, and nothing comes out of his mouth. His RIGHT shoulder (viewer's LEFT) is lower than his "
   "left. Exactly two arms, five fingers on each hand. " + GROUND + " " + NOTEXT, [LS, LSEAT])
K['scoat'] = j('scoat.png', STYLE + "\n" + SIYU + "\n" + NIGHT + "\nThe FIRST attached image shows Siyu at this table (her face, hair, camel coat). The SECOND is the set: the folding table on its far left is where the other customer sits.\n"
   "Image: a wide medium shot at the noodle stall at night. RIGHT HALF of the frame, large, seen from the waist up, FRONT view: SIYU sits at her table "
   "and has jerked BACK in alarm, BOTH hands pulling the two front edges of her camel coat tightly SHUT across her chest, right hand over left, "
   "shoulders up, eyes huge, eyebrows shot up, mouth OPEN in a shocked half-shout, staring at someone across the table (beside the camera). On her "
   "table: her noodle bowl, a small green glass bottle (plain, label turned away), a small dark vinegar bottle with her phone lying flat face-down "
   "beside it.\n"
   "LEFT HALF of the frame, in the middle distance and IN FOCUS, clearly drawn, about half her size: at the next folding table an ordinary middle-aged "
   "Chinese man in a plain grey zip jacket sits on a blue stool, FROZEN mid-slurp: he holds a white noodle bowl up near his chin with one hand and "
   "chopsticks in the other, a bunch of noodles hanging from his mouth down into the bowl, his eyes swivelled sideways, wide, staring toward Siyu's "
   "table. Behind him the warm kitchen window and red lanterns.\n"
   "Exactly two people. Each has exactly two arms and five fingers on each hand. " + GROUND + " " + NOTEXT, [SY, SET])
K['obucket'] = j('obucket.png', STYLE + "\n" + OWNER + "\n" + OREF + " The SECOND attached image shows the same man with a flat, unimpressed look: use that face.\n" + NIGHT.replace("from the attached set image", "from the attached images") + "\n"
   "Image: a medium shot (head to thighs), FRONT three-quarter view. The owner STANDS beside the folding table on the wet pavement and holds a plain RED "
   "PLASTIC BUCKET (an ordinary round red bucket with a thin white wire handle, completely plain, no label) OUT at full ARM'S LENGTH toward the LEFT "
   "side of the frame with his RIGHT hand (the hand on the VIEWER'S LEFT), gripping its rim, the arm straight and level, as far from his own body as it "
   "will go; the whole bucket is inside the frame. His LEFT hand (viewer's right) rests on his hip. He does not look at the bucket: his face is turned "
   "toward the camera with a flat, patient, seen-it-all look, eyebrows level, mouth CLOSED under his moustache, like a teacher correcting a small "
   "mistake. His whole mouth is clearly visible. Behind him the warm kitchen window, red lanterns and the neon night. Exactly one person, exactly two "
   "arms (right: holding the bucket out; left: on his hip), five fingers on each hand. " + NOTEXT, [OW, OW2])
K['bwide'] = j('bwide.png', STYLE + "\n" + OWNER + "\n" + SIYU + "\n" + NIGHT + "\n"
   "The FIRST attached image shows the owner. The SECOND shows Siyu at this table. The THIRD is Logan's character sheet (only his blond hair and the "
   "brown corduroy jacket with the cream fleece collar will be seen). The FOURTH is the set.\n"
   "Image: a medium-wide shot of the centre folding table at night, three people, the camera on the pavement in front of the table.\n"
   "LEFT of the frame: LOGAN sits on his blue stool, bent far FORWARD with his whole FACE DOWN INSIDE a plain RED PLASTIC BUCKET: his face is completely "
   "hidden by the bucket; we see ONLY the top and back of his short honey-blond HAIR above the bucket's rim, and his hunched back and shoulders in the "
   "tan-brown corduroy jacket with the cream fleece collar. His two hands grip the bucket's rim, one on each side. Nothing is visible inside the "
   "bucket and nothing spills.\n"
   "CENTRE: the OWNER stands right beside him holding the red bucket steady from underneath with BOTH hands, patient, and looks straight UP at the "
   "night SKY, head tipped back, mouth closed, waiting for it to be over.\n"
   "RIGHT of the frame: SIYU sits on her stool on the other side of the table, leaning AWAY, her face turned aside with eyes shut and lips pressed "
   "together, using BOTH hands to SLIDE her noodle bowl along the table top toward the far right edge, away from him. On the table: Logan's bowl with a "
   "fork, a small green glass bottle (plain, label turned away), two tiny white cups, a small dark vinegar bottle with her phone lying flat face-down.\n"
   "Exactly three people; each has exactly two arms; six arms in total, each attached to the correct shoulder; five fingers on each visible hand. "
   + GROUND + " " + NOTEXT, [OW, SY, LS, SET])
K['sclose'] = j('sclose.png', STYLE + "\n" + SIYU + "\n" + SREF + " The SECOND attached image is another close view of her face.\n" + SBG + "\n"
   "Image: a tight CLOSE-UP of Siyu's face (forehead to collar), FRONT view, her head slightly tilted, her eyes looking a little DOWN and to the LEFT "
   "of the frame at someone bent over beside her. For the first time tonight her guard is down: her eyebrows are drawn together and up in the middle, "
   "her eyes are soft, worried and a little hurt, with a faint shine; her mouth is CLOSED, small and unsure, no smile. Loose strands of her long "
   "chestnut hair by her cheek; camel coat collar and cream cardigan at the bottom edge. Her whole mouth is clearly visible, well above the bottom "
   "third of the frame. Warm lantern light on one cheek, cool blue neon rim light on the other. " + NOTEXT, [SY, SY2])
BATCH = {'a': ['est', 'egg', 'lph', 'sarm', 'lpuz', 'stalk', 'bottle', 'lcup', 'pour'],
         'b': ['clink', 'lred', 'sdrink', 'lsick', 'scoat', 'obucket', 'bwide', 'sclose']}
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
        exec(open(S + 'scripts/mouths.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
