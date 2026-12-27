# Ep02 scene 1 wardrobe round: Logan redrawn in the Episode 2 outfit (black hoodie, black sweatpants tucked into grey socks, grey cap).
# usage: mkjobs3.py key,key,...  -> jobs_w.json     (patch keys go through mkjobs2.py as before)
import sys, json
S = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/scene1/'
_src = open(S + 'scripts/mkjobs2.py').read().split("\nif __name__")[0]
exec(_src)
exec(open(S + 'scripts/mkref.py').read().split("\nif __name__")[0].split("exec(open")[0] + "\n" + "\n".join(l for l in open(S + 'scripts/mkref.py').read().split("\nif __name__")[0].split("\n") if not l.startswith(('exec(', 'import', 'S ='))))
REF = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/ref/logan_ep02_outfit.png'
OLD = G + 'old_outfit/'
L2 = LOGAN + EYE2 + "\n" + OUTFIT2
SHEET = ("The FIRST attached image is Logan's character sheet for this episode: his exact look (face, grey cap, glasses, black eye, bandage, black hoodie, "
         "black sweatpants tucked into grey socks, plain white shoes). Keep all of it identical.")
PREV = (" The SECOND attached image is an EARLIER version of this exact shot in which he wears the WRONG clothes (a navy jacket, no cap): keep the same "
        "composition, camera, pose, expression, background and lighting as that image, but draw Logan in the Episode 2 outfit with the grey cap ON. "
        "No navy jacket, no white sleeve stripes anywhere.")
CAPF = " Under the cap brim both eyes, the glasses and the black eye are clearly visible and well lit (the brim casts only a light shadow on his forehead)."
W = {}
def w(k, body, refs, bg=STBG): W[k] = j(k + '.png', STYLE + "\n" + L2 + "\n" + SHEET + (PREV if len(refs) > 1 and 'old_outfit' in refs[1] else '') + "\n" + bg + "\n" + body + " " + NOTEXT, refs)
w('street_wide', "Image: a WIDE establishing shot looking down the length of the lane from slightly above head height, the shops and stalls crowding both sides and "
   "receding to a bright hazy vanishing point, red lanterns strung across the top. Logan is in the middle distance but clearly readable (about ONE THIRD of the frame height), "
   "FULL BODY from cap to shoes, in the middle distance at the centre, jogging toward the camera mid-stride, the only blond person on the street. His LIGHT-GREY "
   "crew socks pulled up to mid-shin over the tucked-in black pant cuffs are clearly visible above his white shoes, and his feet are not cut off. A few small generic locals: a shopkeeper arranging fruit, someone on a scooter far away. "
   "On the right foreground, a steamed-bun stall with tall bamboo steamers and thick steam. The upper-left area of the frame is calm (awning and sky haze).",
   [REF, OLD + 'street_wide.png'], STREET)
w('run_side', "Image: a side-on medium shot (from the thighs up) of Logan RUNNING toward the RIGHT of the frame, body in profile, mid-stride, arms pumping in "
   "running form. His head is turned over his shoulder toward the camera: he stares longingly at something delicious just past the camera, eyebrows "
   "raised, eyes wide and tempted, mouth closed, a tiny drop of drool at the corner of his mouth. Because his face is turned to us, both eyes are "
   "visible, the black eye on his LEFT eye (viewer's right)." + CAPF + " A thin wisp of steam drifts across the bottom corner. Logan has exactly two arms. " + GROUND,
   [REF, OLD + 'run_side.png'], STBG + " The background is streaked sideways with soft horizontal motion blur.")
w('logan_grin', "Image: a medium-full shot (from the knees up) of Logan facing the camera on the street. He has stopped to say hello and is JOGGING ON THE SPOT: "
   "body upright, his LEFT arm bent at his side in running form, one knee slightly lifted; his RIGHT hand (on the viewer's left) is raised beside his "
   "shoulder in a small friendly open-palm wave. He looks down toward the lower LEFT of the frame (at a small child off-frame) with a big, warm, "
   "friendly CLOSED-mouth grin and raised eyebrows." + CAPF + " Slightly out of breath, a small sweat drop on his temple. Logan has exactly two arms. " + GROUND,
   [REF, OLD + 'logan_grin.png'])
w('logan_touch', "Image: a medium close-up (chest up) of Logan standing on the street facing the camera, gingerly touching the swollen cheek just BELOW his bruised "
   "LEFT eye with the fingertips of his LEFT hand (the hand on the viewer's right side of the frame) and WINCING at the sting: the bruised eye squeezed "
   "nearly shut, eyebrows pinched, lips pressed in a pained flat line (mouth CLOSED). He looks down toward the lower left (at a small child off-frame). "
   "His right arm hangs at his side. The hand does not cover his mouth." + CAPF + " Five fingers. " + GROUND, [REF, OLD + 'logan_touch.png'])
w('logan_phone', "Image: a medium close-up (chest up) of Logan standing on the street, turned slightly toward camera-right, holding a black smartphone to his RIGHT "
   "ear with his RIGHT hand (the hand and phone are on the viewer's LEFT side of the frame). He has just heard alarming news: eyes wide, eyebrows shot "
   "up, back straight, mouth CLOSED in a tight startled line. His LEFT arm hangs at his side, the left hand clenched in a fist at his hip. The phone "
   "does not cover his mouth or the black eye." + CAPF + " Logan has exactly two arms. " + GROUND, [REF, OLD + 'logan_phone.png'])
