# Row 4.15, Bilibili: his LEFT hand pulls his own hair (one masked edit of lg_dignity -> gen/layers/lg_hair.png).  usage: hair_edit.py job | patch     (run from the project root)
import os, sys, json, numpy as np, cv2
S = 'ep08/scene4/'; G = S + 'gen/'; POLY = [(790, 90), (1130, 90), (1130, 1024), (905, 1024), (925, 860), (935, 560), (880, 400), (846, 335), (846, 235), (800, 190), (770, 165)]
if sys.argv[1] == 'job':
    m = np.full((1024, 1536), 255, np.uint8); cv2.fillPoly(m, [np.int32(POLY)], 0); cv2.imwrite(G + 'crops/hair_mask.png', np.dstack([np.zeros((1024, 1536, 3), np.uint8), m]))
    t = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. Change ONLY his arm on the VIEWER'S RIGHT (his own left arm); everything else stays exactly the same: face, glasses, bun and the hand that holds it, jacket front, jeans, background, colours, line weight.\n"
         "That arm no longer hangs down. It is raised: the upper arm goes out from the shoulder to the viewer's right, the elbow is sharply bent at about head height, and his hand has GRABBED a fistful of his OWN short blond hair at the top of his head on the viewer's right, and pulls it straight UP, hard, the tuft of hair standing up out of his fist, against the sky. The brown corduroy sleeve reaches the wrist. "
         "Where the old arm hung there is now only the side of his jacket, the roof, the parapet and the city: no second hand, nothing left of the old arm. His noble face does not change. Two arms in the whole picture, five fingers. No text.")
    open(S + 'prompts/lg_hair.txt', 'w').write(t); json.dump([{'out': 'lg_hair.png', 'prompt': '@' + S + 'prompts/lg_hair.txt', 'size': '1536x1024', 'quality': 'medium', 'refs': [G + 'lg_dignity.png'], 'mask': G + 'crops/hair_mask.png', 'fidelity': 'high'}], open(S + 'scripts/jobs_lg_hair.json', 'w'), indent=1)
else:                                       # the edit came back clean and in register, so the whole picture is used as the patch
    b = cv2.imread(G + 'lg_hair.png'); cv2.imwrite(G + 'layers/lg_hair.png', np.dstack([b, np.full(b.shape[:2], 255, np.uint8)])); open(G + 'layers/lg_hair.txt', 'w').write('0 0')
