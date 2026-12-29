# Ep04 scene 4 ("妈妈") keys + mouth edits.  usage: mkjobs4.py <key,key,...> [quality]  -> jobs_<first>.json ;  mkjobs4.py patch <k,k> -> jobs_patch_<first>.json
# Character wording comes from ep04/ref/scripts/mkjobs.py (STYLE, LOGAN, GL_ON, EVERYDAY, HEAL, MUM, APT, GLASS).  Only drawn sheets are attached as references.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep04/scene4/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep04/ref/'
ns = {'sys': sys}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
src = open(REF + 'scripts/mkjobs.py').read()
exec("GLASS = (" + src.split("GLASS = (")[1].split("\nK['lantern_glasses']")[0], ns)
exec("APT = (" + src.split("APT = (")[1].split("\nK['set_apartment_night']")[0], ns)
STYLE, NOTEXT, LOGAN, GL_ON, EVERYDAY, HEAL, MUM, APT, GLASS = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'GL_ON', 'EVERYDAY', 'HEAL', 'MUM', 'APT', 'GLASS'))
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
LS = REF + 'logan_ep04.png'; LG = REF + 'lantern_glasses.png'; AN = REF + 'set_apartment_night.png'; AM = REF + 'set_apartment_morning.png'
MS = REF + 'mum.png'; FARM = R + 'ep01/scene1/gen/farm.png'; PK = REF + 'crushed_puck.png'
PLAIN = (" He wears his PLAIN thin dark-grey rectangular glasses, nothing attached to them (no gold part anywhere on the glasses), lenses clear and colourless.")
LREF = ("The attached character sheet shows Logan exactly as he looks tonight (face, hair, thin dark-grey rectangular glasses, the white tape strip on "
        "his nose, the faint pink handprints, the brown corduroy jacket with the cream fleece collar over a black t-shirt): keep him identical.")
FACE = (" On his face: the short white tape strip across the bridge of his nose just below the glasses bridge; a FAINT PINK handprint on his LEFT "
        "cheek (viewer's right) and a FAINT PINK handprint on his RIGHT cheek (viewer's left); a thin dark scab on the middle of his lower lip; a last "
        "faint yellow trace on the SKIN at the outer corner of his LEFT eye (viewer's right) only, the lens is clear; no bruise by his right eye. "
        "Clean-shaven. No blood.")
NIGHT = ("It is late at NIGHT in his tiny dark apartment: the only light is the warm pool of the angle-poise desk lamp and a little cold blue city "
         "light from the window; deep blue shadows.")
GROUND = " Everything is grounded: hands wrap what they hold, nothing floats. Correct anatomy, exactly five fingers on every visible hand, exactly two arms."
MODULE = (" He wears the LANTERN GLASSES exactly as on the attached four-panel glasses sheet: his own thin dark-grey rectangular frames with exactly ONE "
          "addition, a tiny ribbed matte-GOLD barrel the size of a shirt button clipped on the outside of HIS RIGHT temple arm just behind the hinge. "
          "Nothing on the left arm; lenses clear, no glow, no screen, no wires.")
LL = LOGAN + GL_ON + EVERYDAY + HEAL
K = {}
K['desk_wide'] = j('desk_wide.png', STYLE + "\n" + LL + "\n" + APT + "\n" + LREF + " The other attached image is the exact room: keep the SAME wide camera "
   "view, layout, furniture, colours and night lighting (desk lamp ON at the left, blue window at the right, front door closed).\n"
   "Image: the same wide view of the apartment at night, now with ONE person. Logan has just come home and DROPPED into the dark metal folding chair "
   "at the desk: he sits on the chair facing the desk and the left wall, so the camera sees him from BEHIND at a three-quarter angle (his back and "
   "the back of his blond head, a sliver of the side of his face, turned away from us). He is slumped and exhausted: shoulders rounded, his RIGHT "
   "shoulder hanging lower than his left, head hanging forward, both forearms resting limp on his thighs, feet flat on the floor. He wears the brown "
   "corduroy jacket with the cream fleece collar, blue jeans and white sneakers. On the desk in the lamp light, in front of him: the CLOSED grey "
   "laptop, the small flat crushed dull-gold disc and the smartphone in a plain pink case lying face-down, exactly as in the attached room image. "
   "The lamp lights the top of the desk and the edge of his jacket; the rest of the room is dark blue. Exactly one person, two arms, two legs. " + NOTEXT, [AN, LS])
