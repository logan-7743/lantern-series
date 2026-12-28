# Ep04 scene 1 (打针, the hospital) keys + mouth edits.  usage: mkjobs.py <batch | key,key | patchkey,patchkey> [quality]
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU, DUO) and ep04/ref/scripts/mkjobs.py (HOODIE, FRESH, TAPE, DOCTOR).
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep04/scene1/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep04/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, HOODIE, FRESH, TAPE, DOCTOR = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'HOODIE', 'FRESH', 'TAPE', 'DOCTOR'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LH = REF + 'logan_ep04_hospital.png'; DOC = REF + 'doctor.png'; SET = REF + 'set_hospital.png'
SY4 = R + 'ep01/scene4/gen/siyu_cage.png'; SYH = R + 'ep03/scene5/gen/siyu_scooter.png'
GL = (" GLASSES ON: plain thin DARK-GREY rectangular glasses with slightly rounded corners, nothing attached to them; BOTH lenses are perfectly clear and "
      "colourless (no tint, no yellow on the lens).")
A_ = (" STATE A (before treatment): DRIED blood under his nose: two dark brown-red CRUSTED lines from the nostrils down to the upper lip (dry, dark, not "
      "wet, not dripping). There is NO tape and NO bandage on his nose.")
B_ = (" STATE B (after treatment): the blood under his nose has been WIPED AWAY completely, the skin under the nose is clean; and there is " + TAPE + ".")
LA = LOGAN + GL + HOODIE + FRESH + A_
LB = LOGAN + GL + HOODIE + FRESH + B_
LREF_A = ("The attached character sheet shows Logan exactly (face, hair, glasses, black hoodie, the red handprint on EACH cheek, the yellow-green bruise by "
          "his LEFT eye): keep him identical. Use the MIDDLE head of the sheet (dried blood, no tape).")
LREF_B = ("The attached character sheet shows Logan exactly (face, hair, glasses, black hoodie, the red handprint on EACH cheek, the yellow-green bruise by "
          "his LEFT eye): keep him identical. Use the RIGHT-HAND head of the sheet (blood wiped away, white tape strip on the nose).")
MARKS = ("Clearly visible on his face: one bright red handprint on his LEFT cheek (viewer's RIGHT) and one on his RIGHT cheek (viewer's LEFT), the "
         "yellow-green bruise on the SKIN under and beside his LEFT eye only (viewer's RIGHT), the small red cut on his lower lip.")
DOCG = DOCTOR.replace("Bare hands on this sheet.", "She wears thin pale-BLUE disposable GLOVES on BOTH hands.")
DREF = ("The attached sheet of the woman in the white coat shows the doctor exactly (face, grey-streaked bun, mask under the chin, reading glasses on a "
        "beaded cord, white coat over teal scrubs): keep her identical, drawn with the same clean anime line and cel shading as the other characters.")
SIYU1 = (SIYU + " NO helmet on her head in this image: her head is bare, her long chestnut hair loose. No red light, no recording dot, no ring light anywhere.")
SYREF = ("The attached image(s) of the young woman show Siyu's exact face, hair, camel coat and cream cardigan: keep her identical. (One reference shows "
         "her plain white scooter helmet: same helmet.)")
HELM = "a plain rounded WHITE scooter HELMET with no logo and no writing"
ROOM = ("Background: a small emergency treatment room in a public hospital at NIGHT (the room of the attached set image where one is attached): pale "
        "green-white walls with a darker pale-green band on the lower half, hard flat WHITE fluorescent light from above, cold clean white-green palette, "
        "no signs, no posters, no notices.")
