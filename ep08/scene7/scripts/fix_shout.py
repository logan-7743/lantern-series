# The shouting mouth of si_hit was drawn almost down to the chin: the patch is made 22 % lower in height, with the upper lip where it was.  Run once, right after prep_patches.py.
import os
_R = os.environ.get('LANTERN_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from PIL import Image
P = _R + '/ep08/scene7/gen/layers/si_hit_open'
im = Image.open(P + '.png').convert('RGBA'); x, y = map(int, open(P + '.txt').read().split()); n = round(im.height * .78)
im.resize((im.width, n), Image.LANCZOS).save(P + '.png'); open(P + '.txt', 'w').write(f'{x} {y + round((im.height - n) * .22)}'); print(im.size, n, y)
