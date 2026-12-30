# Ep06 scene 8 (星期天, the closing tag) key drawings.  usage: mkjobs8.py key,key,...  -> scripts/jobs_<first>.json
# Character wording from ep06/ref/scripts/mkjobs.py, ep05/ref/scripts/mkjobs.py and ep01/scripts/mkjobs.py.  Only drawn sheets are attached; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep06/scene8/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep06/ref/'
ns = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, SIYU = ns['STYLE'], ns['NOTEXT'], ns['LOGAN'], ns['SIYU']
RF = {'logan': REF + 'logan_ep06_noglasses.png', 'glasses': REF + 'lantern_glasses.png', 'set': REF + 'set_train.png', 'bai': REF + 'baishifu.png', 'att': REF + 'attendant.png',
      'siyu': REF + 'siyu_phone.png', 'luye': REF + 'luye.png', 'spies5': R + 'ep05/scene1/gen/spies.png', 'spysheet': REF + 'spies_ep05.png', 'ring': REF + 'props_ep05.png'}
K = {}
GROUND = "Correct anatomy, five fingers on every visible hand, hands wrap what they hold, nothing floats, feet planted with contact shadows. Same clean line and flat cel shading as the character sheets. "
def k(name, prompt, refs=(), size='1536x1024'):
    txt = STYLE + "\n" + prompt + "\n" + GROUND + NOTEXT
    d = {'out': G + name + '.png', 'prompt': '@' + P + name + '.txt', 'size': size, 'quality': 'medium', '_txt': txt}
    if refs: d['refs'] = [RF.get(r, G + r + '.png') for r in refs]; d['fidelity'] = 'high'
    K[name] = d
CAR = ("Setting: an old Chinese HARD-SEAT train carriage, at NIGHT: cream-grey walls, dark-BLUE bench seats with white headrest covers, steel luggage racks crammed with striped bags, blue curtains beside BLACK night "
       "windows, dim green-white tube light, a narrow aisle down the middle to a grey end door. The carriage is PACKED: every seat is taken by ordinary Chinese passengers in dark winter jackets, nearly all asleep; none is blond, none wears a camel "
       "coat, a uniform, overalls or an indigo jacket. Tired, quiet, late. ")
LG = LOGAN + " He wears a tan-BROWN CORDUROY jacket with a CREAM fleece collar, open, over a plain BLACK t-shirt, brown belt, blue jeans, white sneakers. No bag, no hat. "
MARK = ("He WEARS the thin DARK-GREY rectangular GLASSES of the glasses image; his grey-blue eyes are open NORMALLY, tired, NOT squinting. On HIS LEFT cheek there is ONE small flat soft-edged RED SLAP PRINT of four short fingers side by side, "
        "half the size of a human hand, skin NOT broken, NOT scratches, no blood; his other cheek is clean. In the CENTRE of his forehead just under the hairline there is ONE round red LUMP, walnut-sized. No tape on his nose, clean-shaven. ")
FRONT = ("In this front view the slap print is on the VIEWER'S RIGHT side of his face, and the ONE tiny ribbed GOLD barrel on his glasses shows just outside the frame corner on the VIEWER'S LEFT; nothing gold on the viewer's right. ")
BAI = ("MASTER BAI exactly as in his sheet: a lean, wiry 68-year-old Chinese man, iron-GREY hair in ONE tight TOPKNOT with ONE dark-brown wooden hair stick lying sideways through it (exactly one stick, it stays there), thick jet-BLACK dyed eyebrows, a "
       "short grey CHIN TUFT, NO moustache, faded INDIGO-blue padded jacket with cloth knot buttons and rolled sleeves, loose mid-GREY trousers, a BLACK knee brace over the trousers on EACH knee, white canvas slip-ons, a dented steel THERMOS on a thin "
       "cord at his LEFT hip. ")
STANCE = ("He is ASLEEP ON HIS FEET in a PERFECT kung-fu HORSE STANCE: feet planted flat TWICE shoulder width apart, toes forward, knees bent wide over the feet so that both THIGHS are nearly LEVEL with the floor, hips low as if sitting on an invisible "
          "chair, back perfectly UPRIGHT, both arms FOLDED across his chest, eyes CLOSED, face smooth and peaceful. It looks as comfortable as an armchair. Nothing is under him: no stool, no seat. ")
SY = SIYU + "Keep her identical to her image; ignore the building and the bright phone there. "
SPIES = ("The FAT SPY: shaved head, thin moustache, a white plaster on his nose, navy-blue overalls. The THIN SPY: messy black hair, thin round wire glasses sitting slightly bent, navy-blue overalls. ")
LY = ("LU YE exactly as in his image: a small lean 24-year-old Chinese fighter, spiky SILVER-WHITE hair with black shaved sides, one slit in his LEFT eyebrow, a small hoop in his LEFT ear, glossy WHITE track jacket with MINT-GREEN shoulders open over a "
      "black top, mint-green track trousers, white trainers, thin silver chain. NO grin: his mouth is closed and flat, his face serious and still. ")