BED = "a simple steel-framed EXAM BED with a thin dark-green mattress and a strip of white paper sheet along it"
GROUND = "Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every hand, exactly two arms per person."
K = {}
K['room_wide'] = j('room_wide.png', STYLE + "\n" + LA + "\n" + DOCG + "\n" + SIYU1 + "\n"
   "FOUR attached images: (1) the empty treatment room: draw EXACTLY this room, camera, layout and light; (2) Logan's sheet; (3) the doctor's sheet; (4) Siyu.\n"
   "Image: the SAME wide view of the room as the attached set image (blue curtain far left, steel trolley, the exam bed side-on in the centre with the "
   "paper pillow at its LEFT end, the orange plastic chair at the right, the open door to the corridor far right, dark blank light-box and numberless "
   "clock on the back wall), now with THREE people, each fairly small in this wide view:\n"
   "(1) LOGAN sits on the near edge of the exam bed in the CENTRE, facing the camera, legs hanging, feet in white running shoes just above the floor, "
   "slumped and worn out. His LEFT hand (viewer's right) rests on his left thigh closed in a tight FIST (he is holding something small hidden inside "
   "it); his RIGHT arm (viewer's left) hangs limp and his RIGHT shoulder is clearly LOWER than his left. Glasses on; red slap marks on both cheeks; "
   "dried dark blood under his nose; NO tape on his nose yet.\n"
   "(2) SIYU sits on the ORANGE plastic chair at the RIGHT, turned slightly toward him, legs together, " + HELM + " resting upright in her LAP; her "
   "smartphone lies FACE-DOWN on top of the helmet with her right hand resting on it. She looks at Logan, deadpan and tired.\n"
   "(3) THE DOCTOR stands at the steel trolley on the LEFT, half turned toward Logan, pulling a pale-blue glove onto one hand, looking at him with "
   "heavy unimpressed eyes, mask under her chin.\n"
   "Exactly three people; each has two arms and two legs. The light-box and every surface are blank. " + NOTEXT, [SET, LH, DOC, SY4])
K['doc_chin'] = j('doc_chin.png', STYLE + "\n" + LA + "\n" + DOCG + "\n" + LREF_A + " " + DREF + "\n"
   "Image: a close two-shot, heads and shoulders. LOGAN is on the RIGHT half of the frame, sitting, seen from the FRONT, large. THE DOCTOR stands on "
   "the LEFT half of the frame, seen in three-quarter profile facing RIGHT toward him, her face level with his. She examines him: her RIGHT arm is "
   "raised and ONE pale-blue gloved INDEX FINGER is under his CHIN, tilting his face UP and a little toward her so the hard light falls on his cheek; "
   "her other hand is down, out of frame. She studies the red handprint on his cheek with heavy-lidded, unimpressed eyes; her mouth is slightly OPEN, "
   "asking a short flat question. Logan lets his chin be lifted: head tilted back, eyes glancing sideways at her through his glasses, mouth CLOSED, "
   "patient and a little embarrassed. His RIGHT shoulder (viewer's LEFT) is lower than his left; his arms are down, his hands out of frame. " + MARKS +
   " Dried dark crusted blood under his nose; NO tape on the nose. The doctor has exactly two arms (one raised with the finger under his chin); only "
   "ONE hand is visible in the whole frame (hers), five fingers. Exactly two people.\n" + ROOM + " " + NOTEXT, [LH, DOC])
K['logan_two'] = j('logan_two.png', STYLE + "\n" + LA + "\n" + LREF_A + "\n"
   "Image: a medium close-up (head to mid-chest), FRONT view, camera at his eye level; he sits on the edge of an exam bed. His head is in the CENTRE of "
   "the frame. He is calmly answering a doctor's question, earnest and a bit proud of knowing the right word: eyebrows up, mouth CLOSED between words. His LEFT "
   "hand (on the VIEWER'S RIGHT) is raised at shoulder height at the FAR RIGHT side of the frame, well clear of his face, palm toward the camera, "
   "showing the NUMBER TWO by counting on his fingers: the index finger and the middle finger are raised straight up side by side, and the ring finger, little finger and thumb are folded down. His "
   "RIGHT arm (viewer's left) hangs down limp, the RIGHT shoulder clearly LOWER than the left, that hand out of frame. " + MARKS + " Dried dark crusted "
   "blood under his nose; NO tape on the nose. Exactly one hand visible, five fingers (two raised, three folded).\n" + ROOM + " Behind him the plain "
   "pale-green wall, soft focus. " + NOTEXT, [LH])
