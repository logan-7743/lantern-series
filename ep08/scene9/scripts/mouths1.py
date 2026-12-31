# Mouth-edit prompts for Ep08 scene 9, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS
S = 'ep08/scene9/'; A = S + 'gen/'
MAN = "the blond young man %s: his mouth open mid-word, a dark opening with the upper teeth visible, spanning the full width of the closed mouth, corners where they are, a natural cartoon talking mouth, not a shout, clean skin; his nose and his glasses are not changed"
BAI = "the old man %s: his mouth open mid-word, a small dark opening with a hint of the upper teeth, spanning the full width of the closed mouth, the grey chin tuft below is not changed"
GIRL = "the young woman %s: her small mouth slightly open mid-word, a small dark opening with a hint of the upper teeth, soft lips, the same thin line"
MOUTH = {
 'baip_open': BAI % "reads out something insulting", 'go_open': BAI % "speaks, offended", 'wave_open': MAN % "calls out a cheerful goodbye", 'post_open': GIRL % "says something dry and flat",
 'plane_open': MAN % "says something in wonder", 'happy_open': MAN % "says something happily", 'read_open': MAN % "asks something slowly, not understanding", 'lock_open': GIRL % "reads a paper aloud quietly",
 'yes_open': MAN % "answers with a proud grin", 'door_open': BAI % "explains one word calmly",
 'wave_shut': "the young woman closes BOTH eyes in embarrassment: each eye is now only one clean dark downward-curved line of lashes where the eye was, smooth skin above it, no iris, no white of the eye; hair, brows and nose are not changed",
 'yes_bits': "these are three wooden training posts on a roof, and all three are now BROKEN: the LEFT post still stands but has only ONE short arm left; the MIDDLE post is snapped off just above its cross-shaped foot, a short jagged stump, and its long upper part lies on the roof floor in front; the RIGHT post is only its foot and a low jagged stump with one crooked arm tied on with string. Where wood is gone there is the evening city and the parapet, in the same style and colours. No people",
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless the panel says otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is opened, and the whole open mouth sits inside the face.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(_R + '/' + S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(_R + '/' + S + 'scripts/jobs_patches.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