GYM = ("Setting: a closed MMA gym in the middle of the night, almost completely DARK, deep blue-black shadows, only a faint cold blue light from high windows. ")

k('wide', "The FIRST image shows the carriage and Master Bai asleep in his stance: keep the carriage, the light, the man and his pose identical, but seen from further away. " + CAR + LG + MARK + SY + BAI + "\nImage: a WIDE shot down the aisle, the same view as the set image. In the MIDDLE of the aisle, a little right of the picture's centre and a few rows away, facing us, whole body visible from topknot to shoes: MASTER BAI. " + STANCE +
  "He fills the aisle from seat to seat. In the nearest LEFT bay SIYU sits in the window seat, looking down at the phone in her hands. LOGAN stands in the aisle beside her bay at the LEFT of the frame, nearer to us, seen three-quarter from the front, body turned toward the right, one hand (HIS LEFT) on the seat back, "
  "looking over at the old man; he does not hide the old man. Exactly one blond man, one woman in a camel coat, one old man in the stance.", ['stance', 'logan', 'siyu'])
k('stance', CAR + BAI + "\nImage: straight down the middle of the aisle at chest height, FRONT view, full body: MASTER BAI stands in the CENTRE of the frame, large, from the topknot near the top of the picture to the shoes near the bottom, dead symmetrical. " + STANCE +
  "His knees almost touch the seats on both sides. Sleeping passengers on both sides, dim. Behind him, small and further down the aisle, a woman in a NAVY uniform and brimless navy cap walks away with her BACK to us. A little cool light falls on him from the tube above.", ['set', 'bai'])
k('trolley', "The FIRST image shows the carriage and Master Bai asleep in his stance: keep the carriage, the light, the man, his clothes and his pose identical, but seen from the side. " + CAR + BAI + "The TRAIN ATTENDANT exactly as in her sheet: about 40, black hair in a tight bun, navy uniform jacket and knee-length skirt, small red neck scarf, brimless navy cap, bored half-closed eyes, flat mouth, with her loaded steel SNACK TROLLEY; snack "
  "packets are plain colours with no print. \nImage: a medium-wide shot from the SIDE of the aisle, camera at waist height between two seat backs. At the RIGHT, in profile facing LEFT, full body: MASTER BAI. " + STANCE + "In this side view his thighs point toward the LEFT, level, his back is a straight vertical line. "
  "At the LEFT, facing RIGHT: the attendant stands behind her trolley with BOTH hands on its handle; the front edge of the trolley has stopped right against his shins. She looks at him with no expression at all. He sleeps on. Exactly two standing people, four arms.", ['stance', 'att'])
k('siyu_phone', CAR + SY + "\nImage: a medium shot, chest up: SIYU in the window seat, the black window on the LEFT of the frame, dark blue seat back behind her. She holds a black phone low in front of her in BOTH hands and reads from it, tired and deadpan, eyes lowered to it, mouth CLOSED; the "
  "phone's light on her face. The phone is low in the frame, we see only its back edge. A sleeping passenger in a dark hood at the right edge. Exactly one woman, two hands.", ['siyu', 'set'])
k('siyu_sleep', CAR + SY + "\nImage: a medium close shot, chest up: SIYU in the window seat, pretending to be asleep: her head leans against the black window at the LEFT of the frame, hair falling over her shoulder, her phone lying face down on her chest under BOTH her folded hands. Her face is toward us in three-quarter view, "
  "mouth closed and flat. ONE EYE IS OPEN: the eye further from the window (viewer's right) is wide open and looks sideways straight at the camera; her other eye is CLOSED. Dark blue seat behind her.", ['siyu', 'set'])
k('spies', SPIES + "\nEdit the attached image; keep the same door, the same window in it, the same lit sleeper compartment, bunks, light, framing and line. Change only the two men, still seen through the door's window: \n- LEFT bunk: the FAT SPY sits slumped, sulking, arms hanging, NO drumstick. The top of his navy overalls is "
  "open and a SQUARE of white GAUZE is TAPED to the middle of his bare chest. He wears a black headband with only ONE fluffy black PANDA EAR left, on the viewer's right side; where the other ear was there is nothing.\n- RIGHT bunk: the THIN SPY sits upright and holds a black PHONE to his ear with his LEFT hand (viewer's right), "
  "his RIGHT hand on his knee; mouth CLOSED, worried. ONE thin straight horizontal RED LINE runs across his forehead. He wears his headband with TWO panda ears.\nExactly two men, four arms.", ['spies5', 'spysheet'])
k('spies_write', SPIES + "\nThe first image shows these two men in their train sleeper compartment: keep their faces, clothes, headbands, the gauze, the red line, the bunks and the warm lamp light identical.\nImage: now the camera is INSIDE the compartment, a medium two-shot, chest up. RIGHT of centre, large: the THIN SPY hunched "
  "over a black CLIPBOARD on his knees, a black phone squeezed between his LEFT ear (viewer's right) and his raised LEFT shoulder, his RIGHT hand (viewer's left) writing with a pen, his LEFT hand holding the clipboard; eyes wide, mouth CLOSED tight. LEFT, behind him: the FAT SPY on the other bunk, one panda ear, the gauze square on "
  "his chest, one hand flat over the gauze, looking at the phone with a wince. The paper is not readable. Exactly two men, four arms.", ['spies'])