K['tape'] = j('tape.png', STYLE + "\n" + LB + "\n" + LREF_B + " The other attached sheet shows the doctor (only her gloved hand appears).\n"
   "Image: an EXTREME CLOSE-UP of the middle of Logan's face, FRONT view: from his eyebrows down to his upper lip, his glasses and nose filling the "
   "frame. A short plain WHITE strip of medical tape is being pressed flat across the bridge of his nose, just below the bridge of the glasses: from "
   "the LEFT edge of the frame ONE hand in a thin pale-BLUE disposable glove reaches in, its index finger and thumb smoothing the two ends of the tape "
   "strip down onto his nose. The skin under his nostrils is CLEAN and slightly pink where the dried blood has just been wiped away: no blood anywhere "
   "now. His eyes are crossed slightly inward, looking at the fingers on his nose, wincing a little. Visible: the red finger stripes of a handprint "
   "on each cheek at the left and right edges of the frame, and the yellow-green bruise on the SKIN under his LEFT eye (viewer's RIGHT); both lenses "
   "clear. Exactly ONE hand in the frame, five gloved fingers. Plain pale-green wall behind, hard white light. " + NOTEXT, [LH, DOC])
K['doc_pen'] = j('doc_pen.png', STYLE + "\n" + LB + "\n" + LREF_B + "\n"
   "Image: a medium close-up (head to mid-chest), FRONT view, he sits on the edge of an exam bed, his head a little RIGHT of centre. From the LEFT edge "
   "of the frame ONE hand in a thin pale-BLUE disposable glove (a white coat cuff at its wrist) reaches in holding a plain ballpoint PEN and TAPS the "
   "top of his RIGHT SHOULDER (the shoulder on the VIEWER'S LEFT) with the back end of the pen: the pen touches the black hoodie on that shoulder. He "
   "FLINCHES hard: that right shoulder jerks down and away, his head tips toward it, both eyes squeezed shut, teeth clenched in a sharp wince, mouth "
   "pulled wide showing gritted teeth. His own hands are out of frame. " + MARKS + " White tape strip on his nose; NO blood under the nose. Exactly ONE "
   "hand in the frame (the gloved one), five fingers, one pen.\n" + ROOM + " " + NOTEXT, [LH])
K['logan_finger'] = j('logan_finger.png', STYLE + "\n" + LB + "\n" + LREF_B + "\n"
   "Image: a medium close-up (head to mid-chest), FRONT view, he sits on the edge of an exam bed, his head in the CENTRE-LEFT of the frame. He is "
   "showing off a word he has learned, very pleased with himself, like a pupil who knows the answer: chin up, a small smug closed-mouth smile, eyes "
   "glancing toward the RIGHT side of the frame at a friend sitting there. His LEFT hand (on the VIEWER'S RIGHT) is raised beside his head at the "
   "right side of the frame with exactly ONE finger, the INDEX finger, pointing straight UP like a teacher making a point; the other three fingers and "
   "the thumb are curled shut. His RIGHT arm (viewer's left) hangs down, the RIGHT shoulder clearly LOWER than the left, that hand out of frame. " +
   MARKS + " White tape strip on his nose; NO blood under the nose. Exactly one hand visible, five fingers (one up, four curled).\n" + ROOM +
   " Behind him the plain wall, soft focus. " + NOTEXT, [LH])
K['doc_write'] = j('doc_write.png', STYLE + "\n" + DOCG + "\n" + DREF + "\n"
   "Image: a medium shot (head to waist), FRONT three-quarter view of the doctor standing in the treatment room, in the centre of the frame. She holds "
   "a plain brown CLIPBOARD with a sheet of paper in her LEFT gloved hand, tilted toward herself (we see its plain back and edge, nothing written), "
   "and WRITES on it with a pen in her RIGHT gloved hand. Her head is bowed a little and her EYES ARE DOWN on the clipboard: she does not look up. Her "
   "face is completely flat and bored, mouth CLOSED in a thin straight line. Mask under her chin; the reading glasses hang on her chest from the "
   "beaded cord. Exactly two arms, five fingers on each hand, one pen, one clipboard. Behind her, soft focus: the pale-blue privacy curtain and a "
   "steel trolley. " + ROOM + " " + NOTEXT, [DOC])
