# Reference boards for scene 8: several drawn sheets on one picture, so that a drawing needs one or two references instead of four.   usage: boards.py
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))
from PIL import Image
R = _R + '/ep08/ref/'; O = _R + '/ep08/scene8/gen/raw/'
o = lambda f: Image.open(R + f).convert('RGB')
h = o('logan_hoodie.png'); f = o('logan_fight.png'); g = h.getpixel((5, 5))
hd = f.crop((190, 20, 310, 130)); hd = hd.resize((int(120 * 1.12), int(110 * 1.12))); h.paste(hd, (207, 22))           # the bare face of the fight sheet on the hoodie figure
b = Image.new('RGB', (1536, 1024), g)
b.paste(h.crop((60, 0, 480, 1024)), (0, 0)); b.paste(f.crop((960, 10, 1500, 700)).resize((400, 511)), (420, 0)); b.paste(h.crop((760, 640, 1536, 1024)).resize((400, 198)), (420, 511))
b.paste(o('siyu_ring.png').crop((720, 30, 1200, 1024)).resize((350, 725)), (820, 0)); b.paste(o('siyu_cage.png').crop((760, 20, 1010, 1010)).resize((183, 725)), (1170, 0)); b.paste(o('siyu_phone.png').crop((740, 0, 1220, 1024)).resize((183, 390)), (1353, 0))
b.paste(o('set_roof_night.png').crop((350, 130, 1536, 700)).resize((716, 299)), (820, 725)); b.save(O + 'board_two.png')
v = Image.new('RGB', (1536, 1024), g); v.paste(Image.open(_R + '/ep01/scene3/gen/v_ext.png').convert('RGB').resize((1000, 667)), (0, 0)); s = o('spies.png'); v.paste(s.crop((400, 0, 780, 1024)), (1000, 0)); v.paste(s.crop((770, 520, 1130, 1024)).resize((250, 350)), (0, 667)); v.save(O + 'board_van.png')