k('luye_wide', GYM + LY + "\nImage: a WIDE shot: a raised boxing RING with dark ropes in the middle distance. LU YE sits ALONE on the edge of the ring's apron, right of centre, small in the big dark room, legs hanging, elbows on his knees, head bent over the PHONE in his RIGHT hand; its cold white light on his face and chest is the only "
  "bright thing. Along the LEFT, a straight ROW of five tall RING LIGHTS on tripods (the ring light of the props image), all switched OFF, their rings dull grey, facing him like an empty audience. Heavy bags hang in the black behind. Nobody else.", ['luye', 'ring'])
k('luye_close', GYM + LY + "\nImage: a CLOSE-UP, head and shoulders, FRONT view slightly from below: LU YE looks down at a phone just under the bottom edge of the frame; its cold white-blue light comes from below on his face, everything else is black with one dark ring rope blurred behind him. Eyelids lowered to the screen, eyes "
  "still, mouth closed flat, jaw set: he has read something he does not like. Not angry, not smiling, just still.", ['luye'])
k('hand', LG + "\nSetting: at night in a dim train aisle; the background is a dark blurred carriage floor and blue seats.\nImage: LOGAN'S POINT OF VIEW, looking down at his own RIGHT hand holding a phone UPRIGHT in the CENTRE of the frame, the phone large, almost the full height of the picture, seen nearly straight on. Brown "
  "corduroy cuff at the lower right. His four RIGHT fingers wrap round the LEFT long edge of the phone from behind, only their tips show on the left edge; the palm is behind it at the right; his RIGHT THUMB comes in from the RIGHT edge and reaches over the lower part of the screen, its tip hovering just above the middle of the lower "
  "third, not touching. The phone has a thin black border; the ENTIRE SCREEN is one perfectly flat, uniform, pure CHROMA GREEN (#00FF00), no reflections, no icons, no shading. Exactly one hand, one thumb, four fingertips.", ['logan'])
k('hand_off', "Edit the attached image; keep the same hand, sleeve, phone, framing, background, light and line, and the same flat pure CHROMA GREEN (#00FF00) screen. Change only the THUMB: it has moved OFF the screen and now rests along the RIGHT black edge of the phone, pointing up; the green screen is completely uncovered. "
  "Exactly one hand, one thumb, four fingertips.", ['hand'])
k('logan_face', CAR + LG + MARK + FRONT + "\nImage: a medium close shot, chest up, FRONT view: LOGAN stands in the aisle under the tube light, looking DOWN at the black phone he holds up in front of his chest in HIS RIGHT hand (on the VIEWER'S LEFT), thumb over its screen; we see the phone's back. Its cool light on his chin. HIS LEFT arm "
  "hangs down. Eyelids lowered but open, brows relaxed, tired and quiet, mouth CLOSED. Exactly one hand visible. His face is not covered.", ['logan', 'glasses'])
k('reflection', LG + MARK + "\nImage: a close view of a BLACK night train WINDOW from inside, seen straight on, a strip of blue curtain at the RIGHT edge and the grey window frame along the bottom. In the black glass is LOGAN'S REFLECTION, head and shoulders, front view, looking at himself, tired, mouth closed: a little dim and cool, slightly "
  "transparent, with faint far-off town lights in the dark behind it. Because it is a MIRROR image everything is reversed: the red SLAP PRINT is on the cheek on the VIEWER'S LEFT, and the ONE tiny ribbed GOLD barrel of his glasses is just outside the frame corner on the VIEWER'S RIGHT; the lump is in the centre of the forehead. "
  "Only the reflection: nobody stands in front of the glass.", ['logan', 'glasses'])
k('away', CAR + LG + MARK + "\nThe first image shows him in this place: keep his face, marks, glasses and clothes identical.\nImage: a medium shot from the knees up, FRONT view: LOGAN in the aisle slides his black phone into the RIGHT inside of his open brown jacket with HIS RIGHT hand (on the VIEWER'S LEFT); HIS LEFT hand rests on the top of a "
  "blue seat back at the viewer's right. He looks DOWN to the viewer's right at someone sitting there, out of frame, and is almost smiling, mouth CLOSED. Exactly two arms, two hands.", ['logan_face'])
jobs = []
for a in sys.argv[1].split(','):
    n, _, new = a.partition('@'); d = dict(K[n]); new = new or n
    open(P + new + '.txt', 'w').write(d.pop('_txt')); d['prompt'] = '@' + P + new + '.txt'; d['out'] = G + new + '.png'; jobs.append(d)
f = S + 'scripts/jobs_' + jobs[0]['out'].split('/')[-1][:-4] + '.json'; json.dump(jobs, open(f, 'w'), indent=1, ensure_ascii=False); print(f, len(jobs))
