# Scene 1 (ep01 beats 1-16: cold open, title, airport) key drawings.  usage: mkjobs.py <batch>  -> jobs_<batch>.json
import sys, json, re
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G0 = E + 'gen/'; G = E + 'scene1/gen/'; P = E + 'scene1/prompts/'
src = open(E + 'scripts/mkjobs.py').read()
ns = {}
exec(src.split('\nb = sys.argv[1]')[0], ns)   # reuse STYLE, NOTEXT, LOGAN*, SIYU, LEI, BIAO
STYLE, NOTEXT, LOGAN, GLASSES, LEI, BIAO, SIYU = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GLASSES', 'LEI', 'BIAO', 'SIYU'))
LOGAN_FIGHT, LOGAN_SUIT = ns['LOGAN_FIGHT'], ns['LOGAN_SUIT']
LOGAN_TRAVEL = LOGAN + GLASSES + (" Travel outfit: tan-brown corduroy trucker jacket with a cream sherpa-fleece collar, worn open over a plain black crew-neck "
                                  "t-shirt, a brown leather belt, blue jeans, white sneakers.")
SHEET_L2 = G0 + 'sheet_logan2.png'; SHEET_S = '/Users/loganbishop/Documents/Personal/lantern-illustrated/gen/sheet_siyu.png'
AIR = G0 + 'key_airport.png'; CAGE = G0 + 'key_tri_entry.png'
ANIME_L = '/Users/loganbishop/Documents/Personal/lantern-series/ep-alpaca/anime-ep/gen/logan_proud.png'
CAGESET = ("Setting: INDOORS at night inside the Iron Fist MMA gym: an octagonal MMA cage with black chain-link fence and black padded posts, a clean grey "
           "canvas mat, the gym around it in deep shadow with warm dim lights far behind, hanging heavy bags and championship belts on a dark wall, "
           "blurred. One hard white spotlight from directly above. Match the attached gym/cage key frame's set design and colour.")
REFL = "Use the attached model sheet as the exact reference for {who} (same character, on-model)."
TAXI = ("A cute futuristic self-driving robo-taxi: a small rounded white two-door pod car with soft bubbly curves, a big panoramic tinted glass canopy, no "
        "driver, no steering wheel visible, small black wheels, a thin glowing light-blue light strip along its sides. On its FRONT, between the headlights, "
        "a large rounded-rectangle glossy BLACK display panel, completely blank and dark (screen switched off, nothing on it), like a face screen.")
AIRSET = ("Setting: the airport arrivals curb of a gleaming futuristic airport in a Chinese tech city, the same architecture as the attached airport key "
          "frame: curved white roof ribs, huge glass walls, cool-white and sky-blue palette with warm morning sunlight, shiny pale paving.")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high', mask=None):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    if mask: d['mask'] = mask
    return d

