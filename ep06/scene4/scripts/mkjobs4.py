# Ep06 scene 4 (缆车, the gondola) key drawings.  usage: mkjobs4.py key,key,...  (key@newname = a retry to a new file)  -> scripts/jobs_<first>.json
# Character wording from ep06/ref/scripts/mkjobs.py, ep01/scripts/mkjobs.py and ep06/scene2/scripts/mkjobs2.py.  Only drawn sheets are attached; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep06/scene4/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep06/ref/'
ns = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN = ns['STYLE'], ns['NOTEXT'], ns['LOGAN']
RF = {'logan': REF + 'logan_ep06_noglasses.png', 'spies': REF + 'spies_ep05.png', 'set': REF + 'set_gondola.png', 'laoliu': REF + 'laoliu.png', 'glasses': REF + 'lantern_glasses.png', 'props': REF + 'props.png'}
K = {}
def k(name, prompt, refs=(), size='1536x1024'):
    txt = STYLE + "\n" + prompt + "\n" + GROUND + NOTEXT
    d = {'out': G + name + '.png', 'prompt': '@' + P + name + '.txt', 'size': size, 'quality': 'medium', '_txt': txt}
    if refs: d['refs'] = [RF.get(r, G + r + '.png') for r in refs]; d['fidelity'] = 'high'
    K[name] = d
GROUND = ("Correct anatomy, five fingers on every visible hand, hands wrap what they hold, nothing floats. Same clean line and cel shading as the character sheets. ")
CAB = ("Setting: the INSIDE of a small modern six-seat CABLE-CAR cabin exactly as in the set image: white window frames, big glass windows, two plain GREY moulded BENCHES facing each other, grey ribbed "
       "floor, grey ceiling; outside, sunlit treetops and drifting mist far below, late morning. No signs. ")
LG = LOGAN + " He wears a tan-BROWN CORDUROY jacket with a CREAM fleece collar, open, over a plain BLACK t-shirt, brown belt, blue jeans, white sneakers. No bag, no hat. "
MARK = ("He is NOT wearing glasses: bare face, no frames, SQUINTING short-sightedly. On HIS LEFT cheek there is ONE small flat soft-edged RED SLAP PRINT of four short fingers side by side, half the size "
        "of a human hand, skin NOT broken, NOT scratches, no blood; his other cheek is clean. In the CENTRE of his forehead just under the hairline there is ONE round red LUMP, walnut-sized. ")
FRONT = "In this view the slap print is on the VIEWER'S RIGHT side of his face. "
SHOU = ("the THIN SPY (the tall thin young man of the spies image): messy black hair, thin round WIRE glasses that are visibly BENT and sit crooked, ONE thin straight horizontal RED LINE across his forehead "
        "(from walking into a beam, no blood), a black fluffy PANDA-EAR headband, NAVY-BLUE overalls with rolled grey cuffs over a grey t-shirt, a black camera on a neck strap. ")
PANG = ("the FAT SPY (the big heavy man of the spies image): shaved head, thin moustache, a white plaster on his nose, a black fluffy PANDA-EAR headband, NAVY-BLUE overalls with rolled grey cuffs over a grey "
        "t-shirt, a black camera on a neck strap. ")
SPN = "In the spies image IGNORE the panda bun and the bamboo. "
LAO = ("NUMBER SIX: ONE big adult male Tibetan macaque, about 25 kg, exactly as in the monkey sheet: a mean real wild animal, thick shaggy GREY-BROWN fur, pale grey-buff beard and cheek ruff, "
       "bare pinkish-red wrinkled face, hard amber eyes, dark-grey hands and feet, almost no tail, ONE pale diagonal SCAR across the bridge of its nose and a ragged pink BALD PATCH on top of "
       "its head. NOT cute, not smiling. ")
WEAR = ("The monkey WEARS the thin DARK-GREY rectangular GLASSES of the glasses image right way up on its muzzle, with ONE tiny ribbed GOLD barrel on ITS RIGHT temple arm (the VIEWER'S LEFT in a front view), nothing "
        "gold on the other side. Ignore the man in that image. ")
SEAT = ("Seating, never changed: LOGAN on the LEFT bench; on the RIGHT bench the THIN SPY next to the far window and the FAT SPY nearer the camera. ")