K['logan_call'] = j('logan_call.png', STYLE + "\n" + LL + PLAIN + "\n" + LREF + "\n" + NIGHT + "\n"
   "Image: a medium shot of Logan sitting at his desk on a VIDEO CALL, seen from the far side of the desk, the camera just beside and behind his "
   "open laptop, looking back at him. He FACES THE CAMERA, his whole face clearly visible, chest up. In the LOWER RIGHT foreground is the plain grey "
   "BACK of the open laptop's lid (plain grey metal, NO logo, no sticker, no mark), tipped FAR BACK, leaning away from him toward the camera. His "
   "LEFT arm (on the VIEWER'S RIGHT side of the picture) reaches forward in the brown corduroy sleeve and his LEFT HAND holds the TOP EDGE of that "
   "laptop lid, four fingers hooked over the edge toward the camera and the thumb behind it, holding the lid tipped back. His RIGHT arm (viewer's "
   "left) hangs down out of frame and his RIGHT shoulder (viewer's left) sits clearly lower than his left. He looks down toward the laptop screen "
   "with an awkward, unconvincing little closed-mouth smile, eyebrows raised, a man hiding his face from his mother. MOUTH CLOSED." + FACE +
   " The cold pale-blue glow of the laptop screen lights his face and jacket from below and in front; the warm desk lamp glows at the far right edge "
   "of the frame; behind him the dark room in soft focus: the closed front door and the window with lit tower blocks." + GROUND + " " + NOTEXT, [LS, AN])
K['logan_front'] = j('logan_front.png', STYLE + "\n" + LL + PLAIN + "\n" + LREF + "\n" + NIGHT + "\n"
   "Image: a straight-on HEAD-AND-SHOULDERS shot of Logan sitting at his desk, seen from exactly where his laptop's webcam is: he FACES THE CAMERA "
   "squarely, head upright, level, centred in the frame. The top of his hair is about one fifth of the way down the picture with dark room wall "
   "visible above it; his chin is at about two thirds of the way down; his shoulders, the cream fleece collar and the black t-shirt fill the "
   "bottom. No hands in the picture. His RIGHT shoulder (viewer's left) sits clearly lower than his left. He looks slightly DOWN at the laptop "
   "screen just below the camera: tired, flat, a brave face that is not quite working, eyebrows a little pinched. MOUTH CLOSED in a straight line." + FACE +
   " The cold pale-blue glow of the laptop screen lights his face from the front and below; a warm rim of lamp light on the side of his head at the "
   "viewer's right; behind him, out of focus and dark: the closed front door and the blue window with lit tower blocks at the viewer's left. " + NOTEXT, [LS, AN])
MREF = ("The attached character sheet shows Logan's Mum exactly (face, wavy ash-blonde hair going silver, sage-green quilted vest over a dark-red and "
        "cream plaid shirt): keep her identical, drawn with the same clean anime line and soft cel shading as the other characters of this series "
        "(not more realistic). The other attached image is the family farm behind her: the same red barn with white trim, silver silo and cornfield.")
PORCH = ("She is on the wooden front PORCH of a white farmhouse in bright fresh MORNING light (cool blue sky, low warm sun from the side): a white "
         "porch post and rail beside her; far behind her, small and slightly out of focus, the green-gold CORNFIELD, the RED BARN with white trim and "
         "the silver silo from the attached farm image.")
K['mum_porch'] = j('mum_porch.png', STYLE + "\n" + MUM + "\n" + MREF + "\n"
   "Image: what a VIDEO CALL camera sees. Mum from the chest up, close to the camera, FACING THE CAMERA squarely and LEANING IN toward it a little "
   "as people do on video calls, head slightly tilted, centred in the frame, her face in the upper-middle of the picture. " + PORCH + " Her eyebrows "
   "are raised and she peers warmly into the camera with a fond, slightly puzzled closed-mouth smile. MOUTH CLOSED. No hands in the picture, no "
   "phone, no mug. Light freckles, laugh lines, grey-blue eyes. " + NOTEXT, [MS, FARM])
