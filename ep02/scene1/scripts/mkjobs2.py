# Ep02 scene 1 v2 ("The morning run") keys + mouth edits.  usage: mkjobs2.py <batch | key,key | patchkey,patchkey> [quality]
import sys, json
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/'
exec(open(S + 'scripts/mkjobs.py').read().split("\nK['screen']")[0])
RUN = (GLASSES + " RUNNING OUTFIT (identical in every street image): a zipped-up NAVY-BLUE lightweight running jacket with ONE white stripe down the outside "
       "of each sleeve, plain BLACK jogger pants, WHITE running shoes. No hat, no bag, no headphones. His glasses are ON and the purple black eye shows "
       "around and under the LEFT lens (viewer's right).")
LS = LOGAN + EYE + RUN
LREF2 = ("Use the attached images as the exact reference for Logan (same character: face, hair, glasses, black eye and bandage). IGNORE the clothes and "
         "the room in the references unless they show the navy running jacket: he wears the running outfit described above.")
OUTREF = " The attached street image shows his exact running outfit and look this morning: keep them identical."
SIGNS = ("All shop signs, banners, price tags and labels are BLANK coloured boards or carry only vague unreadable abstract smudges (no real characters, "
         "no letters, no brand names, no logos), each mounted flat on a wall or awning in correct perspective.")
STREET = ("Setting: 'Old Street', a narrow old pedestrian lane in a modern Chinese city, EARLY MORNING: both sides packed with tiny open-front shops and "
          "stalls under faded awnings: stacked bamboo steamer baskets pouring white steam, crates of oranges and apples, hanging dried goods, a parked "
          "electric scooter, strings of small round red paper lanterns overhead, tangled overhead wires, worn grey paving stones, potted plants. Warm "
          "golden low morning sunlight cutting through the steam. " + SIGNS)
STBG = ("Background: the same narrow old shop street in soft focus: tiny open-front shops under faded awnings, bamboo steamers with white steam, fruit "
        "crates, small red paper lanterns overhead, warm golden early-morning light. " + SIGNS + " Any passers-by are far away, small, generic and soft.")
KID = ("Character \"the kid\": a 5-year-old Chinese boy, small and round-cheeked, black bowl-cut hair, big dark eyes. Outfit: a bright YELLOW puffy "
       "sleeveless vest over a red-and-white horizontally striped long-sleeve shirt, navy trousers, small white sneakers, a small green backpack.")
MUM = ("Character \"Mum\": a Chinese woman in her mid-thirties, hair in a low ponytail, wearing a long SAGE-GREEN padded coat and a cream scarf, "
       "dark trousers, flat shoes.")
KREF = " Use the attached image as the exact reference for the boy and his mother (same faces, hair and clothes)."
K = {k: v for k, v in K.items() if k in ('wide_sleep',)}
K['logan_grin'] = j('logan_grin.png', STYLE + "\n" + LS + "\n" + LREF2 + "\n" + STBG + "\n"
   "Image: a medium-full shot (from the knees up) of Logan facing the camera on the street. He has stopped to say hello and is JOGGING ON THE SPOT: "
   "body upright, his LEFT arm bent at his side in running form, one knee slightly lifted; his RIGHT hand (on the viewer's left) is raised beside his "
   "shoulder in a small friendly open-palm wave. He looks down toward the lower LEFT of the frame (at a small child off-frame) with a big, warm, "
   "friendly CLOSED-mouth grin and raised eyebrows. Slightly out of breath, a small sweat drop on his temple. Logan has exactly two arms. " + GROUND + " " + NOTEXT, LR)
K['kid_point'] = j('kid_point.png', STYLE + "\n" + KID + "\n" + MUM + "\n" + STBG + "\n"
   "Image: a medium-wide shot at a child's eye level on the kerb in front of a fruit shop. The boy stands full-body on the LEFT-centre of the frame, "
   "POINTING with his RIGHT arm stretched out and index finger extended up toward the upper RIGHT of the frame (at a tall person off-frame), looking "
   "that way with wide, thrilled eyes and a tight excited closed-mouth smile. His LEFT hand tugs the hem of his mother's coat. Mum stands just behind "
   "him, full-body, on the left edge, turned away toward the fruit crates, each hand carrying one full translucent plastic shopping bag (leafy greens, a "
   "leek poking out), not yet looking. The right third of the frame is empty street. Each person has exactly two arms. " + GROUND + " " + NOTEXT)
