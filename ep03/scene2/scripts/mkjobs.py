# Ep03 scene 2 ("Rounds one and two") key drawings + mouth edits.
# usage: mkjobs.py <batch | key,key | patchkey,patchkey> [quality]  -> scripts/jobs_<name>.json   (prompts written to prompts/)
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep03/scene2/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep03/ref/'
ns = {}
exec(open(R + 'ep03/ref/scripts/mkjobs.py').read().split('\nK = {}')[0].replace("open(P + out.replace('.png', '.prompt.txt'), 'w').write(prompt)", "pass"), ns)
STYLE, NOTEXT, LOGAN, EYE3, OUTFIT3, GL_OFF, DASHAN, AGUN, GARAGE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EYE3', 'OUTFIT3', 'GL_OFF', 'DASHAN', 'AGUN', 'GARAGE'))
ns1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns1)
SIYU0 = ns1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LG = REF + 'logan_ep03.png'; AG = REF + 'agun.png'; DS = REF + 'dashan.png'; DZ = REF + 'dashan_size.png'; GA = REF + 'garage.png'
SP = R + 'ep01/gen/sheet_spies.png'; SP2 = R + 'ep02/scene3/gen/spies.png'; SI1 = R + 'ep01/scene1/gen/siyu_ring.png'; SI2 = R + 'ep01/scene6/gen/siyu_smile.png'
PL = R + 'ep01/gen/prop_lantern.png'
LG3 = LOGAN + EYE3 + OUTFIT3 + GL_OFF
LREF = ("The attached character sheet shows Logan's exact Episode 3 look (face, hair, black hoodie, black sweatpants tucked into grey socks, white shoes): "
        "keep him identical, EXCEPT that the sheet shows him wearing glasses and in THIS image his glasses are OFF: bare face, NO glasses anywhere on him.")
AREF = "The attached character sheet shows A Gun's exact design (undercut, olive bomber jacket with pushed-up sleeves, white t-shirt, black jeans, black high-tops, the short steel pipe): keep him identical."
DREF = "The attached character sheet shows Da Shan's exact design (buzz cut, heavy calm face, plain maroon tracksuit, huge chalk-white palms): keep him identical."
SPIES = ("Characters \"Fat Bro\" and \"Thin Bro\": two fictional Chinese men, bumbling corporate spies dressed as drain-repair workers. Both wear identical "
         "navy-blue utility worker overalls over grey t-shirts, brown work boots, and a black over-ear headset with a small boom mic. FAT BRO: mid 40s, short "
         "and very chubby, round face, buzz cut, a thin little moustache, small eyes, deadly serious. THIN BRO: early 30s, tall and very skinny, long neck, "
         "messy floppy black hair, his own BIG ROUND wire glasses on his face, eager and nervous. No sunflower seeds.")
SPREF = "The attached model sheet shows the exact designs of Fat Bro and Thin Bro (faces, overalls, headsets): keep them identical."
SIYU = (SIYU0.split(' Travel outfit')[0] + " At home at her desk tonight: a cream chunky knit CARDIGAN over a plain white t-shirt, NO coat. Deadpan, sharp "
        "marketing genius who films everything.")
SREF = "Use the attached images as the exact reference for Siyu's face, hair and cream cardigan (same character); she wears NO coat here."
DESK = ("Setting: Siyu's small tidy apartment at NIGHT: a white desk against a pale wall, a warm desk lamp, an open silver laptop, her smartphone standing "
        "upright on a small plain phone stand, a mug, a shelf with a few plants and books softly blurred behind, a dark window with city lights.")
GBG = ("Background: the same underground parking garage at night as in the attached wide garage image: raw concrete, cold blue-green tube light, deep "
       "blue shadows, square concrete pillars with a yellow-and-black band at the base.")