K['mum_phone'] = j('mum_phone.png', STYLE + "\n" + MUM + "\n" + MREF + "\n"
   "Image: what a VIDEO CALL camera sees. Mum on the same porch holds her OWN SMARTPHONE up to the camera to show us its screen. The phone is BIG "
   "in the picture: upright (portrait), in the CENTRE-RIGHT of the frame, close to the camera, about two thirds of the picture's height, seen "
   "almost straight on, its SCREEN FACING US. The screen is completely BLANK: one flat plain DARK-GREY rectangle with nothing on it at all (no "
   "icons, no picture, no reflection, no text). A plain thin black phone body, no logo, no camera bump visible. Her RIGHT hand holds it from "
   "below and behind: the thumb lies along the lower left edge of the phone and the four fingertips just show at its right edge, the rest of the "
   "hand hidden behind the phone; a plain gold wedding band is NOT visible. Her face is at the LEFT of the picture beside the phone, a little "
   "further back, looking into the camera past the phone with a hopeful, careful, loving expression, eyebrows up, MOUTH CLOSED in a small smile. "
   + PORCH + " Exactly one hand visible, five fingers. " + NOTEXT, [MS, FARM])
K['desk_plate'] = j('desk_plate.png', STYLE + "\n"
   "The attached image is Logan's apartment at night: this is a close view of the top of the SAME dark wooden desk under the same lamp.\n"
   "Image: a CLOSE view looking steeply DOWN at the top of a small dark WOODEN DESK at night, lit by the warm pool of an angle-poise desk lamp "
   "(the lamp's black base and the bottom of its arm at the far LEFT edge of the picture; the lamp head is out of frame above). The warm light "
   "falls in a soft round pool in the MIDDLE of the desk and fades to dark blue-brown at the edges. Along the TOP edge of the picture: the front "
   "edge of a CLOSED plain grey laptop (no logo). At the far RIGHT edge: a smartphone in a plain PINK case lying face-down, partly out of frame. "
   "The whole MIDDLE of the picture is EMPTY bare dark wood with visible grain, in the lamp light: nothing lies there at all (no disc, no coin, "
   "no tools, no cup, no paper). No hands, no people. " + NOTEXT, [AN])
K['glasses_hand'] = j('glasses_hand.png', STYLE + "\n"
   "The attached character sheet shows Logan: copy his exact GLASSES (thin dark-grey rectangular frames with slightly rounded corners, thin "
   "straight temple arms, clear lenses) and his brown corduroy jacket sleeve.\n"
   "Image: seen through Logan's own eyes, a CLOSE view looking down over his dark wooden desk at night (warm lamp light from the upper left, dark "
   "blue shadows). His LEFT HAND comes in from the LOWER LEFT of the picture, in the tan-brown corduroy jacket cuff, and holds his GLASSES up in "
   "front of him, which he has just taken OFF: he holds them by the hinge end of one temple arm, pinched between his thumb and the side of his "
   "index finger, the other three fingers curled loosely under. The glasses are OPEN (both temple arms unfolded), tilted at a slight angle, "
   "floating above the desk in the upper-middle of the picture, both lenses turned toward us and clearly visible, each lens a clear pale "
   "rectangle about a seventh of the picture's width. They are his PLAIN glasses: thin dark-grey frames only, NOTHING attached, no gold part "
   "anywhere, no module. Below and to the RIGHT of the hand, the bare dark wooden desk top in the lamp light is EMPTY (clear wood, nothing lying "
   "on it). Exactly ONE hand, five fingers (thumb, index and three curled fingers), a left hand. No face, no second hand. " + NOTEXT, [LS])
K['logan_nog'] = j('logan_nog.png', STYLE + "\n" + LOGAN + EVERYDAY + HEAL + "\n" + LREF + " But in THIS picture he has taken his glasses OFF.\n" + NIGHT + "\n"
   "Image: a CLOSE-UP of Logan's face and collar, front view turned very slightly, at his desk at night. He is NOT wearing glasses: his eyes and "
   "the bridge of his nose are bare, there are no glasses anywhere in the picture. He looks DOWN at something small on the desk in front of him "
   "(out of frame), eyes lowered, brows drawn together: worn out and grieving for a second, then stubborn. MOUTH CLOSED. The short white tape "
   "strip lies across the bridge of his nose; a FAINT PINK handprint on his LEFT cheek (viewer's right) and one on his RIGHT cheek (viewer's "
   "left); a thin dark scab on the middle of his lower lip; a last faint yellow trace on the skin at the outer corner of his LEFT eye (viewer's "
   "right) only. Clean-shaven, no blood. Grey-blue eyes. Warm lamp light on the viewer's right side of his face, cold blue shadow on the other; "
   "the dark room out of focus behind. The cream fleece collar and brown corduroy jacket at the bottom of the frame. " + NOTEXT, [LS])