B = {}
B['keys'] = [
 j('lei_cage.png', STYLE + "\n" + LEI + "\n" + REFL.format(who='Boss Lei') + "\n" + CAGESET + "\n"
   "Image: a dramatic LOW-ANGLE medium shot (waist up) of Boss Lei standing just OUTSIDE the cage, beside a black padded cage post, the chain-link "
   "fence at frame right. His arms are folded across his chest (wrapped hands tucked against his arms). He looks down at the camera with a stern, "
   "intimidating, unimpressed glare, mouth closed in a flat line. The hard spotlight rims his bald head and gold chain; deep shadows. Head and "
   "shoulders sit in the upper-middle of the frame. " + NOTEXT, [G0 + 'sheet_lei.png', CAGE]),
 j('biao_cage.png', STYLE + "\n" + BIAO + "\n" + REFL.format(who='A Biao') + "\n" + CAGESET + "\n"
   "Image: a medium shot (from mid-thigh up) of A Biao INSIDE the cage, three-quarter view facing camera-left, in a bouncy orthodox kickboxing "
   "guard: both gloved fists up near his chin, elbows in, shoulders loose. A cocky confident smirk with his mouth CLOSED, one corner raised, "
   "eyes narrowed, chin down. Spotlight from above, cage fence behind him. Exactly two arms, gloves on both hands. " + NOTEXT, [G0 + 'sheet_biao.png', CAGE]),
 j('logan_cage.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + REFL.format(who='Logan (fight-mode views, NO glasses)') + "\n" + CAGESET + "\n"
   "Image: a medium shot (from the waist up) of Logan INSIDE the cage, facing camera, NO glasses. He holds his gloved fists up in a loose, "
   "awkward guard at chest height and gives a forced, nervous, deeply unconvincing smile with his mouth CLOSED, eyebrows slightly raised and "
   "worried, eyes a little too wide. His athletic build is visible under the fitted black rash guard. Spotlight from above, cage fence behind him. "
   "Exactly two arms, gloves on both hands. " + NOTEXT, [SHEET_L2, CAGE]),
 j('cage_wide.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n" + LEI + "\n"
   "Use the attached model sheets for Logan (NO glasses), A Biao and Boss Lei, and the attached key frame for the gym and cage set design.\n" + CAGESET + "\n"
   "Image: a WIDE establishing shot from slightly above, looking across the octagon cage. Inside the cage, Logan (left, black rash guard and navy "
   "shorts) and A Biao (right, shirtless, black and red shorts, shin guards) stand facing each other in fighting stances about three metres apart, "
   "both feet flat on the canvas with soft shadows, gloved fists up. They are full-body and fairly small in frame. Outside the cage fence, in the "
   "background centre, Boss Lei stands with his arms folded. A circle of hard white spotlight on the canvas; the rest of the gym dark with a few "
   "silhouetted spectators behind the fence. No grappling, no contact. " + NOTEXT, [SHEET_L2, G0 + 'sheet_biao.png', G0 + 'sheet_lei.png', CAGE], fid='low'),
 j('farm.png', STYLE + "\n"
   "Image: an idyllic American Midwest farm, wide shot in warm late-afternoon golden light: tall green-gold cornfield rows in the foreground and at "
   "the sides, a classic red wooden barn with white trim in the middle distance, a white farmhouse and a silver grain silo, a big blue sky with soft "
   "clouds. In front of the barn, standing on short grass at the edge of the cornfield, one black-and-white dairy cow seen exactly in SIDE PROFILE "
   "facing screen-left, calmly chewing, all four hooves on the grass with a soft shadow. The cow is medium-small in frame, slightly right of centre. "
   "No people. " + NOTEXT),
 j('air_plate.png', STYLE + "\n" + AIRSET.replace('arrivals curb of a', 'arrivals hall of a') + "\n"
   "Image: a WIDE establishing shot of the soaring arrivals hall, the same terminal as the attached key frame but WITHOUT the woman: the "
   "foreground is open shiny floor. Small white quadcopter delivery drones fly overhead carrying little parcels, a cute boxy white robot rolls "
   "across the floor hauling two suitcases, a few small distant travellers with rolling luggage. Huge glass walls with morning sun streaming in, "
   "long light shafts. Calm, gleaming, futuristic. " + NOTEXT, [AIR], fid='low'),
 j('logan_hero.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + REFL.format(who='Logan (glasses and corduroy-jacket views)') + "\n"
   "Image: a cinematic anime HERO SHOT, low angle, medium-full (from the knees up). Logan stands in the open sliding glass exit doors of the "
   "futuristic airport (the same architecture as the second attached image), stepping out toward the camera. Behind him, bright daylight and the "
   "glowing glass terminal. A breeze blows his hair and flaps his open corduroy jacket. He wears glasses with a small light glint on one lens, and "
   "a black backpack on both shoulders; his right thumb is hooked under the right backpack strap at chest height, his left hand relaxed at his "
   "side. Confident, determined little smile, mouth closed, chin up, eyes looking into the distance off camera-left. Five fingers on each hand. " + NOTEXT,
   [SHEET_L2, AIR]),
 j('taxi.png', STYLE + "\n" + TAXI + "\n" + AIRSET + "\n"
   "Image: a medium-wide shot of the robo-taxi parked at the curb, front three-quarter view, its blank black front display panel facing the camera "
   "clearly and fully visible near the centre of the frame, all four wheels on the road with soft shadows, doors closed, empty inside. Behind it the "
   "glass terminal facade and a few small distant travellers. Bright, clean, cheerful. The front display must be completely blank black. " + NOTEXT, [AIR], fid='low'),
 j('logan_cash.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + REFL.format(who='Logan (glasses and corduroy-jacket views); the second attached image shows his anime face') + "\n" + AIRSET + "\n"
   "Image: a medium close-up (chest up) of Logan at the airport curb, beaming with pride. In his right hand, raised beside his face, he fans out a "
   "thick stack of paper banknotes like a winning hand of cards. The notes are generic invented money: plain pale-green and cream paper with only "
   "a simple abstract wave pattern and an oval border, NO portraits, NO numbers, NO writing, not any real currency. His fingers and thumb grip the "
   "base of the fan, five fingers. Proud closed-mouth grin, eyebrows up, glasses on. Background slightly blurred. " + NOTEXT, [SHEET_L2, ANIME_L, AIR]),
 j('logan_upside.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + REFL.format(who='Logan (glasses and corduroy-jacket views)') + "\n" + AIRSET + "\n"
   "Image: a close-up from the robo-taxi's point of view: Logan leans in toward the camera, holding a fan of generic paper banknotes (pale-green and "
   "cream, abstract pattern only, no portraits, no numbers) out toward the lens with both hands, pressing them toward the camera hopefully. His face "
   "is panicked and sweaty: eyebrows pulled up in worry, eyes wide behind his glasses, a strained hopeful smile with mouth closed. Both hands "
   "visible gripping the notes, five fingers each. Terminal background blurred. " + NOTEXT, [SHEET_L2, AIR]),
 j('siyu_ring.png', STYLE + "\n" + SIYU + "\n"
   "Use the first attached image (airport key frame) as the exact reference for Siyu's face, hair, camel coat and her phone gimbal with ring light; "
   "the second image is her model sheet.\n"
   "Image: a medium close-up (chest up) of Siyu in the airport hall (same place as the key frame). She holds the black phone gimbal at chest height "
   "in her right hand; the small round ring light clipped on top of the phone glows white. With the fingertips of her left hand she carefully tilts "
   "the ring light, ignoring everything else, looking at the light with a calm, flat, deadpan expression, eyelids slightly lowered, mouth closed. "
   "Hands drawn carefully, five fingers. Background soft and bright. " + NOTEXT, [AIR, SHEET_S]),
 j('logan_hug.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + REFL.format(who='Logan (glasses and corduroy-jacket views)') + "\n" + AIRSET + "\n"
   "Image: a medium shot (waist up) of Logan facing the camera at the airport curb, throwing both arms wide open for a big hug, his hands going "
   "out past the edges of the frame. Overjoyed and relieved: huge warm smile with mouth CLOSED, eyes shining with happy tears behind his glasses, "
   "eyebrows lifted. Open jacket flaring. Bright sunny background. " + NOTEXT, [SHEET_L2, AIR]),
]


