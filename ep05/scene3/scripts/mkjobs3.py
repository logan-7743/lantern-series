# Ep05 scene 3 ("滚滚", the panda base) keys + mouth edits.  usage: mkjobs3.py <batch | key,key | key@newname | patchkey,patchkey> [quality]
# Character wording comes from ep01/scripts/mkjobs.py (STYLE, LOGAN, SIYU) and ep05/ref/scripts/mkjobs.py (EVERYDAY, CLEAN, KEEPER, PANDA).
# Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep05/scene3/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep05/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, LOGAN, EVERYDAY, CLEAN, KEEPER, PANDA = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'EVERYDAY', 'CLEAN', 'KEEPER', 'PANDA'))
n1 = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], n1)
SIYU = n1['SIYU']
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep05.png'; GS = REF + 'lantern_glasses.png'; SY = REF + 'siyu_cage.png'; SET = REF + 'set_panda.png'; PA = REF + 'panda.png'
KP = REF + 'keeper.png'; SP = REF + 'spies_ep05.png'; KID = REF + 'kid_ep02_point.png'; MUM = REF + 'kidmum_ep02_drag.png'
PALE = (" THIS MORNING he is unwell after last night's very spicy hotpot: his face is clearly PALE and a little clammy, with ONE clear bead of sweat "
        "on his temple. The brown corduroy jacket is ON.")
LG = LOGAN + EVERYDAY + CLEAN + PALE
LREF = ("The attached character sheet shows Logan exactly (face, hair, tan-brown corduroy jacket with the cream fleece collar, black t-shirt, brown belt, "
        "blue jeans): keep him identical, only paler and sweating slightly.")
GLREF = (" The attached four-panel glasses sheet shows THE LANTERN GLASSES: copy the GLASSES exactly (IGNORE the tape and pink marks on the face in that "
         "sheet: his face is clean now): THIN DARK-GREY rectangular frames with slightly rounded corners, NOT thick black frames, clear colourless lenses, "
         "and exactly ONE addition, a tiny ribbed matte-GOLD barrel the size of a shirt button clipped on the outside of the wearer's RIGHT temple arm "
         "just behind the hinge. Nothing on the other arm. No lights, no wires, no glow.")
GON_F = (" He WEARS the Lantern glasses (thin dark-grey frames, not thick black). In this FRONT view the gold module shows only as a tiny ribbed gold nub "
         "just outside the frame corner on the VIEWER'S LEFT (HIS right temple); there is NOTHING gold on the viewer's right. The lenses are clear.")
SYREF = ("The attached image of the young woman with long chestnut hair shows Siyu exactly (face, hair, camel coat open over the cream cardigan and white "
         "t-shirt, light-blue jeans): keep her identical. IGNORE the cage, the ring light, the tripod and the jacket and glasses in her hand in that image.")
RAILBG = ("Setting: a panda base on a misty morning. The camera is INSIDE the panda yard looking back at the visitors' side. Across the BOTTOM of the frame "
          "runs the top of a waist-high rustic LOG RAILING (one thick round horizontal log on short log posts); the people stand BEHIND it. Background, "
          "soft focus: a dense wall of tall green BAMBOO in pale morning mist, soft daylight. No signs, no buildings.")
YARDBG = ("Setting: inside a panda yard on a misty morning, seen from the visitors' railing: short dry grass, a big loose HEAP of cut green bamboo stalks "
          "on the ground, a dense wall of tall green bamboo behind in pale mist, soft daylight.")
GROUND = " Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, five fingers on every visible hand."
KREF = ("The attached character sheet shows the keeper exactly (face, short black bob, olive-green cloth sun hat, dark forest-green short-sleeved work "
        "shirt with two chest pockets, khaki cargo trousers, tall black rubber boots, thick grey work gloves, the white megaphone with a dark grip): keep "
        "her identical.")
PREF = ("The attached sheet shows the panda exactly (heavy saggy body, GRUBBY yellowish-cream fur with flat grey-green stain patches, black ears, eye "
        "patches, shoulders, arms and legs, a bamboo leaf stuck on its head, small half-closed bored eyes, flat cel shading): keep it identical. It is an "
        "animal, NOT a cute mascot: no big sparkling eyes, no smile, no blush.")
