# Ep03 shared reference sheets.  usage: mkjobs.py <key,key,...> -> jobs_<first>.json   (prompts written to ref/prompts/)
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
REF = R + 'ep03/ref/'; P = REF + 'prompts/'
ns = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN = ns['STYLE'], ns['NOTEXT'], ns['LOGAN']
OLD = R + 'ep02/ref/logan_ep02_outfit.png'
EYE3 = (" OLD FADING BRUISE: the black eye from last week on his LEFT eye (the eye on the VIEWER'S RIGHT when he faces the camera) has faded: a CLEARLY "
        "VISIBLE patch of YELLOW-GREEN and yellow-brown bruise colour (olive-yellow, like an old bruise) on the skin under that eye and around the outer "
        "corner of that eye socket, reaching the top of the cheekbone, easy to see even on a small figure and visible below the glasses lens; NOT purple, no swelling, "
        "and NO bandage anywhere on his face. His RIGHT eye (viewer's left) is completely normal with no bruise.")
OUTFIT3 = (" EPISODE 3 OUTFIT (identical in every image): a plain BLACK pullover HOODIE (hood down, no logo, no print, no zip, black drawstrings), plain BLACK "
           "SWEATPANTS whose cuffs are TUCKED INTO his socks like a wrestler: light-GREY crew SOCKS pulled up over the bottom of the pant legs to mid-shin, so "
           "the black fabric balloons slightly above the tight sock tops; plain WHITE running shoes with NO stripes and NO logos. NO cap and NO hat: he is "
           "BARE-HEADED, his whole short dark-blond hairstyle visible. No bag, no headphones, no jewellery.")
GL_ON = " His thin dark-grey rectangular GLASSES are ON."
GL_OFF = " His glasses are OFF: he wears NO glasses at all, bare face, both eyes fully visible."
HURT = (" FIGHT DAMAGE from tonight (must be clearly visible, serious but not gory): a NOSEBLEED, a line of red blood running from both nostrils down over "
        "his upper lip to his chin; a SPLIT LOWER LIP with a small red cut and a little blood; a bright RED HANDPRINT slap mark on his LEFT cheek (the cheek "
        "on the VIEWER'S RIGHT when he faces the camera): the red shape of a huge palm and four finger stripes across the cheek; and a second matching bright "
        "RED HANDPRINT slap mark on his RIGHT cheek (viewer's left). So BOTH cheeks carry one red handprint each, a matching pair. His RIGHT SHOULDER (on "
        "the VIEWER'S LEFT when he faces the camera) is injured and carried clearly LOWER than his left shoulder, the right arm hanging heavy and held "
        "slightly in against his body; his left shoulder is at normal height.")
