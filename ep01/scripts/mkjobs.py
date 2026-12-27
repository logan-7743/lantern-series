# Writes prompts/*.txt and scripts/jobs_<batch>.json for ep01.  usage: mkjobs.py <batch>   (sheets | keys)
import sys, json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G = E + 'gen/'; P = E + 'prompts/'
SHEET_S = '/Users/loganbishop/Documents/Personal/lantern-illustrated/gen/sheet_siyu.png'
SHEET_L = '/Users/loganbishop/Documents/Personal/lantern-illustrated/cast/logan/sheet_logan.png'

STYLE = open('/Users/loganbishop/Documents/Personal/lantern-series/ep-alpaca/anime-ep/prompts/style.txt').read().strip()
NOTEXT = "Absolutely no text, no letters, no numbers, no logos with writing, no signage writing, no sound-effect lettering, no watermark, no speech bubbles."
SHEET_REF = ("The attached anime model sheet of a young woman is ONLY a style and layout reference (line art, cel shading, colouring, plain background, "
             "sheet layout). Do NOT copy her face, hair or clothes.")
SHEET_FMT = ("Image: a professional anime character design model sheet on a plain flat light-grey background. LEFT two-thirds: two full-body standing "
             "views side by side, head to toe with feet fully visible: a front view and a three-quarter view. RIGHT third: a grid of three head-and-shoulders "
             "expression close-ups of the same face: {ex}. Consistent face, hair, body and outfit across all views. " + NOTEXT)

LEI = ("Character \"Boss Lei\": a fictional Chinese man about 50 years old, the CEO of a chain of MMA gyms. Burly and powerful: barrel chest, thick neck, "
       "heavy shoulders, thick forearms, a slight solid belly, about 180 cm. Clean-shaven head (shaved bald with a faint stubble shadow), heavy straight black "
       "eyebrows, narrow deep-set intense dark eyes, broad flat nose, a wide mouth, a strong square jaw, a short neat black goatee, slightly cauliflowered "
       "ears from years of wrestling, tanned skin. Outfit: a glossy black track-suit jacket with red side stripes, unzipped over a white ribbed tank top, matching "
       "black track pants with red stripes, black sneakers, a thick gold rope chain around his neck, and white boxing hand wraps wound around both hands and "
       "wrists. Intimidating but secretly fun-loving: a big kid who loves fights.")
ZHOU = ("Character \"Zhou Zihao\": a fictional Chinese man in his early 30s, CEO of a copycat tech startup. Slim, average height (175 cm). Slick, glossy black "
        "hair swept back with lots of product, one stray lock falling on his forehead, narrow sly fox-like eyes, thin arched eyebrows, a sharp chin, a permanent "
        "smug smile. Outfit: an expensive oversized designer hoodie in pale silver-grey with a small geometric emblem on the chest made of jagged broken-mirror "
        "shard shapes (a purely abstract symbol, no letters), slim black tapered trousers, chunky designer white sneakers, a sleek smartwatch. Smarmy, "
        "insecure show-off.")
BIAO = ("Character \"A Biao\": a fictional Chinese kickboxer in his late 20s, 'head of security' for a tech company. Wiry and lean-muscular, shredded "
        "but not bulky, about 176 cm. Black hair shaved short on the sides with a short spiky top, the spiky tips dyed dark red, a thin scar through his left "
        "eyebrow, sharp cheekbones, narrow cocky eyes, a cocky toothy grin. Fight gear: shirtless, black fight shorts with red side panels (no text), black "
        "padded shin guards strapped on both shins, black open-finger 4oz MMA gloves, barefoot. A cocky, bouncy trash-talker.")
DUO = ("Characters \"Fat Bro\" and \"Thin Bro\": two fictional Chinese men who are bumbling corporate spies disguised as drain-repair workers. They wear "
       "identical navy-blue utility worker overalls over grey t-shirts, work boots, and black over-ear headsets with a small boom mic. FAT BRO (left): mid "
       "40s, short and very chubby, round face, buzz cut, a thin little moustache, small eyes, deadly serious expression, holding a handful of sunflower "
       "seeds. THIN BRO (right): early 30s, tall and very skinny, long neck, messy floppy black hair, big round wire glasses, eager nervous expression, "
       "holding a pen and a clipboard notebook. They are a comedy duo: clearly different silhouettes.")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d