K['puck_open'] = j('puck_open.png', STYLE + "\n"
   "The attached prop sheet shows a small flat CRUSHED dull dark-gold metal disc with a scalloped rim and a cracked dark lens in the middle: this "
   "picture shows that SAME object (same dark bronze-gold metal, same scalloped crushed rim, same size) after it has been PRIED OPEN.\n"
   "Image: a CLOSE view looking steeply down at a dark wooden desk top at night in a warm pool of desk-lamp light. In the centre lies the crushed "
   "disc, pried open like a TIN CAN: its thin top skin has been levered up and peeled back on one side like the lid of a tin, bent upward and "
   "still attached at one edge, the same dark bronze-gold metal with the scalloped rim. Inside the open shell: a tiny flat dark-green circuit "
   "board, cracked across, with one small square bright-GOLD microchip sitting in the middle of it, undamaged and catching the light, and a tiny "
   "cracked glass bead beside it. Lying on the desk just to the RIGHT of the disc: one small flat-head precision SCREWDRIVER with a plain red "
   "handle, and two tiny loose screws. Nothing else on the desk. No hands, no people. The disc does not glow. " + NOTEXT, [PK])
HANDC = ("the hand is Logan's LEFT hand, fair skin, with the cuff of his tan-brown corduroy jacket at the edge of the picture; exactly ONE hand, "
         "exactly five fingers, natural anatomy")
K['chip'] = j('chip.png', STYLE + "\n"
   "Image: an EXTREME CLOSE-UP at a dark wooden desk at night, warm desk-lamp light, the desk and a few tiny tools out of focus behind. A hand "
   "holds a pair of fine pointed steel TWEEZERS the way you hold a pen, between the thumb, index and middle fingers, the ring and little fingers "
   "curled; " + HANDC + ". The tips of the tweezers grip ONE small flat square bright-GOLD MICROCHIP the size of a thumbnail, held up in the "
   "centre of the picture, intact and undamaged, with fine gold contact lines along its edges and a tiny glint of light on it. The chip does not "
   "glow. Nothing is written on the chip. " + NOTEXT)
K['lens'] = j('lens.png', STYLE + "\n"
   "Image: an EXTREME CLOSE-UP at a dark wooden desk at night, warm desk-lamp light, dark blurred background. A hand is held up with the INDEX "
   "FINGER extended, pointing upward, its pad toward us, the other three fingers curled into the palm and the thumb resting against the middle "
   "finger; " + HANDC + ". Balanced on the TIP of the index finger sits one tiny clear GLASS BEAD LENS, like a small transparent marble about half "
   "the width of the fingertip, with a clear dark CRACK running right through it and a small chip missing: broken. The bead does not glow. " + NOTEXT)
K['clamp'] = j('clamp.png', STYLE + "\n" + GLASS + "\n"
   "The attached four-panel sheet shows these exact glasses: copy the frames and the small ribbed gold module exactly.\n"
   "Image: a CLOSE view at a dark wooden desk at night, warm desk-lamp light from the upper left, dark blue shadows. In the centre stands a small "
   "steel DESK CLAMP (a little bench vice screwed to the edge of the desk, plain steel, two flat jaws). The jaws hold the glasses gently by the "
   "front of the frame near the bridge, so the glasses sit level and OPEN, seen from BEHIND, from the wearer's side: both temple arms come TOWARD "
   "the camera and the lenses are at the far side. On the temple arm at the VIEWER'S RIGHT, close to its hinge, sits the ONE small ribbed "
   "matte-gold barrel module, just fitted; the temple arm on the viewer's left is completely plain. Beside the clamp on the right, a slim "
   "SOLDERING IRON rests on a small coiled wire stand, its hot tip pointing toward the module, and a thin grey CURL OF SMOKE rises from a tiny "
   "bright bead of fresh solder at the module. A small flat-head screwdriver with a red handle and fine tweezers lie on the desk. No hands, no "
   "people, no glow from the glasses. " + NOTEXT, [LG])