SHEETBG = ("a CHARACTER REFERENCE SHEET on a plain flat light-grey background with soft contact shadows under the feet")
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.prompt.txt'), 'w').write(prompt)
    d = {'out': REF + out, 'prompt': '@' + P + out.replace('.png', '.prompt.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
DASHAN = ("Character \"Da Shan\" (an ORIGINAL fictional cartoon character, not any real person): a GIANT Chinese man about 35, about 215 cm tall and "
          "enormously broad: a slab-like torso, sloping bull shoulders, a neck as wide as his head, a heavy belly-and-chest barrel build like a strongman, "
          "long thick arms. HANDS LIKE SHOVELS: each hand is huge, nearly as big as his own face, with thick blunt fingers (exactly five on each hand), and "
          "both PALMS and the insides of the fingers are coated in WHITE CHALK dust like a weightlifter's. Head: a black buzz cut, a low heavy brow, small "
          "calm sleepy dark eyes, a broad flat nose, a wide closed mouth, a heavy square jaw, thick slightly cauliflowered ears, no beard, no moustache. "
          "Expression: CALM, heavy, patient, almost gentle. Clothes: a plain MAROON (dark wine-red) TRACKSUIT: a zip-up track jacket zipped to the collarbone "
          "with a short stand collar, and matching maroon track pants with plain elastic cuffs; NO stripes, NO logos, NO badges, NO lettering, NO piping; a "
          "plain white t-shirt collar just visible at the neck; plain flat BLACK canvas shoes with thin white soles. No jewellery, no hat, no glasses.")
AGUN = ("Character \"A Gun\" (an ORIGINAL fictional cartoon character, not any real person): a lean, wiry Chinese street thug about 23, about 175 cm, "
        "narrow shoulders, long limbs, quick and cocky. Hair: an UNDERCUT, both SIDES of his head SHAVED to the skin, with a short strip of spiky black "
        "hair on top pushed forward. Face: narrow and sharp, thin angled eyebrows, narrow dark eyes, high cheekbones, a pointed chin, a mean one-sided "
        "sneer, no beard, no glasses. Clothes (street clothes, no logos anywhere): a plain OLIVE-GREEN bomber jacket worn open, sleeves pushed up to the "
        "elbows, over a plain WHITE t-shirt; slim plain BLACK jeans; plain black high-top canvas sneakers with white soles, NO stripes and NO logos. No "
        "jewellery, no hat, no tattoos. Prop: a SHORT STEEL PIPE, a plain straight dull-grey metal tube about 60 cm long (forearm length) and as thick "
        "as a broom handle, with no markings.")
GARAGE = ("Setting: an UNDERGROUND PARKING GARAGE under an old Chinese apartment building, at NIGHT. Low raw-concrete ceiling with exposed pipes and a "
          "row of bare fluorescent tube lights, HALF of the tubes DEAD and dark, the working ones giving weak COLD blue-green light with pools of deep "
          "blue shadow between them. Stained grey concrete floor with faded plain yellow parking-bay lines (lines only), a few oil stains and a thin "
          "puddle. Thick square raw-concrete PILLARS with a plain yellow-and-black diagonal hazard band painted around the base.")
K = {}
K['logan_ep03'] = j('logan_ep03.png', STYLE + "\n" + LOGAN + EYE3 + "\n" + OUTFIT3[1:] + GL_ON + "\n"
   "The attached image is Logan's Episode 2 character sheet (same face, hair colour, build, glasses, black hoodie, black sweatpants tucked into grey "
   "socks, white shoes, drawing style: keep the character identical). CHANGES from that sheet: REMOVE the grey cap completely (bare head, hair visible), "
   "REMOVE the cheek bandage, and the purple black eye has FADED to yellow-green as described.\n"
   "Image: " + SHEETBG + ": THREE full-body standing figures of Logan side by side, evenly spaced, head to shoes fully inside the frame, all the same "
   "height, relaxed neutral pose with arms at his sides, calm neutral expression, mouth closed. LEFT figure: FRONT view facing the camera. MIDDLE "
   "figure: THREE-QUARTER view turned toward camera-right. RIGHT figure: SIDE (profile) view facing camera-right, so we see the LEFT side of his face "
   "with the faded yellow-green bruise by his left eye. Every figure is bare-headed with glasses on and wears exactly the Episode 3 outfit above; the "
   "grey socks pulled over the tucked-in black pant cuffs are clearly visible on every figure. Each figure has exactly two arms and two legs, five "
   "fingers on each hand. " + NOTEXT, [OLD])
K['logan_ep03_hurt'] = j('logan_ep03_hurt.png', STYLE + "\n" + LOGAN + EYE3 + "\n" + OUTFIT3[1:] + GL_OFF + HURT + "\n"
   "The attached image is Logan's Episode 3 character sheet (same face, hair, build, black hoodie, black sweatpants tucked into grey socks, white "
   "shoes, drawing style: keep the character identical). CHANGES from that sheet: his GLASSES are REMOVED (no glasses on any figure), and he now "
   "carries the fight damage described above.\n"
   "Image: " + SHEETBG + " with THREE drawings of Logan side by side. LEFT: a full-body FRONT view facing the camera, head to shoes inside the frame, "
   "standing tired, his RIGHT shoulder (viewer's LEFT) drooping clearly lower than the other, right arm hanging; both cheeks show a red handprint; "
   "nosebleed and split lip. MIDDLE: a full-body THREE-QUARTER view turned toward camera-right, same damage, the right shoulder low. RIGHT: a large "
   "HEAD-AND-SHOULDERS CLOSE-UP, front view facing the camera, filling the right third of the sheet: NO glasses; the faded yellow-green bruise by his "
   "LEFT eye (viewer's right); a red handprint on his LEFT cheek (viewer's right) and a red handprint on his RIGHT cheek (viewer's left); blood from "
   "the nose; a split lower lip; tired, stubborn expression, mouth closed. Each full-body figure has exactly two arms and two legs, five fingers on "
   "each hand; the grey socks over the tucked-in pant cuffs are visible. " + NOTEXT, [REF + 'logan_ep03.png'])
K['dashan'] = j('dashan.png', STYLE + "\n" + DASHAN + "\n"
   "Image: " + SHEETBG + ": THREE full-body standing figures of Da Shan side by side, evenly spaced, head to shoes fully inside the frame, all the "
   "same height. LEFT figure: FRONT view facing the camera, arms hanging slightly away from his body with both huge open PALMS turned toward the "
   "camera so the WHITE CHALK on the palms and fingers is clearly visible. MIDDLE figure: THREE-QUARTER view turned toward camera-right, arms "
   "hanging, the near hand's chalky palm partly visible. RIGHT figure: BACK view, facing directly away from the camera, showing the plain back of "
   "the maroon track jacket (completely plain, nothing on it), the buzz-cut back of his head and thick neck, arms hanging, chalk dust on his "
   "fingertips. Calm closed-mouth expression. Each figure has exactly two arms and two legs and exactly five fingers on each hand. " + NOTEXT)
K['dashan_size'] = j('dashan_size.png', STYLE + "\n" + DASHAN + "\n" + LOGAN + EYE3 + "\n" + OUTFIT3[1:] + GL_ON + "\n"
   "The FIRST attached image is Da Shan's character sheet and the SECOND attached image is Logan's character sheet: keep both characters exactly "
   "identical to their sheets (faces, hair, clothes, colours).\n"
   "Image: a SIZE COMPARISON chart on a plain flat light-grey background with soft contact shadows, everything standing on the same ground line, seen "
   "straight on at eye level with no perspective distortion. LEFT: Logan (178 cm), full-body FRONT view, arms at his sides, bare-headed, glasses on. "
   "CENTRE: Da Shan (about 215 cm), full-body FRONT view, standing right next to Logan, arms hanging, chalk-white palms turned slightly forward. "
   "The TOP of Logan's head is only as high as Da Shan's SHOULDER line; Da Shan is much wider, about twice Logan's width, and each of his hands is "
   "bigger than Logan's head. RIGHT: an ordinary small dark-blue four-door sedan car seen exactly SIDE-ON, parked on the same ground line, with no "
   "badge, no brand shape and a completely blank number plate; the car's ROOF is only as high as Da Shan's CHEST, so his shoulders and whole head "
   "stand clear above the roof, while the roof is about level with Logan's shoulders. Exactly two people: each has exactly two arms, two legs and five "
   "fingers on each hand. " + NOTEXT, [REF + 'dashan.png', REF + 'logan_ep03.png'])
K['agun'] = j('agun.png', STYLE + "\n" + AGUN + "\n"
   "Image: " + SHEETBG + ": TWO full-body standing figures of A Gun side by side, well spaced, head to shoes fully inside the frame, the same height. "
   "LEFT figure: FRONT view facing the camera, weight on one leg, the steel pipe held in his RIGHT hand (the hand on the VIEWER'S LEFT) and resting "
   "on his RIGHT shoulder, his left hand in his jacket pocket. RIGHT figure: THREE-QUARTER view turned toward camera-left, so the shaved side of his "
   "head is clearly visible, the steel pipe held low in his RIGHT hand, its other end tapping into his open LEFT palm in front of his belt. There is "
   "exactly ONE pipe per figure. Each figure has exactly two arms and two legs and five fingers on each hand, the fingers wrapping fully around the "
   "pipe. " + NOTEXT)
K['garage'] = j('garage.png', STYLE + "\n" + GARAGE + "\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the empty garage, NO people at all, camera at standing eye height near the front-left corner looking across "
   "the open concrete floor toward the back wall. LAYOUT (exactly this): along the BACK WALL, a row of three parked cars standing nose-out, their "
   "fronts and windscreens facing the camera, all whole and undamaged, lights off. From LEFT to RIGHT in the back row: a small WHITE hatchback; right "
   "beside it a DARK-BLUE four-door sedan; then a square concrete pillar standing in the row; then a BEIGE-TAN older boxy sedan. To the RIGHT of the "
   "beige car, at the far RIGHT of the frame, a wide concrete RAMP rises up and away toward the street, with a faint warm-orange streetlight glow and "
   "a slice of night sky at its top, and a plain steel handrail along its side. The CENTRE of the frame is a wide OPEN empty stretch of concrete floor "
   "under one working tube light. In the LEFT FOREGROUND, standing alone on the open floor, one big square concrete PILLAR with the yellow-and-black "
   "band at its base, partly in shadow. The cars are generic invented designs with NO badges, NO brand shapes, and completely BLANK number plates. "
   "No signs, no painted numbers, no arrows, no posters, no writing anywhere. Cool blue-green night palette, moody, slightly damp. " + NOTEXT)
keys = sys.argv[1].split(',')
json.dump([K[k] for k in keys], open(REF + 'scripts/jobs_' + keys[0] + '.json', 'w'), indent=1, ensure_ascii=False)
print('jobs_' + keys[0] + '.json', len(keys))
