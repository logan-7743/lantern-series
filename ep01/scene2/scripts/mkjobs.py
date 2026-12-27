# Scene 2 (ep01 beats 17-27: the noodle shop) key drawings + masked edits.  usage: mkjobs.py <batch>  -> jobs_<batch>.json
import sys, json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G0 = E + 'gen/'; G1 = E + 'scene1/gen/'; G = E + 'scene2/gen/'; P = E + 'scene2/prompts/'
ns = {}
exec(open(E + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, GLASSES, SIYU, DEVICE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GLASSES', 'SIYU', 'DEVICE'))
LOGAN_T = LOGAN + GLASSES + (" Outfit: tan-brown corduroy trucker jacket with a cream sherpa-fleece collar, worn open over a plain black crew-neck t-shirt, "
                             "blue jeans, white sneakers.")
SHEET_L2 = G0 + 'sheet_logan2.png'; L_FACE = G1 + 'logan_cash.png'; S_AIR = G0 + 'key_airport.png'; S_RING = G1 + 'siyu_ring.png'
PROP = G0 + 'prop_lantern.png'
OWNER = ("Character \"the noodle-shop owner\": a fictional Chinese man about 50, big and broad with a round belly and thick strong forearms, a round "
         "friendly face with ruddy cheeks, a thick black moustache, a short black buzz cut going grey at the temples, small bright eyes and bushy "
         "eyebrows. Outfit: a faded white sleeveless undershirt under a dark-navy canvas work apron, a white towel draped around his neck, sleeves "
         "nowhere (bare arms), black cloth shoes. Hearty, loud, warm.")
NIGHT = ("Setting: NIGHT on a sidewalk in a gleaming high-tech Chinese city. A tiny family noodle shop with an open front, a warm yellow-lit "
         "kitchen counter and a big steaming soup pot, a glowing red shop sign board that is completely blank (no characters), red paper lanterns. "
         "Out front on the pavement: small folding tables with blue plastic stools. Behind and above: enormous glass skyscrapers with cool blue and "
         "magenta neon light strips (no lettering), a parked e-scooter. Warm tungsten light from the shop against cool neon night.")
SETREF = "Match the attached night street key frame's set, palette and lighting exactly."
TABLE = ("The table: a small square folding table with a scuffed light-wood top. On it, each sitting flat with a contact shadow: two big white "
         "ceramic bowls of beef noodle soup (wide noodles, sliced beef, green scallions, a slick of red chili oil), each with a pair of wooden "
         "chopsticks resting across the rim, a small steel tin of paper napkins, and a little glass jar of red chili oil.")
LREF = "Use the attached model sheet for Logan (glasses and corduroy-jacket views) and the attached close-up for his anime face; same character."
SREF = "Use the attached airport images as the exact reference for Siyu's face, hair and camel coat (same character)."
GROUND = ("Everything is grounded: stool legs on the pavement, bowls flat on the table, hands wrapping what they hold, nothing floating. "
          "Correct anatomy, five fingers on every hand.")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high', mask=None):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    if mask: d['mask'] = mask
    return d
W = G + 'n_wide.png'; OW = G + 'n_owner.png'
B = {}
B['a'] = [
 j('n_wide.png', STYLE + "\n" + LOGAN_T + "\n" + SIYU + "\n" + NIGHT + "\n" + LREF.split(' and the attached close-up')[0] + " The second attached image is Siyu (same character, same camel coat).\n"
   "Image: a WIDE establishing shot of the noodle shop at night from across the sidewalk, slightly elevated. In the foreground-centre one folding "
   "table: Logan sits slumped on a tiny blue plastic stool that is far too small for him, knees up high near his chest, shoulders sagging, eyes "
   "half shut with jet lag, both forearms resting on the table edge. Across the table sits Siyu on another stool, upright and composed, with a "
   "small smartphone standing on a mini tripod on the table pointed at Logan. Two steaming bowls sit flat on the table between them. Steam rises "
   "from the shop's big pot. The figures are medium-small in frame; the city towers and neon fill the top half. " + GROUND + " " + NOTEXT,
   [SHEET_L2, S_AIR], fid='low'),
 j('n_robot.png', STYLE + "\n" + NIGHT + "\n"
   "Image: a low-angle medium shot at the kerb of the night sidewalk: a small cute six-wheeled white sidewalk delivery robot (a rounded box on "
   "six little black wheels, a short antenna, a lid on top) stands on the pavement near the kerb, all six wheels on the ground with a contact "
   "shadow. On its front is a single round camera lens eye inside a dark visor, the lens dark and switched off. It is turned three-quarters "
   "toward camera-right, as if looking at something. Behind it, blurred: the warm noodle-shop front with folding tables and the neon towers. "
   "Slightly ominous framing. " + NOTEXT),
]
B['b'] = [
 j('n_owner.png', STYLE + "\n" + OWNER + "\n" + NIGHT + "\n" + SETREF + "\n" + TABLE + "\n"
   "Image: a medium shot at the folding table outside the shop: the owner leans over the table and sets down two big steaming bowls of beef "
   "noodles, one in each hand, his fingers and thumbs gripping the bowl rims, the bowls just touching down flat on the table. He grins with a "
   "big hearty closed-mouth smile, eyebrows up. Steam curls up. The shop's warm counter behind him. " + GROUND + " " + NOTEXT, [W]),
 j('n_siyu.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up of Siyu sitting at the folding table at night (camera across the table from her), chest up, warm shop light on "
   "one side of her face and cool neon rim light on the other. On the table in front of her, a small smartphone stands on a mini tripod, its back "
   "to us. She leans toward it a little, speaking brightly to her livestream audience with a sly smile, mouth closed, eyes bright. Her hands rest "
   "flat on the table either side of the tripod. A steaming bowl at the frame edge. " + GROUND + " " + NOTEXT, [W, S_AIR, S_RING]),
 j('n_siyu2.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up of Siyu at the folding table at night, chest up, flat unimpressed DEADPAN face, eyelids half lowered, mouth closed. "
   "In her right hand, held upright at shoulder height like a confiscated item, a pair of wooden chopsticks she has just taken away (her fingers "
   "wrap them, thumb in front). Her left forearm rests on the table. Warm shop light and cool neon rim light. " + GROUND + " " + NOTEXT, [W, S_AIR, S_RING]),
 j('n_tired.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n" + TABLE + "\n"
   "Image: a medium shot of Logan sitting at the folding table on a tiny blue plastic stool far too small for him, knees poking up above the "
   "table edge. He is utterly exhausted by jet lag: shoulders slumped, head drooping forward, eyes half shut behind his glasses, mouth closed in "
   "a weak tired smile. His right hand is raised weakly at shoulder height in a feeble little wave toward the camera (palm open, five fingers), "
   "his left forearm on the table. A steaming bowl of beef noodles sits flat in front of him with chopsticks across the rim. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, W]),
 j('n_sink.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a close-up from the side-front: Logan's head has sunk low over the steaming bowl of beef noodles on the folding table, his chin only a "
   "hand's width above the soup, eyes nearly closed, falling asleep. Thick white steam curls up around his face and over his glasses. His forearms "
   "rest on the table either side of the bowl. The bowl sits flat with chopsticks across it. Warm light from below. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, W]),
 j('n_nerd.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up (chest up) of Logan at the night table, suddenly WIDE AWAKE and nerding out with total enthusiasm: eyes bright and "
   "sparkling behind his glasses, eyebrows high, an excited closed-mouth grin, leaning forward. His right hand is raised beside his face holding a "
   "pair of wooden chopsticks together correctly between thumb and fingers, pointing them up and forward like a laser pointer. Neon and warm light. "
   + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, W]),
 j('n_device.png', STYLE + "\nProp: " + DEVICE + "\nUse the attached product image as the exact design reference for the device.\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a close-up on the folding table top at night. The palm-sized Lantern device stands upright on the light-wood table, sitting flat with a "
   "contact shadow, its ribbed sides glowing warm gold. A braided black USB-C cable runs from the back of its base across the table to a "
   "smartphone lying flat on the table, plugged into the phone's charging port; the phone screen is dark. Logan's left hand (corduroy cuff) rests "
   "on the table beside the phone, fingers relaxed. A steaming noodle bowl is soft in the background. The top lens of the device glows; the space "
   "above it is clear dark night air (for a hologram to be added later). " + GROUND + " " + NOTEXT, [PROP, W]),
 j('n_phone.png', STYLE + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a top-down close-up of the light-wood folding table at night: a woman's hand (camel coat sleeve, cream knit cuff) rests on a smartphone "
   "lying flat on the table, her fingertips on its lower edge, as if sliding it across. The phone screen is turned on but completely BLANK and "
   "plain dark grey (nothing on it). Beside it, the rim of a noodle bowl and a crumpled paper napkin. " + GROUND + " " + NOTEXT, [W]),
 j('n_napkin.png', STYLE + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a top-down close-up of the light-wood folding table: a plain white paper napkin lies flat and unfolded in the centre, completely clean "
   "and empty, ready to be drawn on. At the top edge, the rim of a noodle bowl with a slick of red chili oil, and a small glass jar of chili oil. "
   "Warm light. " + NOTEXT, [W]),
 j('n_faceplant.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a comedic medium close-up: Logan has fallen asleep FACE-DOWN in his bowl of beef noodles on the folding table: the front of his face "
   "rests gently in the noodles, a few noodles draped over his glasses, which sit askew. His arms hang limp at his sides of the table. Steam rises. "
   "The bowl sits flat on the table. Peaceful, ridiculous. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, W]),
 j('n_asleep.png', STYLE + "\n" + LOGAN_T + "\n" + SIYU + "\n" + LREF.split(' and the attached close-up')[0] + " " + SREF.replace('images', 'image') + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a WIDE shot of the folding table at night: Logan is fast asleep with his cheek flat on the table top, glasses askew, mouth open, arms "
   "dangling, still perched on the tiny stool. Across the table, Siyu calmly keeps filming him with her phone held up in her right hand; with her "
   "left hand she has pulled his noodle bowl over to her side of the table (her fingers on its rim, bowl flat on the table). Shop and neon towers "
   "behind. " + GROUND + " " + NOTEXT, [SHEET_L2, S_AIR, W], fid='low'),
]
B['c'] = [
 j('n_pull.png', STYLE + "\n" + OWNER + "\nUse the attached image as the exact reference for the owner (same man, same outfit).\n" + NIGHT + "\n"
   "Image: a medium shot of the owner behind his open-front kitchen counter, hand-pulling noodles: he holds a long rope of white dough stretched "
   "between his two hands at chest height, hands about shoulder-width apart, gripping each end with his fingers wrapped around the dough. He has "
   "frozen mid-pull, eyes wide, staring in surprise at something in front of him (toward camera-left), mouth closed. Steam from the big pot beside "
   "him. Warm kitchen light, neon night beyond. " + GROUND + " " + NOTEXT, [OW, W]),
 j('n_panic.png', STYLE + "\n" + OWNER + "\nUse the attached image as the exact reference for the owner (same man, same outfit).\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up of the owner beside the folding table, in a total panic: eyes bulging, eyebrows shot up, sweat drops, mouth closed "
   "tight in alarm, holding a smartphone up to his ear with his right hand (fingers wrapped around it), his left hand raised open in alarm. "
   + GROUND + " " + NOTEXT, [OW, W]),
 j('n_egg.png', STYLE + "\n" + NIGHT + "\n" + SETREF + "\nThe second attached image shows the owner's bare forearm and white towel for reference.\n"
   "Image: a close-up of the folding table top: a big bare male forearm and hand (the owner's) sets a small white saucer down flat on the table "
   "next to a bowl of beef noodles; on the saucer sits one glossy brown marinated tea egg cut in half, showing the yolk. His fingers hold the "
   "saucer edge from below with the thumb on top. Warm light, steam. " + GROUND + " " + NOTEXT, [W, OW]),
]

B['d'] = [
 j('n_fork.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up (chest up) of Logan at the night table, tired and awkward, turned slightly toward the shop counter, asking for something "
   "sheepishly: eyebrows raised hopefully, a sheepish closed-mouth smile. His right hand is raised beside his face in a loose fist, as if gripping an "
   "invisible fork, held mid-air in a little stabbing motion (the hand is empty, there is no utensil). His left forearm rests on the table edge. "
   + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, W]),
 j('n_offend.png', STYLE + "\n" + OWNER + "\nUse the attached image as the exact reference for the owner (same man, same outfit).\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium shot of the owner standing beside the folding table, deeply OFFENDED: arms crossed firmly over his apron (each hand tucked "
   "under the opposite upper arm), chin raised, eyebrows lowered in an indignant scowl, mouth closed in a frown under his moustache. Behind him at "
   "another table, a small background customer (an ordinary middle-aged man in a grey jacket) slurps noodles from a bowl lifted to his mouth. "
   + GROUND + " " + NOTEXT, [OW, W]),
 j('n_fist.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a comedic medium close-up of Logan struggling to eat noodles: he holds a pair of wooden chopsticks clumsily in his right FIST (all four "
   "fingers wrapped around both chopsticks together, thumb over them, like gripping a dagger), the chopstick tips dipped into the bowl of beef "
   "noodles on the table in front of him, a few noodles draped over the tips sliding back into the bowl. He stares down at it with intense, "
   "frustrated concentration, tongue slightly out at the corner of his mouth, glasses on. The bowl sits flat on the table. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, W]),
 j('n_scissor.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a comedic close-up of Logan's face and right hand: he holds two wooden chopsticks crossed in an X like scissors between his fingers, "
   "lifting them just above the bowl; a single long noodle hangs from the crossed tips, swinging, about to slip off. He squints at it through his "
   "glasses with grim determination, mouth closed tight. The bowl's rim is at the bottom of frame, flat on the table. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, W]),
 j('n_spoon.png', STYLE + "\n" + NIGHT + "\n" + SETREF + "\nThe second attached image shows the owner's bare forearm for reference.\n"
   "Image: a close-up of the folding table top: a bowl of beef noodles sits flat on the table; a big bare male hand (the owner's) holds a white "
   "Chinese ceramic soup spoon by its handle between thumb and fingers just above the bowl, about to drop it in. Steam rises. " + GROUND + " " + NOTEXT,
   [W, OW]),
]

EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line art, "
        "colours, lighting and skin tone. ")
MOUTH = {
 'owner_open': "he is shouting cheerfully, mouth open wide in a hearty 'ah' shape under the same thick moustache, upper teeth visible, cheeks still smiling",
 'siyu_open': "she is talking brightly, mouth open in a small friendly 'ah' shape, upper teeth slightly visible, corners smiling",
 'siyu2_open': "she is speaking flatly, mouth open in a small neutral 'eh' shape, no smile, deadpan",
 'nerd_open': "he is talking excitedly, mouth open in an eager toothy 'ah' shape, upper teeth visible, corners grinning",
 'tired_open': "he is mumbling weakly, mouth slightly open in a small tired 'oh' shape, slack, no teeth",
 'pull_open': "he is asking in surprise, mouth open in a round 'oh' shape under the same thick moustache, lower teeth faintly visible",
 'fork_open': "he is asking sheepishly, mouth open in a small awkward 'eh' shape, corners in a sheepish smile, upper teeth slightly visible",
 'offend_open': "he is barking indignantly, mouth open in a wide scowling 'ah' shape under the same thick moustache, teeth visible, no smile",
 'wipe_open': "he is protesting sheepishly, mouth open in a small flustered 'ah' shape, upper teeth slightly visible",
 'panic_open': "he is yelling in panic, mouth open wide in a frantic 'ah' shape under the same thick moustache, teeth visible",
}
OTHER = {
 'siyu_blink': "Change only the eyes: both eyes fully closed in a natural blink (soft curved closed eyelid lines with lashes), same eyebrows, same hair strands.",
 'nerd_empty': ("Remove the chopsticks completely: the same raised right hand is now EMPTY, frozen mid-gesture with the thumb and fingers loosely curled "
                "around nothing (an empty grip, five fingers), and the background behind where the chopsticks were is filled in seamlessly (lanterns, "
                "steam, kitchen). No chopsticks anywhere."),
}
def patch_jobs(keys):
    out = []
    for k in keys:
        body = ("Change only the mouth: " + MOUTH[k] + ". Same head position, same size.") if k in MOUTH else OTHER[k]
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + body + " No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium' if k == 'nerd_empty' else 'low',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['patches'] = patch_jobs(list(MOUTH) + list(OTHER))
B['patches2'] = patch_jobs(['fork_open', 'offend_open'])

FIXP = {
 'tired_wave': "Change only the raised waving hand: the same open right hand (palm toward camera, five fingers, same size) mid-wave, now tilted about 25 degrees to the LEFT at the wrist (fingertips leaning toward frame-left). The background behind the hand is filled in seamlessly (kitchen, lanterns). Same sleeve, same lighting.",
 'fork_stab': "Change only the raised right fist: it is now lower and pushed slightly forward toward the camera, mid-stab, the same empty loose fist (no utensil), thumb over the curled fingers, wrist bent downward, as if stabbing an invisible fork into food. The jacket and background where the fist used to be are filled in seamlessly.",
 'nerd_wave': "Change only the raised right hand and the chopsticks: the same hand holding the same pair of wooden chopsticks together, but now tilted the other way, pointing up and to the RIGHT at about 45 degrees (tips toward frame-right) like an excited laser pointer mid-gesture. Both chopsticks are complete and fully inside the hand's grip. The background where the chopsticks used to be (lanterns, steam, kitchen) is filled in seamlessly. No extra chopsticks.",
 'spoon_in': "Change only the hand and the spoon: the same big bare hand, same position and size, now OPEN with the fingers spread slightly, having just let go; the white ceramic soup spoon has dropped into the noodle bowl below and rests in the broth with its handle leaning on the rim, a few small splash droplets. Same arm, same background.",
 'egg_clean': "Remove the man's arm, hand and the small saucer with the egg completely. Fill the area seamlessly: the dark shop background and the wooden table top with its grain and reflections continue naturally. Nothing else changes; the noodle bowl, napkin tin and jar stay exactly as they are.",
 'sink_flick': "Add a young woman's slender right hand and forearm reaching in from the RIGHT edge of the frame (camel-colour wool coat sleeve with a cream knit cuff, the arm continuing off the right edge), flicking the sleepy man's forehead with her middle finger snapping off her thumb, a tiny impact at his forehead. Five fingers, correct anatomy. The rest of the night background stays.",
 'scis_nn': "Remove the single long hanging noodle completely: the chopstick tips are empty. Fill in what is behind it seamlessly: his nose and chin, his black t-shirt, the sherpa collar and the bowl rim, matching the existing line art and shading. No noodle anywhere.",
}
def fix_jobs(keys):
    out = []
    for k in keys:
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + FIXP[k] + " No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['fix2'] = fix_jobs(['spoon_in']) + patch_jobs(['wipe_open'])
B['fix'] = fix_jobs(list(FIXP)) + [
 j('n_wipe.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up (chest up) of Logan at the night table, just jolted awake and flustered: he has taken his glasses off and holds "
   "them in both hands in front of his chest, rubbing the fogged-up lenses on the hem of his black t-shirt (the lenses are misty white with "
   "steam). Without glasses his eyes are squinting and blinking, eyebrows raised, mouth closed in an awkward embarrassed line. Steam rises "
   "from the bowl at the bottom of frame. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, W]),
]

# v2 continuity: the chopstick pluck shown on screen (insert of both hands) instead of chopsticks vanishing
B['pluck'] = [
 j('n_pluck.png', STYLE + "\n" + NIGHT + "\n"
   "Use the first attached image for Logan's hand, his tan-brown corduroy jacket cuff and the plain wooden chopsticks; the second for Siyu's camel coat "
   "sleeve with the cream knit sweater cuff.\n"
   "Image: a tight close-up INSERT at the noodle shop at night, warm lantern light, soft neon bokeh behind. From the LEFT edge: Logan's right hand "
   "(tan-brown corduroy jacket cuff) raised at shoulder height, fingers still curled in a loose chopstick grip, the pair of plain wooden chopsticks "
   "slipping out between his fingers. From the RIGHT edge: Siyu's slender hand (camel coat sleeve, cream knit sweater cuff) pinching both "
   "chopsticks firmly between her thumb and index finger near their middle and pulling them away to the right, a quick decisive pluck. "
   "Exactly two hands in frame: one male hand from the left, one female hand from the right, five fingers each, both attached to their sleeves. "
   "The two chopsticks are solid opaque wood, parallel, the same pair, held by both hands at once. No faces. " + NOTEXT,
   [G + 'n_nerd.png', G + 'n_siyu2.png']),
]

# v3 mouth fix: full-width symmetric openings (old ellipses were too narrow and left of centre)

# v3 (user review): the table is EMPTY when we open (owner then brings the bowls); owner holds the phone OUT (not at his ear) for 26a
B['v3'] = [
 j('n_wide_empty.png', STYLE + "\n" + EDIT + "In the masked area, the two noodle bowls and their steam are removed: show only the bare, empty dark wooden "
   "folding-table top continuing naturally (same wood grain, same glossy reflections of the warm lights), and the dark night background behind it "
   "continuing naturally above the table. Nothing on the table in that area. Keep Logan's sleeve and the phone tripod exactly as they are. " + NOTEXT,
   [W], mask=G + 'crops/wide_empty_mask.png'),
 j('n_panic2.png', STYLE + "\n" + OWNER + "\nUse the first attached image as the exact reference for the shot: same owner, same outfit, same table "
   "with the same two bowls, same background, same framing and camera angle; the second attached image is the same owner for reference.\n" + NIGHT + "\n"
   "Image: the same medium close-up of the owner beside the folding table, in a total panic: eyes bulging, eyebrows shot up, sweat drops, mouth "
   "closed tight in alarm. He holds his smartphone OUT IN FRONT OF HIM with his right hand at chest height, arm bent, the phone's screen facing "
   "him (we see the back of the phone), his right thumb hovering over the screen as if about to dial; he is staring at the phone, NOT holding it "
   "to his ear. His left hand is raised open beside his head in alarm, palm out. Exactly two arms and two hands, five fingers each. "
   + GROUND + " " + NOTEXT, [G + 'n_panic.png', OW]),
]
FULL = "Change only the mouth: {expr}. The open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including the full lower-lip outline, sits well inside the editable area with clear skin below it; crisp clean line art at the same line weight as the face. Same head position, same size, same skin and line art."
MOUTH3 = {'tired_open2': "he is speaking sleepily, mouth open in a tired medium 'ah' shape", 'fork_open2': "he is speaking with an embarrassed smile, mouth open in a medium 'ah' shape, upper teeth visible", 'nerd_open2': "he is speaking excitedly, mouth open in a wide confident grinning 'ah' shape, upper teeth visible", 'wipe_open2': "he is speaking, flustered, mouth open in a medium 'ah' shape, upper teeth slightly visible"}
def mouth3_jobs():
    out = []
    for k, e in MOUTH3.items():
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + FULL.format(expr=e) + " No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['mouth3'] = mouth3_jobs()
MOUTH3['panic2_open'] = "he is yelling in panic, mouth open wide in a frantic 'ah' shape under the same thick moustache, teeth visible"
B['panic2m'] = [j for j in mouth3_jobs() if 'panic2_open' in j['out']]

# ---------------- round 4: set up the jet lag (16x-16z), sleepy thank-you, face-down poke, tired eyes everywhere
BAGS = "visible tired under-eye bags (two small soft curved grey-purple shadow lines under each eye)"
SUIT = "a small dark-grey hard-shell carry-on suitcase on wheels with its telescopic handle pulled up"
WE = G + 'n_wide_empty.png'
EMPTYT = "The folding table in front of him is completely EMPTY (no bowls, no food yet), just the scuffed light-wood top."
B['r4'] = [
 j('n_yawn.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium shot of Logan arriving at the noodle shop's little folding table, lowering himself onto a tiny blue plastic stool that is far "
   "too small for him. His right hand still holds the handle of " + SUIT + " standing beside him on the pavement. His left fist is raised beside "
   "his head in a HUGE jaw-cracking yawn: mouth stretched wide open, eyes squeezed shut behind his glasses with tiny tears at the corners, "
   + BAGS + ". " + EMPTYT + " " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, WE]),
 j('n_jet.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n"
   "Image: a medium close-up (chest up) of Logan sitting slumped at the folding table on a tiny blue plastic stool, both forearms resting on "
   "the table, shoulders sagging, head slightly lowered toward the camera. He is wrecked by jet lag: eyelids very HEAVY, only about half open, "
   "a dazed far-away look behind his glasses, " + BAGS + ", messy hair, mouth CLOSED in a flat tired line. The top of " + SUIT + " is visible "
   "beside him. " + EMPTYT + " " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, WE]),
 j('n_thank.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + NIGHT + "\n" + SETREF + "\n" + TABLE + "\n"
   "Image: a medium shot of Logan at the folding table, a steaming bowl of beef noodles flat in front of him. In his right hand he loosely holds "
   "a white ceramic Chinese soup spoon upright at chest height (fingers wrapped around its short handle), like a precious gift. He is barely "
   "awake: eyelids drooping, only a third open, head tilted in a slow sleepy nod, " + BAGS + ", mouth CLOSED in a soft slack line (NOT smiling). "
   "Exactly two arms and two hands, five fingers each. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, W]),
 j('n_pokeplant.png', STYLE + "\n" + LOGAN_T + "\nUse the first attached image as the exact reference for the shot: the same composition, same Logan "
   "face-down in the same bowl of noodles on the same table, same background and lighting. The second attached image shows Siyu's camel coat and "
   "cream cardigan cuff for reference.\n" + NIGHT + "\n"
   "Image: the same comedic medium close-up: Logan asleep FACE-DOWN in his bowl of beef noodles, glasses askew, arms limp. NEW: from the right "
   "edge of the frame, Siyu's slim arm reaches in (camel coat sleeve with the cream knit cardigan cuff showing) and her index finger pokes the "
   "top of his blond head firmly; her other fingers are curled. Only her forearm and hand are visible. Exactly one hand of Siyu, five fingers. "
   + GROUND + " " + NOTEXT, [G + 'n_faceplant.png', G + 'n_siyu2.png']),
]
EYES = {'tired_eyes': "eyelids heavy and drooping, about 60% open, sleepy", 'fork_eyes': "eyelids heavy, about 55% open, sleepy and sheepish",
        'fist_eyes': "eyelids half closed, about 45% open, groggy", 'nerd_eyes': "eyes stay open and bright exactly as they are (he is wired awake)",
        'wipe_eyes': "keep the same eye expression (one eye squeezed shut, the other open)"}
def eye_jobs():
    out = []
    for k, e in EYES.items():
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + "Change only the eye area: " + e + "; add " + BAGS + ". Keep EXACTLY the same glasses: "
             "the same thin RECTANGULAR dark-grey frames with the same shape, size and position (do not make them round). Same blue irises, same "
             "eyebrows, same hair, same skin tone, same head position and size; crisp clean line art at the same line weight. No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['r4eyes'] = eye_jobs()

MOUTH3['jet_open2'] = "he is speaking wearily, mouth open in a tired medium 'ah' shape"
MOUTH3['thank_open2'] = "he is mumbling sleepily, mouth open in a small slack 'oh' shape"
B['r4m2'] = [dict(jj, quality='low') for jj in mouth3_jobs() if any(n in jj['out'] for n in ('jet_open2', 'thank_open2'))]
EYES2 = {'wipe_eyes': "keep the same eye expression (one eye squeezed shut, the other open). He is NOT wearing glasses: his glasses are off his face (he is wiping them), so draw NO glasses, no frames, on his face",
         'tired_bagL_eyes': None, 'tired_bagR_eyes': None}
def eye2_jobs():
    out = []
    for k, e in EYES2.items():
        if e: txt = STYLE + "\n" + EDIT + "Change only the eye area: " + e + "; add " + BAGS + ". Same blue irises, same eyebrows, same skin tone; crisp clean line art. No text."
        else: txt = STYLE + "\n" + EDIT + "In the masked area only, add a soft tired under-eye bag: a faint curved grey-purple shadow with one thin soft line, under the eye. Do not change the eye, the eyelid or the glasses frame. No text."
        open(P + k + '.txt', 'w').write(txt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': 'medium' if e else 'low',
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['r4b'] = eye2_jobs() + [dict(jj, quality='low') for jj in mouth3_jobs() if 'tired_open2' in jj['out']]
EYES2 = {'nerd_bagL_eyes': None, 'nerd_bagR_eyes': None}
B['r4c'] = eye2_jobs()
B['r4m'] = [j for j in mouth3_jobs() if any(n in j['out'] for n in ('hug_open2', 'tired_open2', 'panic2_open'))]

if __name__ == '__main__':
    b = sys.argv[1]
    json.dump(B[b], open(E + f'scene2/scripts/jobs_{b}.json', 'w'), indent=1, ensure_ascii=False)
    print(b, len(B[b]))
