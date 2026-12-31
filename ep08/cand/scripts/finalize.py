# Run once on Dec 31: gave the kept drawings their final letters, moved the rest to rejected/, cut the gap, mirrored fall row 2. Kept as the record of what became what.
import os, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../ref/scripts'))
from paths import CAND as C
from PIL import Image, ImageOps
KEEP = {'hook_body_F': 'hook_body_A', 'hook_body_C': 'hook_body_B', 'hook_body_D': 'hook_body_C', 'counter_E': 'counter_A', 'counter_C': 'counter_B', 'counter_D': 'counter_C',
        'hook_rib_E': 'hook_rib_A', 'hook_rib_D': 'hook_rib_B', 'fall_A': 'fall_A', 'fall_B': 'fall_B', 'fall_C': 'fall_C', 'fall_D': 'fall_D'}
if __name__ == '__main__':
    os.makedirs(C + '_new', exist_ok=True)
    for f in sorted(os.listdir(C)):
        k = f[:-4]
        if not f.endswith('.png'): continue
        if k in KEEP: os.rename(C + f, C + '_new/' + KEEP[k] + '.png')
        else: os.rename(C + f, C + 'rejected/' + k + '_round.png')
    for f in os.listdir(C + '_new'): os.rename(C + '_new/' + f, C + f)
    os.rmdir(C + '_new'); os.system(f'{sys.executable} {C}scripts/gap.py {C}fall_B.png')
    shutil.copy(C + 'fall_C.png', C + 'rejected/fall_C_before_mirror.png'); ImageOps.mirror(Image.open(C + 'fall_C.png')).save(C + 'fall_C.png')