K = {}
K['est'] = j('est.png', STYLE + "\n" + PANDA + "\nThe FIRST attached image is THE SET, a wide painting of the panda yard seen from the visitor path: keep its "
   "layout, camera and painted look exactly: grey stone paving in the foreground, the waist-high log railing across the frame, the dry grassy moat, "
   "the low log platform with a ramp in the centre, the heap of cut bamboo to its left, the tree with the tyre swing at the right, the BLANK wooden "
   "signpost at the far left (its board stays completely blank), the wall of bamboo and morning mist behind. The SECOND attached image is the panda "
   "sheet: " + PREF + "\n"
   "Image: the same wide view, with these additions. (1) On top of the log platform, to the LEFT of the ramp, the PANDA lies flat on its BACK, "
   "asleep, exactly as in the LEFT-hand pose of the sheet: belly up, legs open, head toward the left; it is small in the distance and has not a "
   "care in the world. (2) Along the railing, seen FROM BEHIND, a loose row of about nine morning visitors in plain everyday jackets and coats "
   "lean on the rail looking at the panda; four of them hold a phone up in one hand to film it. All of them have their BACKS to the camera: no "
   "faces are visible. They stand on the paving, feet on the ground. (3) In the CENTRE of the row, a little nearer the camera than the others, "
   "two people stand side by side at the rail, also from behind: on the LEFT a young man with short dark-golden blond hair with faded sides, in a "
   "tan-brown corduroy jacket with a cream fleece collar, blue jeans and white sneakers, his arms at his sides; immediately to his RIGHT a slim "
   "young woman with long straight chestnut-brown hair down her back, in a long camel wool coat, light-blue jeans and white sneakers, her RIGHT "
   "arm raised holding a plain black smartphone up toward the yard. The upper RIGHT of the frame (tree canopy and mist) stays calm. Nobody is "
   "inside the yard. " + GROUND + " " + NOTEXT, [SET, PA])
K['two'] = j('two.png', STYLE + "\n" + LG + GON_F + "\n" + SIYU + "\n" +
   "The FIRST attached image is Logan's character sheet: " + LREF + " The SECOND attached image is the glasses sheet." + GLREF +
   " The THIRD attached image shows Siyu: " + SYREF + "\n" + RAILBG + "\n"
   "Image: a medium TWO-SHOT, both seen from the hips up, standing side by side behind the log railing, facing the camera. LOGAN stands on the "
   "LEFT half of the frame, upright and a little stiff: his LEFT hand (on the VIEWER'S RIGHT) rests flat on his own stomach over the black t-shirt; "
   "his RIGHT arm (viewer's left) hangs straight down at his side. His head is turned slightly toward the viewer's right, his eyes on the phone that "
   "is pointed at him: wary, queasy, eyebrows a little raised, mouth CLOSED in a straight line. SIYU stands on the RIGHT half of the frame, a little "
   "shorter than he is, her body turned three-quarters toward him. Her RIGHT hand (on the VIEWER'S LEFT, the side nearest Logan) holds a plain black "
   "smartphone UP at the height of his chin, in the space between them, its screen toward her and its back and camera lenses pointing at Logan's "
   "face: she is FILMING him. The phone does not cover either face. Her LEFT hand is in her coat pocket. Her face: completely deadpan, eyes on her "
   "phone screen, eyebrows level, mouth CLOSED in a small flat line. She wears NO glasses. There is clear space between the two heads. Logan has "
   "exactly two arms (left: hand on his stomach; right: down); Siyu has exactly two arms (right: holding the phone up; left: in her pocket). Four "
   "arms in total, each attached to the correct shoulder. Exactly two people, nobody else in the frame; one phone." + GROUND + " " + NOTEXT, [LS, GS, SY])
K['logan_cond'] = j('logan_cond.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n" + RAILBG + "\n"
   "Image: a medium shot (head to hips), FRONT view, eye level, Logan alone in the CENTRE of the frame behind the log railing, facing the camera. He "
   "is reciting something he has practised, very carefully, like a schoolboy: his LEFT hand (on the VIEWER'S RIGHT) is raised in front of his left "
   "shoulder with the INDEX FINGER pointing straight UP like a conductor's baton, the other fingers curled, the palm turned toward his own face. His "
   "RIGHT arm (viewer's left) hangs straight down at his side. His face: earnest, concentrating hard, eyebrows raised, eyes on the camera, mouth "
   "CLOSED with the lips pressed together. Exactly one person, exactly two arms, five fingers on the raised hand. The top third of the frame above "
   "his head is plain misty bamboo." + GROUND + " " + NOTEXT, [LS, GS])