CARS = " Any car is a generic invented design with NO badge, NO brand shape and a completely BLANK number plate."
PUCK = "the small palm-sized ribbed gold paper-lantern-shaped device (softly glowing warm gold, black cap and base)"
SCALE = "a plain white square bathroom scale with a blank grey display window (nothing shown on it)"
SPECS = "a FOLDED pair of thin dark-grey rectangular glasses (Logan's, not his own)"
GROUND = "Everything is grounded: feet on the floor, hands wrapping what they hold, nothing floating. Correct anatomy, exactly five fingers on every hand."
K = {}
K['setup'] = j('setup.png', STYLE + "\n" + GARAGE + CARS + "\nThe attached wide image shows this garage; the second attached image shows the gold lantern device.\n"
   "Image: a LOW close shot at knee height beside the FRONT of the parked DARK-BLUE four-door sedan, seen from its front-right three-quarter. NO people. "
   "On the MIDDLE of the car's flat dark-blue bonnet (hood) sits " + PUCK + ", small, standing upright, its glow reflecting on the paint. On the concrete "
   "floor in the lower-right foreground a modern black smartphone stands upright, LEANING against the tread of the car's front tyre, its screen facing the "
   "camera: the screen is a plain flat dark charcoal rectangle, switched off, completely blank. The upper half of the frame above the bonnet is dark, "
   "empty garage space (ceiling pipes, one dim tube light far off). Cold blue-green light, the only warm colour is the little gold device. " + GROUND + " " + NOTEXT, [GA, PL])
K['four'] = j('four.png', STYLE + "\n" + SPIES + "\n" + AGUN + "\n" + DASHAN + "\n" + GARAGE + "\n"
   "The attached images are: the spies' model sheet, A Gun's sheet, Da Shan's sheet and the garage. Keep every design identical.\n"
   "Image: a WIDE shot across the open concrete floor of the garage, camera at chest height. FOUR men stand facing the camera in a loose line, full "
   "bodies, head to shoes inside the frame, lit from above by one cold tube light, the dark garage and a concrete pillar behind them. From LEFT to RIGHT: "
   "(1) THIN BRO, a clipboard tucked under his RIGHT arm, his LEFT hand held carefully in front of his chest holding " + SPECS + "; "
   "(2) FAT BRO, hands on his hips, and on the floor just in front of his boots " + SCALE + " lying flat; "
   "(3) A GUN, the short steel pipe resting on his RIGHT shoulder, held in his right hand, sneering; "
   "(4) DA SHAN, standing a step BEHIND the other three, a GIANT: the other men's heads only reach his chest, his head near the top of the frame, arms "
   "hanging, huge chalk-white palms. Exactly four people; each has exactly two arms and two legs. Menacing but a little ridiculous. " + GROUND + " " + NOTEXT, [SP, AG, DS, GA])
K['siyu_back'] = j('siyu_back.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + DESK + "\n"
   "Image: a shot from directly BEHIND Siyu, who sits at her desk. In the LOWER-LEFT of the frame, the BACK of her head and shoulders (long straight "
   "chestnut hair down her back, cream cardigan): her whole head is TILTED far over to the RIGHT, about 45 degrees, ear toward her right shoulder, "
   "as if trying to look at something sideways. We do not see her face. On the desk in front of her, filling the UPPER-RIGHT two thirds of the frame, "
   "an open silver laptop whose SCREEN faces the camera squarely: a large clean flat rectangle, completely BLANK, plain flat dark charcoal grey, "
   "switched off (no icons, no reflections), thin dark bezel. Her head does not overlap the screen. Left of the laptop, her phone on a small stand; a "
   "mug. Warm lamp light. One person, two arms resting on the desk. " + NOTEXT, [SI1])
K['siyu_rec'] = j('siyu_rec.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + DESK + "\n"
   "Image: a medium close-up (chest up) of Siyu at her desk, seen from the point of view of her own phone on its stand: she faces the camera "
   "squarely and leans a little toward it, looking straight into the lens with her usual DEADPAN vlogger face, eyebrows slightly raised, mouth "
   "CLOSED (lips together). Her RIGHT arm reaches toward the camera, the index finger extended toward the lower-right corner of the frame, about to "
   "tap the record button; the hand is large in the foreground corner and does NOT cover her face. Behind her the pale wall, the shelf and the lamp glow; "
   "the edge of her open laptop's lid at the left edge of the frame. Siyu has exactly two arms, five fingers on each hand. " + NOTEXT, [SI1, SI2])
