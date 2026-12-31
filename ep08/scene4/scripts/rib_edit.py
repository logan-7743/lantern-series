# Row 2: the drawn hand lay across the middle of his belly; his bad rib is the LOWER RIGHT one (viewer's left).  usage: rib_edit.py job | paste     (run from the project root)
import os, sys, json, shutil, numpy as np, cv2
S = 'ep08/scene4/'; G = S + 'gen/'; POLY = [(500, 560), (640, 600), (690, 610), (905, 790), (905, 985), (600, 985), (540, 930), (440, 860), (440, 720)]
if sys.argv[1] == 'job':
    m = np.full((1024, 1536), 255, np.uint8); cv2.fillPoly(m, [np.int32(POLY)], 0); cv2.imwrite(G + 'crops/rib_mask.png', np.dstack([np.zeros((1024, 1536, 3), np.uint8), m]))
    t = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. Change ONLY his bent arm and hand on the VIEWER'S LEFT; everything else stays exactly the same: face, raised arm, jacket, background, colours, line weight.\n"
         "Now that hand is pressed FLAT against the side of his OWN LOWER RIBS on the VIEWER'S LEFT side of his body: the palm lies on the black T-shirt just inside the open jacket's edge on the viewer's left, at about x 660, y 740 in the picture, the fingers together, pointing to the middle of his chest and ending well before the middle of the T-shirt. "
         "The elbow is sharply bent, tucked back against his side, the upper arm close to his body, brown corduroy sleeve to the wrist. The rest of the black T-shirt, the belly and the belt line are EMPTY: no second hand, nothing left of the old hand. Exactly one hand with five fingers there. No text.")
    open(S + 'prompts/rib_fix.txt', 'w').write(t); json.dump([{'out': 'rib_fix.png', 'prompt': '@' + S + 'prompts/rib_fix.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [G + 'rib_down.png'], 'mask': G + 'crops/rib_mask.png', 'fidelity': 'high'}], open(S + 'scripts/jobs_rib_fix.json', 'w'), indent=1)
else:                                       # the edit came back whole and clean, so it replaces the drawing; the first one is kept in gen/raw
    if not os.path.exists(G + 'raw/rib_down.png'): shutil.copy(G + 'rib_down.png', G + 'raw/rib_down.png')
    shutil.copy(G + 'rib_fix.png', G + 'rib_down.png')
