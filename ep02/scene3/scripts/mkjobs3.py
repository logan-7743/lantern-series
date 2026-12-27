# Ep02 scene 3 ("Rex at the door") keys + mouth edits.  usage: mkjobs3.py <batch | key,key | patchkey,patchkey> [quality]
import sys, json
S1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/'
S3 = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene3/'
exec(open(S3 + 'scripts/mkjobs_base.py').read().split("\nK = {}")[0])
S = S3; G = S + 'gen/'; P = S + 'prompts/'; GS1 = S1 + 'gen/'; G3 = E1 + 'scene3/gen/'
SHEET = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/ref/logan_ep02_outfit.png'
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
OUTFIT = (" EPISODE 2 OUTFIT (identical in every image): a plain BLACK pullover HOODIE (hood down, no logo, no print, no zip, black drawstrings), plain BLACK "
          "SWEATPANTS whose cuffs are TUCKED INTO his socks like a wrestler: light-GREY crew SOCKS pulled up over the bottom of the pant legs to mid-shin; "
          "plain WHITE running shoes with NO stripes and NO logos; a plain mid-GREY baseball CAP worn forward (curved brim, no logo, no writing, nothing "
          "stuck on it), his short dark-blond hair showing at the sides. His thin dark rectangular GLASSES are ON under the cap brim, and BOTH eyes are "
          "clearly visible under the brim. No headphones, no jewellery.")
LG3 = LOGAN + EYE + OUTFIT
SREFL = ("The attached character sheet shows Logan's exact Episode 2 look (face, grey cap, glasses, black eye, bandage, black hoodie, black sweatpants "
         "tucked into grey socks, plain white shoes): keep all of it identical.")
PACK = " He carries a plain black BACKPACK slung over his RIGHT shoulder only (the strap is on the VIEWER'S LEFT side of his chest)."
NOPACK = " He carries NO bag and NO backpack; no strap on either shoulder."
REX = ("Character \"Rex\" (an ORIGINAL fictional cartoon character, not any real person): an American fight-league tycoon about 55, huge and broad, a "
       "shaved shiny bald head, a thick neck, a deep tan, a heavy square jaw with no beard, small black rectangular SUNGLASSES that hide his eyes (worn "
       "indoors at night), a very dark navy-black suit with an open-collared black shirt, no tie, a chunky gold signet ring on his right ring finger. A "
       "charming, pushy, comedic salesman type with a HUGE wide grin.")
RREF = "The attached close-up shows Rex's exact design (same bald head, same small black sunglasses, same jaw and grin, same dark suit and gold ring): keep him identical."
HALL = ("Setting: the long narrow corridor outside Logan's apartment in an old Chinese apartment block at NIGHT, the same corridor as in the attached "
        "doorway image: dark teal-grey walls, a row of plain dark wooden apartment doors, a glossy dark floor, one bare fluorescent tube on the ceiling "
        "giving weak cold light, deep blue shadows.")
HALLBG = ("Background: the same dim apartment corridor at night in soft focus: dark teal-grey walls, plain dark wooden doors, a glossy dark floor, one "
          "weak cold fluorescent tube, deep blue shadows.")
APTN = ("Setting: Logan's tiny rented studio apartment at NIGHT, the same room as in the attached night-time desk image: a small dark-wood desk against "
        "the left wall with a black articulated desk lamp switched ON (a warm pool of light), a closed silver laptop and stacked orange instant-noodle "
        "cups; dark metal folding chairs; a window with grey curtains showing night apartment towers with small lit windows; an unmade bed; cool blue "
        "night shadows.")
DESKBG = ("Background (soft focus): the left side of Logan's small studio apartment at night: the dark-wood desk against the wall with the black desk lamp "
          "switched on (warm light), stacked orange instant-noodle cups, cool blue night shadows.")
WINBG = ("Background (soft focus): the right side of Logan's small studio apartment at night: a window with grey curtains and night apartment towers with "
         "small lit windows, a kitchenette shelf, cool blue shadows, a little warm lamp light from the left.")
ENVT = "the thick matte GOLD envelope with a round black wax seal (the seal is blank, no letters)"
PUCK = "the palm-sized ribbed gold paper-lantern-shaped device (softly glowing warm gold, black cap and base)"
SLIP = "a small pale-cream rectangular paper slip, the size and shape of a bank cheque, completely BLANK (nothing printed or written on it)"
SEATED = ("Rex is SITTING on Logan's small dark metal folding chair beside the desk (the desk is on the left of the frame behind him), his big body "
          "turned toward camera-right; the chair is comically small for him.")
