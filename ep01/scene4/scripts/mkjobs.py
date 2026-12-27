# Scene 4 (ep01 beats 48-58c: "prove it in the cage") key drawings + mouth / eye patches.  usage: mkjobs.py <batch> -> jobs_<batch>.json
# Rules (qc-lessons.md): every gesture is a freshly drawn key of its own shot (no pose-B edits of hands/arms); two-person keys spell out every arm;
# the glasses handoff is its own close-up insert; patches are face-only (mouth / eyes / brow) at low quality.
import sys, json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G0 = E + 'gen/'; G1 = E + 'scene1/gen/'; G3 = E + 'scene3/gen/'; G = E + 'scene4/gen/'; P = E + 'scene4/prompts/'
ns = {}
exec(open(E + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, GLASSES, SIYU, LEI, BIAO = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GLASSES', 'SIYU', 'LEI', 'BIAO'))
BIAO = BIAO.replace("'head of security' for a tech company", "the star pupil of Boss Lei's MMA gym")
LOGAN_T = LOGAN + GLASSES + (" Outfit: tan-brown corduroy trucker jacket with a cream sherpa-fleece collar, worn open over a plain black crew-neck t-shirt, "
                             "blue jeans, white sneakers.")
LOGAN_CAGE = LOGAN + (" Fight-day outfit: a fitted short-sleeve black rash guard with thin gold trim on the shoulders (no text, no logos), navy-blue MMA "
                      "fight shorts, barefoot.")
SHEET_L2 = G0 + 'sheet_logan2.png'; L_FACE = G1 + 'logan_cash.png'; S_AIR = G0 + 'key_airport.png'; S_RING = G1 + 'siyu_ring.png'
S_LEI = G0 + 'sheet_lei.png'; S_BIAO = G0 + 'sheet_biao.png'; PITCH = G0 + 'key_pitch2.png'; LA = G3 + 'lei_a.png'; LST = G3 + 'lei_stare.png'
CAGEW = G1 + 'cage_wide.png'; LCAGE = G1 + 'logan_cage.png'; BCAGE = G1 + 'biao_cage.png'; SST = G3 + 'siyu_steps.png'; LTH = G3 + 'logan_thumbs.png'
HQ = ("Setting: the Iron Fist Fitness headquarters conference room, half sleek executive office and half MMA gym: a long polished dark-wood conference "
      "table with black leather chairs, floor-to-ceiling windows onto a glittering city at dusk, warm recessed spotlights, black heavy punching bags "
      "hanging on chains, lit wall shelves displaying generic gold championship belts (plain ornate plates, no lettering), potted plants. Moody warm "
      "amber light against cool blue city light.")
SETREF = "Match the attached Iron Fist office key frame's set, palette and lighting (same room, same character design)."
LREF = "Use the attached model sheet for Logan and the attached close-up for his anime face; same character, on-model."
SREF = "Use the attached images as the exact reference for Siyu's face, hair and camel coat (same character)."
CAGESET = ("Setting: INDOORS in the evening inside the Iron Fist MMA gym: an octagonal MMA cage with black chain-link fence and black padded posts, a clean "
           "grey canvas mat, the gym around it dim with warm lights far behind, hanging heavy bags and championship belts on a dark wall. A hard white "
           "spotlight from above. Match the attached cage key frame's set design, colour and lighting exactly.")
GROUND = ("Everything is grounded: feet on the floor, things flat on surfaces, hands wrapping what they hold, nothing floating. Correct anatomy, five "
          "fingers on every hand, two arms per person.")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high', mask=None):
    open(P + out.replace('.png', '.txt').split('/')[-1], 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt').split('/')[-1], 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    if mask: d['mask'] = mask
    return d
B = {}
# ---------------------------------------------------------------- the meeting room (48-51, 53)
B['a'] = [
 j('lei_up.png', STYLE + "\n" + LEI + "\nUse the attached images as the exact reference for Boss Lei, his white hand wraps, the teacup and the room.\n" + HQ + "\n"
   "Image: a medium shot of Boss Lei who has just SPRUNG UP onto his feet behind the head of the conference table, his black leather chair pushed back "
   "behind him. He leans forward over the table with both wrapped hands planted flat on the tabletop (five fingers each, spread), shoulders hunched "
   "forward, thrilled: eyes wide and shining, eyebrows up, a huge delighted grin with the mouth CLOSED. The small white teacup on its saucer sits flat "
   "on the table near his right hand. Exactly two arms. " + GROUND + " " + NOTEXT, [LA, S_LEI]),
 j('lei_circle.png', STYLE + "\n" + LEI + "\n" + LOGAN_T + "\n" + LREF + " Use the attached sheet for Boss Lei.\n" + HQ + "\n"
   "Image: a two-person medium shot (from the hips up) in the conference room. LOGAN stands at the centre-left of the frame facing the camera, stiff "
   "and awkward, in his glasses and tan corduroy jacket over a black t-shirt, BOTH of his arms hanging straight down at his sides, a nervous polite "
   "closed-mouth smile. BOSS LEI stands just behind Logan's left shoulder at frame right, bent forward and leaning in very close, sceptically "
   "inspecting Logan's glasses from a few centimetres away, one eyebrow raised, mouth closed; Lei's BOTH hands are clasped together behind his own "
   "back. Arms: Logan exactly two arms, both down at his sides; Boss Lei exactly two arms, both behind his back; four arms in total, each attached to "
   "the right shoulder. Lei is a head taller and much broader. " + GROUND + " " + NOTEXT, [SHEET_L2, S_LEI, L_FACE]),
 j('coaches_laugh.png', STYLE + "\n" + HQ + "\n" + SETREF + "\n"
   "Characters: two minor background characters, Boss Lei's MMA coaches (generic, clearly NOT any main character): COACH ONE is a lean older Chinese "
   "man about 55 with a short grey buzz cut and a grey zip hoodie; COACH TWO is a stocky Chinese man about 35 with a thick black beard and a plain "
   "black t-shirt (no text) stretched over big arms.\n"
   "Image: a medium shot of the two coaches leaning side by side against the frame of the open glass door of the conference room, BOTH with their "
   "arms folded across their chests, BURSTING OUT LAUGHING: heads tipped back, eyes squeezed shut, mouths wide open, shoulders shaking. Each man "
   "exactly two arms, folded. " + GROUND + " " + NOTEXT, [PITCH]),
 j('coaches_stare.png', STYLE + "\nUse the attached image as the exact reference for the two coaches (same faces, same clothes) and the room.\n" + HQ + "\n"
   "Image: a closer medium close-up (chest up) of the same two coaches in the conference-room doorway, now STUNNED: their jaws have dropped wide "
   "open, eyes bulging, eyebrows shot up, totally silent. Their arms have dropped and hang at their sides below the frame. Classic anime shocked "
   "faces. " + GROUND + " " + NOTEXT, [G + 'coaches_laugh.png']),
 j('logan_calm.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium close-up (chest up) of Logan standing in the conference room, three-quarters toward frame right, and for the first time completely "
   "CALM and in his element: relaxed shoulders, steady focused eyes behind his glasses looking off frame right, the faintest knowing smile, mouth "
   "closed. His arms are relaxed and below the frame. Warm amber light, the dusk city behind him slightly out of focus. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, PITCH]),
 j('lei_fold.png', STYLE + "\n" + LEI + "\nUse the attached images as the exact reference for Boss Lei and the room.\n" + HQ + "\n"
   "Image: a medium close-up (from the waist up) of Boss Lei STANDING in the conference room, three-quarters toward frame left, arms folded across "
   "his chest (wrapped hands tucked against his arms), chin up, sizing someone up with a hard, unimpressed, faintly amused look, mouth closed. "
   "Exactly two arms. " + GROUND + " " + NOTEXT, [LA, S_LEI]),
 j('lei_point.png', STYLE + "\n" + LEI + "\n" + BIAO + "\nUse the attached sheets for Boss Lei and A Biao and the attached office frame for the room.\n" + HQ + "\n"
   "Image: an over-the-shoulder shot from just behind Boss Lei's right shoulder: we see the back of his bald head, his broad back in the black track "
   "jacket and his right arm extended forward, POINTING with his right index finger (other fingers curled) straight through the floor-to-ceiling "
   "glass wall of the conference room. Beyond the glass, one floor down, a big bright MMA gym: an octagon cage with black chain-link fence in the "
   "middle, black heavy bags hanging on chains around it. Near the cage, A Biao (shirtless, spiky black hair with red tips, black-and-red shorts, "
   "black shin guards, black MMA gloves) is punching a heavy bag, small in the frame, full figure, feet on the mats. Lei's left arm hangs at his side. "
   "Exactly two arms for Lei. " + GROUND + " " + NOTEXT, [S_LEI, S_BIAO, PITCH]),
 j('biao_stare.png', STYLE + "\n" + BIAO + "\nUse the attached model sheet as the exact reference for A Biao.\n"
   "Setting: a big bright modern MMA gym floor: black heavy bags on chains, black mats, an octagon cage behind, a glass wall above.\n"
   "Image: a medium shot (waist up) of A Biao standing beside a black heavy bag, having just stopped hitting it: his left gloved hand rests flat on "
   "the bag, his right gloved fist lowered at his side, and he has turned his head and shoulders to look straight at the camera with a slow, cold, "
   "cocky stare, eyes narrowed, chin down, the faintest smirk, mouth closed. Sweat on his shoulders. Exactly two arms, gloves on both hands. "
   + GROUND + " " + NOTEXT, [S_BIAO, BCAGE]),
]
# ---------------------------------------------------------------- the steps (55-57) + the cage (57a-58c)
B['b'] = [
 j('logan_steps.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n"
   "Image: a medium close-up (chest up) of Logan standing on the grey stone steps outside a modern glass gym building in clear afternoon light, "
   "three-quarters toward frame right, looking at someone just off frame right with a flat, tired, deadpan look: half-lidded eyes behind his "
   "glasses, eyebrows slightly raised, mouth closed in a flat line. Both hands are in his jacket pockets. Background: soft-focus dark glass facade "
   "with a heavy bag silhouette inside, like the attached steps frame. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, LTH]),
 j('cage_packed.png', STYLE + "\n" + BIAO + "\n" + SIYU + "\nUse the attached frames for the cage set and the attached sheet for A Biao.\n" + CAGESET + "\n"
   "Image: a WIDE establishing shot from slightly above, looking across the octagon cage, the canvas mostly empty. Inside the cage at the far side, A "
   "Biao bounces on his toes in his fight gear, full figure, small in frame, feet on the canvas. All around the outside of the fence the gym is PACKED "
   "with gym members standing shoulder to shoulder on the floor, mostly dark silhouettes in the dim light with a few lit faces, some holding up "
   "phones, everyone standing on the floor (nobody floating). In the near foreground at frame right, just outside the fence: a filming setup, a black "
   "tripod standing on the floor with a glowing white ring light and a smartphone mounted in the middle of the ring. Electric, buzzing atmosphere. "
   + GROUND + " " + NOTEXT, [CAGEW, S_BIAO]),
 j('logan_cnerd.png', STYLE + "\n" + LOGAN_CAGE + GLASSES + " Over the rash guard he still wears his tan-brown corduroy trucker jacket with the cream "
   "sherpa-fleece collar, open.\n" + LREF + "\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) of Logan standing inside the cage, facing the camera, in his glasses and corduroy jacket over a black rash guard, "
   "looking like a harmless tech nerd who wandered into the cage. But his expression is calm and STEELY: eyes narrowed and steady behind the "
   "glasses, a faint cool smirk, mouth closed, like a courtroom closer before the final argument. Both arms relaxed at his sides. The spotlight rims "
   "his hair; the fence and the dim crowd behind him. Exactly two arms. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, LCAGE]),
 j('glasses_hand.png', STYLE + "\n" + CAGESET + "\n"
   "Image: a CLOSE-UP INSERT of a hand-off beside the cage fence: from frame left, a man's right hand (tan corduroy jacket sleeve) holds out a "
   "pair of FOLDED glasses with slim dark-grey rectangular frames, pinching them by the bridge between thumb and index finger. From frame right, a "
   "woman's right hand (camel wool coat sleeve with a cream knit cuff) reaches in and takes them, her fingers closing around the folded temples. "
   "BOTH hands are on the glasses at the same moment. Exactly two hands in the frame, five fingers each. Blurred black chain-link fence and warm "
   "dim gym lights behind. " + GROUND + " " + NOTEXT, [LCAGE]),
 j('logan_toss.png', STYLE + "\n" + LOGAN_CAGE + "\n" + LREF + "\n" + CAGESET + "\n"
   "Image: a dynamic medium shot (from the thighs up) of Logan inside the cage, NO glasses, mid-motion TOSSING his tan corduroy jacket away: his "
   "right arm is flung out to frame right, his right hand gripping the jacket's collar, the jacket flaring open in the air like a cape; his left arm "
   "swings low at his left side. Under it, the fitted black rash guard reveals a genuinely athletic grappler's build: broad shoulders, thick neck, "
   "defined arms. Calm, focused face, mouth closed. Exactly two arms. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, LCAGE]),
 j('logan_reveal.png', STYLE + "\n" + LOGAN_CAGE + "\n" + LREF + "\n" + CAGESET + "\n"
   "Image: a heroic LOW-ANGLE medium shot (from the waist up) of Logan standing inside the cage under the hard spotlight, NO glasses, in a fitted "
   "black rash guard with thin gold trim: a genuinely fit athletic grappler's physique, broad shoulders, thick neck, defined forearms, lean and "
   "functional (not bodybuilder-huge). He rolls his neck, calm and dangerous: steady half-lidded eyes looking just off frame right, a faint "
   "confident smirk, mouth closed. Both hands loose at his sides, fingers relaxed (no gloves). Exactly two arms. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, LCAGE]),
 j('logan_point.png', STYLE + "\n" + LOGAN_CAGE + "\n" + LREF + "\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) of Logan inside the cage, NO glasses, black rash guard, in full TRASH-TALK mode: his right arm extended toward "
   "frame right, POINTING his right index finger at his opponent off screen (other fingers curled, thumb up), chin up, eyebrows raised, a cocky "
   "toothy grin with the mouth CLOSED, eyes blazing with over-confidence. Left hand in a loose fist at his side. Exactly two arms. "
   + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, LCAGE]),
 j('biao_confused.png', STYLE + "\n" + BIAO + "\nUse the attached model sheet and cage frame as the exact reference for A Biao and the cage.\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) of A Biao inside the cage, genuinely CONFUSED: his head tilted, eyebrows knitted, one eye squinting, mouth "
   "closed, and his eyes glancing sideways to frame left toward the cage DOOR: a black padded door frame with a steel latch set into the chain-link "
   "fence, visible at frame left. His gloved fists are lowered to chest height. Exactly two arms, gloves on both hands. " + GROUND + " " + NOTEXT,
   [S_BIAO, BCAGE]),
 j('siyu_cage.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + CAGESET + "\n"
   "Image: a medium shot (waist up) of Siyu standing just outside the cage fence, three-quarters toward frame left. Beside her at frame left, a black "
   "tripod with a glowing white ring light and a smartphone mounted in the ring, filming the cage. Her LEFT forearm has a folded tan corduroy jacket "
   "with a cream sherpa collar draped over it, and her LEFT hand holds a pair of folded dark-grey rectangular glasses; her RIGHT hand holds her "
   "smartphone up at chest height (we see the back of the phone), filming. Flat, deadpan, slightly doubtful face, eyes looking at someone off frame "
   "left, mouth closed. Exactly two arms. The fence and the dim crowd behind. " + GROUND + " " + NOTEXT, [S_AIR, S_RING, CAGEW]),
 j('fair_photo.png', STYLE + "\n" + LOGAN + "\nUse the attached close-up only for his face, made about ten years younger.\n"
   "Image: a warm, slightly faded old SNAPSHOT (drawn in the same anime style): TEENAGE Logan about 15 years old, the same honey-blond hair and "
   "grey-blue eyes, skinny, in a plain white t-shirt and jeans, at a Midwest county fair on a summer evening, grinning proudly and holding up a blue "
   "rosette prize ribbon in his right hand (plain, no writing). Behind him a big pink pig in a straw-filled wooden pen, a red-and-white striped fair "
   "tent, string lights and a Ferris wheel in the distance. Exactly two arms. " + GROUND + " " + NOTEXT, [L_FACE]),
]
B['patches'] = []; B['patches2'] = []   # filled from prep_crops.CROPS below
OPENS = {
 'leiup_open': ("Change only the mouth: he is shouting with delight, mouth WIDE open in a big excited 'ah' shape, teeth and tongue visible, the WHOLE "
                "mouth open evenly from the left corner to the right corner (both corners open the same amount, symmetric). Same head, same size."),
 'leicir_open': ("Change only the mouth of the bald man: he is talking sceptically, mouth open in a medium 'ah' shape, teeth visible, the WHOLE mouth "
                 "open evenly from corner to corner (symmetric). Same head, same size."),
 'fold_open': ("Change only the mouth: he is talking firmly, mouth open in a clear 'ah' shape, upper and lower teeth visible, the WHOLE mouth open "
               "evenly from the left corner to the right corner (symmetric, both corners equally open). Same head, same size."),
 'calm_open': ("Change only the mouth: he is speaking calmly and fluently, mouth open in a relaxed 'ah' shape, upper teeth visible, the WHOLE mouth "
               "open evenly from the left corner to the right corner: both corners open by the same amount, nothing closed on either side. Same "
               "head, same size."),
 'steps_open': ("Change only the mouth: he is talking flatly, mouth open in a medium 'eh' shape, upper teeth visible, the WHOLE mouth open evenly "
                "from the left corner to the right corner (symmetric, both corners equally open). Same head, same size."),
 'cnerd_open': ("Change only the mouth: he is speaking calmly, mouth open in a relaxed 'ah' shape, upper teeth visible, the WHOLE mouth open evenly "
                "from the left corner to the right corner (symmetric, both corners equally open). Same head, same size."),
 'point_open': ("Change only the mouth: he is shouting trash talk, mouth WIDE open in a big 'ah' shape, teeth visible, the WHOLE mouth open evenly "
                "from the left corner to the right corner (symmetric, both corners equally open). Same head, same size."),
 'bconf_open': ("Change only the mouth: he is asking a confused question, mouth open in a medium 'ah' shape, teeth visible, the WHOLE mouth open "
                "evenly from corner to corner (symmetric). Same head, same size."),
 'scage_open': ("Change only the mouth: she is talking, mouth open in a small natural 'ah' shape, upper teeth visible, the whole mouth open evenly "
                "from corner to corner (symmetric). Same head, same size."),
 'siyu_look': ("Change only the eyes and eyebrows: her eyes are now looking UP at someone across the table, opened wide in surprise, eyebrows raised; "
               "the irises and pupils fully visible. Same head, same size, same hair."),
 'lcage_brow': ("Change only the eyebrows and eyes: ONE eyebrow (his left, frame right) is raised high in intrigued surprise, the other stays level; "
                "eyes slightly wider. Same head, same size."),
}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same "
        "line art, colours, lighting and skin tone. ")
if sys.argv[1] in ('patches', 'patches2'):
    sys.path.insert(0, E + 'scene4/scripts')
    from prep_crops import CROPS
    for k, txt in OPENS.items():
        if sys.argv[2:] and k not in sys.argv[2:]: continue
        B[sys.argv[1]].append(j(k + '.png', STYLE + "\n" + EDIT + txt + " No text.", [G + f'crops/{k}_base.png'], size='1024x1024', q='low',
                                mask=G + f'crops/{k}_mask.png'))
        B[sys.argv[1]][-1]['out'] = G + f'crops/{k}.png'
# ------------------------------------------------------------------ fix5 (user notes on the full cut): real lenses on the hand-off glasses; establishing exterior before the steps
B['fix5'] = [
 j('glasses_hand_v2.png', "Edit the attached anime close-up: keep EVERYTHING identical (both hands, sleeves, fingers, the grip, the fence background, "
   "lighting, line art, colouring) and change ONLY the pair of glasses. Replace them with Logan's everyday glasses: simple modern THIN-rimmed "
   "glasses, slim dark-grey frames, rectangular with slightly rounded corners, NOT chunky, NOT oversized, folded, held in the same place by the same "
   "fingers. They have real clear glass LENSES: each lens shows a soft white diagonal reflection glint and a very faint cool blue-grey tint, and the "
   "background behind is seen through the lenses slightly shifted, so the lenses clearly read as glass, not empty frames. " + NOTEXT,
   [G + 'glasses_hand.png'], q='medium'),
 j('ext_out.png', STYLE + "\n" + LOGAN_T + "\n" + SIYU + "\n" + LREF + " " + SREF + "\n"
   "Edit the FIRST attached image: the SAME modern glass-fronted MMA gym building, its glass doors and the wide stone steps, but now LATE AFTERNOON "
   "golden hour: warm low sunlight from the right, long shadows on the steps, the sky warm amber with soft clouds, the glass reflecting gold. The camera "
   "is a little LOWER and closer than in the reference, so the dark sign panel above the doors is OUT of frame at the top. Logan (tan-brown corduroy "
   "jacket, glasses, jeans) and Siyu (camel coat) have just come OUT through the glass doors and walk DOWN the steps TOWARD the camera, side by side, "
   "small-to-medium in frame, faces visible: Siyu a half step ahead, glancing back at him with a determined look; Logan thoughtful, hands in his "
   "pockets. One glass door is still swinging shut behind them. Nobody floats; feet on the steps. " + NOTEXT,
   [G3 + 'ext_steps.png', SHEET_L2, G + 'siyu_steps.png'], q='medium'),
]

B['fix6'] = [
 j('biao_confused_v2.png', STYLE + "\n" + EDIT + "Remove the foreground cage DOOR, its black padded door post, steel latch and the near chain-link fence from the "
   "masked left part of the image. Replace them with the SAME background that is visible on the right side behind A Biao: the far side of the "
   "octagon cage several metres behind him (black chain-link fence with black padded posts at the same distance and height as on the right), the "
   "dim gym beyond with hanging red heavy bags and warm lights, the championship belts on the back wall at the top, and the same grey canvas mat "
   "floor continuing at the bottom. He is standing in the CENTRE of the cage, so nothing is close to the camera at frame left. Match the lighting, "
   "colours and line style exactly. No people added. No text.",
   [G + 'biao_confused.png'], q='medium', mask=G + 'masks/bconf_door.png'),
]

b = sys.argv[1]
json.dump(B[b], open(E + f'scene4/scripts/jobs_{b}.json', 'w'), indent=1)
print(b, len(B[b]), 'jobs')