K['auntie'] = j('auntie.png', STYLE + "\n" + STBG + "\n"
   "Image: a medium shot of a steamed-bun street stall and its owner, a cheerful stout Chinese AUNTIE of about 55: short permed black hair under a "
   "white cook's cap, floral-print sleeve covers, a red-checked apron, and a light-blue disposable FACE MASK covering her nose and mouth (food-stall "
   "hygiene), her eyes squeezed into happy smiling crescents. She stands behind her counter, leaning out toward the camera-right, her RIGHT hand waving a "
   "round woven bamboo steamer LID high in the air to hail a passer-by, her LEFT hand resting on a tall stack of bamboo steamer baskets; the top basket "
   "is open, full of fat white fluffy steamed buns, thick white steam rolling up. On the front of the counter stands a small upright rectangular "
   "placard that is completely BLANK plain white (nothing on it). She has exactly two arms. " + GROUND + " " + NOTEXT)
K['siyu_desk'] = j('siyu_desk.png', STYLE + "\n" + SIYU + "\n" + SREF + " Indoors her camel coat hangs on the back of her chair: she wears the cream "
   "chunky knit cardigan over the white t-shirt.\n"
   "Setting: a small, bright shared office in the morning: a plain white desk by a window with half-open blinds, an open silver laptop, a paper coffee "
   "cup, a messy fan of blank sticky notes, a potted plant.\n"
   "Image: a medium shot of Siyu sitting at the desk, three-quarter view facing camera-left, STRESSED and in a hurry: her smartphone is WEDGED between "
   "her raised RIGHT shoulder and her ear (head tilted onto it, no hand holding the phone), while BOTH hands hammer the laptop keyboard. Eyebrows "
   "pinched together, eyes sharp and tense, one sweat drop on her temple, mouth CLOSED in a tight line. Her mouth is fully visible and not covered by "
   "the phone or hair. Siyu has exactly two arms, both hands on the keyboard. " + GROUND + " " + NOTEXT, SR)
K['cap_cover'] = j('cap_cover.png', STYLE + "\nThe attached image shows this exact desk a moment earlier with the gold envelope, its black wax seal and "
   "the red cap; draw the SAME desk, light and objects.\n"
   "Image: a close-up INSERT, the same three-quarter view from above of the dark-wood desk in warm golden MORNING sunlight. The cheap plain RED baseball "
   "cap (no logo) has just been DROPPED on top of the thick matte gold envelope, hiding it: the cap sits crown-up over the envelope's middle and only "
   "two matte-gold CORNERS of the envelope stick out from under the cap's brim and back. The envelope is still sealed and flat. At the top-right of the "
   "frame, a man's hand in a grey hoodie sleeve is lifting a pair of WHITE running shoes off the desk edge, hooked by their heels with two fingers. A "
   "corner of the ribbed gold lantern-shaped device glows at the top-left edge. Five fingers. " + NOTEXT, [G + 'env_cu.png'])
GR = G + 'logan_grin.png'; KP = G + 'kid_point.png'
K['street_wide'] = j('street_wide.png', STYLE + "\n" + LS + OUTREF + "\n" + STREET + "\n"
   "Image: a WIDE establishing shot looking down the length of the lane from slightly above head height, the shops and stalls crowding both sides and "
   "receding to a bright hazy vanishing point, red lanterns strung across the top. Logan is SMALL in the frame (about one fifth of the frame height), in "
   "the middle distance at the centre, jogging toward the camera mid-stride, the only blond person on the street. A few small generic locals: a "
   "shopkeeper arranging fruit, someone on a scooter far away. On the right foreground, a steamed-bun stall with tall bamboo steamers and thick steam. "
   "The upper-left area of the frame is calm (awning and sky haze). " + NOTEXT, [GR])