k('land', CAB + LG + MARK + "\nImage: a LOW wide shot, camera ON THE FLOOR of the cabin. LOGAN has just dived in and lies flat on his STOMACH on the ribbed floor, his head toward the camera, in the centre of the frame, FRONT view of his "
  "face, chin just lifted off the floor, squinting up, dazed, mouth CLOSED; both forearms flat on the floor in front of him. " + FRONT + "In the near foreground, one at the LEFT edge and one at the RIGHT edge of the frame, "
  "stand TWO PAIRS of big worn BROWN lace-up WORK BOOTS with navy-blue trouser cuffs (cropped at the shin), toes pointing toward him: his face is exactly between the two pairs. Behind him his legs and white sneakers, and behind them "
  "the cabin's two white-framed glass sliding DOORS almost shut, a bright strip of grey concrete platform between them. Exactly one man's face, four boots.", ['logan', 'set'])
k('trio', CAB + LG + MARK + SHOU + PANG + SPN + "\nImage: exactly the view of the set image, a little closer: the cabin seen from its door end toward the big uphill window. " + SEAT + "LOGAN sits on the LEFT bench leaning "
  "forward, elbows on knees, hands loosely together, turned THREE-QUARTER to the camera, smiling a friendly closed-mouth smile at the two men across from him, squinting: both his cheeks can be seen, the print is on the cheek "
  "FURTHER from the camera (the viewer's right side of his face). On the RIGHT bench, shoulder to shoulder, pressed back into the seat, stiff with terror: the THIN SPY by the window, a long-handled green LANDING NET lying "
  "across his knees, both his hands on its pole; the FAT SPY nearer to us, pinching his own plastered nose shut with his RIGHT hand, his LEFT hand on his knee, eyes wide. Through the far window, the other white gondola ahead with one "
  "small grey-brown MONKEY sitting on its roof, back to us. Exactly three men, six arms, six legs.", ['set', 'logan', 'spies'])
k('spies', CAB + SHOU + PANG + SPN + "\nImage: a medium TWO-SHOT, waist up, straight FRONT view from the opposite bench: the two men sit side by side on the grey bench against the side window, rigid, staring at the camera like two "
  "boys in a headmaster's office. LEFT of the frame: the THIN SPY, tall, two fingers of his RIGHT hand (viewer's left) touching his own panda ear as if showing evidence, his LEFT hand on the pole of a green landing net across "
  "his knees; mouth CLOSED in a tight false smile. RIGHT of the frame: the FAT SPY, wide, pinching his plastered nose shut with his RIGHT hand, eyes sliding sideways, LEFT hand on his thigh. Both pairs of panda ears stand clear against the "
  "bright window. Exactly two men, four arms.", ['spies', 'set'])
k('ahead', "Setting: outdoors, high above a steep forested mountainside in Sichuan, treetops and drifting mist far below, late morning light; a thick steel haul cable crosses the picture diagonally up to the RIGHT. " + LAO + WEAR +
  "\nImage: TWO SEPARATE PANELS stacked one above the other, each filling the full width and exactly half the height, divided by a thin plain black line. BOTH panels show the SAME view: ONE white cable-car cabin with a flat grey roof, dark "
  "windows (nobody inside), hanging from its steel arm on the cable in the centre of the panel, seen from a little below and behind, from another cabin twenty metres away; the cabin fills about a third of the panel's width; same place, same size "
  "in both panels. TOP PANEL: the monkey sits hunched on the cabin's ROOF beside the hanger arm, its BACK to us, looking up the mountain. BOTTOM PANEL: the same monkey on the same spot has TURNED its head and "
  "shoulders round and stares straight back at us over its shoulder, the glasses on its face clearly visible. Its weight is on its haunches on the roof, with a contact shadow. No people. Exactly one monkey per panel.",
  ['laoliu', 'glasses', 'set'], '1024x1536')
k('ceiling', "Setting: the plain GREY metal CEILING of a small cable-car cabin, seen from a seat below, looking up. \nImage: a close view of the ceiling: LEFT of centre a big round perforated steel SPEAKER GRILLE set in the ceiling, a "
  "little old and dented, about a third of the picture's height; RIGHT of centre a small black DOME security CAMERA with one dark lens pointing down at us and a tiny red light. White window frames and bright misty treetops only along "
  "the bottom edge. Soft daylight from below. No people, no signs, nothing written.")