K = {}
OF = SHEET; AD = G6 + 'apt_door.png'; DK = G6 + 'apt_desk.png'; RF = G6 + 'rex_face.png'; PL = G0 + 'prop_lantern.png'
# ---------------------------------------------------------------- hallway
K['hall_walk'] = j('hall_walk.png', STYLE + "\n" + LG3 + "\n" + SREFL + "\n" + HALL + "\n"
   "Image: a full-body shot, camera at chest height looking down the corridor: Logan TRUDGES toward the camera, exhausted after a very long day: "
   "shoulders slumped, head a little low, eyelids heavy, mouth closed, arms hanging, mid-step. He is on the left-centre of the frame and fills about "
   "three quarters of the frame height, head to shoes fully inside the frame, the grey socks pulled over his tucked-in black pant cuffs clearly visible. "
   "A plain black BACKPACK hangs from his RIGHT shoulder by one strap (the strap on the viewer's left), the bag hanging beside his right hip; its top "
   "zip is half open and a soft warm GOLD glow leaks out of the opening (a small lamp inside). The top of his grey cap is plain and clean with empty "
   "wall behind it. The corridor stretches away behind him. Logan has exactly two arms and two legs. " + GROUND + " " + NOTEXT, [OF, AD])
K['rex_sil'] = j('rex_sil.png', STYLE + "\n" + REX + "\n" + HALL + "\n"
   "Image: looking down the dim corridor from a walker's eye level. On the RIGHT side, beside a plain dark wooden apartment door, a very big broad "
   "man LEANS one shoulder against the wall with his arms folded, waiting. He is almost a pure dark SILHOUETTE against the weak tube light behind "
   "him: the round outline of a bald head, big suit shoulders, and only two tiny cold glints on a pair of small sunglasses and the faint pale curve of "
   "a wide grin. Mysterious and a little funny. The left half of the frame is empty corridor. One person only, two arms. " + NOTEXT, [AD, RF])
K['rex_arms'] = j('rex_arms.png', STYLE + "\n" + REX + "\n" + RREF + "\n" + HALLBG + "\n"
   "Image: a medium shot (waist up) of Rex in the corridor, placed on the RIGHT half of the frame, facing the camera: he has stepped out of the shadow "
   "with BOTH arms spread wide open in a big showman's welcome, palms open, head tilted, a HUGE wide friendly closed-mouth grin (lips together, "
   "stretched wide, no teeth). Cold tube light on his bald head, sunglasses on. The LEFT third of the frame is empty dark corridor. Rex has exactly "
   "two arms, five fingers on each hand. " + GROUND + " " + NOTEXT, [RF, AD])
K['rex_door'] = j('rex_door.png', STYLE + "\n" + REX + "\nThe first attached image shows this apartment's front door and the corridor outside; the second "
   "shows Rex from behind (same bald head, same broad shoulders and dark suit).\n"
   "Image: a medium shot from INSIDE the apartment at night, looking at the open front doorway: Rex is walking OUT through the doorway into the dim "
   "corridor with his broad BACK to the camera (we do not see his face), filling most of the door frame; his RIGHT hand is raised lazily beside his "
   "shoulder in a small goodbye wave without looking back, the gold signet ring catching the light. Warm lamp light on his back from the room, cold "
   "tube light in the corridor beyond. Rex has exactly two arms. " + GROUND + " " + NOTEXT, [AD, G6 + 'rex_screens.png'])
K['spies'] = j('spies.png', STYLE + "\n" + ns['DUO'] + "\nThe first attached image shows Fat Bro and Thin Bro exactly (same faces, hair, glasses, navy overalls, "
   "headsets): keep them identical. The second attached image shows the corridor.\n" + HALL + "\n"
   "Image: a comedic shot looking down the corridor. In the right foreground, seen from BEHIND and cropped at the shoulders, a huge bald man in a dark "
   "suit walks away from the camera down the corridor (back of his bald head and broad back only, no face). At a corner on the LEFT side, a few "
   "metres ahead, the two spies PEEK around the edge of the wall, only their heads and gripping fingers showing, one head stacked above the other: "
   "FAT BRO's round head below, THIN BRO's head with big round glasses above, both watching the big man with wide nervous eyes, mouths closed. No "
   "sunflower seeds, no clipboard in this image. " + NOTEXT, [G3 + 'v_int.png', AD])