B = {}
B['sheets'] = [
 j('sheet_lei.png', STYLE + "\n" + LEI + "\n" + SHEET_REF + "\n" + SHEET_FMT.format(
   ex="arms folded with a stern intimidating glare; a huge booming open-mouth laugh; one eyebrow raised in suspicion") +
   " In both full-body views he stands with his arms folded across his chest, feet apart.", [SHEET_S], fid='low'),
 j('sheet_zhou.png', STYLE + "\n" + ZHOU + "\n" + SHEET_REF + "\n" + SHEET_FMT.format(
   ex="a smug half-lidded smirk; a fake loud laugh with his head tilted back; panicking with sweat drops and a forced smile") +
   " In the front view his hands are in his hoodie pocket; in the three-quarter view he holds a smartphone.", [SHEET_S], fid='low'),
 j('sheet_biao.png', STYLE + "\n" + BIAO + "\n" + SHEET_REF + "\n" + SHEET_FMT.format(
   ex="a cocky toothy grin; snarling with gritted teeth; red-faced and panicking, eyes bulging") +
   " Front view: relaxed stance with gloved fists at his sides. Three-quarter view: an orthodox kickboxing guard stance, gloved fists up.", [SHEET_S], fid='low'),
 j('sheet_spies.png', STYLE + "\n" + DUO + "\n" + SHEET_REF + "\n" +
   "Image: a professional anime character design model sheet of the duo on a plain flat light-grey background. LEFT two-thirds: both men standing side "
   "by side in full body, head to toe with boots visible, front view, Fat Bro on the left and Thin Bro on the right, showing the height and width "
   "contrast (Thin Bro is a head taller). RIGHT third: a grid of four head-and-shoulders expression close-ups: Fat Bro dead serious; Fat Bro cracking a "
   "sunflower seed between his teeth; Thin Bro confused, tilting his head; Thin Bro proud and confident. Consistent faces and outfits across all views. "
   + NOTEXT, [SHEET_S], fid='low'),
]
LOGAN = ("Character \"Logan\": a 26-year-old blond American man from the Midwest, 178 cm, fit athletic grappler build, natural and realistic, not bulky. "
         "Short dark-golden honey-blond hair: neatly faded short sides, a longer textured top swept up and slightly forward into a casual messy fringe. "
         "Straight, fairly thick eyebrows a shade darker than his hair, grey-blue eyes, strong defined jaw and squarish chin, straight nose, fair skin, clean-shaven.")
GLASSES = " Everyday look: he wears simple modern thin-rimmed glasses with slim dark-grey rectangular frames with slightly rounded corners (not oversized)."
LOGAN_FIGHT = LOGAN + (" Fight outfit: a fitted short-sleeve black rash guard with thin gold trim on the shoulders (no text, no logos), navy-blue MMA fight "
                       "shorts, black open-finger 4oz MMA gloves, barefoot.")
LOGAN_SUIT = LOGAN + GLASSES + " Pitch outfit: tan-brown corduroy trucker jacket with a cream sherpa-fleece collar over a plain black crew-neck t-shirt."
SIYU = ("Character \"Siyu\": a 25-year-old Chinese woman, slim, about 172 cm tall. Soft oval face, large warm dark-brown eyes, natural thin dark-brown eyebrows, "
        "small nose, small mouth. Long straight chestnut-brown hair reaching mid-back, soft wispy side-swept bangs parted slightly to her right. Travel "
        "outfit: a long camel-coloured wool coat worn open over a cream chunky knit cardigan and white t-shirt, light-blue straight jeans, white sneakers. "
        "Deadpan, sharp marketing genius who films everything.")