k('lookup', CAB + LG + MARK + SHOU + PANG + SPN + "\nThe first image shows these three men in this cabin: keep them, their clothes and their seats identical.\nImage: a HIGH-ANGLE shot from the CEILING of the cabin looking straight DOWN between the benches, "
  "wide lens: all three men have tipped their heads back and look UP into the camera with the same blank obedient expression, mouths CLOSED. LEFT side of the frame: LOGAN alone on the left bench, face up, the slap print on HIS LEFT cheek, the lump on his "
  "forehead. RIGHT side of the frame: the THIN SPY (upper) and the FAT SPY (lower) on the right bench, the green landing net across the thin one's knees. Grey ribbed floor between them. Exactly three men, six arms, hands on knees.", ['trio', 'logan', 'spies'])
k('button', CAB + LG + MARK + SHOU + SPN + "\nThe first image shows these men in this cabin: keep them identical.\nImage: a medium close shot beside the big uphill window, seen from inside the cabin. LOGAN has got up from the left and leans across toward the RIGHT: his "
  "LEFT arm is stretched out straight to the RIGHT of the frame and his LEFT THUMB presses a round RED BUTTON on a small blank steel plate on the white window pillar. His face is in three-quarter view turned to the RIGHT and tilted UP toward "
  "the ceiling, polite and hopeful, squinting, mouth CLOSED; we see his RIGHT cheek, which is CLEAN, and the lump on his forehead; the slap print is on the far cheek, out of sight. His RIGHT arm hangs down. Below the outstretched arm, at the lower right, "
  "the THIN SPY sits squashed back flat against the bench, chin pulled in, eyes crossed on the sleeve in front of his nose, hands holding the green net's pole down in his lap. Exactly two men, four arms, one button.", ['trio', 'logan', 'set'])
k('button2', "Edit the attached image; keep the same cabin, the same framing, the same two men, clothes, faces, light and line. Change only this:\n- The THIN SPY on the right slides DOWN and back in his seat so that his whole head, panda ears included, is well BELOW the outstretched arm, chin pulled "
  "in, looking up at the sleeve above him with round eyes; nothing touches him.\n- LOGAN's outstretched LEFT arm (toward the right of the picture) passes level ABOVE the thin spy's head and reaches all the way to the white window pillar at the right: his LEFT hand is a loose fist with the THUMB pressed flat on the round RED BUTTON on its small blank "
  "steel plate; the red rim of the button shows round the thumb, the plate is fully visible.\nLogan keeps his bare face with no glasses, the lump on his forehead, his clean near cheek, his closed mouth. Exactly two men, four arms.", ['button'])
k('grab', CAB + LG + MARK + SHOU + PANG + SPN + "\nThe first image shows these three men in this cabin from the same camera: keep them, their clothes and their seats identical.\nImage: the same wide view toward the uphill window at the moment the cabin STOPS DEAD: "
  "all three men are thrown toward the far window and hang on. LEFT: LOGAN on the left bench, body tipped, BOTH hands clamped on the front edge of his own bench on either side of his knees, eyes wide open, mouth CLOSED tight, face "
  "three-quarter to us, the print on the cheek further from us. RIGHT: the THIN SPY clutches the bench edge with one hand and the net pole with the other, panda ears slipping; the FAT SPY nearer to us grips the bench with BOTH hands, cheeks "
  "wobbling, eyes shut. Exactly three men, six arms.", ['trio', 'logan', 'spies'])
k('ask', CAB + SHOU + PANG + SPN + "\nImage: a medium TWO-SHOT, chest up, from the opposite bench, FRONT view. The FAT SPY in the RIGHT-CENTRE leans far FORWARD toward the camera, elbows on his knees, deeply sincere and a little shy, eyebrows up, eyes on us, mouth "
  "CLOSED: in his RIGHT hand (viewer's left) a PEN ready to write, in his LEFT hand (viewer's right) a black CLIPBOARD with a white sheet tilted toward himself, held low so that it covers nobody's face. Behind him on the LEFT of the frame the "
  "THIN SPY sits back against the window, both eyes CLOSED in despair, his mouth a flat line, a net pole across his knees. Exactly two men, four arms. The sheet of paper is not readable.", ['spies', 'set'])