# ---------------------------------------------------------------- apartment (no Logan)
K['rex_tear'] = j('rex_tear.png', STYLE + "\nThe attached image shows the exact gold envelope with its black wax seal.\n"
   "Image: a dynamic close-up at a dark-wood desk at night, warm desk-lamp light: a big man's two large tanned hands (very dark navy-black suit "
   "sleeves, black shirt cuffs, a chunky gold signet ring on the RIGHT ring finger) TEARING the short end of " + ENVT + " open in one confident rip: "
   "the left hand grips the envelope, the right hand has ripped a strip off its end and pulls it away to the right, small gold paper scraps flying. "
   "The black wax seal is visible on the envelope. Blurred night apartment behind. Exactly two hands, five fingers on each. " + NOTEXT, [GS1 + 'env_cu.png'])
K['rex_sit'] = j('rex_sit.png', STYLE + "\n" + REX + "\n" + RREF + "\n" + APTN + "\n"
   "Image: a medium shot (knees up). " + SEATED + " He leans back like he owns the place, legs apart, his LEFT elbow resting on the desk, his RIGHT "
   "hand open in the air in front of him in a smooth 'let me explain' salesman gesture, a HUGE wide confident closed-mouth grin (lips together, no "
   "teeth), sunglasses on. On the desk beside his elbow lies the gold envelope, now TORN OPEN at one end, and the lamp shines warm light on his bald "
   "head. The right third of the frame is empty dim room. Rex has exactly two arms, five fingers on each hand. " + GROUND + " " + NOTEXT, [RF, DK])
K['puck_set'] = j('puck_set.png', STYLE + "\nProp: use the first attached product image for the glowing Lantern device exactly. The second attached image shows the desk.\n"
   "Image: a close-up INSERT, three-quarter view from above, of the dark-wood desk at night in warm desk-lamp light: a young man's RIGHT hand in a "
   "plain BLACK hoodie sleeve is SETTING " + PUCK + " down on the desk, fingers still wrapped around its sides, the device's base just touching the "
   "wood, its glow lighting his fingers. Next to it on the desk lies a thick matte gold envelope, TORN OPEN at one short end, with a round blank black "
   "wax seal. Soft shadows, everything flat on the desk. Five fingers. " + NOTEXT, [PL, DK])
K['rex_scan'] = j('rex_scan.png', STYLE + "\n" + REX + "\n" + RREF + "\n" + DESKBG + "\n"
   "Image: a straight-on, centred close-up portrait (head and shoulders) of Rex sitting in the apartment, looking straight into the camera with his "
   "HUGE wide closed-mouth grin (lips together, stretched wide, no teeth), sunglasses on, warm lamp light from the left on his bald head, cool blue "
   "shadow on the right. Even framing with some empty background above his head and in both top corners. " + NOTEXT, [RF])
K['apt_in'] = j('apt_in.png', STYLE + "\n" + REX + "\n" + RREF + "\n" + LG3 + PACK + "\n" + SREFL + "\n" + APTN + "\n"
   "Image: a wide shot of the whole room, the same camera angle as the attached night-time desk image. On the LEFT, Rex stands at the desk, seen in "
   "three-quarter view from the side, bending slightly as his RIGHT hand picks " + ENVT + ", still SEALED, up off the desk; he grins. There is NO "
   "lantern device on the desk (only the lamp, the closed laptop, the noodle cups and the envelope). In the BACKGROUND on the right, the apartment's "
   "front door stands open and Logan stands frozen in the doorway, small in the frame, full body, staring at the big man, mouth closed, one hand still "
   "on the door handle, the black backpack on his right shoulder. Two people only; each has exactly two arms. " + GROUND + " " + NOTEXT, [DK, RF, OF])
K['logan_flat'] = j('logan_flat.png', STYLE + "\n" + LG3 + NOPACK + "\n" + SREFL + "\n" + WINBG + "\n"
   "Image: a medium close-up (chest up) of Logan STANDING in his apartment at night, his body turned three-quarters toward camera-LEFT, looking at "
   "someone off-frame to the left with a completely FLAT, unimpressed, deadpan stare: eyebrows level, eyelids half lowered, mouth CLOSED in a small "
   "straight line. Arms down at his sides. Both eyes visible under the cap brim, the black eye on HIS LEFT eye (viewer's right), the bandage on his "
   "left cheek. Warm lamp light on his face from the left. Logan has exactly two arms. " + GROUND + " " + NOTEXT, [OF, DK])