K['keeper_mega'] = j('keeper_mega.png', STYLE + "\n" + KEEPER + "\n" + KREF + "\n" + YARDBG + "\n"
   "Image: a medium shot (head to knees), the keeper standing on the grass in the LEFT-CENTRE of the frame, FRONT three-quarter view, FACING the "
   "camera (the visitors). On her RIGHT shoulder (the VIEWER'S LEFT) she carries a BUNDLE of long cut green bamboo stalks, steadied by her "
   "gloved RIGHT hand. Her LEFT hand (the VIEWER'S RIGHT) holds the white MEGAPHONE up AT HER MOUTH, its wide bell pointing at the camera, so the "
   "megaphone COVERS her mouth and chin; she is barking orders through it. Above the megaphone: her flat, furious stare from under the brim of the "
   "sun hat, eyebrows down. There is exactly ONE megaphone in the picture, the one in her left hand at her mouth: NOTHING hangs at her hip, there "
   "is no second megaphone anywhere. The heap of cut bamboo lies on the grass behind her at the left. The RIGHT third of the frame is calm: grass "
   "and misty bamboo only. No animals and no other people in the frame. Exactly one person, exactly two arms." + GROUND + " " + NOTEXT, [KP])
K['keeper_pov'] = j('keeper_pov.png', STYLE + "\n" + KEEPER + "\n" + KREF + "\n" + YARDBG + "\n"
   "Image: a first-person view from the visitors' railing: the keeper stands on the grass in the LEFT-CENTRE of the frame, seen from head to knees, "
   "FRONT view, squarely FACING the camera, and she has stopped dead. On her RIGHT shoulder (the VIEWER'S LEFT) she still carries a BUNDLE of long "
   "cut green bamboo stalks, steadied by her gloved RIGHT hand. Her LEFT hand (the VIEWER'S RIGHT) has LOWERED the white MEGAPHONE: she holds it by "
   "its grip down at the level of her belt, the bell pointing at the ground. Her whole face is visible: she is looking STRAIGHT into the camera with "
   "a flat, cold, disbelieving stare, one eyebrow slightly raised, mouth CLOSED in a hard line. There is exactly ONE megaphone in the picture, the "
   "one in her lowered left hand: there is no second megaphone at her hip or anywhere else. The heap of cut bamboo lies on the grass behind her at "
   "the left. The RIGHT half of the frame is calm and empty: grass and misty bamboo only. No animals and no other people in the frame. Exactly one "
   "person, exactly two arms." + GROUND + " " + NOTEXT, [KP])
K['logan_wave'] = j('logan_wave.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF + "\n" + RAILBG + "\n"
   "Image: a medium shot (head to hips), FRONT view, Logan alone in the CENTRE of the frame. He LEANS FORWARD over the log railing toward the "
   "camera, thrilled to have found someone to talk to: his RIGHT hand (on the VIEWER'S LEFT) rests on top of the rail, taking his weight; his LEFT "
   "arm (on the VIEWER'S RIGHT) is raised high beside his head, WAVING, the hand open with the palm toward the camera and all five fingers spread. "
   "His face: a big, friendly, eager smile with the mouth CLOSED (lips together, corners far up), eyebrows high, eyes bright and looking straight at "
   "the camera; he is still pale, with the bead of sweat on his temple. Exactly one person, exactly two arms (right: hand on the rail; left: "
   "waving). Nobody else in the frame." + GROUND + " " + NOTEXT, [LS, GS])