K['tray'] = j('tray.png', STYLE + "\n"
   "Image: a CLOSE-UP looking down at an angle at a shallow stainless-STEEL instrument TRAY on top of a steel hospital trolley. On the tray: a roll of "
   "white medical tape, a few cotton swabs, a small steel kidney dish, and, in the middle, ONE plain medical SYRINGE with a capped needle, lying on a "
   "square of white gauze. From the upper LEFT, ONE hand in a thin pale-BLUE disposable glove (a white coat cuff at the wrist) reaches down, its thumb "
   "and two fingers closing on the barrel of the syringe to pick it up. The syringe barrel is plain clear plastic with NO markings, NO scale and NO "
   "label. Hard flat white hospital light, cold reflections on the steel, a pale-green wall out of focus behind. Exactly ONE hand, five gloved "
   "fingers, one syringe. " + NOTEXT)
K['logan_wall'] = j('logan_wall.png', STYLE + "\n" + LB + "\n" + LREF_B + " The second attached image is the treatment room: its back wall and exam bed.\n"
   "Image: a medium-wide shot (head to knees). Logan has jumped OFF the exam bed and stands with his BACK PRESSED FLAT against the pale-green back wall "
   "of the room, in the centre of the frame, facing the camera, in a comic PANIC. BOTH of his hands are BEHIND HIM, hidden behind his body, clamped "
   "over his backside to protect it: both arms go back from the shoulders, elbows out, hands not visible. He is up on his toes, knees together, "
   "shoulders hunched, his RIGHT shoulder (viewer's left) still lower. His eyes are huge and round with shrunken pupils, eyebrows shot up, mouth WIDE "
   "OPEN shouting for help toward the RIGHT side of the frame. " + MARKS + " White tape strip on his nose; NO blood under the nose. Black hoodie, "
   "black sweatpants. In the low foreground, across the bottom of the frame, the edge of the empty dark-green exam bed with its crumpled white paper "
   "sheet. On the wall beside him the corner of the dark blank light-box. Exactly one person, two arms (both going behind his back), two legs.\n" +
   ROOM + " " + NOTEXT, [LH, SET])
K['doc_syringe'] = j('doc_syringe.png', STYLE + "\n" + DOCG + "\n" + DREF + "\n"
   "Image: a medium close-up (head to chest), FRONT view of the doctor, her head in the centre-LEFT of the frame. She HOLDS UP a plain medical SYRINGE "
   "in ONE pale-blue gloved hand, raised beside her face on the RIGHT side of the frame at eye height, held upright between thumb and two fingers, "
   "the thin needle pointing straight UP with one tiny drop at its tip. The syringe barrel is plain clear plastic with NO markings, NO scale, NO "
   "label. She looks straight at the camera with heavy-lidded, patient, utterly unimpressed eyes, explaining something obvious to an idiot; her mouth "
   "is CLOSED in a thin flat line. Her other arm is down, that hand out of frame. Mask under her chin; reading glasses hanging on her chest from the "
   "beaded cord. Exactly ONE hand visible, five gloved fingers, one syringe. Behind her, soft focus: the pale-blue curtain. " + ROOM + " " + NOTEXT, [DOC])
K['siyu_chair'] = j('siyu_chair.png', STYLE + "\n" + SIYU1 + "\n" + SYREF + "\n"
   "Image: a medium shot (head to knees), FRONT view: Siyu SITS on a plain ORANGE moulded plastic chair against the pale-green wall of a hospital "
   "treatment room, in the centre of the frame, legs together. In her LAP sits " + HELM + ", upright, held steady by her LEFT hand on its side. Her "
   "smartphone lies FACE-DOWN on top of the helmet (we see only its plain dark back, no screen), and her RIGHT hand rests flat on the phone, pinning "
   "it there. She looks toward the LEFT side of the frame with a completely DEADPAN face: half-lowered eyelids, one eyebrow very slightly raised, "
   "mouth CLOSED in a small flat line. Camel coat open over the cream cardigan. Exactly two arms, five fingers on each hand, one helmet, one phone. "
   "No red light, no glow from the phone.\n" + ROOM + " " + NOTEXT, [SY4, SYH])