B['hugt'] = [
 j('hug_taxi.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + SIYU + "\n" + TAXI + "\n"
   "Use the first attached image as the exact reference for the robo-taxi and the curb location, the second for Logan (glasses and corduroy-jacket "
   "views) and the third for Siyu's face, hair, camel coat and her phone gimbal.\n" + AIRSET + "\n"
   "Image: a comedy medium-wide shot at the curb. LEFT/CENTRE: Logan, eyes closed in bliss, wraps both arms around the front corner of the white "
   "robo-taxi in a big hug, his cheek pressed against the car's rounded white hood beside the headlight, glasses slightly askew. The taxi's "
   "blank black front display panel is visible and unobstructed in front of him. RIGHT: Siyu stands one step away on the pavement, having just "
   "sidestepped, her phone gimbal lowered in her right hand at her side, her left hand in her coat pocket, looking at Logan with a flat deadpan "
   "expression, mouth closed. Siyu is shown from the knees up, her face clearly visible. Both stand with feet on the ground. Exactly two arms each, "
   "five fingers. " + NOTEXT, [G + 'taxi.png', SHEET_L2, AIR]),
]

# v2 (user review): 12b he stands OUTSIDE the taxi facing Siyu; 14-15 he hugs SIYU (not the taxi)
B['v2'] = [
 j('logan_plead.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + SIYU + "\n" + TAXI + "\n"
   "Use the first attached image as the exact reference for Logan's face, glasses and corduroy jacket, the second for Siyu's long brown hair, camel "
   "coat and her phone gimbal with ring light, the third for the white robo-taxi.\n" + AIRSET + "\n"
   "Image: an OVER-THE-SHOULDER medium shot from behind Siyu at the airport curb. FOREGROUND, frame left edge, out of focus: the back of Siyu's head "
   "and shoulder (long brown hair, camel coat) and her raised right hand holding the black phone gimbal with the small ring light, pointed at Logan. "
   "MIDGROUND, centre-right, sharp, from the waist up: Logan standing on the pavement OUTSIDE the white robo-taxi (the taxi is parked behind him, its "
   "door closed), his body turned toward Siyu and the camera, pleading: eyebrows raised and worried, puppy-dog eyes behind his glasses, mouth CLOSED "
   "in a wobbly line. He holds a fan of paper banknotes UPSIDE DOWN in his right hand at chest height, his left hand open in a helpless gesture. "
   "Exactly two arms and two hands for Logan, five fingers each; only one hand of Siyu visible. " + NOTEXT, [SHEET_L2, G + 'siyu_air.png', G + 'taxi.png', AIR]),
 j('hug_siyu.png', STYLE + "\n" + LOGAN_TRAVEL + "\n" + SIYU + "\n"
   "Use the first attached image as the exact reference for Logan's face, glasses and corduroy jacket, the second for Siyu's face, long brown hair, "
   "camel coat, cream cardigan and her phone gimbal with ring light.\n" + AIRSET + "\n"
   "Image: a comedy medium two-shot (from the waist up) at the airport curb, the white robo-taxi softly blurred in the background. Logan, on the LEFT, "
   "seen in three-quarter view from behind his right shoulder, gives Siyu a huge happy bear hug: both his arms wrapped around her upper back, his "
   "eyes squeezed shut in bliss, a big grin, his chin over her left shoulder. Siyu, on the RIGHT, faces the camera, completely stiff as a board: "
   "her LEFT arm pinned straight down at her side inside the hug, her RIGHT arm raised straight up past Logan's shoulder holding the black phone gimbal "
   "with the small ring light, still filming. Her face is clearly visible over his shoulder: flat deadpan expression, half-lidded unimpressed eyes, "
   "mouth CLOSED. Count carefully: Logan has exactly two arms (both around her back, both hands visible on her back with five fingers); Siyu has "
   "exactly two arms (one down at her side, one raised with the gimbal); four arms in total, all attached to the right shoulders. " + NOTEXT,
   [SHEET_L2, G + 'siyu_air.png', AIR]),
]