K['palm'] = j('palm.png', STYLE + "\n" + GLASS + "\n"
   "The attached four-panel sheet shows these exact glasses (see its bottom-right panel for this view) and the other attached sheet shows Logan's "
   "jacket sleeve and skin tone.\n"
   "Image: seen through Logan's own eyes, a CLOSE view of his open LEFT HAND held out flat, palm UP, over his dark wooden desk at night (warm "
   "lamp light, dark blue shadows, a soldering iron and small tools out of focus on the desk beyond). The hand comes in from the BOTTOM of the "
   "picture with the tan-brown corduroy cuff at the wrist; the four fingers point away from us toward the top of the picture and the THUMB is on "
   "the LEFT side of the hand (a left hand, palm up). Lying on the palm are the finished glasses, OPEN, seen from the wearer's side: the two "
   "temple arm tips point TOWARD the camera, lying across the heel of the hand, and the lenses are at the far side over the fingers. On the "
   "temple arm at the VIEWER'S RIGHT, close to its hinge, sits the ONE small ribbed matte-gold barrel module, the size of a shirt button; the "
   "temple arm on the viewer's left is completely plain. Thin dark-grey frames, clear lenses, no glow. Exactly ONE hand, exactly five fingers. "
   "No face. " + NOTEXT, [LG, LS])
LGREF = (" The second attached sheet (four panels) shows the Lantern glasses on his face from the front and from his right side: copy the glasses "
         "and the position and size of the small gold module exactly.")
K['wear'] = j('wear.png', STYLE + "\n" + LOGAN + EVERYDAY + HEAL + MODULE + "\n" + LREF + LGREF + "\n" + NIGHT + "\n"
   "Image: a CLOSE-UP of Logan's head and collar in THREE-QUARTER view from HIS RIGHT side: his nose points toward the VIEWER'S RIGHT, so we see "
   "HIS RIGHT cheek, right ear and right temple. He has just put the finished glasses on and sits very still with his EYES CLOSED, both eyelids "
   "shut, face calm, holding his breath, MOUTH CLOSED. The Lantern glasses are ON his face: the temple arm running from the frame back to his "
   "right ear is fully visible, and on it, just behind the hinge, the ONE small ribbed matte-gold barrel module, clear and unmistakable, near his "
   "right temple. The white tape strip lies across the bridge of his nose under the glasses bridge; a FAINT PINK handprint on his right cheek "
   "(the cheek toward us); a thin dark scab on his lower lip; NO yellow bruise on this side. Clean-shaven. Warm lamp light on his face from the "
   "viewer's right, deep blue night shadow behind; the first grey-blue of dawn in the window far behind him. No glow on the lenses. No hands. " + NOTEXT, [LS, LG])
K['alive'] = j('alive.png', STYLE + "\n" + LOGAN + EVERYDAY + HEAL + MODULE + "\n" + LREF + LGREF + "\n"
   "Image: a CLOSE-UP of Logan's face and collar, FRONT view facing the camera squarely, at his desk just before dawn (dark blue room behind, a "
   "little warm lamp light from the viewer's right). The Lantern glasses are ON: from the front the gold module shows only as a tiny ribbed gold "
   "nub just outside the frame corner on the VIEWER'S LEFT (his right temple); nothing on the viewer's right side. His eyes are WIDE OPEN and "
   "bright, grey-blue, looking straight ahead in delight and disbelief, eyebrows up, and he has a big, real, boyish closed-lip SMILE, the first "
   "real smile in days, cheeks lifted. MOUTH CLOSED, lips together, smiling. The white tape strip across the bridge of his nose; a FAINT PINK "
   "handprint on his LEFT cheek (viewer's right) and one on his RIGHT cheek (viewer's left); a thin dark scab on the middle of his lower lip; a "
   "last faint yellow trace on the skin at the outer corner of his LEFT eye (viewer's right) only. Clean-shaven. The lenses are clear and "
   "colourless with NO reflections and NO glow (light is added later). No hands. " + NOTEXT, [LS, LG])