K['crowd'] = j('crowd.png', STYLE + "\n" + LG + "\n" +
   "The FIRST attached image is Logan's character sheet: " + LREF + " He wears his glasses: THIN dark-grey rectangular frames, not thick black. The "
   "SECOND attached image shows two men in navy-blue overalls with fluffy panda-ear headbands and cameras on neck straps (a short very chubby one "
   "with a white plaster on his nose, and a tall skinny one with round wire glasses holding a clipboard): they appear here SMALL at the far left. The "
   "THIRD attached image shows Siyu: " + SYREF + "\n" + RAILBG + "\n"
   "Image: a WIDE shot. The log railing runs straight across the whole frame at about one third of the height from the bottom. Behind it stands a "
   "row of visitors seen from the waist up, all drawn with SIMPLE, clean anime faces. In the exact CENTRE stands LOGAN, alone, facing the camera, "
   "frozen: his LEFT hand (viewer's right) still half raised in a small wave that has died, shoulders up, a fixed embarrassed closed-mouth smile, "
   "pale. On EACH side of him there is a clear EMPTY GAP at the railing, two arm-lengths wide, with only misty bamboo behind it: everyone has "
   "shuffled away from him. LEFT of the left gap: a tight group of exactly FOUR visitors (an old man in a flat cap, a woman with short hair, a "
   "teenage girl with a ponytail, a man with a moustache). RIGHT of the right gap: a tight group of exactly FOUR people: nearest to Logan, SIYU, "
   "deadpan, holding her black phone up in her RIGHT hand and filming him; then a young couple in matching beige jackets; then a round-faced "
   "grandmother. All EIGHT of these people have turned their heads to STARE at Logan: shocked, appalled or delighted; two of the left group lean "
   "away from him; one of them holds a phone pointed at him. Count: four heads, gap, Logan, gap, four heads: nine faces in the row. At the FAR "
   "LEFT edge of the frame, further back and clearly SMALLER, half hidden behind a plain wooden signpost post, stand the two men in navy overalls "
   "and panda-ear headbands: the tall thin one is writing on his clipboard, the short fat one with the plaster on his nose stares at Logan. Every "
   "figure stands on the ground behind the rail; nobody floats; nobody except Logan has blond hair or a brown corduroy jacket. No signs with "
   "writing. " + NOTEXT, [LS, SP, SY])
K['kid_mum'] = j('kid_mum.png', STYLE + "\n"
   "The two attached images show the SAME two characters from an earlier scene: a Chinese boy of about five (black bowl cut, round face, a YELLOW "
   "padded vest over a RED-and-WHITE striped long-sleeved top, dark jeans, white sneakers, a small GREEN backpack) and his mother (a long SAGE-GREEN "
   "padded coat, a cream scarf, black hair in a low ponytail), who is only ever seen from BEHIND. Keep both characters identical. IGNORE the market "
   "street, the shopping bags and everything else in those images.\n"
   "Setting: the visitor path of a panda base on a misty morning: grey stone paving, a waist-high rustic log railing running along the LEFT side of "
   "the picture into the distance, tall green bamboo and pale mist behind. No signs.\n"
   "Image: a medium shot at the boy's eye level. The BOY stands in the LEFT-CENTRE of the frame, seen from head to knees, his body facing the "
   "camera, and he now also wears a fluffy PANDA-EAR HEADBAND (a thin black band with two round black plush ears) on top of his bowl cut. He is "
   "POINTING with his whole RIGHT arm (on the VIEWER'S LEFT), stretched straight out toward the LEFT edge of the frame, index finger extended, at "
   "someone out of frame; his head is turned that way too, eyes wide and shining with delight, a huge excited smile with the mouth CLOSED (lips "
   "together). His other arm is bent at his side. His MOTHER stands on the RIGHT half of the frame, taller, seen from the knees up, with her BACK "
   "to the camera: she is already walking away toward the right background and we see only the back of her head, her ponytail, the cream scarf and "
   "the back of the long sage-green coat; her face is NOT visible at all. Her LEFT arm reaches back and her hand grips the top handle of the boy's "
   "green backpack, hauling him away after her; the backpack straps pull tight on his shoulders. The boy has exactly two arms, the mother exactly "
   "two arms (one hauling the backpack, one at her side, empty). Exactly two people." + GROUND + " " + NOTEXT, [KID, MUM])
K['logan_point'] = j('logan_point.png', STYLE + "\n" + LG + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows how they sit on his face.\n" + RAILBG + "\n"
   "Image: a medium shot (head to hips), Logan alone in the LEFT-CENTRE of the frame behind the log railing, his chest facing the camera. He is "
   "protesting desperately to people standing off-frame to the RIGHT: his HEAD is turned toward the VIEWER'S RIGHT (a three-quarter view of his "
   "face, nose toward the right edge), eyes wide, eyebrows up and pinched together, pleading, mouth CLOSED tight. At the same time his LEFT arm "
   "(on the VIEWER'S RIGHT) is thrust out straight in front of him over the railing, toward the lower-right foreground, the index finger POINTING "
   "firmly at something in the yard in front of him; the pointing hand is large in the lower right of the frame, five fingers, one extended. His "
   "RIGHT arm (viewer's left) hangs at his side. He WEARS the Lantern glasses (thin dark-grey frames, not thick black); because his head is turned "
   "toward the viewer's right, the tiny ribbed gold module is visible on the temple arm on the VIEWER'S LEFT side of his head, between the lens and "
   "his ear; nothing gold on the other side. Exactly one person, exactly two arms. Nobody else in the frame." + GROUND + " " + NOTEXT, [LS, GS])