K['pang_charge'] = j('pang_charge.png', STYLE + "\n" + SPIES + "\n" + SPREF + "\n" + GBG + CARS + "\n"
   "Image: FAT BRO alone, full body, CHARGING straight toward the camera across the open concrete floor like a small bull: mid-stride, leaning "
   "forward, BOTH arms spread WIDE open to grab, fists open, cheeks puffed, eyes squeezed in determination, mouth closed. On the floor directly in "
   "FRONT of his leading boot, between him and the camera, lies " + SCALE + ", flat on the concrete, exactly where his next step will land: he "
   "has not seen it. Head to boots inside the frame, the scale clearly visible in the lower-centre foreground. One person only, exactly two arms and two "
   "legs. " + GROUND + " " + NOTEXT, [SP, SP2, GA])
K['pang_down'] = j('pang_down.png', STYLE + "\n" + LG3 + "\n" + LREF + "\n" + SPIES + "\n" + SPREF + "\n" + GBG + "\n"
   "Image: a WIDE shot at knee height across the open concrete floor. FAT BRO lies flat on his belly, FACE-DOWN on the concrete in the LEFT half of "
   "the frame, his head toward the left edge, both arms stretched out ahead of him, legs straight, toes down: he has tripped and belly-flopped. Just "
   "behind his boots, in the centre of the frame, " + SCALE + " lies on the floor, knocked a little crooked. On the RIGHT side of the frame LOGAN "
   "stands calmly one step aside, full body, relaxed and upright, BOTH hands tucked into the front pouch pocket of his black hoodie, looking down "
   "at Fat Bro over his shoulder with a flat unimpressed face, mouth closed. Logan's body is turned three-quarters toward camera-LEFT (his nose "
   "points to the viewer's left), so the faded yellow-green bruise by HIS LEFT eye is on the side of his face we see. NO glasses on Logan. Logan has "
   "not been touched. Exactly two people; each has exactly two arms and two legs. " + GROUND + " " + NOTEXT, [LG, SP, GA])
K['shou_note'] = j('shou_note.png', STYLE + "\n" + SPIES + "\n" + SPREF + "\n" + GBG + "\n"
   "Image: a medium shot (waist up) of THIN BRO alone, standing in the garage, facing the camera, head bowed a little as he looks down at a "
   "CLIPBOARD and carefully writes on it. THIN BRO HAS EXACTLY TWO ARMS: his LEFT forearm is held level across his belly with the clipboard resting "
   "on it, the LEFT hand gripping the far edge of the clipboard, and that same LEFT hand also holds " + SPECS + ", pinched flat against the clipboard's "
   "edge under his thumb, clearly visible; his RIGHT hand holds a pen with its tip on the clipboard's paper. The paper on the clipboard is BLANK (no "
   "writing visible; we see it at a steep angle). His own big round wire glasses are ON his face. Serious, diligent expression, mouth CLOSED. So there "
   "are two pairs of glasses in the picture: the round pair on his face and the folded rectangular pair in his left hand. One person only. " + GROUND + " " + NOTEXT, [SP, SP2])
K['gun_step'] = j('gun_step.png', STYLE + "\n" + AGUN + "\n" + AREF + "\n" + SPIES + "\n" + GBG + "\n"
   "Image: a LOW-angle medium-wide shot from floor level. Across the bottom foreground lies FAT BRO, FACE-DOWN on the concrete (we see only his navy-"
   "blue overall back, his buzz-cut head turned away, one arm): he does not move. A GUN is STEPPING OVER him toward the camera with a big lazy stride: "
   "his front foot planted on the concrete on the near side of Fat Bro, his back leg still on the far side, so Fat Bro's body lies between his feet. "
   "A Gun's RIGHT hand holds the short steel pipe resting back on his RIGHT shoulder; his LEFT hand is in his jeans pocket. He looks down past the "
   "camera with a contemptuous one-sided sneer, his mouth a little OPEN, mid-insult. His whole figure from head to shoes is inside the frame, on the "
   "right-centre; the upper-left of the frame is empty dark garage. A Gun has exactly two arms and two legs, one pipe. " + GROUND + " " + NOTEXT, [AG, SP, GA])
K['gun_swing'] = j('gun_swing.png', STYLE + "\n" + AGUN + "\n" + AREF + "\n"
   "Image: A GUN alone, full body, on a completely PLAIN FLAT MID-GREY background (a cut-out pose, no floor detail, no shadow shapes, nothing else). "
   "He is in the middle of an OVERHEAD SWING, seen from the front three-quarter, lunging toward the camera-left: his RIGHT arm is raised straight "
   "up high above his head, the fist gripping the short steel pipe, the pipe pointing up and back, about to be smashed STRAIGHT DOWN; his LEFT arm "
   "is thrown forward for balance, hand open; front knee bent, back leg stretched, jacket flying open. Snarling, teeth showing. Head to shoes and "
   "the whole pipe are fully inside the frame with empty grey margin all round. Exactly two arms, two legs, ONE pipe, five fingers on each hand. " + NOTEXT, [AG])
