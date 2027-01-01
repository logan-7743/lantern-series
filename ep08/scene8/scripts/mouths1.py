# Mouth-edit prompts for Ep08 scene 8, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_sheet1.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS, A
S = _R + '/ep08/scene8/'
LOGAN = "the blond young man "
WIDE = ", spanning the full width of the closed mouth, clean skin, no stubble, no marks"
MOUTH = {
 'read_open': LOGAN + "says something flat and grave: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible" + WIDE,
 'lafr_open': LOGAN + "admits something quietly: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible" + WIDE,
 'lgive_open': LOGAN + "speaks warmly: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible, corners slightly up" + WIDE,
 'lstay_open': LOGAN + "speaks calmly: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible, corners slightly up" + WIDE,
 'edge_open': LOGAN + "says something glum: his mouth a little open mid-word, a narrow dark opening with the upper teeth just visible" + WIDE,
 'eng_open': LOGAN + "speaks proudly, seen from the side: his mouth open mid-word, a dark opening with the upper teeth visible" + WIDE,
 'sgive_open': "the young woman speaks softly: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line",
 'sstay_open': "the young woman speaks softly, almost smiling: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line",
 'door_open': "the young woman speaks quietly: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line",
 'safr_open': "the young woman admits something quietly: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line",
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
    jobs.append({'out': f'crops/{name}.png', 'prompt': f'@ep08/scene8/prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [f'ep08/scene8/gen/crops/{name}_base.png'], 'mask': f'ep08/scene8/gen/crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(S + 'scripts/jobs_' + sys.argv[1] + '.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
