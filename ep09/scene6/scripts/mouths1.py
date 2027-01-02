# Mouth-edit prompts for Ep09 scene 6, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS
S = 'ep09/scene6/'; A = S + 'gen/'
MAN = "the blond young man %s: his mouth open mid-word, a dark opening with the upper teeth visible, spanning the full width of the closed mouth, corners where they are, a natural cartoon talking mouth, not a shout, clean skin; his nose%s not changed"
GIRL = "the young woman %s: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line"
MOUTH = {
 'twol_open': MAN % ("asks something, proud and puzzled", ' and his glasses are'), 'hard_open': MAN % ("says something low and angry through a tight jaw", ' and his glasses are'), 'off_open': MAN % ("says something quietly", ' is'), 'blank_open': MAN % ("says one word, baffled", ' is'), 'forty_open': MAN % ("says something in despair", ' is'),
 'twor_open': GIRL % "corrects a word, dry", 'sph_open': GIRL % "speaks calmly and dangerously", 'wr_open': GIRL % "speaks fast and businesslike", 'deal_open': GIRL % "says one final word", 'tl_open': GIRL % "says something flat, without any expression",
 'fin_gloves': "on the empty wet wooden counter lies ONE PAIR of small open-finger plain BLACK MMA GLOVES, just thrown there, one half on top of the other, seen from slightly above, short dark contact shadows on the wood, no logo; the wood around them, the lamp light and the man are not changed",
 'gloves': "in the middle of the flat bright GREEN panel float ONE PAIR of small open-finger plain BLACK MMA GLOVES held together by their wrist straps, seen from the side, soft warm light, crisp edges, no logo, no hands, no shadow; the background stays perfectly flat pure green",
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless the panel says otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is opened, and the whole open mouth sits inside the face. Panels without a face get only what is described.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(_R + '/' + S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(_R + '/' + S + 'scripts/jobs_patches.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