# v3 (user review): backstory inserts between the farm gag and the title, + Logan's frozen "Ummm" face
DEVICE = ns['DEVICE']
B['v3'] = [
 j('apt_code.png', STYLE + "\n" + LOGAN + GLASSES + " Home outfit: a faded grey hoodie over a plain black t-shirt.\n"
   "Use the attached model sheet as the exact reference for Logan's face, blond hair and glasses.\n"
   "Setting: NIGHT inside a small, cosy, slightly messy American studio apartment in the Midwest: a cheap wooden desk against a window with "
   "blinds half open onto a dark small-town street with one orange streetlight and a water tower silhouette far away; a mini fridge, a pizza box, "
   "an energy-drink can, a corkboard with blank sticky notes, a worn couch behind. Lit mainly by cool blue monitor glow and a warm desk lamp.\n"
   "Image: a medium-wide shot from slightly behind and to the side of Logan (three-quarter rear view, his face in profile, focused, tired but "
   "determined), sitting at the desk typing on a keyboard in front of TWO monitors filled with abstract code-like coloured lines (no readable "
   "text). On the desk beside the keyboard stands " + DEVICE + " It projects, from its top lens, a tiny glowing GOLD wireframe hologram of a "
   "small cat (about the size of a real kitten, made of thin gold light lines), sitting and looking at Logan. Exactly two arms and two hands. " + NOTEXT,
   [SHEET_L2]),
 j('video_call.png', STYLE + "\n" + SIYU + "\n"
   "Use the attached image as the exact reference for Siyu's face, long chestnut-brown hair and outfit colours.\n"
   "Image: a straight-on close shot of an open laptop screen on a dark desk at night (the laptop's thin dark bezel visible around the frame "
   "edges, a small webcam dot at the top of the bezel, a sliver of keyboard at the very bottom). The screen fills most of the frame and shows a "
   "video call: Siyu, in a bright modern daytime apartment in a Chinese tech city (big window, glittering futuristic skyline behind her), in a cream "
   "knit cardigan over a white t-shirt, smiling a confident small smile and holding up with both hands, at chest height, a large BLANK plain white "
   "rectangular cardboard sign facing the camera (completely empty, nothing written on it, flat and front-facing, not tilted). Her two hands hold "
   "the sign's lower corners. A tiny inset video box in the screen's lower-right corner shows a blurry blond man in a dark room. No interface "
   "icons, no letters. " + NOTEXT, [G + 'siyu_air.png']),
 j('plane_pacific.png', STYLE + "\n"
   "Image: a sweeping cinematic wide shot of a white passenger airliner (generic, no airline livery, no logos, no letters) flying from left to "
   "right high over the vast Pacific Ocean at golden sunset, tiny in the frame on the left third, a long contrail behind it, towering glowing "
   "cumulus clouds, the sea far below shimmering orange and deep blue. Painterly anime sky. " + NOTEXT),
 j('plane_land.png', STYLE + "\n"
   "Image: a wide establishing shot at bright morning of a glittering futuristic Chinese coastal tech city called Xinhai: elegant curving "
   "white-and-glass skyscrapers, some with gentle pagoda-inspired tiered roofs, green sky gardens, a sweeping harbour with a modern bridge, small "
   "delivery drones in the air. In the foreground, the long runway of a gleaming futuristic airport with curved white roof ribs; a white generic "
   "passenger airliner (no livery, no logos, no letters) is just touching down on the runway, a puff of tyre smoke under its rear wheels. "
   "Cool-white, sky-blue and gold palette. No signs, no letters. " + NOTEXT),
]


EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line art, "
        "colours, lighting and skin tone. ")
MOUTH = {
 'lei_open': "he is speaking gruffly, mouth open in a firm medium 'ah' shape, lower teeth slightly visible, stern, no smile, same goatee",
 'biao_open': "he is trash-talking, mouth open in a cocky toothy 'ah' shape, teeth visible, corners still smirking",
 'lcage_open': "he is speaking nervously, mouth open in a small awkward 'eh' shape, corners in a forced smile, upper teeth slightly visible",
 'cash_open': "he is speaking proudly, mouth open in a wide confident grinning 'ah' shape, upper teeth visible",
 'ups_open': "he is pleading, mouth open in a worried 'ah' shape, upper teeth visible",
 'hug_open': "he is calling out happily, mouth open in a wide joyful 'ah' shape, upper teeth visible",
 'ring_open': "she is speaking flatly, mouth slightly open in a small neutral 'eh' shape, no smile",
 'air_open': "she is speaking brightly to her livestream, mouth open in a natural medium 'ah' shape, upper teeth slightly visible, smiling",
 'hugt_open': "she is speaking flatly and deadpan, mouth slightly open in a small neutral 'eh' shape, no smile",
 'plead_open': "he is pleading, mouth open in a worried 'ah' shape, upper teeth slightly visible, eyebrows unchanged",
 'hugs_open': "she is speaking flatly and deadpan, mouth slightly open in a small neutral 'eh' shape, no smile",
}
OTHER = {
 'lei_blink': "Change only the eyes: both eyes fully closed in a natural blink (closed eyelid lines), same heavy eyebrows, same skin.",
 'lcage_blink': "Change only the eyes: both eyes fully closed in a natural blink (curved closed eyelid lines), same worried eyebrows.",
 'ring_blink': "Change only the eyes: both eyes fully closed in a slow deadpan blink (flat closed eyelid lines with lashes), same eyebrows, same hair strands.",
 'air_blink': "Change only the eyes: both eyes fully closed in a natural blink (curved closed eyelid lines with lashes), same eyebrows, same hair strands.",
 'hero_blink': "Change only the eyes behind the glasses: both eyes fully closed in a natural blink (curved closed eyelid lines). Keep the glasses frames exactly the same.",
 'cow_turn': "Change only the cow's head: the cow has turned its head to look STRAIGHT AT THE VIEWER, face seen from the front, both eyes visible, a blank, deadpan, slightly judgemental stare, still chewing a little grass. Same black-and-white markings, same lighting, same size, natural cow anatomy.",
}
def patch_jobs(keys):
    out = []
    for k in keys:
        body = ("Change only the mouth: " + MOUTH[k] + ". Same head position, same size.") if k in MOUTH else OTHER[k]
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + body + " No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium' if k == 'cow_turn' else 'low',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['patches'] = patch_jobs([k for k in list(MOUTH) + list(OTHER) if k not in ('hugt_open', 'plead_open', 'hugs_open')])
B['patches3'] = patch_jobs(['plead_open', 'hugs_open'])
B['patches2'] = patch_jobs(['hugt_open'])