K['wry'] = j('wry.png', STYLE + "\n" + LOGAN + EVERYDAY + HEAL + MODULE + "\n" + LREF + LGREF + "\n"
   "Image: a CLOSE-UP of Logan's face and collar, front view with his head turned just slightly toward the viewer's right, at his desk just "
   "before dawn (dark blue room behind, a little warm lamp light from the viewer's right). The Lantern glasses are ON: the gold module shows as a "
   "small ribbed gold nub just outside the frame corner on the VIEWER'S LEFT (his right temple); nothing on the viewer's right side. His "
   "expression is WRY and fond: a crooked, lopsided closed-lip half-smile, one corner of the mouth up, one eyebrow raised, eyes glancing down and "
   "to the side at something small in the lower corner of his view, amused and a little rueful, like a man teased by a friend. MOUTH CLOSED. The "
   "white tape strip across the bridge of his nose; a FAINT PINK handprint on his LEFT cheek (viewer's right) and one on his RIGHT cheek "
   "(viewer's left); a thin dark scab on the middle of his lower lip; a last faint yellow trace on the skin at the outer corner of his LEFT eye "
   "(viewer's right) only. Clean-shaven. The lenses are clear and colourless with NO reflections and NO glow. No hands. " + NOTEXT, [LS, LG])
K['pov_room'] = j('pov_room.png', STYLE + "\n" + APT + "\n"
   "The attached images are this exact room (at night, and in the morning with the tools on the desk): the same desk, lamp, noodle cups and the "
   "same dark metal FOLDING CHAIR.\n"
   "Image: seen through Logan's own eyes as he stands beside his desk just before dawn, looking DOWN at it: NO people and NO hands in the "
   "picture. In the LEFT half: the dark wooden desk top seen from above at an angle, in the warm pool of the angle-poise lamp (lamp at the far "
   "left): a small steel desk clamp, a slim soldering iron on its coiled stand, fine tweezers, a small red-handled screwdriver, a few tiny "
   "screws, the closed grey laptop pushed to the back and a smartphone in a plain pink case face-down. In the RIGHT half, standing on the dark "
   "wooden floor a little way back from the desk, the EMPTY dark metal FOLDING CHAIR he has just stood up from, seen whole from above and in "
   "front at a three-quarter angle: thin dark tubular steel frame, flat dark seat, curved backrest, crossed folding legs, complete from the top "
   "of its backrest to all four feet on the floor, with clear dark floor all around it. Deep blue night shadows, a faint cold grey-blue first "
   "light from the window at the right edge. Nothing glows. " + NOTEXT, [AN, AM])
MOUTH = {}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        body = MOUTH[k]
        if body.startswith('!'): prompt = body[1:]
        else: prompt = ("Change only the mouth inside the editable area: " + body + ". The open mouth spans the FULL width of the original closed mouth line, from the left "
                        "corner all the way to the right corner; both corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted "
                        "to one side. The whole open mouth, including the full lower-lip outline, sits well inside the editable area with clear skin below it. Exactly "
                        "ONE mouth; nothing of the old closed line remains. Do not change the nose, the tape, the cheeks, the chin, the glasses or anything else.")
        open(P + k + '.txt', 'w').write(prompt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
LO = "a dark open mouth with the upper teeth visible, the same skin and line weight; the lower lip keeps its small dark scab"
MOUTH.update({
    'call_open': "the young man is speaking with an awkward little smile: his mouth half open mid-word, " + LO,
    'front_open': "the young man is speaking quietly, tired and flat: his mouth a little open mid-word, not smiling: a small dark opening with a thin strip of the upper teeth at the top only, NO lower teeth, NO white outline around the lips, the lips in his normal skin colour with the same thin dark line weight; the lower lip keeps its small dark scab",
    'mum_open': "the woman is speaking warmly: her mouth open mid-word in a soft smile, a dark opening with the upper teeth visible, natural lips in the same soft colour, the same skin, laugh lines and line weight",
    'alive_open': "the young man shouts one happy word: his mouth WIDE open in a big delighted open smile, upper teeth visible, a dark inside, the same skin and line weight; the lower lip keeps its small dark scab",
    'wry_open': "the young man says a few dry words through his crooked half-smile: his mouth slightly open mid-word, a small dark opening with the edge of the upper teeth, one corner still turned up, the same skin and line weight; the lower lip keeps its small dark scab",
})
if __name__ == '__main__':
    if sys.argv[1] == 'patch':
        ks = sys.argv[2].split(','); json.dump(patch_jobs(ks), open(S + 'scripts/jobs_patch_' + ks[0] + '.json', 'w'), indent=1, ensure_ascii=False); print('patch jobs', ks)
    else:
        ks = sys.argv[1].split(','); q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
        js = [K[k] for k in ks]
        for d in js: d['quality'] = q
        json.dump(js, open(S + 'scripts/jobs_' + ks[0] + '.json', 'w'), indent=1, ensure_ascii=False); print('jobs', ks)