k('teach', CAB + LG + MARK + FRONT + "\nImage: a medium shot, chest up, straight FRONT view from the opposite bench: LOGAN sits in the CENTRE on the grey bench with the side window behind him, kind and patient like a primary-school teacher, a small warm "
  "closed-mouth smile, squinting at someone just beside the camera. His LEFT hand (on the VIEWER'S RIGHT) is raised beside his shoulder with ONE index finger up, like a conductor giving the beat; the hand is clear of his face. His RIGHT hand is "
  "down on his knee. Calm empty window on both sides of him. Exactly one man, two arms.", ['logan', 'set'])
k('shou', CAB + SHOU + SPN + "\nImage: a CLOSE-UP, head and shoulders, of the THIN SPY alone, turned slightly to the LEFT of the frame, pretending to be casual: his head faces out of the window but his EYES slide sideways to look at the camera, "
  "one eyebrow up, mouth CLOSED in a thin fake-relaxed line, one bead of sweat drawn ON the skin of his temple. The bent wire glasses and the red line on his forehead are clear. Misty treetops behind him, soft. Exactly one man, no hands in frame.", ['spies', 'set'])
k('point', CAB + LG + MARK + FRONT + "\nImage: a medium shot, waist up, FRONT view from the opposite bench: LOGAN sits LEFT of centre on the grey bench, his LEFT arm (on the VIEWER'S RIGHT) stretched up and out to the RIGHT edge of the frame, "
  "pointing with the index finger up and ahead through the glass, confidently and not quite at anything. His face is turned a little toward the VIEWER'S RIGHT but still nearly frontal, so the slap print on the VIEWER'S RIGHT cheek is clearly seen; "
  "wronged and dignified, squinting, mouth CLOSED. His RIGHT hand lies on his knee. Window and mist behind. Exactly one man, two arms.", ['logan', 'set'])
k('mpov', LG + MARK + SHOU + PANG + SPN + "\nThe first image shows these three men and their cabin.\nImage: seen from OUTSIDE, high up, from the roof of the cabin ahead, looking slightly DOWN at the big front WINDOW of ONE white cable-car cabin hanging on its cable "
  "against a steep misty forest. The cabin fills most of the frame's height. Through the clear glass we see all THREE men sitting on the two facing benches: LEFT behind the glass LOGAN, alone, pointing up at us with his LEFT arm and squinting in quite the "
  "wrong direction; RIGHT behind the glass the THIN SPY and the FAT SPY side by side, both staring straight at us with greedy round eyes. Exactly three men in the cabin, faces clear. Empty forest and mist at both sides of the frame. No monkey in the picture.", ['trio', 'spies'])
k('mpov2', "Edit the attached image; keep the same cabin, the same framing, the same three men in the same seats, clothes, faces, light and line. Change only the arms of the blond man (LOGAN, on the left of the picture), who faces us:\n- the arm on the LEFT side of the picture (HIS RIGHT arm), now raised, comes "
  "DOWN: it hangs relaxed with the hand resting on his knee, and the glass and forest behind it are seen again.\n- the arm on the RIGHT side of the picture (HIS LEFT arm, the shoulder nearest the thin spy) is now the one RAISED, bent, its index finger pointing up toward the top of the window, clear of his own face and of the thin spy.\n"
  "His cheek on the LEFT side of the picture is CLEAN skin; the red slap print is on his cheek on the RIGHT side of the picture. No glasses on him. Exactly three men, six arms.", ['mpov'])
k('whisper', CAB + LG + MARK + SHOU + PANG + SPN + "\nThe first image shows these three men in this cabin: keep them, their clothes and their seats identical.\nImage: a medium shot at seated eye height toward the uphill window, closer than the first image. LEFT: LOGAN on "
  "the left bench, three-quarter view, chin on his LEFT fist, turned toward the big window, smiling blissfully at a view he cannot see, squinting, mouth closed. RIGHT: the two spies have put their heads together behind ONE black CLIPBOARD "
  "which the FAT SPY holds up in both hands so that it hides both their MOUTHS from Logan; the fat one's eyes point at Logan, the thin one looks at the fat one, worried. The net lies across the thin one's knees. Exactly three men.", ['trio', 'spies'])