# v3 mouth fix: full-width symmetric openings (old ellipses were too narrow and left of centre)
FULL = "Change only the mouth: {expr}. The open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including the full lower-lip outline, sits well inside the editable area with clear skin below it; crisp clean line art at the same line weight as the face. Same head position, same size, same skin and line art."
MOUTH3 = {'lcage_open2': "he is speaking nervously, mouth open in an awkward medium 'eh' shape, corners in a forced smile, upper teeth visible", 'plead_open2': "he is pleading, mouth open in a worried medium 'ah' shape, upper teeth slightly visible", 'hug_open2': "he is calling out happily, mouth wide open in a joyful 'ah' shape, upper teeth visible", 'cash_open2': "he is speaking proudly and confidently, mouth open in a medium 'ah' shape with a confident grin, upper teeth visible"}
def mouth3_jobs():
    out = []
    for k, e in MOUTH3.items():
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + FULL.format(expr=e) + " No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['mouth3'] = mouth3_jobs()
open(P + 'umm_face.txt', 'w').write(STYLE + "\n" + EDIT + "Change only the facial expression to awkward, frozen, unsure embarrassment: eyebrows raised and tilted up in the middle, "
    "eyes wide and blank staring slightly to the side behind the same glasses, the SAME bright BLUE irises as the original, no tears on the cheeks, a small nervous sweat-free grimace with the mouth CLOSED and lips pressed into a "
    "small wobbly flat line (a pursed 'mmm'). Keep EXACTLY the same glasses: the same thin RECTANGULAR dark-grey frames with the same shape, size and position (do not make them round). Same face shape and jaw, same hair, same head position and size, same skin and line art. No text.")
B['umm'] = [{'out': G + 'crops/umm_face.png', 'prompt': '@' + P + 'umm_face.txt', 'size': '1024x1024', 'quality': 'low',
             'refs': [G + 'crops/umm_face_base.png'], 'mask': G + 'crops/umm_face_mask.png', 'fidelity': 'high'}]

B['r4m'] = [j for j in mouth3_jobs() if any(n in j['out'] for n in ('hug_open2', 'tired_open2', 'panic2_open'))]

B['r5'] = [j for j in mouth3_jobs() if 'cash_open2' in j['out']]

if __name__ == '__main__':
    b = sys.argv[1]
    json.dump(B[b], open(E + f'scene1/scripts/jobs_{b}.json', 'w'), indent=1, ensure_ascii=False)
    print(b, len(B[b]))