K['pillow_yelp'] = j('pillow_yelp.png', STYLE + "\n" + LB + "\n" + LREF_B + "\n"
   "Image: an EXTREME CLOSE-UP, comic. Logan lies face-down on an exam bed and ONLY HIS HEAD is in the frame, lying SIDEWAYS: his RIGHT cheek is "
   "pressed and squashed into a flat white PAPER-covered PILLOW (crinkled paper), the top of his head toward the LEFT edge of the frame, his chin "
   "toward the right, his face turned toward the camera so we see the LEFT side of his face. A big comic cartoon SURPRISE take: his eyes are HUGE "
   "and round, pupils shrunk to dots, eyebrows shot up, his mouth stretched wide OPEN in a comic gasp with the teeth showing, a single cartoon sweat-drop at the "
   "corner of one eye. His glasses are CROOKED, knocked diagonal across his face by the pillow, one lens riding up on his forehead. On the visible "
   "side of his face: the bright red handprint on his LEFT cheek and the yellow-green bruise on the SKIN under his LEFT eye; the white tape strip "
   "across the bridge of his nose; NO blood. His fingers of one hand grip the edge of the pillow at the right edge of the frame (one hand, five "
   "fingers). No body below the neck is shown. Hard white hospital light, the pale-green wall out of focus. " + NOTEXT, [LH])
K['doc_gloves'] = j('doc_gloves.png', STYLE + "\n" + DOCG + "\n" + DREF + " The second attached image is the treatment room: its right side with the open door to the corridor.\n"
   "Image: a medium shot (head to knees) of the doctor seen from BEHIND and slightly to one side, WALKING AWAY from the camera toward the open "
   "doorway of the treatment room at the right, already finished with her patient. We see the BACK of her head (the low grey-streaked bun, the mask "
   "loops behind her ears) and the back of her white coat; her face is turned AWAY from the camera so that NO part of her mouth is visible. Without "
   "looking back, she is PEELING OFF a pale-blue disposable glove: her arms are bent out to her left side where we can see them, the fingers of one "
   "hand pulling the glove off the other hand, the glove half off and stretched, snapping. Beside the door a steel pedal bin. Through the doorway: "
   "the bright empty corridor with a row of waiting seats. Exactly one person, two arms, two hands, five fingers each, two legs.\n" + ROOM + " " + NOTEXT, [DOC, SET])
K['pillow_thumb'] = j('pillow_thumb.png', STYLE + "\n" + LB + "\n" + LREF_B + "\n"
   "Image: a medium close shot, side-on to an exam bed. Logan lies FACE-DOWN on the bed with his head on a flat white PAPER-covered PILLOW in the LEFT "
   "half of the frame, lying SIDEWAYS: his RIGHT cheek squashed into the pillow, the top of his head toward the LEFT edge of the frame, his face "
   "turned toward the camera so we see the LEFT side of his face. His expression is completely BLANK: wide glassy eyes staring at nothing, eyebrows "
   "level, his mouth hanging slightly OPEN and slack; nothing he is being told is going in. His glasses are CROOKED, knocked diagonal on his face. "
   "His shoulders and upper back in the black hoodie run off toward the right; nothing below his shoulder blades is in the frame. In the RIGHT half "
   "of the frame, well apart from his head, his LEFT forearm (the arm nearest the camera) stands straight up from the elbow, which rests on the "
   "mattress, and that LEFT hand gives a firm THUMBS-UP: fist closed, thumb straight up. On the visible side of his face: the bright red handprint on "
   "his LEFT cheek, the yellow-green bruise on the SKIN under his LEFT eye, the white tape strip across his nose; NO blood. Exactly ONE hand visible "
   "(the thumbs-up), five fingers. Dark-green mattress with a white paper sheet. " + ROOM + " " + NOTEXT, [LH])
