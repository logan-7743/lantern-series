# Mouth-edit prompts for Ep09 scene 1, one masked edit per SHEET of six 512 px tiles (see tiles.py).  usage: mouths1.py sheet1 [sheet2]  -> jobs_patches.json
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import sys, json
from prep_crops import SHEETS
S = 'ep09/scene1/'; A = S + 'gen/'
BARE = "the same clean skin and line weight, no stubble, no marks, the glasses untouched"
MOUTH = {
 'open_shut': "the blond young man's mouth is CLOSED now: instead of the big open shout there is ONE wide closed beaming smile, a single thin dark curved line from corner to corner with a hint of the lower lip under it, and smooth clean skin everywhere else in the area; no teeth, no tongue, no dark opening",
 'ma_open': "the small woman asks something kindly: her mouth is open mid-word in a smile, a small rounded dark opening the full width of the closed line, upper teeth as one clean white band, soft pink lips, corners lifted exactly where they were",
 'trio_open': "the blond young man asks a baffled question: mouth open mid-word, a dark opening the full width of the closed line, a thin even strip of the upper teeth, both corners exactly where they were, " + BARE,
 'poli_open': "the blond young man speaks happily and politely: his smile is open mid-word, a dark opening the full width of the closed line, upper teeth as one clean white band, both corners lifted exactly where they were, " + BARE,
 'palm_open': "the blond young man protests in panic: mouth open mid-word, a dark opening the full width of the closed line, a strip of the upper teeth, both corners exactly where they were, " + BARE,
 'bowl_open': "the small woman in PROFILE, facing right, speaks: her lips part a little more at the front, a small dark wedge-shaped opening between the upper and the lower lip, the corner exactly where it was, the outline of nose and chin unchanged",
 'wrap_open': "the young woman speaks flatly, almost without moving her face: her mouth only slightly open, a narrow dark gap the full width of the closed line, a hint of the upper teeth, corners level and exactly where they were, no smile",
 'fist_open': "the young woman speaks flatly, almost without moving her face: her mouth slightly open, a narrow dark gap the full width of the closed line, a thin strip of the upper teeth, natural soft lips, corners level and exactly where they were, no smile",
 'mutt_open': "the blond young man mutters gloomily: mouth a little open mid-word, a low dark opening the full width of the closed line, a thin strip of the upper teeth, corners exactly where they were, " + BARE,
 'eyes_half': "change ONLY the young woman's two EYES, not her mouth: her eyelids have lifted a little, the eyes are now normally open, the same dark-brown irises looking in the same direction to the left; eyebrows, hair strands and nose stay exactly the same",
 'eyes_wide': "change ONLY the young woman's two EYES, not her mouth: her eyes are now opened VERY WIDE in silent alarm, round, white visible above and below the small dark-brown irises, still looking to the left, upper lids high; eyebrows, hair strands and nose stay exactly the same",
}
POS = ['top-left', 'top-middle', 'top-right', 'bottom-left', 'bottom-middle', 'bottom-right']
jobs = []
for name in sys.argv[1:]:
    ks = SHEETS[name]
    txt = ("Hand-drawn 2D anime illustration, clean line art, flat cel shading. This image is a contact sheet: a 3 by 2 grid of SEPARATE square panels, "
           "each one a close-up crop of a different drawing. Keep the grid, every panel border and every panel exactly where it is. In each panel change "
           "ONLY the small area described (the mouth, unless stated otherwise); everything else in every panel stays exactly as it is: same face position, "
           "same size, same colours, same line weight, same lighting. Each panel keeps exactly ONE mouth; nothing of the old closed mouth line remains where "
           "a mouth is changed, and the whole open mouth sits inside the face.\n")
    for i, k in enumerate(ks): txt += f"Panel {i + 1} ({POS[i]}): {MOUTH[k]}.\n"
    if len(ks) < 6: txt += "The remaining dark empty panels stay dark and empty.\n"
    txt += "No text, no letters, no captions, no numbers."
    open(_R + '/' + S + f'prompts/{name}.txt', 'w').write(txt)
    jobs.append({'out': f'crops/{name}.png', 'prompt': '@' + S + f'prompts/{name}.txt', 'size': '1536x1024', 'quality': 'medium',
                 'refs': [A + f'crops/{name}_base.png'], 'mask': A + f'crops/{name}_mask.png', 'fidelity': 'high'})
json.dump(jobs, open(_R + '/' + S + 'scripts/jobs_patches.json', 'w'), indent=1, ensure_ascii=False); print(len(jobs))