k('up', CAB + SHOU + PANG + SPN + "\nImage: a medium close TWO-SHOT, chest up, FRONT view from the opposite bench, camera slightly LOW: the two spies side by side, heads together, both have rolled their eyes and tilted their faces UP toward something on the ceiling "
  "above the camera, frozen, caught. LEFT of the frame the THIN SPY, his mouth CLOSED; RIGHT of the frame the FAT SPY, holding a black clipboard flat against his chest with both arms, mouth CLOSED, eyebrows high. Their panda ears touch. Exactly two men.", ['spies', 'set'])
k('phone', CAB + LG + MARK + "\nImage: a quiet CLOSE-UP, head and shoulders, in LEFT PROFILE turned slightly to us: LOGAN faces the LEFT edge of the frame, so we see HIS LEFT side, HIS LEFT cheek with the red slap print and HIS LEFT ear. With his LEFT hand he "
  "holds a PINK SMARTPHONE upright in front of his face, so close that its glowing screen TOUCHES THE TIP OF HIS NOSE; we see the phone edge-on, thin, its pink back toward the left edge of the frame. The white light of the screen falls on his nose, "
  "his cheek and the slap print. Eyes squinting at the screen a hand's width away, eyebrows soft, a little homesick, mouth CLOSED and visible below the phone. The rest of the cabin behind him is dim and soft, mist in the window. Exactly one man, one hand, one phone.", ['logan', 'set'])
k('tilt', CAB + SHOU + SPN + "\nImage: a medium close shot, chest up, FRONT view from the opposite bench: the THIN SPY alone, his head tipped far over SIDEWAYS, almost upside down, reading something in front of him that is the wrong way up, eyes narrowed behind the bent glasses, "
  "the tip of his tongue at the corner of his closed mouth; his RIGHT hand (viewer's left) writes with a PEN on a black CLIPBOARD that his LEFT arm holds against his chest. The panda headband has slid a little. Misty window behind. Exactly one man, two arms.", ['spies', 'set'])
k('doors', LAO + WEAR + "\nImage: looking OUT of a cable-car cabin through its two open white-framed glass sliding DOORS, the dark door frame at both sides of the picture; outside, cold bright WHITE light, blowing cloud, thin snow-white mist, a bare grey concrete "
  "platform edge. In the upper part of the opening, against the white sky, the monkey is in MID-LEAP from the flat grey roof of another white cable-car cabin at the LEFT toward the upturned corner of an old GREY-TILED temple EAVE at the RIGHT: one leap, body "
  "stretched out in profile travelling to the RIGHT, arms reaching for the tiles, the glasses on its face. No people. Exactly one monkey, two arms, two legs, a stub of a tail.", ['laoliu', 'glasses'])
k('wedge', LG + MARK + FRONT + SHOU + PANG + SPN + "\nImage: from OUTSIDE on a cold windy mountain platform in white light: a straight FRONT view of the narrow open DOORWAY of a white cable-car cabin, with THREE men trying to get out of it at the same moment and stuck fast: "
  "three heads and three pairs of shoulders wedged side by side in the frame, cheeks squashed together. LEFT the THIN SPY, his panda ears knocked askew; in the MIDDLE LOGAN, squinting, teeth gritted; RIGHT the FAT SPY, purple with effort. Seen from the chest "
  "up; NO hands and NO arms visible below the shoulders, everyone's arms are trapped behind the door frame. Hair and mist blown sideways by the wind. Exactly three heads.", ['logan', 'spies'])
if __name__ == '__main__':
    jobs = []
    for a in sys.argv[1].split(','):
        kk, _, nn = a.partition('@'); d = dict(K[kk]); open(P + kk + '.txt', 'w').write(d.pop('_txt'))
        if nn: d['out'] = G + nn + '.png'
        jobs.append(d)
    n = S + 'scripts/jobs_' + sys.argv[1].split(',')[0].replace('@', '_') + '.json'
    json.dump(jobs, open(n, 'w'), indent=1, ensure_ascii=False); print(n, len(jobs))