K['over_shoulder'] = j('over_shoulder.png', STYLE + "\n" + SIYU1 + "\n" + LB + "\n" +
   "The FIRST attached image shows Siyu (face, hair, camel coat, cream cardigan). The SECOND attached sheet shows Logan: use its RIGHT-HAND head (tape on the nose, no blood).\n"
   "Image: a medium two-shot. SIYU sits in the FOREGROUND, centre-LEFT of the frame, on an orange plastic chair pulled up beside an exam bed, seen from "
   "the FRONT (head to waist). She holds her smartphone UP in front of her chest in her RIGHT hand, its SCREEN turned toward her own face so we see "
   "only the plain dark BACK of the phone; a faint cool glow from the screen lights her face. She reads it with a flat, tired, deadpan face, eyes "
   "down on the screen, mouth CLOSED. " + HELM[0].upper() + HELM[1:] + " rests in her lap under her LEFT hand. BEHIND her and to the RIGHT, LOGAN "
   "leans in from the exam bed, propped up carefully on one hip, and PEEKS OVER HER SHOULDER at the phone: his head appears just above and behind her "
   "shoulder on the RIGHT side of the frame, and his MOUTH AND CHIN ARE HIDDEN behind her shoulder and coat collar: we see only his hair, his "
   "forehead, his glasses, his eyes (wide, curious, reading the screen) and his nose with the white TAPE strip across it. The yellow-green bruise is "
   "on the SKIN under his LEFT eye (viewer's RIGHT); a red handprint shows on each of his cheeks above her shoulder; NO blood. His hands are not "
   "visible. Siyu has exactly two arms (right: phone; left: on the helmet); Logan's arms are out of sight. Exactly two people, two visible hands, "
   "five fingers each. No red light anywhere.\n" + ROOM + " " + NOTEXT, [SY4, LH])
K['cashier'] = j('cashier.png', STYLE + "\n" +
   "The attached images are character references: the young woman (long chestnut hair, long camel coat) and the young man (blond, black hoodie, black sweatpants tucked into light-grey socks, white shoes).\n"
   "Image: a wide-ish shot in a bright, empty hospital CORRIDOR at night, hard white light, pale-green walls, speckled grey floor. Two people stand "
   "at a CASHIER WINDOW set in the wall, both seen from BEHIND (we see their backs, not their faces). The window is a plain glass pane with a small "
   "arched opening and a steel counter ledge; behind the glass only a vague pale blur (no clerk's face). On the ledge stands a small plain grey "
   "payment SCANNER with a blank dark screen. On the RIGHT, the slim young WOMAN in the long camel coat, long straight chestnut hair down her back, "
   "holds her smartphone out in her RIGHT hand over the scanner to pay, and carries a plain white scooter helmet under her LEFT arm. On the LEFT, "
   "beside her, the taller blond young MAN in the black hoodie and black sweatpants tucked into grey socks stands crookedly, all his weight on one "
   "leg, his RIGHT shoulder (on the RIGHT side of his back as we see it) hanging clearly lower than the left, his LEFT hand closed in a fist at his "
   "side. A row of empty waiting seats along the wall at the far left. Absolutely no signs, no window lettering, no numbers, no price boards, no "
   "notices, no posters. Exactly two people, each with two arms and two legs. " + NOTEXT, [SY4, LH])
K['siyu_helmet'] = j('siyu_helmet.png', STYLE + "\n" + SIYU.replace("Deadpan, sharp marketing genius who films everything.", "") + "\n" + SYREF + "\n"
   "Image: a medium close-up (head to chest), FRONT view of Siyu standing in a bright hospital corridor at night. She is jamming her " + HELM[2:] +
   " down onto her head with BOTH hands, one hand on each side of the helmet; it sits CROOKED, tilted to one side, the chin strap hanging loose and "
   "unbuckled, her long chestnut hair coming out under it. Her face is set and DEFIANT: eyebrows drawn down, eyes straight at the camera, jaw firm, "
   "mouth CLOSED in a hard little line. She is not smiling. Camel coat open over the cream cardigan. No phone in her hands (it is in her pocket). "
   "Exactly two arms, both raised to the helmet, five fingers on each hand. Behind her, soft focus: the pale-green corridor wall and white ceiling "
   "lights. No red light anywhere. " + NOTEXT, [SY4, SYH])
BATCH = {'a': ['logan_two', 'doc_chin', 'tape', 'doc_pen', 'logan_finger', 'doc_write', 'doc_syringe', 'siyu_chair', 'room_wide'],
         'b': ['tray', 'logan_wall', 'pillow_yelp', 'pillow_thumb', 'over_shoulder', 'cashier', 'siyu_helmet', 'doc_gloves']}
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
