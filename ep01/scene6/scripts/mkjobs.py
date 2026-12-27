# Scene 6 (ep01 beats 90-99d: aftermath, pharmacy tag, van + Rex cliffhanger, end card) key drawings + mouth edits.  usage: mkjobs.py <batch> -> jobs_<batch>.json
import sys, json
E = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
G0 = E + 'gen/'; G1 = E + 'scene1/gen/'; G3 = E + 'scene3/gen/'; G4 = E + 'scene4/gen/'; G = E + 'scene6/gen/'; P = E + 'scene6/prompts/'
ns = {}
exec(open(E + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, GLASSES, SIYU, LEI = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GLASSES', 'SIYU', 'LEI'))
EYE = (" FIGHT DAMAGE (must be visible): a BLACK EYE on his LEFT eye (the eye on the VIEWER'S RIGHT when he faces the camera): a purple-blue "
       "bruise ring around that eye socket, the upper and lower lids a little puffy and swollen, the eye slightly narrower than the other; "
       "a small adhesive bandage strip on his right cheekbone. His other eye is normal.")
CALF = " A large purple-red bruise on the outside of his LEFT calf (lower leg), clearly visible."
FIGHT = (" Outfit after the fight: a fitted black short-sleeve rash guard with thin gold seam lines on the shoulders, navy-black MMA fight shorts "
         "to the knee, bare shins, black slide sandals. NO glasses (he took them off for the fight). Sweaty hair, a towel around his neck.")
JACKET = (" Outfit: his tan-brown corduroy trucker jacket with cream sherpa collar worn open over the black rash guard, navy-black fight shorts "
          "to the knee, bare shins, black slide sandals. NO glasses.")
HOME = GLASSES + (" At home: a soft grey hoodie, black shorts, bare feet. His glasses are on and the purple black eye shows around and under "
                  "the LEFT lens (viewer's right).")
LREF = "Use the attached images as the exact reference for Logan's face and hair (same character); the anime close-up is his face."
SREF = "Use the attached images as the exact reference for Siyu's face, hair and camel coat (same character)."
GYM = ("Setting: the Iron Fist gym floor at night right after a fight: a black octagon cage with padded black posts and chain-link fence, "
       "black rubber mats, heavy bags on chains, gold championship belt displays (plain plates, no lettering) on the walls, warm spotlights, "
       "gym members in black t-shirts in the soft-focus background.")
GROUND = ("Everything is grounded: feet on the floor with contact shadows, hands wrapping what they hold, nothing floating. Correct anatomy, five "
          "fingers on every hand, exactly two arms per person.")
LS = [G0 + 'sheet_logan2.png', G1 + 'logan_cash.png', G4 + 'logan_cage.png']
LH = [G0 + 'sheet_logan2.png', G1 + 'logan_cash.png']
LEIR = [G0 + 'sheet_lei.png', G4 + 'lei_cage.png']
SR = [G0 + 'key_airport.png', G1 + 'siyu_ring.png', G4 + 'siyu_cage.png']
REX = ("Character \"Rex\" (an ORIGINAL fictional character, not any real person): an American fight-league tycoon about 55, huge and broad, "
       "a shaved shiny bald head, a thick neck, a deep tan, a heavy square jaw with no beard, small black rectangular sunglasses worn indoors at "
       "night, a dark navy suit with an open-collared black shirt, a chunky gold signet ring on his right ring finger.")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
B = {}
B['a'] = [
 j('lei_laugh.png', STYLE + "\n" + LEI + "\nUse the attached images as the exact reference for Boss Lei (bald, goatee, black track jacket with red stripes, "
   "white ribbed tank, gold chain, white hand wraps).\n" + GYM + "\n"
   "Image: a medium shot of Boss Lei standing cage-side, throwing his head back in a huge delighted belly laugh, eyes squeezed shut in crescents, "
   "a big closed-mouth grin stretching his cheeks (mouth closed), both wrapped fists on his hips. Warm spotlight. " + GROUND + " " + NOTEXT, LEIR),
 j('backslap.png', STYLE + "\n" + LOGAN + EYE + FIGHT + "\n" + LEI + "\n" + LREF + " Use the attached Boss Lei images for him.\n" + GYM + "\n"
   "Image: a comedic medium-wide two-shot cage-side. Boss Lei (right) laughing, swinging his big RIGHT hand to clap Logan hard on the upper back. "
   "Logan (left) is staggering forward from the slap, knocked off balance, one foot stepping forward, eyes bugging, cheeks puffed, a pained grin. "
   "Logan exactly two arms (both flung forward for balance); Boss Lei exactly two arms (right hand on Logan's back, left fist on his hip). Four arms "
   "in total, each attached to the right shoulder. " + GROUND + " " + NOTEXT, LS[:2] + LEIR[:1]),
 j('lei_hand.png', STYLE + "\n" + LEI + "\nUse the attached images as the exact reference for Boss Lei.\n" + GYM + "\n"
   "Image: a medium shot of Boss Lei standing cage-side facing the camera, serious but pleased, holding out his big RIGHT hand toward the camera for "
   "a handshake (palm sideways, thumb up, fingers together, wrapped in a white hand wrap), his left hand relaxed at his side. A small satisfied smile, "
   "mouth closed. " + GROUND + " " + NOTEXT, LEIR),
 j('handshake.png', STYLE + "\n" + LOGAN + EYE + FIGHT + "\n" + LEI + "\n" + LREF + " Use the attached Boss Lei images for him.\n" + GYM + "\n"
   "Image: a medium two-shot in profile, cage-side: Logan (left) grabs Boss Lei's right hand with BOTH of his hands and shakes it with overly earnest, "
   "teary-eyed gratitude, leaning in, eyebrows up, eyes glistening, mouth closed in a wobbly emotional smile. Boss Lei (right) stands stiffly, his "
   "right hand clasped inside Logan's two hands, his left arm at his side, looking down at the handshake, puzzled. Logan exactly two arms, Boss Lei "
   "exactly two arms. " + GROUND + " " + NOTEXT, LS[:2] + LEIR[:1]),
 j('lei_blush.png', STYLE + "\n" + LEI + "\nUse the attached images as the exact reference for Boss Lei.\n" + GYM + "\n"
   "Image: a medium close-up of Boss Lei completely FROZEN in awkward surprise, stiff as a statue, eyes wide and blank, a small round pink blush on "
   "both cheeks, a single sweat drop, mouth a tight flat line (closed). " + NOTEXT, LEIR),
 j('siyu_cage.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n" + GYM + "\n"
   "Image: a medium close-up (chest up) of Siyu standing cage-side, turned three-quarters toward camera-left, smoothly stepping in with a calm "
   "professional deadpan face, one eyebrow slightly raised, mouth closed. She holds her smartphone at chest height in her right hand (back of the "
   "phone to us). Camel coat over cream cardigan. " + GROUND + " " + NOTEXT, SR),
 j('logan_limp.png', STYLE + "\n" + LOGAN + EYE + JACKET + CALF + "\n" + LREF + "\n"
   "Image: a medium-wide shot at dusk on the grey stone steps outside the glass-walled Iron Fist gym building: Logan limping down the steps, his "
   "weight on his right leg, the bruised left leg held stiffly, a black gym bag over his right shoulder, his left hand on the stair rail. Exhausted "
   "but happy, a hopeful hesitant face looking toward camera-right, mouth closed. Orange-purple dusk sky, warm light from the gym windows. "
   + GROUND + " " + NOTEXT, LS),
 j('siyu_phone.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n"
   "Image: a medium close-up of Siyu standing on stone steps outside a glass gym at dusk, facing the camera, holding her smartphone up toward the "
   "camera at face height with her right hand, SCREEN FACING US (the screen is plain glowing white-blue, blank, nothing on it), fingers around the "
   "phone edges, five fingers. Over the top of the phone, her deadpan face with the tiniest smug smile, mouth closed. Dusk light. "
   + GROUND + " " + NOTEXT, SR),
 j('siyu_smile.png', STYLE + "\n" + SIYU + "\n" + SREF + "\n"
   "Image: a close-up of Siyu on the steps outside the gym at dusk, three-quarter view, a perfectly deadpan face with the TINIEST hint of a proud "
   "smile at one corner of her mouth (mouth closed), eyes half-lidded, wind lifting a few strands of hair. Warm dusk light. " + NOTEXT, SR),
]
PH = ("Setting: a small bright Chinese neighbourhood pharmacy at night: a white counter with a glass top, shelves of medicine boxes behind (plain "
      "coloured boxes, no readable text), a green cross light glowing on the wall (no letters), fluorescent light.")
AYI = ("Character \"the pharmacist auntie\": a fictional Chinese woman about 60, short permed greyish-black hair, reading glasses on a beaded chain, "
       "a white pharmacist coat over a floral blouse, a sharp no-nonsense face.")
B['b'] = [
 j('pharm_wide.png', STYLE + "\n" + LOGAN + EYE + JACKET + CALF + "\n" + AYI + "\n" + LREF + "\n" + PH + "\n"
   "Image: a wide side view across the pharmacy counter. Logan (left) stands at the counter with his left leg lifted and propped up on a small stool so "
   "the purple calf bruise faces the camera, pointing down at his calf with his right index finger and smiling eagerly, mouth closed. The pharmacist "
   "auntie (right, behind the counter) has taken a big alarmed step BACK, leaning away with both palms raised, eyes wide. Logan exactly two arms, "
   "auntie exactly two arms. " + GROUND + " " + NOTEXT, LS),
 j('ayi_cu.png', STYLE + "\n" + AYI + "\n" + PH + "\n"
   "Image: a medium close-up of the pharmacist auntie behind the counter, peering over her reading glasses with a flat, deeply unimpressed, patient "
   "teacher expression, one eyebrow raised, mouth closed. Her right hand holds up a blue gel ice pack (no writing). " + GROUND + " " + NOTEXT),
 j('logan_ice.png', STYLE + "\n" + LOGAN + EYE + JACKET + CALF + "\n" + LREF + "\n" + PH + "\n"
   "Image: a medium shot of Logan by the pharmacy's glass door, limping out, proudly holding up a clear plastic bag of ice cubes in his right hand, "
   "his left thumb up, a huge proud closed-mouth grin, chest out. " + GROUND + " " + NOTEXT, LS),
]
B['c'] = [
 j('rex_screens.png', STYLE + "\n" + REX + "\n"
   "Image: night inside a dark luxury VIP skybox high above an empty fight arena. Seen strictly FROM BEHIND (back of his shaved head, broad shoulders), "
   "the man sits in a big leather armchair facing a WALL OF NINE large screens arranged in a 3x3 grid; every screen is plain glowing blue-white and "
   "BLANK (nothing on them). Screen glow outlines him. His right hand rests on the armrest holding a small remote, the gold ring catching the light. "
   "Ominous, mysterious. " + NOTEXT, [G3 + 'boss_sky.png'], fid='low'),
 j('rex_face.png', STYLE + "\n" + REX + "\nThe attached image shows the same man from behind and his skybox; now we see his face for the first time.\n"
   "Image: a slow dramatic medium close-up FROM THE FRONT: the bald tycoon leaning forward in his armchair in the dark skybox, his face lit only by "
   "cold blue-white screen glow from below and the front, small black sunglasses reflecting two tiny glowing screens, and a HUGE wide confident "
   "predatory grin with the mouth closed (lips stretched wide, no teeth). His right hand with the gold signet ring is raised, fingers steepled with "
   "his left hand under his chin. Menacing, charismatic, comedic-villain. " + NOTEXT, [G3 + 'boss_sky.png'], fid='low'),
]
APT = ("Setting: Logan's tiny rented studio apartment in a Chinese city at 2 a.m.: a narrow room, a small desk with a laptop and a glowing palm-sized "
       "gold paper-lantern-shaped device, instant noodle cups, a single desk lamp, a window with distant city lights, cool blue night shadows.")
B['d'] = [
 j('apt_desk.png', STYLE + "\n" + LOGAN + EYE + HOME + CALF + "\n" + LREF + "\nProp: use the attached product image for the glowing Lantern device on the desk.\n"
   + APT + "\n"
   "Image: a medium-wide shot of Logan sitting at the desk at 2 a.m., typing on the laptop, face lit by the screen and the warm gold glow of the "
   "Lantern device, focused and tired. His bruised left leg is stretched out and resting on a second chair with a blue ice pack wrapped on the calf. "
   + GROUND + " " + NOTEXT, LH + [G0 + 'prop_lantern.png']),
 j('apt_door.png', STYLE + "\n" + LOGAN + EYE + HOME + CALF + "\n" + LREF + "\n"
   "Image: a moody medium shot from inside the apartment: Logan standing in his open front doorway at 2 a.m., in profile facing frame right, holding a "
   "flat GOLD envelope in his right hand and a cheap plain baseball cap (no logo) in his left hand, slowly turning his head to look down a long, dark, "
   "empty apartment hallway that recedes to frame right, lit by one flickering fluorescent tube. Uneasy, wary expression, mouth closed. "
   + GROUND + " " + NOTEXT, LH),
 j('mat_insert.png', STYLE + "\n"
   "Image: a top-down close-up INSERT of a worn doormat outside an apartment door at night, cold hallway light: lying flat on the mat, a thick "
   "matte GOLD envelope with a black wax seal in the middle (the seal is blank, no letters) and, beside it, a cheap plain red baseball cap (no logo, "
   "no writing). Bare toes at the bottom edge of the frame. Everything flat on the mat with soft shadows. " + NOTEXT),
]
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners open equally, no flat closed section on either side.")
MOUTH = {}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        open(P + k + '.txt', 'w').write(STYLE + "\n" + EDIT + "Change only the mouth: " + MOUTH[k] + "." + SYM + " Same head position, same size. No text.")
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
if __name__ == '__main__':
    b = sys.argv[1]
    if b in B: jobs = B[b]
    else:
        exec(open(E + 'scene6/scripts/mouths.py').read()); jobs = patch_jobs(b.split(','))
    json.dump(jobs, open(E + f'scene6/scripts/jobs_{b if b in B else "patches"}.json', 'w'), indent=1, ensure_ascii=False)
    print(b, len(jobs))
