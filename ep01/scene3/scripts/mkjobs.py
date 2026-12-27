# Scene 3 (ep01 beats 28-47: spy van cutaway + Iron Fist HQ pitch) key drawings + masked edits.  usage: mkjobs.py <batch> -> jobs_<batch>.json
import sys, json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G0 = E + 'gen/'; G1 = E + 'scene1/gen/'; G2 = E + 'scene2/gen/'; G = E + 'scene3/gen/'; P = E + 'scene3/prompts/'
ns = {}
exec(open(E + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, GLASSES, SIYU, DEVICE, LEI, ZHOU, DUO = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GLASSES', 'SIYU', 'DEVICE', 'LEI', 'ZHOU', 'DUO'))
LOGAN_T = LOGAN + GLASSES + (" Outfit: tan-brown corduroy trucker jacket with a cream sherpa-fleece collar, worn open over a plain black crew-neck t-shirt, "
                             "blue jeans, white sneakers.")
SHEET_L2 = G0 + 'sheet_logan2.png'; L_FACE = G1 + 'logan_cash.png'; S_AIR = G0 + 'key_airport.png'; S_RING = G1 + 'siyu_ring.png'
S_LEI = G0 + 'sheet_lei.png'; S_ZHOU = G0 + 'sheet_zhou.png'; S_SPY = G0 + 'sheet_spies.png'; PROP = G0 + 'prop_lantern.png'; PITCH = G0 + 'key_pitch2.png'
HQ = ("Setting: the Iron Fist Fitness headquarters, half sleek executive office and half MMA gym: a long polished dark-wood conference table with black "
      "leather chairs, floor-to-ceiling windows onto a glittering city at dusk, warm recessed spotlights, black heavy punching bags hanging on chains in "
      "the gym half, lit wall shelves displaying generic gold championship belts (plain ornate plates, no lettering, no logos), potted plants. Moody warm "
      "amber light against cool blue city light.")
SETREF = "Match the attached Iron Fist office key frame's set, palette and lighting (same room, same character design for the boss if he appears)."
LREF = "Use the attached model sheet for Logan (glasses and corduroy-jacket views) and the attached close-up for his anime face; same character."
SREF = "Use the attached airport images as the exact reference for Siyu's face, hair and camel coat (same character)."
CUP = "a small white porcelain teacup with a handle, full of amber tea, sitting flat on a white saucer on the table"
GROUND = ("Everything is grounded: chairs on the floor, cups and laptops flat on the table, hands wrapping what they hold, nothing floating. "
          "Correct anatomy, five fingers on every hand, two arms per person.")
VAN = ("The spy van: a plain white boxy panel van with tinted windows, a small satellite dish and two whip antennas on the roof. Its long side panel is "
       "completely blank smooth white (no writing at all).")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high', mask=None):
    open(P + out.replace('.png', '.txt').split('/')[-1], 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt').split('/')[-1], 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    if mask: d['mask'] = mask
    return d
B = {}
B['a'] = [
 j('v_ext.png', STYLE + "\n" + VAN + "\n"
   "Image: a wide night exterior on a quiet side street of a gleaming high-tech Chinese city: the white van is parked at the kerb under a street lamp, "
   "seen side-on from across the street, filling the middle of the frame, all four wheels on the road with contact shadows. Cool blue and magenta neon "
   "from the glass towers behind (no lettering), a wet road with reflections, a faint warm glow leaking from the van's tinted rear window. A small pile of "
   "sunflower seed shells on the pavement under the sliding door. Slightly comedic, suspicious mood. " + NOTEXT),
 j('v_int.png', STYLE + "\n" + DUO + "\nUse the attached model sheet as the exact reference for both men (same faces, same outfits, same headsets).\n"
   "Image: a cramped interior of the surveillance van at night, camera looking from the front of the van toward the two men, who sit side by side on "
   "cheap swivel stools at a long console desk that runs across the bottom of the frame. FAT BRO on the left, dead serious, holding a handful of "
   "sunflower seeds in his left palm resting on the desk. THIN BRO on the right, eager, both hands on a keyboard on the desk, typing. Both wear the black "
   "headsets and face the camera (looking at monitors at the camera position). Behind them on the van wall: a bank of six small monitors glowing plain "
   "blue (blank screens, nothing on them), tangled cables, a coffee thermos. Sunflower seed shells scattered EVERYWHERE: on the desk, the keyboard, their "
   "laps, the floor. Cold blue monitor light on their faces, warm practical light above. Both mouths closed. " + GROUND + " " + NOTEXT, [S_SPY]),
 j('v_file.png', STYLE + "\n"
   "Image: a top-down close-up of a cluttered console desk inside a surveillance van, cold blue monitor light: an open manila paper dossier lies flat on "
   "the desk. On its left page, a small blank white rectangular photo card is paperclipped (the photo is plain blank light grey). The right page is a "
   "printed form with plain empty ruled lines (no writing). A skinny man's right hand (navy work-overall sleeve rolled up over a grey t-shirt cuff) holds "
   "a black pen, its tip resting on the right page, fingers wrapped correctly around the pen. Sunflower seed shells are scattered over the desk and the "
   "dossier. " + GROUND + " " + NOTEXT, [S_SPY]),
 j('z_phone.png', STYLE + "\n" + ZHOU + "\nUse the attached model sheet as the exact reference for Zhou (same face, hair and hoodie). On this hoodie the "
   "chest is a plain flat silver-grey panel with NO emblem.\n"
   "Image: a medium shot (waist up) of Zhou standing in his glass-walled corner office at night, furious, yelling into a smartphone held to his right "
   "ear with his right hand (fingers wrapped around the phone), his left hand on his hip. Eyebrows slammed down, eyes blazing, a vein on his temple, "
   "mouth closed tight in a snarl. The office is a slightly worse copy of a fancy tech office: a lopsided knockoff abstract sculpture, a crooked "
   "imitation designer lamp, a framed poster with a plain gold lantern shape on it (no text), city lights through the glass. Cool blue light. "
   + GROUND + " " + NOTEXT, [S_ZHOU]),
 j('hq_wide.png', STYLE + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a WIDE establishing shot of the headquarters lobby from a high corner: the gym half in the foreground-left with a row of five black heavy "
   "punching bags hanging on chains over black rubber matting, a rack of dumbbells, a wall of lit display shelves with generic gold championship belts; "
   "the office half on the right with the glass-walled conference room and its long dark-wood table and leather chairs, the city skyline at dusk "
   "through the windows. Nobody is in the room. Clean, rich, a little intimidating. " + NOTEXT, [PITCH], fid='low'),
 j('lei_a.png', STYLE + "\n" + LEI + "\nUse the attached model sheet as the exact reference for Boss Lei (same face, bald head, goatee, track suit, "
   "gold chain).\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium shot of Boss Lei seated at the far head of the conference table, facing the camera, upright and imposing in a big black leather "
   "chair. He is wrapping his hands: his left hand is raised in front of his chest, palm toward him, and his right hand winds a white cloth hand wrap "
   "around his left knuckles (the wrap runs between his two hands). On the table in front of him, to his right side (frame left), " + CUP +
   ". Stern, unreadable expression, eyes looking at the camera, mouth closed. Championship belt shelves and a heavy bag behind him. " + GROUND + " " + NOTEXT,
   [S_LEI, PITCH]),
 j('lei_ecu.png', STYLE + "\n" + LEI + "\nUse the attached model sheet as the exact reference for Boss Lei.\n" + HQ + "\n"
   "Image: an EXTREME close-up of Boss Lei's face filling the frame (eyebrows to chin): ONE eyebrow raised very high in suspicious disbelief, the other "
   "lowered, narrow eyes staring straight at the camera, mouth closed in a flat line under the goatee. Warm amber key light, blurred office behind. "
   + NOTEXT, [S_LEI]),
]
B['b'] = [
 j('lei_boss.png', STYLE + "\n" + LEI + "\nUse the attached model sheet as the exact reference for Boss Lei's face.\n"
   "Image: a comedic FANTASY shot styled like a 1990s Hong Kong gangster movie poster frame: Boss Lei as a crime boss, wearing small black sunglasses, a "
   "sharp black double-breasted suit with a wide collar over a white shirt, his thick gold chain, sitting back in a huge carved wooden chair with his "
   "legs spread and hands resting on the armrests (five fingers each), in a dim smoky room with slatted blinds casting stripes of light. Menacing smirk, "
   "mouth closed. Hazy, warm, grainy. " + GROUND + " " + NOTEXT, [S_LEI]),
 j('cake.png', STYLE + "\n"
   "Image: a dreamy FANTASY close-up on a polished dark-wood conference table: a birthday cake made to look exactly like an open laptop (a sheet cake "
   "base for the keyboard, a fondant screen standing up), covered in pastel frosting and sprinkles, with six lit birthday candles standing on the "
   "keyboard part, little flames glowing. The cake sits flat on a cake board on the table. Soft pink sparkly glow, bokeh. " + NOTEXT),
 j('zhou_seat.png', STYLE + "\n" + ZHOU + "\nUse the attached model sheet as the exact reference for Zhou (same face, hair, hoodie with the jagged "
   "mirror-shard emblem).\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium shot of Zhou seated at the side of the conference table, turned three-quarters toward camera-right, leaning back smugly in a black "
   "leather chair, right arm draped over the chair back, left hand resting on the edge of a thin silver laptop that sits open and flat on the table in "
   "front of him (we see the back of its lid; the screen faces him). A smug half-lidded smirk, mouth closed. City windows and a heavy bag behind. "
   + GROUND + " " + NOTEXT, [S_ZHOU, PITCH]),
 j('siyu_seat.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium close-up of Siyu seated at the conference table, chest up, turned slightly toward camera-left. She holds a black handheld phone "
   "gimbal with both hands just above the table, the smartphone mounted sideways on it (we see the back of the phone), filming across the table; her "
   "eyes are lowered to watch the phone screen, flat DEADPAN face, mouth closed. Long chestnut hair, camel coat over cream knit cardigan. "
   + GROUND + " " + NOTEXT, [S_AIR, S_RING, PITCH]),
 j('chibi.png', STYLE.replace('expressive but natural proportions (adult anatomy, not chibi)', 'super-deformed chibi proportions') + "\n" + LOGAN_T + "\n"
   + LREF.split(' and the attached close-up')[0] + "\n"
   "Image: a tiny comedic super-deformed CHIBI version of Logan (big head, small body, glasses, tan corduroy jacket with cream sherpa collar, black tee, "
   "jeans), full body, in total cartoon shock: his jaw has dropped comically all the way down to the floor, his eyes are huge white circles, glasses "
   "knocked crooked, both little arms flung up. Centered on a plain flat pure white background with nothing else (no shadow, no floor line). " + NOTEXT,
   [SHEET_L2], size='1024x1024', fid='low'),
 j('logan_pitch.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium shot (waist up) of Logan standing tall at the end of the conference room beside a large wall-mounted presentation screen (the "
   "screen is dark and blank, at frame left), chest out, beaming a huge proud confident closed-mouth grin, eyes bright behind his glasses. His right "
   "hand holds a small black presentation clicker pointed toward the screen, his left hand relaxed at his side. " + GROUND + " " + NOTEXT,
   [SHEET_L2, L_FACE, PITCH]),
 j('logan_shady.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a comedic medium close-up of Logan leaning toward the camera conspiratorially, looking EXTREMELY shady: a sly sideways grin with the mouth "
   "closed, eyebrows raised suggestively, a glint on his glasses. His right hand is raised beside his face rubbing his thumb across his first two "
   "fingertips in the universal 'money' gesture (five fingers, thumb on top). " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, PITCH]),
 j('guard.png', STYLE + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a full-figure shot (head to shoes, floor visible) of a big burly security guard standing beside the glass door of the conference room: a "
   "fictional Chinese man in his 30s with a flat-top haircut, a thick neck, a black polo shirt (completely plain, no text or logos), black cargo pants, "
   "black boots, a curly earpiece wire. He holds a white paper coffee cup with a lid in his right hand at chest height, fingers wrapped around it, about "
   "to sip, frozen with a blank stunned stare. Feet planted on the dark polished floor with a shadow. " + GROUND + " " + NOTEXT, [PITCH]),
 j('dev_table.png', STYLE + "\nProp: " + DEVICE + "\nUse the attached product image as the exact design reference for the device.\n" + HQ + "\n" + SETREF + "\n"
   "Image: a close-up on the polished dark-wood conference table: the palm-sized Lantern device stands upright on the table, sitting flat with a "
   "contact shadow and reflection, ribbed frosted sides glowing warm gold. A braided black USB-C cable runs from the back of its base across the table "
   "to the side port of an open silver laptop at the right edge of frame. A man's right hand (tan corduroy jacket cuff) rests flat on the table just "
   "beside the device, having just set it down, fingers relaxed. The top lens of the device glows; the space above it is clear dark air (for a hologram "
   "added later). " + GROUND + " " + NOTEXT, [PROP, PITCH]),
 j('zhou_panic.png', STYLE + "\n" + ZHOU + "\nUse the attached model sheet as the exact reference for Zhou (his panicking expression).\n" + HQ + "\n" + SETREF + "\n"
   "Image: a close-up of Zhou seated at the conference table, PANICKING: sweat drops, eyes wide and darting, eyebrows up, a forced horrified grin with "
   "teeth clenched, both palms slammed flat down on top of his CLOSED silver laptop on the table in front of him (fingers spread, five each). "
   + GROUND + " " + NOTEXT, [S_ZHOU, PITCH]),
]

LA = G + 'lei_a.png'; ZP = G + 'z_phone.png'; GU = G + 'guard.png'
B['c'] = [
 j('v_ext.png', STYLE + "\n" + VAN + "\n"
   "Image: a wide night exterior on an EMPTY quiet side street of a gleaming high-tech Chinese city: the white van is parked alone at the kerb under a "
   "street lamp, seen exactly side-on from across the street, filling the middle of the frame, all four wheels on the road with contact shadows. "
   "There are NO people anywhere in the image. Cool blue and magenta neon from the glass towers behind (no lettering), a wet road with reflections, a "
   "faint warm glow leaking from the van's tinted rear window. A small pile of sunflower seed shells on the pavement under the sliding door. "
   "Suspicious, comedic mood. " + NOTEXT),
 j('z_palm.png', STYLE + "\n" + ZHOU + "\nUse the attached image as the exact reference for Zhou and his office (same man, same plain silver-grey "
   "hoodie, same office at night).\n"
   "Image: a closer medium close-up of Zhou in his office, utterly defeated: head bowed, his face buried in both hands (palms over his eyes, fingers "
   "spread on his forehead, five fingers each), his smartphone still held loosely in his right hand against his temple, shoulders slumped. "
   "City lights through the glass behind. " + NOTEXT, [ZP]),
 j('lei_reach.png', STYLE + "\nUse the attached image as the exact reference for Boss Lei's hands, white hand wraps, black track-suit sleeve with red "
   "stripe, the teacup, saucer and the dark-wood table.\n" + HQ + "\n"
   "Image: a tight close-up INSERT on the table top, side angle: Boss Lei's big right hand (wrapped in white cloth hand wraps, black track-suit cuff "
   "with a red stripe) is frozen in mid-air halfway toward " + CUP + ", fingers half open, not yet touching the cup. The cup and saucer sit flat on "
   "the polished table with a reflection. Shallow focus. " + GROUND + " " + NOTEXT, [LA]),
 j('lei_feint.png', STYLE + "\n" + LEI + "\nUse the attached image as the exact reference for Boss Lei, his hand wraps, the table, the teacup and the room.\n"
   + HQ + "\n"
   "Image: a medium shot of Boss Lei seated at the head of the table from a low angle slightly to his right: he is doing a sneaky FEINT, his whole "
   "upper body leaning to his left (frame right) and his wrapped left arm swung out wide to that side, the open hand grabbing at empty air, while his "
   "eyes slide sideways with a crafty challenging look, mouth closed. His right hand rests on the table near " + CUP + ". " + GROUND + " " + NOTEXT,
   [LA, S_LEI]),
 j('lei_cup.png', STYLE + "\n" + LEI + "\nUse the attached image as the exact reference for Boss Lei, his hand wraps, the teacup and the room.\n" + HQ + "\n"
   "Image: a medium close-up of Boss Lei seated, holding the small white porcelain teacup up near his chin in his wrapped right hand (thumb and "
   "fingers around the cup by its handle and body), about to sip; the saucer stays on the table. He stares past the cup at something in front of him "
   "with eyes wide in astonishment, mouth closed. " + GROUND + " " + NOTEXT, [LA, S_LEI]),
 j('guard_floor.png', STYLE + "\nUse the attached image as the exact reference for the security guard's black cargo pants and boots and the polished "
   "dark floor.\n" + HQ + "\n"
   "Image: a low close-up at floor level: the security guard's lower legs in black cargo pants and black boots standing on the polished dark-wood "
   "floor, feet apart, with reflections. The floor in front of his boots is clean and empty. Nothing else on the floor. " + NOTEXT, [GU]),
]

# ---- v2 story rebuild (Dec 25): Rex shadow, robot feed, steps outside Iron Fist, guard setup, watch tap, final stare
VI = G + 'v_int.png'; LC = G + 'lei_cup.png'
B['d'] = [
 j('boss_sky.png', STYLE + "\n"
   "Image: a moody night shot inside a luxury VIP skybox high above an EMPTY fight arena. In the foreground, seen strictly FROM BEHIND (back to the "
   "camera, we never see his face), a big broad-shouldered bald man in a dark expensive suit stands at the floor-to-ceiling glass looking down. Only "
   "the back of his shaved head (shining with a highlight), his thick neck, his shoulders and his right hand are visible. His right hand rests against "
   "the glass at shoulder height, knuckles touching it, a huge chunky gold signet ring on his ring finger catching the light (five fingers, natural "
   "pose). Below and beyond the glass: a vast dark arena with an empty octagon cage lit by a single cold spotlight, rows of empty seats fading into "
   "darkness. The skybox is dark; he is mostly a silhouette with a cold rim light. Ominous, mysterious, comedic-villain mood. " + NOTEXT),
 j('van_phone.png', STYLE + "\nUse the attached image as the exact reference for the van interior, its console desk, lighting and the sunflower seed "
   "shells.\n"
   "Image: a close-up INSERT of a black smartphone lying flat face-up on the cluttered console desk inside the surveillance van, between a keyboard "
   "edge and a coffee thermos, sunflower seed shells all around it. The phone screen is plain glowing dark grey (blank, nothing on it). Cold blue "
   "monitor light, a warm practical light above. No hands, no people. Everything flat on the desk with contact shadows. " + NOTEXT, [VI], fid='low'),
 j('ext_steps.png', STYLE + "\n" + LOGAN_T + "\n" + SIYU + "\n" + LREF + " " + SREF + "\n"
   "Image: a wide morning exterior of the Iron Fist Fitness headquarters in a gleaming high-tech Chinese city: a bold modern building of dark glass and "
   "concrete, its ground floor a glass-walled MMA gym where black heavy punching bags hang on chains inside, a large plain BLANK dark sign panel above "
   "the entrance (no lettering), wide grey stone steps leading up to tall glass doors. Logan and Siyu are walking up the steps side by side, seen from "
   "a three-quarter rear angle so we see their backs and profiles: Logan in his tan corduroy jacket and glasses, a little nervous; Siyu beside him in "
   "her camel coat holding her smartphone up in her right hand, filming him (we see the back of the phone). Feet on the steps with shadows. Clear "
   "morning light, long shadows, a few city towers behind. " + GROUND + " " + NOTEXT, [SHEET_L2, S_AIR, L_FACE]),
 j('siyu_steps.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n"
   "Image: a medium close-up (chest up) of Siyu standing on the grey stone steps outside a modern glass gym building in clear morning light, turned "
   "three-quarters toward camera-left, looking at someone just off frame left with a flat, serious, no-nonsense DEADPAN face, one eyebrow slightly "
   "raised, mouth closed. Her right hand holds her smartphone up at chest height (we see the back of the phone), fingers wrapped around it. Long "
   "chestnut hair, camel coat over a cream knit cardigan. Background: soft-focus dark glass facade with a heavy bag silhouette inside. "
   + GROUND + " " + NOTEXT, [S_AIR, S_RING]),
 j('logan_thumbs.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n"
   "Image: a medium shot (waist up) of Logan standing on the grey stone steps outside a modern glass gym building in clear morning light, facing the "
   "camera, giving a big confident THUMBS UP with his right hand at chest height (fist closed, thumb pointing straight up, correct anatomy), beaming a "
   "huge sparkly over-confident closed-mouth grin, eyes bright behind his glasses. Left arm relaxed. Background: soft-focus dark glass facade. "
   + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE]),
 j('guard_lips.png', STYLE + "\nUse the attached image as the exact reference for the security guard (same man, face, flat-top haircut, earpiece, "
   "plain black polo, same paper coffee cup) and the room.\n" + HQ + "\n"
   "Image: a medium close-up (chest up) of the security guard standing by the glass door, FROZEN mid-sip: his right hand holds the white paper coffee "
   "cup with a lid right at his lips (fingers wrapped around the cup), but he has stopped drinking, eyes bulging wide in stunned disbelief, eyebrows "
   "up, staring straight ahead. A single sweat drop on his temple. " + GROUND + " " + NOTEXT, [G + 'guard.png']),
 j('lei_watch.png', STYLE + "\n" + LEI + "\nUse the attached image as the exact reference for Boss Lei, his white hand wraps, track suit, the table and "
   "the room.\n" + HQ + "\n"
   "Image: a medium shot of Boss Lei seated at the head of the conference table, impatient: his left forearm is raised in front of his chest, showing "
   "a big chunky steel wristwatch on his left wrist just above the white hand wrap, and the index finger of his right hand taps the watch face (other "
   "fingers curled, five fingers on each hand). Stern, unimpressed look straight at the camera, mouth closed. The teacup on its saucer sits flat on "
   "the table. " + GROUND + " " + NOTEXT, [LA, S_LEI]),
 j('lei_stare.png', STYLE + "\n" + LEI + "\nUse the attached image as the exact reference for Boss Lei, his hand wraps, the teacup and the room.\n" + HQ + "\n"
   "Image: a medium close-up of Boss Lei seated at the table, leaning slightly forward, both wrapped hands resting flat on the table, staring "
   "intently at something glowing just in front of him below frame: his face is lit from below by a warm GOLD glow, eyes narrowed with sudden "
   "fascination and calculation, the faintest hint of an interested half-smile, mouth closed. The teacup on its saucer sits flat on the table. "
   + GROUND + " " + NOTEXT, [LC, S_LEI]),
]

# ---- v3 (Dec 25 round 3): the assistant + coffee slip demo, Logan finger-up, Lei frown / anime wow, Logan rising
LS = G + 'lei_stare.png'; LP = G + 'logan_pitch.png'; AW = G + 'asst_walk.png'
ASST = ("Character, Boss Lei's ASSISTANT (a new minor character): a fictional young Chinese man about 23, slim, neat short black hair with a tidy side "
        "part, eager polite face, clean-shaven. Office clothes: a crisp white long-sleeve dress shirt tucked into charcoal-grey slacks, a slim black tie, "
        "black leather shoes. Around his neck a bright RED lanyard with a plain white ID card clipped on (the card is blank, no text). ")
TRAY = "a round black serving tray, and standing upright on it ONE tall white paper coffee cup with a black plastic lid (a big venti-size cup, fully opaque)"
FLOOR = ("The room: the Iron Fist conference room seen side-on at eye level, a polished dark-wood floor gleaming with reflections running across the whole "
         "bottom third of the frame, the glass wall and glass door behind with the dusk city beyond, a black heavy punching bag hanging on a chain at "
         "far frame left, warm amber spotlights. The camera is static and wide: the full figure fits with plenty of floor around him. ")
B['e1'] = [
 j('asst_walk.png', STYLE + "\n" + ASST + "\n" + HQ + "\n" + SETREF + "\n" + FLOOR + "\n"
   "Image: a WIDE full-figure shot (head to shoes, lots of empty floor visible) of the assistant walking briskly from frame left toward frame right "
   "across the polished floor, in profile three-quarters toward the camera, mid-stride (left foot forward flat on the floor, right heel lifting). "
   "He carries " + TRAY + " balanced on his flat left palm at shoulder height, his right arm swinging naturally. Proud careful smile, eyes on the "
   "tray, mouth closed. He stands in the left-centre of the frame; the right half of the floor ahead of him is clear and empty. Contact shadow and "
   "reflection under his shoes. " + GROUND + " " + NOTEXT, [PITCH]),
 j('logan_rise.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium shot of Logan at the side of the conference table RISING from his black leather chair: half-standing, knees still bent, both "
   "palms pressed flat on the table edge pushing himself up, a small black presentation clicker held under his right thumb against the table, "
   "leaning forward with an eager determined grin, mouth closed, eyes bright behind his glasses. The chair is pushed back behind him on the floor. "
   + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, PITCH]),
 j('logan_finger.png', STYLE + "\n" + LOGAN_T + "\n" + LREF + "\n" + HQ + "\n" + SETREF + "\n"
   "Image: a medium close-up (chest up) of Logan standing in the conference room, perfectly calm and confident: his right hand raised beside his face "
   "with ONLY the index finger pointing straight up (other fingers curled, thumb tucked, correct anatomy, five fingers), a small knowing smile with the "
   "mouth closed, eyes half-lidded and steady behind his glasses, looking slightly off to frame right. Warm gold light from below on one side of his "
   "face from a hologram off-screen. " + GROUND + " " + NOTEXT, [SHEET_L2, L_FACE, PITCH]),
 j('lei_frown.png', STYLE + "\n" + LEI + "\nUse the attached image as the exact reference for Boss Lei, his hand wraps, the teacup and the room.\n" + HQ + "\n"
   "Image: a medium close-up of Boss Lei seated at the table, leaning slightly forward, both wrapped hands resting flat on the table, frowning in deep "
   "CONFUSION at something glowing just in front of him below frame: eyebrows knitted hard together, one lower than the other, forehead creased, "
   "eyes squinting, mouth closed in a puzzled flat line under the goatee. His face is lit from below by a warm GOLD glow. " + GROUND + " " + NOTEXT,
   [LS, S_LEI]),
 j('lei_wow.png', STYLE + "\n" + LEI + "\nUse the attached image as the exact reference for Boss Lei's face, goatee, track suit, gold chain and the room.\n" + HQ + "\n"
   "Image: a classic ANIME HAPPY-SURPRISED reaction close-up of Boss Lei seated at the table, upper body thrown back slightly: his eyes have gone HUGE, "
   "round and glistening with big white star-shaped sparkle highlights in them, eyebrows shot up high, mouth wide open in a delighted amazed 'O' gasp "
   "(teeth and tongue visible), pink blush on his cheeks, both wrapped hands raised beside his face with fingers spread in wonder (five fingers each). "
   "Warm gold glow on his face from below. Bright, joyful, comedic. " + GROUND + " " + NOTEXT, [LS, S_LEI]),
]
B['e2'] = [
 j('asst_slip1.png', STYLE + "\n" + ASST + "\nUse the attached image as the EXACT reference: same assistant (face, hair, white shirt, black tie, red "
   "lanyard, grey slacks), same tray and tall coffee cup, same room, SAME camera position and framing, same floor and lighting.\n" + FLOOR + "\n"
   "Image: the same wide full-figure shot one second later: the assistant SLIPS. His right foot has shot forward and up off the slick polished floor, "
   "his body tips backward in mid-air, arms flung up and out in panic, eyes wide, mouth open in a yelp. The black tray is tilting away from his left "
   "hand and the tall white coffee cup (lid still on) has flown off the tray and is tumbling in the air above and ahead of him, tilted sideways, a "
   "few brown coffee drops trailing. His left shoe is the only thing still touching the floor. Comedic, dynamic, motion lines. "
   "Correct anatomy, five fingers on every hand, exactly two arms and two legs. " + NOTEXT, [AW]),
 j('asst_slip2.png', STYLE + "\n" + ASST + "\nUse the attached image as the EXACT reference: same assistant (face, hair, white shirt, black tie, red "
   "lanyard, grey slacks), same tray and tall coffee cup, same room, SAME camera position and framing, same floor and lighting.\n" + FLOOR + "\n"
   "Image: the same wide full-figure shot, the moment after: the assistant has landed sitting on the floor, legs stretched out in front of him, "
   "leaning back on his right hand, dazed with a stunned blank look, mouth open. The empty black tray lies flat on the floor beside him. The tall white "
   "coffee cup has landed UPSIDE DOWN (lid down on the floor, base pointing up) standing on the floor about a metre ahead of his feet toward frame "
   "right, with a splash of brown coffee spread around it in a puddle. Everything rests on the floor with contact shadows. "
   "Correct anatomy, five fingers on every hand, exactly two arms and two legs. " + NOTEXT, [AW]),
]

EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line art, "
        "colours, lighting and skin tone. ")
MOUTH = {
 'pang_open': "he is talking gravely, mouth open in a medium 'ah' shape under the same thin moustache, lower teeth faintly visible, dead serious",
 'shou_open': "he is talking: his ONE mouth opens in a small 'eh' shape exactly where the closed mouth line is (the closed line becomes the upper lip edge, nothing of it remains below or above), upper teeth slightly visible, a soft lower lip; the headset microphone stays unchanged",
 'zphone_open': "he is yelling furiously, mouth open wide in an angry shouting 'ah' shape, teeth visible, snarling",
 'leia_open': "he is speaking gruffly, mouth open in a small stern 'ah' shape inside the same goatee, lower teeth faintly visible",
 'leiecu_open': "he is speaking suspiciously, mouth open in a medium 'eh' shape inside the same goatee, teeth visible",
 'zseat_open': "he is talking smugly, mouth open in a smirking 'ah' shape, upper teeth visible, corners curled up",
 'ssteps_open': "she is speaking flatly and firmly, mouth open in a small neutral 'eh' shape, no smile, deadpan",
 'thumbs_open': "he is exclaiming cheerfully, mouth open in a big confident toothy 'ah' grin, upper teeth visible, corners smiling",
 'watch_open': "he is speaking gruffly and impatiently, mouth open in a small stern 'ah' shape inside the same goatee, lower teeth faintly visible",
 'siyu_open': "she is speaking flatly, mouth open in a small neutral 'eh' shape, no smile, deadpan",
 'rise_open': "he is talking cheerfully as he pushes up from the table: mouth open mid-word in a friendly 'ah' shape, upper teeth visible, corners smiling; the nose and stubble stay unchanged",
 'pitch_open': "he is talking cheerfully and confidently, mouth open in a friendly toothy 'ah' shape, upper teeth visible, corners smiling",
 'shady_open': "he is talking slyly, mouth open in a sly sideways grinning 'eh' shape, upper teeth visible",
 'finger_open': "he is saying 'wait for it' calmly, mouth open in a small relaxed 'eh' shape, upper teeth slightly visible, faint knowing smile",
 'frown_open': "he is asking gruffly in confusion, mouth open in a small puzzled 'eh' shape inside the same goatee, lower teeth faintly visible",
 'panic_open': "he is stammering in panic, mouth open wide in a frantic 'ah' shape, teeth visible, corners pulled back",
}
OTHER = {
 'pang_look': "Change only the eyes: both eyes now glance sharply sideways toward frame RIGHT (pupils at the right corners of the eyes), same narrow serious eyelids and same eyebrows.",
 'shou_look': "Change only the eyes behind the round glasses: both eyes now glance sideways toward frame LEFT (pupils at the left corners), same eyebrows, same glasses frames.",
 'siyu_blink': "Change only the eyes: both eyes fully closed in a natural blink (soft curved closed eyelid lines with lashes), same eyebrows, same hair strands.",
}
SYM_L = " IMPORTANT: the mouth opens SYMMETRICALLY across its full width: the dark mouth interior and teeth run all the way from the left corner to the right corner, both corners equally open and at the same height, no flat closed section on either side."
SYMK = {'shou_open', 'pitch_open', 'shady_open', 'thumbs_open', 'finger_open', 'rise_open'}
def patch_jobs(keys, q='low'):
    out = []
    for k in keys:
        body = ("Change only the mouth: " + MOUTH[k] + "." + (SYM_L if k in SYMK else "") + " Same head position, same size.") if k in MOUTH else OTHER[k]
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + body + " No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
B['patches'] = patch_jobs(list(MOUTH) + list(OTHER))
B['patches3'] = patch_jobs(['pitch_open', 'shady_open', 'thumbs_open'])
B['patches4'] = patch_jobs(['finger_open', 'frown_open'])
B['patches5'] = patch_jobs(['pitch_open', 'shady_open', 'thumbs_open', 'finger_open'], 'medium')   # crisp re-do (blurry lower lip note)
B['patches6'] = patch_jobs(['shou_open'], 'medium')
B['patches7'] = patch_jobs(['rise_open'], 'medium')   # r4: 033a said in the rise pose   # r4: two-mouths fix (re-centred ellipse)
B['patches2'] = patch_jobs(['ssteps_open', 'thumbs_open', 'watch_open'])

if __name__ == '__main__':
    b = sys.argv[1]
    json.dump(B[b], open(E + f'scene3/scripts/jobs_{b}.json', 'w'), indent=1, ensure_ascii=False)
    print(b, len(B[b]))