K['siyu_shout'] = j('siyu_shout.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + DESK + "\n"
   "Image: a medium shot of Siyu at her desk from the front-left three-quarter, in a panic: she is half out of her chair, leaning hard over the desk, "
   "BOTH hands gripping the two sides of her open laptop's screen (we see the BACK of the laptop lid, plain silver, no logo), her face close to "
   "the screen, SHOUTING at it: eyes wide, eyebrows up, mouth WIDE OPEN in a shout showing her upper teeth. Her hair swings forward. Her phone on "
   "its small stand at the edge of the desk. Siyu has exactly two arms, five fingers on each hand, one hand on each side of the laptop screen. " + NOTEXT, [SI1, SI2])
K['logan_phone'] = j('logan_phone.png', STYLE + "\n" + LG3 + "\n" + LREF + "\n" + GBG + "\n"
   "Image: a medium shot (thighs up) of Logan in the garage, in the middle of a fight but DISTRACTED: his body is in a low ready crouch with both "
   "open hands up in front of his chest like a wrestler, but his HEAD is turned and tipped DOWN toward the lower-right corner of the frame, looking "
   "DOWN at something on the floor there (his phone, out of frame), completely puzzled: eyebrows up and pinched, mouth CLOSED in a small confused "
   "line. He is NOT looking up. His face is turned three-quarters, both eyes visible; the faded yellow-green bruise is by HIS LEFT eye (the eye on "
   "the viewer's right). NO glasses. The upper-left third of the frame is empty dark garage. Logan has exactly two arms, five fingers on each hand. " + NOTEXT, [LG, GA])
K['logan_knee'] = j('logan_knee.png', STYLE + "\n" + LG3 + "\n" + LREF + "\n" + AGUN + "\n" + AREF + "\n" + GBG + "\n"
   "Image: a medium-wide shot. In the foreground LEFT-centre, LOGAN has been driven DOWN ONTO ONE KNEE on the concrete (one knee on the floor, the "
   "other foot planted), facing the camera: his LEFT hand is clamped over the top of his RIGHT shoulder (his right shoulder is on the VIEWER'S LEFT), "
   "which has just been hit; that right shoulder sags clearly LOWER than the other and his right arm hangs limp to the floor. His head is bowed a "
   "little, eyes squeezed half shut, TEETH BARED in a grimace of pain. No blood anywhere. NO glasses; the faded yellow-green bruise is by HIS LEFT eye "
   "(viewer's right). Behind him on the RIGHT, a few steps back and smaller, A GUN stands relaxed, full body, smirking down at him, the short steel "
   "pipe held low in his RIGHT hand, pointing at the floor. The two do not touch. Exactly two people; each has exactly two arms and two legs. "
   + GROUND + " " + NOTEXT, [LG, AG, GA])
K['logan_shut'] = j('logan_shut.png', STYLE + "\n" + LG3 + "\n" + LREF + "\n"
   "Image: a tight CLOSE-UP of Logan's face and the top of his shoulders, facing the camera, head bowed slightly: his EYES are SHUT tight, eyebrows "
   "drawn together, jaw clenched, mouth CLOSED in a hard line, a drop of sweat on his temple: a man furious with himself, listening to his own "
   "thoughts. NO glasses at all, bare face. The faded yellow-green bruise is on the skin under and beside HIS LEFT eye (the viewer's RIGHT side "
   "of the picture); the other eye has no bruise. No blood. Background: dark blurred garage, cold blue-green light, soft rim light on his hair. " + NOTEXT, [LG])
