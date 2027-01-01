# Pack mouth crops into 3x2 sheets of 512 px tiles for one masked edit per sheet, and split the edited sheet back into per-patch crops.
# usage: tiles.py pack sheet1 [sheet2 ...]   -> gen/crops/<sheet>_base.png, <sheet>_mask.png
#        tiles.py split sheet1 [...]         -> gen/crops/<key>.png (1024x1024, what prep_patches.py expects)
import sys
from PIL import Image
from prep_crops import CROPS, SHEETS, A, SCR, make
T = 512
def pack(name):
    ks = SHEETS[name]
    for k in ks: make(k).save(SCR + f"_mk_{k}.jpg")
    base = Image.new('RGB', (1536, 1024), (40, 40, 44)); mask = Image.new('RGBA', (1536, 1024), (0, 0, 0, 255))
    for i, k in enumerate(ks):
        xy = (T * (i % 3), T * (i // 3))
        base.paste(Image.open(A + f'crops/{k}_base.png').resize((T, T), Image.LANCZOS), xy)
        mask.paste(Image.open(A + f'crops/{k}_mask.png').resize((T, T), Image.LANCZOS), xy)
    base.save(A + f'crops/{name}_base.png'); mask.save(A + f'crops/{name}_mask.png')
def split(name):
    im = Image.open(A + f'crops/{name}.png').convert('RGB').resize((1536, 1024), Image.LANCZOS)
    for i, k in enumerate(SHEETS[name]):
        x, y = T * (i % 3), T * (i // 3); im.crop((x, y, x + T, y + T)).resize((1024, 1024), Image.LANCZOS).save(A + f'crops/{k}.png')
if __name__ == '__main__':
    for n in sys.argv[2:]: (pack if sys.argv[1] == 'pack' else split)(n)