# ---------------------------------------------------------------- batch b (need batch-a keys as references)
HS = G + 'hall_walk.png'; RA = G + 'rex_arms.png'; RS = G + 'rex_sit.png'; LF = G + 'logan_flat.png'; PS = G + 'puck_set.png'
K['hall_stop'] = j('hall_stop.png', STYLE + "\n" + LG3 + PACK + "\n" + SREFL + " The second attached image shows him in this corridor a second earlier.\n" + HALLBG + "\n"
   "Image: a medium close-up (chest up) of Logan in the corridor, facing the camera, FROZEN mid-step: he has just noticed someone ahead. His eyes are "
   "wide open, looking past the camera toward the upper right, eyebrows raised, mouth CLOSED in a small tight line, shoulders stiff. Both eyes clearly "
   "visible under the cap brim, the black eye on HIS LEFT eye (viewer's right), the bandage on his left cheek. The backpack strap crosses his right "
   "shoulder (viewer's left). The top of his grey cap is plain and clean, with empty wall above it. Logan has exactly two arms. " + NOTEXT, [OF, HS])
K['cap_touch'] = j('cap_touch.png', STYLE + "\n" + LG3 + PACK + "\n" + SREFL + " The second attached image shows him in this corridor.\n" + HALLBG + "\n"
   "Image: a close-up (head and shoulders) of Logan in the corridor, facing the camera. His RIGHT hand (on the viewer's LEFT side of the frame) has "
   "come up slowly and its fingertips are touching the edge of the grey cap's brim; his eyes are rolled UP toward the brim, eyebrows knitted, slowly "
   "realising something, mouth CLOSED in a small uneasy line. The hand does not cover his face. Both eyes clearly visible under the brim, the black eye "
   "on HIS LEFT eye (viewer's right), the bandage on his left cheek. The backpack strap is on his right shoulder (viewer's left). Five fingers. "
   + NOTEXT, [OF, HS])
K['rex_keys'] = j('rex_keys.png', STYLE + "\n" + REX + "\n" + RREF + " The second attached image shows him in this corridor a moment earlier.\n" + HALLBG + "\n"
   "Image: a medium close-up (chest up) of Rex in the corridor, facing the camera, casually holding up a big steel RING of many old door keys beside "
   "his face, pinched between the thumb and forefinger of his RIGHT hand so the keys dangle and jingle; his other arm is down. A smug, pleased, wide "
   "closed-mouth grin (lips together, no teeth), sunglasses on. The keys do not cover his mouth. Rex has exactly two arms, five fingers. " + NOTEXT, [RF, RA])
K['rex_point'] = j('rex_point.png', STYLE + "\n" + REX + "\n" + RREF + " The second attached image shows him in this corridor a moment earlier.\n" + HALLBG + "\n"
   "Image: a close-up (head and shoulders) of Rex ALONE in the corridor (no other person anywhere in the frame, no foreground shoulder or head), "
   "facing the camera and leaning in a little, POINTING with the index finger of his LEFT hand (on the viewer's RIGHT side of the frame) up toward the "
   "top of the frame, as if pointing at a cap on the viewer's own head. His left hand is completely BARE: no ring, no jewellery on it (his ring is on "
   "the other hand, which is out of frame). Head tilted, amused, a wide closed-mouth grin (lips together, no teeth), sunglasses on. The finger does "
   "not cover his mouth. One person only, five fingers. " + NOTEXT, [RF, RA])
K['puck_tap'] = j('puck_tap.png', STYLE + "\nProp: use the first attached product image for the glowing Lantern device exactly. The second attached image shows "
   "this desk, the device and the torn envelope a moment earlier.\n"
   "Image: a close-up INSERT of the same dark-wood desk at night, warm desk-lamp light: " + PUCK + " stands on the desk, and a big man's large tanned "
   "RIGHT hand (very dark navy-black suit sleeve, black shirt cuff, a chunky gold signet ring on the ring finger) reaches in from the LEFT and TAPS "
   "the top of the device with the tip of its thick index finger, the other fingers curled. The torn-open gold envelope lies beside the device. One "
   "hand only, five fingers. " + NOTEXT, [PL, PS])