K['dl_entry'] = j('dl_entry.png', STYLE + "\n" + LG3 + "\n" + LREF + "\n" + AGUN + "\n" + AREF + "\n" + GBG + "\n"
   "Image: a wrestling DOUBLE-LEG TAKEDOWN at the moment of entry, seen from the SIDE at hip height, full bodies. A GUN stands on the RIGHT, facing "
   "LEFT. LOGAN has shot in from the LEFT, moving RIGHT, very LOW: he is bent forward in a deep lunge, back flat, front knee bent, his head and "
   "shoulders at the height of A Gun's HIPS. Logan's FAR shoulder (his left) is driven into A Gun's lower belly, and Logan's head is on the CAMERA "
   "side of A Gun's waist, in profile facing right, jaw set, eyes focused, NO glasses. LOGAN HAS EXACTLY TWO ARMS and BOTH wrap around the BACK of "
   "A Gun's TWO THIGHS just above the knees: Logan's near arm (black sleeve) goes around the back of A Gun's near thigh with the hand gripping behind "
   "that knee; Logan's far arm is hidden behind A Gun's legs with only its hand visible gripping behind the far thigh. A GUN HAS EXACTLY TWO ARMS: "
   "his RIGHT arm is raised high above his head holding the short steel pipe in mid-swing, the pipe up in the air above Logan's back, hitting "
   "NOTHING; his LEFT arm flails out in front of him for balance, hand open. Four arms in total, each attached to the correct shoulder. A Gun's "
   "heels are already lifting off the floor, his body starting to fold over Logan's back, eyes wide and mouth open in surprise. Each man has exactly "
   "two legs. " + GROUND + " " + NOTEXT, [LG, AG, GA])
K['gun_hood'] = j('gun_hood.png', STYLE + "\n" + AGUN + "\n" + AREF + "\n" + GARAGE + CARS + "\n"
   "The attached wide garage image shows the two cars (the small white hatchback on the left, the dark-blue sedan beside it); the last attached image shows the gold lantern device.\n"
   "Image: a medium-wide shot of the FRONTS of two cars parked side by side, nose toward the camera, seen from the front at chest height. On the "
   "LEFT, the small WHITE hatchback: A GUN lies sprawled ON HIS BACK across its bonnet (hood), knocked out cold: his head and shoulders up against "
   "the base of the windscreen, arms flung out to both sides, legs dangling limp over the front of the car, eyes shut, mouth hanging open, tongue "
   "out a little. No blood, no wounds. The hatchback's WINDSCREEN behind his head is CRACKED all over in a big SPIDER-WEB pattern radiating from "
   "the point where he hit it. Both of the hatchback's front corner indicator lamps are plain amber lenses, UNLIT. On the concrete floor in front "
   "of the white car lies the short steel pipe, on its own. On the RIGHT, the DARK-BLUE sedan, completely undamaged, windscreen whole, and on the "
   "MIDDLE of its bonnet sits " + PUCK + ", small, upright, untouched. A Gun has exactly two arms and two legs; his hands are empty. Exactly one "
   "person in the picture. " + GROUND + " " + NOTEXT, [AG, GA, PL])
K['logan_stand'] = j('logan_stand.png', STYLE + "\n" + LG3 + "\n" + LREF + "\n" + GBG + "\n"
   "Image: a medium shot (knees up) of Logan standing in the open floor of the garage, facing the camera, on the left-centre of the frame, just "
   "after a hard effort: chest heaving, hair messy, sweat on his forehead, a tired crooked half-smile with the mouth CLOSED. His RIGHT SHOULDER (on "
   "the VIEWER'S LEFT) is hurt and hangs clearly LOWER than his left shoulder, the right arm hanging heavy and straight down, held a little in "
   "against his body; his left arm hangs normally, hand open. NO glasses, bare face; the faded yellow-green bruise is by HIS LEFT eye (viewer's "
   "right). No blood. The upper part of the frame above and behind him is empty dark garage with one dim tube light; a concrete pillar far behind. "
   "No cars and no other people in this picture. Logan has exactly two arms, five fingers on each hand. " + NOTEXT, [LG, GA])
K['siyu_count'] = j('siyu_count.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + DESK + "\n"
   "Image: a medium close-up (chest up) of Siyu at her desk, facing the camera, delighted for once: bright eyes, eyebrows up, a small triumphant "
   "smile with the mouth CLOSED (lips together). She is COUNTING ON HER FINGERS: her RIGHT hand is held up beside her face, palm toward the camera, "
   "with exactly TWO fingers raised (index and middle finger up in a V, the other fingers and thumb folded); her LEFT hand's index finger points "
   "at those two raised fingers. The hands do not cover her mouth. The edge of her open laptop's lid at the right edge of the frame. Siyu has "
   "exactly two arms, five fingers on each hand. " + NOTEXT, [SI1, SI2])