K['keeper_plain'] = j('keeper_plain.png', STYLE + "\n" + KEEPER + "\n" + KREF + "\n" + YARDBG + "\n"
   "Image: a medium shot (head to hips), the keeper standing on the grass in the CENTRE of the frame, FRONT view, facing the camera. She has put "
   "her load down and is DUSTING HER GLOVES: both gloved hands are together in front of her stomach, one palm brushing across the other. The white "
   "MEGAPHONE now HANGS AT HER HIP on its dark strap across her body (on the viewer's right side of her hips), not in her hands. There is exactly "
   "ONE megaphone, at her hip. Nothing is on her shoulders. Her face: flat, bored, unimpressed, looking at the camera from under the brim of the "
   "sun hat, eyebrows level, mouth CLOSED in a straight line. Behind her at the left, on the grass: the heap of cut bamboo with the bundle she has "
   "just dropped on top of it. No animals and no other people in the frame. Exactly one person, exactly two arms." + GROUND + " " + NOTEXT, [KP])
K['collar'] = j('collar.png', STYLE + "\n" + LG + "\n" + SIYU + "\n" +
   "The FIRST attached image is Logan's character sheet: " + LREF + " The SECOND attached image shows Siyu: " + SYREF + "\n" + RAILBG + "\n"
   "Image: a medium two-shot, both seen from the hips up, behind the log railing. LOGAN is on the LEFT half of the frame and has TURNED TO LEAVE: "
   "his BACK is to the camera and he is stepping away toward the upper-left background; we see the back of his blond head, the back of the "
   "tan-brown corduroy jacket and its cream fleece collar; his face is NOT visible; his arms are at his sides, shoulders hunched. Thin dark-grey "
   "glasses arms show behind his ears. SIYU stands on the RIGHT half of the frame, facing the camera, turned three-quarters toward him, and she has "
   "caught him without even looking up: her LEFT arm (the arm nearer the camera) is stretched out toward the left and her LEFT hand has a firm "
   "FISTFUL of the back of his jacket COLLAR (the cream fleece), pulling it tight so the jacket rides up at his neck. Her RIGHT hand still holds "
   "her plain black smartphone up in front of her chest, filming. Her face: deadpan, patient, eyes half-lidded and looking at him sideways, mouth "
   "CLOSED in a small flat line. She wears NO glasses. Logan has exactly two arms (both down at his sides); Siyu has exactly two arms (left: "
   "gripping his collar; right: holding the phone). Four arms in total, each attached to the correct shoulder. Exactly two people; one phone. "
   "Nobody else in the frame." + GROUND + " " + NOTEXT, [LS, SY])
K['panda_eyes'] = j('panda_eyes.png', STYLE + "\n" + PANDA + "\n" + PREF + "\n"
   "Image: a CLOSE-UP of the panda's HEAD AND SHOULDERS as it lies flat on its BACK on a platform of round weathered logs, seen from the side at "
   "platform level, exactly like the LEFT-hand pose of the sheet but much closer: the head is in the LEFT-CENTRE of the frame resting on the logs, "
   "face toward the sky and turned a little toward the camera, the round belly rising out of frame at the right. It has JUST WOKEN, and it is not "
   "pleased: both small dark eyes are open only HALF way, heavy-lidded, sliding sideways to look at the camera with flat, bored annoyance. The mouth "
   "is shut. One black ear against the logs, the bamboo leaf still stuck on its head. Grubby cream fur with grey-green stains. Background: soft "
   "misty green bamboo. It is a heavy real animal drawn in flat cel shading: NOT cute, no sparkles, no smile, no big round eyes. Exactly one panda. "
   + NOTEXT, [PA])
