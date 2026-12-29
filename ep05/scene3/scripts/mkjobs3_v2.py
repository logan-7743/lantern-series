# Ep05 scene 3, v2 (owner note: "the panda looked terrible"): the panda is DRAWN INTO the yard instead of a sheet cut-out pasted on the set painting.
# usage: mkjobs3_v2.py key[,key]   -> jobs_v2.json     keys: pov2 (wide POV over the rail), sleep2 (closer, asleep), back2 (closer, back turned), est (redraw)
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
S = R + 'ep05/scene3/'; G = S + 'gen/'; P = S + 'prompts/'; REF = R + 'ep05/ref/'
ns = {}
exec(open(REF + 'scripts/mkjobs.py').read().split("\nK = {}")[0].replace("def j(", "def _j_unused("), ns)
STYLE, NOTEXT, PANDA = (ns[k] for k in ('STYLE', 'NOTEXT', 'PANDA'))
SET = REF + 'set_panda.png'; PA = REF + 'panda.png'
def j(out, prompt, refs, size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    return {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q, 'refs': list(refs), 'fidelity': fid}
SHEET = ("the panda sheet: it shows the panda exactly (heavy saggy body, GRUBBY yellowish-cream fur with flat grey-green stain patches, black ears, eye "
         "patches, shoulders, arms and legs, a bamboo leaf stuck on its head, flat matte colour with clean thin dark outlines): keep the animal identical. "
         "It is an animal, NOT a cute mascot: no big sparkling eyes, no smile, no blush.")
LIE = ("the PANDA lies FLAT ON ITS BACK, fast asleep, exactly the LEFT-hand pose of the sheet: round belly up toward the sky, head at the LEFT end resting "
       "on the logs, face up, mouth hanging open with the pink TONGUE lolling out, eyes shut, one black arm flopped out on the logs, both black hind legs "
       "flopped open at the RIGHT end with the dark soles showing, the bamboo leaf stuck on its head. Its whole weight is ON the logs: its back, head, arm "
       "and legs press down on the platform, and there is a soft dark CONTACT SHADOW on the logs all along underneath it. It does not float, it does not "
       "hang over the edge, and it is not a sticker: it is drawn into the picture in the same light as the yard (soft misty morning daylight from the "
       "upper right), flat matte colours with clean thin dark outlines, the same drawn look as the rest of the image.")
YARD = ("the panda yard of the set image: the low platform of round weathered LOGS on short log legs with a log RAMP coming down toward the camera, short "
        "dry grass, the big loose heap of cut green bamboo on the ground at the left, the tree with the black TYRE SWING at the right, a dense wall of "
        "tall green bamboo in pale morning mist behind.")
K = {}
K['pov2'] = j('pov2.png', STYLE + "\n" + PANDA + "\nThe FIRST attached image is THE SET, a painting of a panda yard seen from the visitor path: keep its "
   "layout, colours and misty morning light. The SECOND attached image is " + SHEET + "\nImage: a first-person view from the visitors' railing, standing AT "
   "the rail and looking across the narrow grassy moat into " + YARD + " The camera is closer than in the set image: the platform spans the middle of "
   "the frame from about one quarter to three quarters of the width, with the ramp in its middle. Across the very BOTTOM of the frame runs the top of "
   "the rustic log railing (one thick horizontal log on two or three short posts), out of focus. No paving, no signpost, no people. On top of the "
   "platform, on the part to the LEFT of the ramp, " + LIE + " The panda is about one fifth of the frame wide, clearly readable. The UPPER RIGHT of the "
   "frame (bamboo and mist, above the tyre swing) and the LOWER LEFT (grass and the bamboo heap) stay calm and uncluttered. Exactly one panda, no "
   "people. " + NOTEXT, [SET, PA])
K['sleep2'] = j('sleep2.png', STYLE + "\n" + PANDA + "\nThe FIRST attached image is the wide view of this exact moment: the panda asleep on its back on the "
   "log platform in the yard. The SECOND attached image is " + SHEET + "\nImage: the SAME yard, the SAME platform and the SAME panda in the SAME pose and "
   "the SAME spot as the first image, seen from the same direction but with a long lens, much CLOSER: a wide-screen medium shot. The left half of the "
   "log platform runs across the lower third of the frame, its front logs seen edge-on, a little of the top of the log ramp at the far RIGHT edge. On "
   "top of the platform, in the CENTRE of the frame, " + LIE + " The panda is about half the frame wide and seen whole, from the ear at the left to the "
   "hind feet at the right, with clear space all round it. Behind it only the soft wall of tall green bamboo in pale mist; the UPPER LEFT of the frame "
   "is calm misty bamboo with nothing else in it. Below the platform: the log legs, shadow and a little grass. Exactly one panda, no people, no "
   "railing. " + NOTEXT, ['@pov2', PA])
K['back2'] = j('back2.png', STYLE + "\n" + PANDA + "\nThe FIRST attached image shows the panda asleep on its back on the log platform. The SECOND attached "
   "image is " + SHEET + "\nImage: EXACTLY the same picture as the first image: same camera, same platform logs, same ramp at the right edge, same misty "
   "bamboo, same light. ONE change: the panda has got up and now SITS on the same spot of the platform with its BACK TO THE CAMERA, exactly the THIRD "
   "pose of the sheet (seen from behind): a huge round cream rump and back with grey-green stains, the black band across the shoulders, the two black "
   "ears and the bamboo leaf at the top, the small pale tail low in the middle, the black hind legs folded out to each side with its weight sunk down "
   "onto the logs. Its face is not visible. It sits slumped and heavy, a soft dark CONTACT SHADOW on the logs all round its base. On the logs just to "
   "the RIGHT of the panda there is a clear empty stretch of platform top, at least as wide as the panda. Flat matte colours, clean thin dark outlines, "
   "the same drawn look as the first image. Exactly one panda, no people, no railing, nothing else on the platform. " + NOTEXT, ['@sleep2', PA])
K['est'] = j('est.png', STYLE + "\n" + PANDA + "\nThe FIRST attached image is the finished wide shot. The SECOND attached image shows how the panda lies on "
   "the platform. Image: EXACTLY the first image, unchanged: the same nine visitors seen from behind along the log railing, the same young man in the "
   "tan corduroy jacket and the same young woman in the camel coat holding her phone up in her RIGHT hand in the middle, the same paving, the same "
   "blank signpost at the far left, the same platform, ramp, bamboo heap, tyre swing, trees and mist, the same camera. ONE change only: the small "
   "panda on top of the log platform (left of the ramp) now lies FLAT ON ITS BACK exactly as in the second image: belly up toward the sky, head at the "
   "LEFT end, mouth open, the black hind legs flopped open at the RIGHT end, a soft contact shadow under it on the logs. It is small in the distance, "
   "its whole body resting ON TOP of the platform. All the people keep their backs to the camera: no faces. The signboard stays completely blank. "
   "Exactly one panda. " + NOTEXT, ['@v1_replaced/est', '@sleep2'])
ks = sys.argv[1].split(',')
out = []
for k in ks:
    d = dict(K[k]); d['refs'] = [G + r[1:] + '.png' if r.startswith('@') else r for r in d['refs']]; out.append(d)
json.dump(out, open(S + 'scripts/jobs_v2.json', 'w'), ensure_ascii=False, indent=1); print([o['out'] for o in out])