w('logan_ok', "Image: a medium close-up (chest up) of Logan on the street, squared up to the camera, chin slightly raised, holding the black smartphone to his "
   "RIGHT ear with his RIGHT hand (the hand and phone are on the viewer's LEFT side of the frame). He has DECIDED: calm, confident and determined, "
   "eyebrows set low and firm, eyes steady and bright, a small confident CLOSED-mouth smile (lips together, one corner slightly up). His LEFT hand is a "
   "firm clenched fist of resolve raised HIGH beside his LEFT shoulder (at the viewer's right, at the height of his chin, NOT in front of his chest), "
   "leaving the centre of his chest clear. The phone and the fist do not cover his mouth or the black eye." + CAPF + " Logan has exactly two arms. " + GROUND,
   [REF, OLD + 'logan_ok.png'])
w('baozi_run', "Image: a dynamic FULL-BODY shot (cap to shoes all inside the frame, he fills about four fifths of the frame height) of Logan SPRINTING toward the "
   "right of the frame, leaning hard into the run, seen three-quarter from the front: a big round white steamed BUN is clamped in his teeth, filling "
   "his mouth, and his eyes and eyebrows are smug and PROUD. His RIGHT hand holds his black smartphone as his arms pump; his LEFT hand is an empty "
   "running fist. One foot off the ground, knee driving up: the light-grey socks pulled up over his tucked-in black pant cuffs and the plain white shoes "
   "are clearly visible. Both eyes visible, the black eye on his LEFT eye (viewer's right)." + CAPF + " Logan has exactly two arms and two legs. " + GROUND,
   [REF, OLD + 'baozi_run.png'], STBG + " A steamed-bun stall with bamboo steamers and steam behind him on the left.")
W['phone_hand'] = j('phone_hand.png', STYLE + "\n" + STBG + "\n"
   "The attached image is an earlier version of this exact shot: keep the SAME hand, phone, blank dark screen, composition and background, pixel for "
   "pixel where possible. Change ONLY the sleeve: it is now the cuff of a plain BLACK cotton HOODIE sleeve (ribbed black cuff, no stripe, no logo, no "
   "navy). The phone screen stays completely BLANK flat dark charcoal grey (nothing on it). Five fingers. " + NOTEXT, [OLD + 'phone_hand.png'])
W['mum_drag'] = j('mum_drag.png', STYLE + "\n" + KID + "\n" + MUM + KREF + "\n" + STBG + "\n"
   "Image: a medium-wide shot from BEHIND as Mum marches away from the camera up the lane, her BACK to us (we do not see her face at all), firmly "
   "towing the boy along by his LEFT wrist with her RIGHT hand; her LEFT hand carries TWO full translucent plastic shopping bags together (exactly two "
   "bags, side by side in the same hand: one with leafy greens, one with a leek poking out). The boy, being pulled along, twists his head and upper "
   "body back toward the camera and WAVES goodbye with his free RIGHT hand held high, beaming with a big happy closed-mouth smile. They are on the "
   "left-centre of the frame, a few steps away. Each person has exactly two arms. " + GROUND + " " + NOTEXT, [KP, OLD + 'mum_drag.png'])
W['cap_on'] = j('cap_on.png', STYLE + "\n" + L2 + "\n" + SHEET + " The SECOND attached image shows his tiny studio apartment this morning (the same "
   "room: dark-wood desk against the wall, black desk lamp, silver laptop, orange instant-noodle cups, glowing gold lantern device, the sealed gold "
   "envelope on the desk, metal folding chairs, unmade bed, plain pale walls, grey curtains, warm morning sun): draw the SAME small, cheap, cluttered "
   "room. No plants, no framed pictures, no bookshelves.\n"
   "Image: a LOW shot across the dark-wood desk top in warm golden MORNING sunlight. In the sharp FOREGROUND, on the left half of the frame, the thick "
   "matte GOLD envelope lies flat on the desk, still SEALED with its round black wax seal (the seal is blank), completely uncovered, nothing on top of it; "
   "behind it the palm-sized ribbed gold paper-lantern-shaped device glows softly and a stack of orange instant-noodle cups stands at the left edge. On "
   "the RIGHT half of the frame, a few steps away, Logan is WALKING AWAY toward his plain grey apartment door, seen from BEHIND, FULL BODY and fairly "
   "large (about two thirds of the frame height): plain grey cap on his head, black hoodie, black sweatpants tucked into light-grey socks, in his "
   "socks (no shoes on yet), his plain white running shoes dangling from his RIGHT hand by their heels, his LEFT hand reaching for the door handle. "
   "We do not see his face. Small bare pale-walled room. Logan has exactly two arms. " + GROUND + " " + NOTEXT, [REF, G + 'wide_sleep.png'])
if __name__ == '__main__':
    ks = sys.argv[1].split(',') if len(sys.argv) > 1 else list(W)
    json.dump([W[k] for k in ks], open(S + 'scripts/jobs_w.json', 'w'), indent=1, ensure_ascii=False); print(len(ks))