K['cheque_slide'] = j('cheque_slide.png', STYLE + "\nThe attached image shows this desk, the glowing lantern device and the torn envelope.\n"
   "Image: a close-up INSERT, three-quarter view from above, of the same dark-wood desk at night in warm desk-lamp light: a big man's large tanned "
   "RIGHT hand (very dark navy-black suit sleeve, black shirt cuff, a chunky gold signet ring on the ring finger) presses two fingertips on " + SLIP +
   " and SLIDES it flat across the desk toward the lower right of the frame. The slip lies flat on the wood, in the centre of the frame, about one "
   "third of the frame wide. The glowing gold lantern device stands at the top-left edge of the frame. One hand only, five fingers. " + NOTEXT, [PS])
K['rex_thumb'] = j('rex_thumb.png', STYLE + "\n" + REX + "\n" + RREF + " The second attached image shows him sitting in this room a moment earlier (same chair, desk, lamp).\n" + DESKBG + "\n"
   "Image: a medium close-up (chest up). " + SEATED + " He is VERY proud of himself: chest out, chin up, his RIGHT hand giving a big THUMBS-UP beside "
   "his shoulder, a HUGE wide closed-mouth grin (lips together, stretched wide, no teeth), sunglasses on. The thumb does not cover his mouth. Rex has "
   "exactly two arms, five fingers on each hand. " + NOTEXT, [RF, RS])
K['rex_blank'] = j('rex_blank.png', STYLE + "\n" + REX + "\n" + RREF + " The second attached image shows him sitting in this room a moment earlier.\n" + DESKBG + "\n"
   "Image: a close-up (head and shoulders) of Rex in the chair, caught off guard: he has just been CORRECTED. His big grin is FROZEN and stiff, lips "
   "together, one eyebrow raised high above the sunglasses, the sunglasses slipped a little way down his nose (his eyes still hidden), one small sweat "
   "drop on his bald temple. Comedic. " + NOTEXT, [RF, RS])
K['rex_and'] = j('rex_and.png', STYLE + "\n" + REX + "\n" + RREF + " The second attached image shows him sitting in this room a moment earlier (same chair, desk, lamp).\n" + DESKBG + "\n"
   "Image: a medium close-up (chest up). " + SEATED + " He leans forward, delighted, as if announcing a wonderful bonus, POINTING with his RIGHT index "
   "finger up toward the upper right of the frame (at a cap on the head of someone standing off-frame), eyebrows raised above the sunglasses, his "
   "mouth OPEN mid-word in a huge happy grin showing his white upper teeth. The finger does not cover his mouth. Rex has exactly two arms, five "
   "fingers on each hand. " + NOTEXT, [RF, RS])
K['rex_cold'] = j('rex_cold.png', STYLE + "\n" + REX + "\n" + RREF + " The second attached image shows him in this room a moment earlier (same desk, lamp, chair).\n" + DESKBG + "\n"
   "Image: a medium shot (waist up) from a slightly LOW camera angle: Rex has STOOD UP from the little chair and stands tall beside the desk, body "
   "turned toward camera-right, calmly buttoning his suit jacket with one hand. His grin is completely GONE: his mouth is CLOSED in a flat, serious, "
   "businesslike line, jaw set, sunglasses on, looking down toward the right. Half his face is in cool shadow. The empty folding chair is behind "
   "him. Rex has exactly two arms, five fingers. " + GROUND + " " + NOTEXT, [RF, RS])
K['logan_correct'] = j('logan_correct.png', STYLE + "\n" + LG3 + NOPACK + "\n" + SREFL + " The second attached image shows him standing in this spot a moment earlier (same background and light).\n" + WINBG + "\n"
   "Image: a medium close-up (chest up) of Logan standing in his apartment at night, body turned three-quarters toward camera-LEFT, looking at someone "
   "off-frame to the left. For once HE is the teacher: his RIGHT index finger is raised beside his shoulder in a gentle 'actually...' correcting "
   "gesture, eyebrows up, a small PROUD closed-mouth smile (lips together). The finger does not cover his face. Both eyes visible under the cap brim, "
   "the black eye on HIS LEFT eye (viewer's right), the bandage on his left cheek. Logan has exactly two arms, five fingers. " + NOTEXT, [OF, LF])
K['logan_cheque'] = j('logan_cheque.png', STYLE + "\n" + LG3 + NOPACK + "\n" + SREFL + " The second attached image shows him standing in this spot a moment earlier (same background and light).\n" + WINBG + "\n"
   "Image: a medium close-up (chest up) of Logan standing in his apartment at night, holding " + SLIP + " up in front of his chest with BOTH hands, "
   "pinched at its two short ends; we see the slip's blank BACK. He stares down at it, doing the sums in his head, deadpan and unconvinced: one "
   "eyebrow raised, mouth CLOSED in a flat line. The slip does not cover his mouth. Both eyes visible under the cap brim, the black eye on HIS LEFT eye "
   "(viewer's right), the bandage on his left cheek. Logan has exactly two arms, five fingers on each hand. " + NOTEXT, [OF, LF])