K['run_side'] = j('run_side.png', STYLE + "\n" + LS + OUTREF + "\n" + LREF2 + "\n" + STBG + " The background is streaked sideways with soft horizontal motion blur.\n"
   "Image: a side-on medium shot (from the thighs up) of Logan RUNNING toward the RIGHT of the frame, body in profile, mid-stride, arms pumping in "
   "running form. His head is turned over his shoulder toward the camera: he stares longingly at something delicious just past the camera, eyebrows "
   "raised, eyes wide and tempted, mouth closed, a tiny drop of drool at the corner of his mouth. Because his face is turned to us, both eyes are "
   "visible, the black eye on his LEFT eye (viewer's right). A thin wisp of steam drifts across the bottom corner. Logan has exactly two arms. " + GROUND + " " + NOTEXT, [GR, G1 + 'logan_cash.png'])
K['logan_touch'] = j('logan_touch.png', STYLE + "\n" + LS + OUTREF + "\n" + LREF2 + "\n" + STBG + "\n"
   "Image: a medium close-up (chest up) of Logan standing on the street facing the camera, gingerly touching the swollen cheek just BELOW his bruised "
   "LEFT eye with the fingertips of his LEFT hand (the hand on the viewer's right side of the frame) and WINCING at the sting: the bruised eye squeezed "
   "nearly shut, eyebrows pinched, lips pressed in a pained flat line (mouth CLOSED). He looks down toward the lower left (at a small child off-frame). "
   "His right arm hangs at his side. The hand does not cover his mouth. Five fingers. " + GROUND + " " + NOTEXT, [GR, G1 + 'logan_cash.png'])
K['logan_phone'] = j('logan_phone.png', STYLE + "\n" + LS + OUTREF + "\n" + LREF2 + "\n" + STBG + "\n"
   "Image: a medium close-up (chest up) of Logan standing on the street, turned slightly toward camera-right, holding a black smartphone to his RIGHT "
   "ear with his RIGHT hand (the hand and phone are on the viewer's LEFT side of the frame). He has just heard alarming news: eyes wide, eyebrows shot "
   "up, back straight, mouth CLOSED in a tight startled line. His LEFT arm hangs at his side, the left hand clenched in a fist at his hip. The phone "
   "does not cover his mouth or the black eye. Logan has exactly two arms. " + GROUND + " " + NOTEXT, [GR, G1 + 'logan_cash.png'])
K['kid_sparkle'] = j('kid_sparkle.png', STYLE + "\n" + KID + KREF + "\n" + STBG + "\n"
   "Image: a close-up (head and shoulders) of the boy looking UP toward the upper right of the frame in total AWE: his eyes gone HUGE and glittering "
   "with big star-shaped anime highlights, pink blush on his round cheeks, both small fists raised under his chin, mouth CLOSED in a small amazed "
   "smile. Soft sparkles float around his head. He has exactly two arms. " + NOTEXT, [KP])
K['mum_drag'] = j('mum_drag.png', STYLE + "\n" + KID + "\n" + MUM + KREF + "\n" + STBG + "\n"
   "Image: a medium-wide shot from BEHIND as Mum marches away from the camera up the lane, her BACK to us (we do not see her face at all), firmly "
   "towing the boy along by his LEFT wrist with her RIGHT hand; her LEFT hand carries both full plastic shopping bags (leafy greens, a leek). The boy, "
   "being pulled along, twists his head and upper body back toward the camera and WAVES goodbye with his free RIGHT hand held high, beaming with a big "
   "happy closed-mouth smile. They are on the left-centre of the frame, a few steps away. Each person has exactly two arms. " + GROUND + " " + NOTEXT, [KP])
K['phone_hand'] = j('phone_hand.png', STYLE + "\n" + OUTREF.strip() + "\n" + STBG + "\n"
   "Image: a close-up of a man's RIGHT hand (navy-blue running-jacket sleeve with one white stripe) holding a modern black smartphone upright in the "
   "centre of the frame, its SCREEN facing the camera squarely: the screen is a large flat rectangle that is completely BLANK, plain flat dark charcoal "
   "grey, switched off (nothing on it at all, no icons, no reflections). His thumb rests on the phone's left edge, fingers wrapped behind it, not "
   "covering the screen. The phone fills about two-thirds of the frame height. Five fingers. " + NOTEXT, [GR])
