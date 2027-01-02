# Mouth-edit prompts for Ep09 scene 8, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_sheet1.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep09/scene8/'
LOGAN = "the blond young man "
WIDE = ", spanning the full width of the closed mouth, clean skin, no stubble, no marks"
MOUTH = {
 'two_open': "the black-haired young woman speaks without any expression: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, the same thin line",
 'lsay_open': LOGAN + "says something half joking: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible, corners slightly up" + WIDE,
 'tiema_open': "the kind older woman speaks warmly, smiling: her mouth open mid-word, a dark opening with the upper teeth visible, corners up, spanning the full width of the closed smile; the smile folds beside it stay",
 'lhear_open': LOGAN + "speaks calmly and surely: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible" + WIDE,
 'lface_open': LOGAN + "says something that is hard to say: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible; the same pale light from below" + WIDE,
 'siyu_open': "the brown-haired young woman speaks softly and sadly: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line",
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless stated otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is opened, and the whole open mouth sits inside the face.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': f'crops/{name}.png', 'prompt': f'@ep09/scene8/prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [f'ep09/scene8/gen/crops/{name}_base.png'], 'mask': f'ep09/scene8/gen/crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(S + 'scripts/jobs_' + sys.argv[1] + '.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