K['panda_sit'] = j('panda_sit.png', STYLE + "\n" + PANDA + "\n" + PREF + "\n"
   "Image: a first-person view from a visitors' railing across a narrow grassy moat. The PANDA is SITTING UPRIGHT on a low platform of round "
   "weathered logs, exactly like the SECOND pose of the sheet: slumped like a fat man on a sofa, big saggy belly out, hind legs splayed toward the "
   "camera with the dark soles of both feet showing. It fills the RIGHT two-thirds of the frame, seen whole from the top of its head to its feet. "
   "In its two front paws it holds a green BAMBOO STALK as thick as a man's wrist, and it has just SNAPPED the stalk in two in its JAWS: the stalk "
   "is broken in the middle at its mouth, the two halves bent down at an angle, pale splintered fibres at the break, and it is chewing. Its small "
   "dark eyes are HALF-CLOSED and STARE STRAIGHT INTO THE CAMERA, flat, bored and faintly threatening. The notch in the tip of ITS LEFT ear (the "
   "ear on the VIEWER'S RIGHT) and the bamboo leaf on its head are visible. Behind it: a wall of tall green bamboo in pale morning mist. The LEFT "
   "third of the frame is calm: platform logs, grass and misty bamboo only. It is a heavy real animal in flat cel shading: NOT cute, no sparkles, "
   "no smile, no big round eyes, no blush. Exactly one panda, exactly one broken bamboo stalk, no people. " + NOTEXT, [PA])
K['logan_gurgle'] = j('logan_gurgle.png', STYLE + "\n" + LG + GON_F + "\n" + "The FIRST attached image: " + LREF + " The SECOND attached image:" + GLREF +
   " Its TOP-LEFT panel shows exactly how they look on his face from the front.\n"
   "Image: a CLOSE-UP of Logan's face and shoulders, FRONT view, eye level, his head in the centre of the frame, soft-focus misty green bamboo "
   "behind him. Something has just moved in his stomach. He has gone rigid: his eyes are WIDE open behind the glasses, pupils small, staring "
   "straight ahead at nothing; eyebrows high; his mouth is CLOSED, pressed into a thin tight line; his face is very PALE with a faint greenish "
   "shadow under the eyes, and ONE large clear bead of sweat runs down his temple on the VIEWER'S RIGHT side. The cream fleece collar of the "
   "brown corduroy jacket at his neck, black t-shirt. No hands in the frame. Exactly one person. " + NOTEXT, [LS, GS])
K['pov_belly'] = j('pov_belly.png', STYLE + "\nThe attached character sheet shows a young man's clothes: a tan-brown corduroy jacket with a cream fleece "
   "collar worn open over a plain black t-shirt, a brown leather belt, blue jeans, white sneakers. Keep the clothes identical.\n"
   "Image: a FIRST-PERSON view: the camera is the young man's own eyes, and he is looking straight DOWN at his own body while standing. In the "
   "centre of the frame: his own stomach in the plain BLACK t-shirt, seen from above, with the two open front edges of the brown corduroy jacket "
   "hanging on either side, the brown belt and the top of the blue jeans below. His own LEFT hand comes in from the LEFT side of the frame and "
   "lies flat on the black t-shirt over his stomach, fingers spread a little, the brown corduroy cuff at the wrist: five fingers. No other hand "
   "is visible. Far below, at the bottom of the frame: the toes of his two white sneakers on grey stone paving, and beyond them the round top of "
   "a rustic log railing. Soft misty morning light. The RIGHT third of the frame (jacket and paving) is calm. No face, no head in the picture. "
   "Exactly one hand." + GROUND + " " + NOTEXT, [LS])
BATCH = {'a': ['est', 'two', 'logan_cond', 'keeper_mega', 'keeper_pov', 'logan_wave', 'panda_sit', 'kid_mum'],
         'b': ['crowd', 'logan_point', 'keeper_plain', 'collar', 'panda_eyes', 'logan_gurgle', 'pov_belly']}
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
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else None
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k.split('@')[0] in K for k in b.split(',')):   # key or key@newname (a retry written to a new file)
        jobs = []
        for k in b.split(','):
            kk, _, nn = k.partition('@'); d = dict(K[kk])
            if q: d['quality'] = q
            if nn: d['out'] = G + nn + '.png'
            jobs.append(d)
        name = 'redo'
    else:
        exec(open(S + 'scripts/mouths3.py').read()); jobs = patch_jobs(b.split(','), q or 'medium'); name = 'patches'
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