K['baozi_run'] = j('baozi_run.png', STYLE + "\n" + LS + OUTREF + "\n" + LREF2 + "\n" + STBG + " A steamed-bun stall with bamboo steamers and steam behind him on the left.\n"
   "Image: a dynamic medium shot of Logan SPRINTING toward the right of the frame, leaning hard into the run, seen three-quarter from the front: a big "
   "round white steamed BUN is clamped in his teeth, filling his mouth, and his eyes and eyebrows are smug and PROUD. His RIGHT hand holds his black "
   "smartphone as his arms pump; his LEFT hand is an empty running fist. One foot off the ground. Both eyes visible, the black eye on his LEFT eye "
   "(viewer's right). Logan has exactly two arms. " + GROUND + " " + NOTEXT, [GR, G1 + 'logan_cash.png'])
K['siyu_dead'] = j('siyu_dead.png', STYLE + "\n" + SIYU + "\n" + SREF + " The first attached image shows her at her office desk a moment earlier "
   "(same desk, laptop, coffee cup, window blinds, cream cardigan, camel coat on the chair back): keep everything identical.\n"
   "Image: a straight-on medium close-up (chest up) of Siyu at the same desk, a moment later. She has STOPPED typing and now holds the smartphone to "
   "her RIGHT ear with her RIGHT hand (the phone is on the viewer's LEFT side of the frame); her LEFT hand rests flat on the desk beside the laptop. She "
   "stares straight into the camera, completely DEADPAN and unimpressed: eyes half-lidded, eyebrows flat, mouth CLOSED in a small straight line. Her "
   "mouth is fully visible. The upper right of the frame is calm, softly blurred office wall. Siyu has exactly two arms. " + GROUND + " " + NOTEXT,
   [G + 'siyu_desk.png', G1 + 'siyu_ring.png'])
K['logan_ok'] = j('logan_ok.png', STYLE + "\n" + LS + "\n" + STBG + "\n"
   "The first attached image shows Logan on this same street a few seconds earlier, on the same phone call (same face, hair, glasses, black eye, "
   "bandage, navy jacket, black phone, same hand holding the phone): keep all of that identical, but draw a NEW pose and expression.\n"
   "Image: a medium close-up (chest up) of Logan on the street, squared up to the camera, chin slightly raised, holding the black smartphone to his "
   "RIGHT ear with his RIGHT hand (the hand and phone are on the viewer's LEFT side of the frame). He has DECIDED: calm, confident and determined, "
   "eyebrows set low and firm, eyes steady and bright looking ahead past the camera, a small confident CLOSED-mouth smile (lips together, one corner "
   "slightly up). His LEFT hand is raised in front of his chest in a firm clenched fist of resolve. The phone and the fist do not cover his mouth or "
   "the black eye. The purple black eye is on HIS LEFT eye (viewer's right) and the small bandage is on his left cheek. Logan has exactly two arms. "
   + GROUND + " " + NOTEXT, [G + 'logan_phone.png', GR])
BATCH = {'a': ['logan_grin', 'kid_point', 'auntie', 'siyu_desk', 'cap_cover'],
         'b': ['street_wide', 'run_side', 'logan_touch', 'logan_phone', 'kid_sparkle', 'mum_drag', 'phone_hand', 'baozi_run']}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including "
       "the full lower-lip outline, sits well inside the editable area with clear skin below it.")
MOUTH = {}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        body = MOUTH[k]
        txt = STYLE + "\n" + EDIT + "Change only the mouth: " + body + "." + SYM + " Same head position, same size. No text."
        open(P + k + '.txt', 'w').write(txt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
if __name__ == '__main__':
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k in K for k in b.split(',')):
        jobs = [dict(K[k], quality=q) for k in b.split(',')]; name = 'redo'
    else:
        exec(open(S + 'scripts/mouths2.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