SHEET_L2 = G + 'sheet_logan2.png'
B['logan'] = [
 j('sheet_logan2.png', STYLE + "\n" + LOGAN + "\n"
   "Use the attached model sheet as the exact reference for Logan's face, hair, skin and eye colour (same character, on-model, same line art and colouring).\n"
   "Image: an updated professional anime character model sheet of Logan on the same plain flat light-grey background, showing his 'sleeper build' contrast. "
   "LEFT HALF, 'nerd mode': two full-body standing views (front and three-quarter), head to toe: he now wears simple modern thin-rimmed glasses with slim "
   "dark-grey rectangular frames with slightly rounded corners (not oversized), the same tan corduroy trucker jacket with cream sherpa collar worn open over "
   "the black crew-neck t-shirt, mid-blue jeans, brown belt, white sneakers; slightly hunched, friendly, a little awkward, an average-looking tech nerd; the "
   "loose jacket hides his build. RIGHT HALF, 'fight mode': two full-body views (front standing relaxed, and three-quarter in an MMA fighting stance with hands "
   "up), NO glasses, barefoot, wearing a fitted short-sleeve black rash guard with thin gold trim on the shoulders (no text, no logos) and navy-blue MMA fight "
   "shorts, black open-finger MMA gloves; the fitted rash guard reveals a genuinely fit, athletic grappler's physique: broad shoulders, thick neck, defined "
   "arms and forearms, strong legs, lean and functional, NOT bodybuilder-huge. Calm, focused, confident expression. Bottom-left small inset: head-and-shoulders "
   "close-up of him pushing his glasses up his nose with one finger, sheepish smile. Same face in every view. " + NOTEXT, [SHEET_L]),
]
B['keys'] = [
 j('key_pitch.png', STYLE + "\n" + LEI + "\n" + LOGAN_SUIT + "\n"
   "Use the attached model sheets as the exact reference for Boss Lei and Logan (faces, hair, build, outfits, on-model).\n"
   "Image: an anime cinematic key frame, wide shot, in a corporate boardroom inside an MMA gym headquarters: dark wood conference table, glass wall at the "
   "back showing a gym floor with hanging heavy bags, gleaming championship belts mounted on the wall. Moody evening light with cool blue ambient tones. "
   "FOREGROUND, lower left: Logan (wearing his glasses) seen from behind over his right shoulder in a three-quarter rear view so the side of his glasses is visible, slightly out of focus, his hand resting beside an open silver laptop on the "
   "table. Rising out of the laptop screen: a large translucent HOLOGRAPHIC PAPER LANTERN made of glowing golden-amber light, its ribbed paper panels "
   "unfolding open like origami in mid-air above the table, casting a fan of soft gold light beams down the table. BACKGROUND, at the far head of the "
   "table: Boss Lei sitting in a big leather chair, wrapping his hands, looking straight at the lantern with narrowed suspicious eyes. Overlaid on Boss "
   "Lei's body: a glowing thin GOLD WIREFRAME SKELETON of lines and small glowing joint nodes (shoulders, elbows, wrists, spine, hips) that follows his "
   "pose exactly. A faint translucent golden GHOST copy of his right arm and hand is reaching ahead toward a white porcelain teacup on the table in front "
   "of him, while his real right hand is still resting on the table. Futuristic HUD graphics float around him: thin gold circular targeting reticles, "
   "corner brackets framing his head and torso, a small radial confidence ring, tiny dotted motion-trail arcs, thin bar meters, all purely graphic shapes "
   "with no characters or numbers. The teacup sits flat on the table with a contact shadow. Rich glow and bloom, cinematic depth of field. " + NOTEXT,
   [G + 'sheet_lei.png', SHEET_L2]),
 j('key_triangle.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Use the attached model sheets as the exact reference for Logan and A Biao (faces, hair, build, outfits, on-model); for Logan use the fight-mode views (no glasses, rash guard).\n"
   "Image: an explosive anime hero-moment key frame, a frozen mid-air instant of an MMA fight. Logan has just jumped and is AIRBORNE, locking a FLYING "
   "TRIANGLE CHOKE on A Biao, who is still standing and staggering forward under his weight. Correct triangle-choke mechanics: Logan's thighs encircle "
   "A Biao's head AND his right arm together: Logan's left leg wraps across the back of A Biao's neck, and Logan's right leg hooks over his own left "
   "ankle, the back of his right knee clamped over his left foot, forming a tight figure-four lock around A Biao's neck and trapped right arm (A Biao's "
   "right arm is pinned diagonally across his own throat inside the lock; his left arm flails outward). Logan's torso hangs down in front of A Biao, "
   "his back arched, both gloved hands pulling down on the back of A Biao's head. Logan's expression: calm, fierce focus. A Biao's face: shocked, eyes "
   "bulging, turning red. A Biao's feet are on the canvas, knees buckling; Logan's feet are off the ground. Setting: inside an octagonal MMA cage, the "
   "black chain-link fence behind them. Behind and through the cage, a radiant SUPER-MOVE ENERGY BACKGROUND: a vast golden cornfield at sunset, tall "
   "corn stalks glowing in orange and gold light under a blazing setting sun with a red barn silhouette tiny on the horizon, blending into dramatic "
   "radial anime speed lines bursting from the centre, golden light particles and corn leaves swirling. Logan wears NO glasses (fight mode). Logan's hair flutters. Dynamic low camera angle, "
   "strong foreshortening, impact energy. Correct anatomy for both men, every limb traceable, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png']),
 j('key_airport.png', STYLE + "\n" + SIYU + "\n"
   "Use the attached model sheet as the exact reference for Siyu's face and hair (same character, on-model); her coat is new.\n"
   "Image: an anime medium-wide key frame in a gleaming FUTURISTIC AIRPORT TERMINAL in a Chinese tech city: soaring curved white ceiling ribs, huge glass "
   "walls with morning light, small white delivery drones flying overhead, a cute boxy robot hauling a suitcase across the shiny floor. Siyu stands "
   "centre-right, three-quarter view, livestreaming: she holds a smartphone mounted on a black handheld gimbal stick at arm's length in her right "
   "hand, a small round ring light clipped to the phone glowing white, the phone screen facing her. She gives a sly deadpan half-smile to the phone, "
   "her left hand making a small wave toward the camera. Her hand wraps fully around the gimbal handle, five fingers. Her feet stand flat on the floor "
   "with a soft reflection. A few distant travellers as simple background figures. Bright, airy, cool-white and sky-blue palette with warm sunlight. "
   + NOTEXT, [SHEET_S]),
]

B['tri2'] = [
 j('key_triangle2.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Use the attached model sheets as the exact reference for Logan and A Biao (faces, hair, build, outfits, on-model); for Logan use the fight-mode views (no glasses, rash guard).\n"
   "Image: an explosive anime hero-moment key frame, SIDE VIEW (profile camera), frozen instant of an MMA FLYING TRIANGLE CHOKE, exactly like the classic "
   "grappling move. A Biao stands on the canvas on the right, bent forward at the waist, knees buckling, facing left. Logan is IN FRONT of A Biao, facing him, "
   "his whole body suspended in the air and hanging from A Biao's neck by his legs: Logan's back faces the floor, his torso hangs down and diagonally "
   "toward the mat, his head is low (around A Biao's belt height) and his face looks up at A Biao. Logan's legs are up high around A Biao's head and "
   "shoulders: his right thigh presses against one side of A Biao's neck and his left leg goes over the back of A Biao's neck; the back of Logan's right "
   "knee is clamped over his own left ankle, making a tight triangle shape of legs around A Biao's head. A Biao's right arm is trapped inside Logan's "
   "legs, squashed against A Biao's own neck; A Biao's left arm flails outward. Logan's gloved hands grip and pull down on the back of A Biao's head. "
   "Logan: calm, fierce focus, NO glasses. A Biao: shocked, eyes bulging, face turning red. Neither man is on the other's back; they are chest-to-chest "
   "with Logan upside-down-ish in front. Setting: inside an octagonal MMA cage, black chain-link fence behind them. Behind and through the cage, a "
   "radiant SUPER-MOVE ENERGY BACKGROUND: a vast golden cornfield at sunset, tall corn stalks glowing orange and gold under a blazing setting sun, a "
   "tiny red barn on the horizon, blending into dramatic radial anime speed lines, golden light particles and corn leaves swirling. Logan's hair "
   "flutters. Correct anatomy for both men, every limb traceable to its body, two arms and two legs each, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png']),
]

B['tri3'] = [
 j('key_triangle3.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Attached: model sheets for Logan (fight-mode views, no glasses) and A Biao, plus a previous draft of this exact frame. Keep the draft's composition, "
   "camera, lighting, cornfield-sunset energy background, cage and both characters, but FIX the grappling so it is a technically correct FLYING TRIANGLE CHOKE "
   "that a jiu-jitsu black belt would approve:\n"
   "- Logan hangs in front of A Biao, back toward the mat, head low near A Biao's waist, face looking up, with natural normal-length arms.\n"
   "- A Biao's head AND his RIGHT ARM are both encircled by Logan's legs: A Biao's right arm is clearly visible pinned straight up alongside his own head and neck, "
   "trapped between Logan's thighs (his gloved right hand sticking out past Logan's leg).\n"
   "- Logan's left leg wraps over the back of A Biao's neck, its shin running horizontally behind A Biao's head; Logan's RIGHT leg is bent sharply and the "
   "back of his right knee is hooked down over his own LEFT ANKLE, making a figure-four triangle shape. The feet do NOT point up at the sky; the lock is "
   "tight around the neck.\n"
   "- Logan's gloved hands pull A Biao's head down toward his own chest.\n"
   "- A Biao's left arm flails outward; his feet stay on the canvas, knees buckling.\n"
   "Every limb traceable, two arms and two legs per man, hands with five fingers. Logan: NO glasses, calm fierce focus. A Biao: eyes bulging, face red. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png', G + 'key_triangle2.png']),
]

DEVICE = ("the 'Lantern' device: a sleek palm-sized modern hardware gadget (about 8 cm wide and 10 cm tall), product design subtly shaped like a "
          "traditional Chinese paper lantern: a slightly rounded barrel form with vertical ribbed translucent frosted sides that glow warm gold from inside, "
          "a thin matte graphite-black cap on top with a small circular glass projection lens, and a matching graphite base ring. A braided black USB-C "
          "cable comes out of the back of the base.")
GYM = ("INDOORS inside an octagonal MMA cage that has risen out of the floor of a modern Chinese MMA gym headquarters (a corporate boardroom turned fight "
       "venue): black chain-link cage fence with black padded posts, a clean grey canvas mat, and beyond the cage a sleek gym interior with polished "
       "concrete and dark wood, rows of hanging heavy bags, red and black floor mats, gleaming championship belts mounted on the wall, glass office walls and "
       "warm overhead gym spotlights. No outdoors, no sky, no fields.")
TRI = ("CORRECT TRIANGLE-CHOKE ANATOMY (one arm in, one arm out, armbar-ready): A Biao's head AND exactly ONE of his arms, his LEFT arm, are inside the loop "
       "of Logan's legs; that trapped left arm is pressed diagonally across A Biao's own neck and chest, between Logan's thighs. A Biao's OTHER arm, his RIGHT "
       "arm, is completely OUTSIDE Logan's legs and free. Logan's legs form a closed FIGURE-FOUR: Logan's LEFT leg goes over the back of A Biao's neck, "
       "crossing diagonally over A Biao's RIGHT shoulder (the side of the free arm); Logan's left ankle is tucked into the back of his own right knee, and "
       "his RIGHT leg folds down over his left foot to close the lock. Logan's hips are tight against A Biao's head, angled slightly toward the trapped-arm "
       "side, not square. Logan grips the trapped LEFT wrist of A Biao with his hand and pulls it across his own centre line; his other hand pulls down on the back of A Biao's head.")
B['device'] = [
 j('prop_lantern.png', STYLE + "\nProp design reference, anime style, painted like a clean product key visual. Subject: " + DEVICE +
   " Image: a three-quarter view of the device alone, centred, standing on a plain dark matte desk surface with a soft contact shadow and a gentle gold "
   "reflection, the USB-C cable curving away out of frame to the right. Its ribbed sides glow softly warm gold; a faint thin cone of golden light rises "
   "from the top lens. Plain soft dark-grey gradient background, no other objects. " + NOTEXT, size='1024x1024'),
]
B['v2'] = [
 j('key_pitch2.png', STYLE + "\n" + LEI + "\n" + LOGAN_SUIT + "\nProp: " + DEVICE + "\n"
   "Attached: model sheets for Boss Lei and Logan (use them for faces, hair, build, outfits, on-model; Logan wears his thin-rimmed glasses), the Lantern "
   "device prop reference, and a previous draft of this frame. Keep the draft's composition, boardroom, lighting and characters, with these CHANGES: the "
   "laptop is just a normal open laptop with an ordinary dim screen, NOTHING comes out of the screen. The physical Lantern device stands on the table "
   "beside the laptop, connected to the laptop by its black USB-C cable lying on the table. The hologram projects UP and OUT from the device's top lens: "
   "a large translucent holographic paper lantern of golden-amber light unfolds in mid-air above the device, and a fan of thin gold scanning beams "
   "spreads from the device across the table to Boss Lei. Boss Lei at the head of the table keeps the glowing gold wireframe skeleton overlay, the "
   "translucent golden ghost of his right arm reaching toward the teacup while his real right hand rests on the table, and the floating text-free HUD "
   "graphics (reticles, corner brackets, rings). Logan in the foreground, three-quarter rear view, glasses visible. Device, cable, laptop and teacup "
   "all sit flat on the table with contact shadows. " + NOTEXT,
   [G + 'sheet_lei.png', SHEET_L2, G + 'prop_lantern.png', G + 'key_pitch.png']),
]
B['tri'] = [
 j('key_tri_entry.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Use the attached model sheets as the exact reference for Logan (fight-mode views, NO glasses) and A Biao.\n"
   "Image: an explosive anime hero-moment key frame, the FLYING ENTRY of a flying triangle choke, frozen in mid-air. Setting: " + GYM + " "
   "A Biao stands facing the camera-left, having just thrown a knee: his left knee is raised. Logan has stepped his right foot onto A Biao's raised left "
   "thigh and launched upward: Logan is AIRBORNE, his body rising and twisting, his LEFT leg swinging high up and over A Biao's RIGHT shoulder toward the "
   "back of his neck, his right leg about to follow. Logan's gloved hands grip A Biao's LEFT wrist and pull that arm in toward Logan's own chest, so A "
   "Biao's left arm is going between Logan's legs while A Biao's RIGHT arm stays outside, flung wide in surprise. The lock is not closed yet: this is the "
   "dynamic swing. Logan: no glasses, calm fierce focus, hair fluttering. A Biao: shocked, wide eyes. Dramatic low camera angle, strong radial anime speed "
   "lines bursting behind them, a warm golden aura and gold rim light around Logan, glowing golden particles, the gym background slightly motion-blurred. "
   "Correct anatomy, exactly two arms and two legs per man, every limb traceable, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png']),
 j('key_tri_locked.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Use the attached model sheets as the exact reference for Logan (fight-mode views, NO glasses) and A Biao.\n"
   "Image: an anime key frame of a fully LOCKED TRIANGLE CHOKE on the mat, seen from a clear slightly-overhead side camera angle so every limb can be "
   "counted. Setting: " + GYM + " Logan lies on his back on the grey canvas. A Biao is on his knees in front of Logan, bent forward, his head pulled down "
   "onto Logan's hips. " + TRI + " A Biao's free RIGHT hand is clearly visible OUTSIDE the legs, slapping (tapping) Logan's thigh. The trapped LEFT arm is "
   "clearly visible between Logan's thighs, its wrist held in Logan's grip across Logan's belly. Logan: no glasses, calm, focused, squeezing. A Biao: face "
   "reddening, eyes bulging. Dramatic anime energy: subtle radial speed lines, a warm golden aura and gold rim light around Logan, glowing particles, warm "
   "spotlight from above. Correct anatomy, exactly two arms and two legs per man, every limb traceable to its body, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png']),
]

FIX = ("FIX THE LEG LOCK so it is a CLOSED figure-four that a jiu-jitsu black belt would approve: Logan's LEFT shin lies horizontally across the back of A "
       "Biao's neck, and Logan's LEFT FOOT/ANKLE is tucked snugly into the crook behind Logan's own RIGHT KNEE; Logan's RIGHT leg is bent at a sharp angle "
       "with its shin folded down over that left ankle, the right foot pointing down toward the mat beside A Biao's back. NO foot points up at the ceiling; "
       "the legs form a tight triangle-shaped frame around A Biao's head and trapped left arm. A Biao's free RIGHT hand (outside the legs) is clearly TAPPING "
       "Logan's thigh. Logan's free hand cups the back of A Biao's head. Count: A Biao has exactly two arms, one inside the leg loop, one outside tapping.")
B['locked2'] = [
 j('key_tri_locked2.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Attached: model sheets for Logan (fight-mode, NO glasses) and A Biao, plus a previous draft of this frame. Keep the draft's setting (Chinese MMA gym cage, "
   "belts, heavy bags), lighting, camera angle and characters, and keep the trapped left arm between Logan's thighs with its wrist gripped across Logan's belly. "
   + FIX + " Correct anatomy, every limb traceable, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png', G + 'key_tri_locked.png']),
 j('key_tri_locked3.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Use the attached model sheets as the exact reference for Logan (fight-mode views, NO glasses) and A Biao.\n"
   "Image: an anime key frame of a fully LOCKED TRIANGLE CHOKE on the mat, camera slightly overhead from the side so every limb can be counted. Setting: "
   + GYM + " Logan lies on his back; A Biao kneels in front of him, bent forward, head pulled down onto Logan's hips. " + TRI + " " + FIX +
   " Logan: no glasses, calm, squeezing. A Biao: face reddening, eyes bulging. Subtle radial speed lines, warm golden aura and gold rim light around Logan, "
   "glowing particles. Correct anatomy, every limb traceable, hands with five fingers. " + NOTEXT, [SHEET_L2, G + 'sheet_biao.png']),
]

FIG4 = ("THE KEY DETAIL TO GET RIGHT, the figure-four leg lock: think of the number 4. Logan's LEFT leg is the horizontal bar: his left thigh runs up past "
        "A Biao's free-arm-side shoulder and his left SHIN lies flat and horizontal across the BACK of A Biao's neck, its foot ending at the far side of A Biao's "
        "neck. Logan's RIGHT leg is the vertical stroke: his right thigh rises from his hip and his right knee bends sharply so that the BACK OF HIS RIGHT KNEE "
        "clamps DOWN onto his own LEFT ANKLE/INSTEP, hiding that left foot; the right shin and right foot then hang DOWN alongside A Biao's back, foot pointing "
        "toward the mat. NO bare feet sticking up into the air, NO crossed ankles: the left foot is buried in the right knee pit.")
B['locked4'] = [
 j('key_tri_locked4.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Attached: model sheets for Logan (fight-mode, NO glasses) and A Biao, plus a previous draft of this frame. Keep the draft's setting, lighting, golden aura, "
   "camera, characters, Logan's grip on the trapped wrist at his belly, his hand on A Biao's head, and A Biao's free gloved hand outside on Logan's thigh. "
   "Redraw ONLY Logan's legs. " + FIG4 + " Correct anatomy, every limb traceable, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png', G + 'key_tri_locked3.png']),
 j('key_tri_locked5.png', STYLE + "\n" + LOGAN_FIGHT + "\n" + BIAO + "\n"
   "Use the attached model sheets as the exact reference for Logan (fight-mode views, NO glasses) and A Biao.\n"
   "Image: an anime key frame of a fully LOCKED TRIANGLE CHOKE on the mat, seen from a HIGH OVERHEAD three-quarter camera looking down, so the leg "
   "triangle is clearly readable as a shape. Setting: " + GYM + " Logan lies on his back on the grey canvas; A Biao kneels between Logan's legs, bent "
   "forward, his head pulled down onto Logan's hips. " + TRI + " " + FIG4 + " A Biao's free RIGHT hand, outside the legs, taps Logan's thigh. Logan: no "
   "glasses, calm, squeezing. A Biao: face reddening, eyes bulging. Warm golden aura and gold rim light around Logan, subtle radial speed lines, "
   "glowing particles. Correct anatomy, exactly two arms and two legs per man, every limb traceable, hands with five fingers. " + NOTEXT,
   [SHEET_L2, G + 'sheet_biao.png']),
]
b = sys.argv[1]
json.dump(B[b], open(E + 'scripts/jobs_' + b + '.json', 'w'), indent=1)
print(len(B[b]), 'jobs ->', 'jobs_' + b + '.json')