K['dashan_wide'] = j('dashan_wide.png', STYLE + "\n" + DASHAN + "\n" + DREF + " The second attached image shows the SCALE of Da Shan next to Logan: the top of Logan's head only reaches Da Shan's collarbone; hold that scale.\n"
   + LOGAN + OUTFIT3 + "\n" + GBG + "\n"
   "Image: an over-the-shoulder shot from BEHIND Logan. In the LOWER-LEFT foreground, seen from the BACK: Logan's head and shoulders (the back of "
   "his short dark-blond head, black hoodie with the hood down), small, his RIGHT shoulder (on the viewer's RIGHT in this back view) hanging lower "
   "than the left. Facing him and the camera, filling the CENTRE and RIGHT of the frame, DA SHAN has stepped out of the darkness: ENORMOUS, a wall "
   "of maroon tracksuit, so tall that Logan's head only reaches his collarbone and the top of Da Shan's head nearly touches the top of the frame. "
   "Da Shan holds his two HUGE hands together in front of his chest, PALMS PRESSED TOGETHER as he claps chalk onto them, the hands white with "
   "chalk, each hand bigger than Logan's head. He looks down at Logan with a calm, sleepy, unhurried face, mouth closed. Da Shan has exactly two "
   "arms and exactly five fingers on each hand. Exactly two people. " + GROUND + " " + NOTEXT, [DS, DZ, GA])
K['dashan_low'] = j('dashan_low.png', STYLE + "\n" + DASHAN + "\n" + DREF + "\n"
   "Image: an extreme LOW-ANGLE shot from the floor looking straight UP at Da Shan, chest and head, towering over the camera like a mountain: his "
   "huge maroon chest and zip in the lower frame, his thick neck, his heavy jaw and calm sleepy eyes looking DOWN at the camera from far above, "
   "mouth CLOSED in a flat patient line, black buzz cut. Behind his head the low raw-concrete garage ceiling with pipes and one cold blue-green "
   "tube light glowing like a halo. His two huge chalk-white hands hang open at the lower-left and lower-right edges of the frame, a little chalk "
   "dust on the fingers. Calm, not angry. Exactly two arms, five fingers on each hand. " + NOTEXT, [DS])
BATCH = {'a': ['setup', 'four', 'siyu_back', 'siyu_rec', 'pang_charge', 'pang_down', 'shou_note', 'gun_step', 'gun_swing', 'siyu_shout'],
         'b': ['logan_phone', 'logan_knee', 'logan_shut', 'dl_entry', 'gun_hood', 'logan_stand', 'siyu_count', 'dashan_wide', 'dashan_low']}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including "
       "the full lower-lip outline, sits well inside the editable area with clear skin below it. There is exactly ONE mouth; nothing of the old closed "
       "mouth line remains.")
MOUTH = {
    'rec_open': "her mouth is OPEN mid-word, a natural medium speaking shape, the upper teeth just visible, dark inside; deadpan, not smiling",
    'note_open': "his mouth is OPEN mid-word, a small natural speaking shape, dark inside, upper teeth just visible; serious",
    'phone_open': "his mouth is OPEN mid-word in a confused question, a medium oval, dark inside, upper teeth just visible",
    'stand_open': "his mouth is OPEN mid-word, a natural medium speaking shape, upper teeth visible, dark inside; a tired half-grin",
    'count_open': "her mouth is OPEN in a happy shout, mid-word, a medium oval, upper teeth visible, dark inside",
    'low_open': "his mouth is OPEN a little, mid-word, a small low calm speaking shape seen from below, dark inside, lower teeth just visible",
}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        body = MOUTH[k]
        txt = STYLE + "\n" + EDIT + "Change only the mouth: " + body + "." + SYM + " Same head position, same size. No glasses are added. No text."
        open(P + k + '.txt', 'w').write(txt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
if __name__ == '__main__':
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
    name = sys.argv[3] if len(sys.argv) > 3 else None
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = name or b
    elif all(k in K for k in b.split(',')): jobs = [dict(K[k], quality=q) for k in b.split(',')]; name = name or 'redo'
    else: jobs = patch_jobs(b.split(','), q); name = name or 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