K['logan_point'] = j('logan_point.png', STYLE + "\n" + LG3 + NOPACK + "\n" + SREFL + " The second attached image shows him standing in this spot a moment earlier (same background and light).\n" + WINBG + "\n"
   "Image: a medium shot (waist up) of Logan standing TALL in his apartment at night, chest out, chin up, body turned three-quarters toward camera-LEFT, "
   "his RIGHT arm stretched straight out toward the LEFT edge of the frame, index finger POINTING firmly at someone off-frame to the left; his left "
   "hand is a fist at his side. Brave, determined, a little nervous: eyebrows set, mouth CLOSED in a firm line. The arm does not cover his face. Both "
   "eyes visible under the cap brim, the black eye on HIS LEFT eye (viewer's right), the bandage on his left cheek. Logan has exactly two arms, five "
   "fingers. " + NOTEXT, [OF, LF])
K['logan_capoff'] = j('logan_capoff.png', STYLE + "\n" + LG3.replace('worn forward', 'which in THIS image he has TAKEN OFF and holds in his hands') + NOPACK + "\n" + SREFL +
   " The second attached image shows him standing in this spot a moment earlier (same background and light).\n" + WINBG + "\n"
   "Image: a medium close-up (chest up) of Logan standing in his apartment at night, facing the camera. He has taken the grey cap OFF: his short "
   "dark-blond hair is flattened and messy from the cap, and he holds the plain grey cap in BOTH hands in front of his chest, looking DOWN at it with "
   "a worried, sinking expression: eyebrows pinched up, mouth CLOSED in a small uneasy line. His head is BARE (no cap on his head). Glasses on, the "
   "black eye on HIS LEFT eye (viewer's right), the bandage on his left cheek. The cap does not cover his mouth. Logan has exactly two arms, five "
   "fingers on each hand. " + NOTEXT, [OF, LF])
K['phone_desk'] = j('phone_desk.png', STYLE + "\nThe attached image shows this desk, the glowing lantern device and the torn envelope.\n"
   "Image: a close-up INSERT looking almost straight DOWN at the same dark-wood desk at night, warm desk-lamp light: a modern black smartphone lies "
   "flat on the desk, screen up, upright in the frame, filling about two-thirds of the frame height, on the LEFT-centre of the frame; its SCREEN is a "
   "large clean rectangle, completely BLANK, plain flat dark charcoal grey, switched off (no icons, no reflections). To the RIGHT of the phone lies "
   + SLIP + ", flat on the desk, landscape, square to the frame. The glowing gold lantern device stands at the top-right corner of the frame. No "
   "hands. " + NOTEXT, [PS])
K['cap_pov'] = j('cap_pov.png', STYLE + "\nThe attached image shows the young man, his black hoodie sleeves and the exact plain grey cap he is holding.\n"
   "Image: a close-up from his own point of view, looking DOWN at his two hands (plain black hoodie sleeves) holding the plain mid-GREY baseball cap "
   "by its brim and back, the cap's crown facing up toward us, plain fabric with NO logo and NO writing. Below and behind the cap, the dark wooden "
   "floor of the apartment, softly blurred, with a little warm lamp light. The upper third of the frame is calm and dark. Exactly two hands, five "
   "fingers on each. " + NOTEXT, [G + 'logan_capoff.png'])
BATCH = {'a': ['hall_walk', 'rex_sil', 'rex_arms', 'rex_door', 'spies', 'rex_tear', 'rex_sit', 'puck_set', 'rex_scan', 'apt_in', 'logan_flat'],
         'b': ['hall_stop', 'cap_touch', 'rex_keys', 'rex_point', 'puck_tap', 'cheque_slide', 'rex_thumb', 'rex_blank', 'rex_and', 'rex_cold',
               'logan_correct', 'logan_cheque', 'logan_point', 'logan_capoff', 'phone_desk'],
         'c': ['cap_pov']}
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
    elif all(k in K for k in b.split(',')):
        jobs = [dict(K[k], quality=q) for k in b.split(',')]; name = 'redo'
    else:
        exec(open(S + 'scripts/mouths3.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
