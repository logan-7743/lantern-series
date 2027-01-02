# Reference boards for Ep09 scene 8: several drawn sheets on one picture, so that a drawing needs one or two references instead of four.   usage: boards.py
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))
from PIL import Image
R = _R + '/ep09/ref/'; O = _R + '/ep09/scene8/gen/raw/'; E8 = _R + '/ep08/scene8/gen/'
o = lambda f: Image.open(f if f.startswith('/') else R + f).convert('RGB')
h = o('logan_hoodie.png'); f = o('logan_fight.png'); g = h.getpixel((5, 5))
hd = f.crop((190, 20, 310, 130)); hd = hd.resize((int(120 * 1.12), int(110 * 1.12))); h.paste(hd, (207, 22))           # the bare face of the fight sheet on the hoodie figure
def logan(b):       # left third: the hoodie figure and his bare face twice (drawn in Episode 8, same clothes)
    b.paste(h.crop((100, 0, 460, 1024)).resize((300, 853)), (0, 0)); b.paste(o(E8 + 'lstay.png').crop((420, 130, 1000, 760)).resize((330, 358)), (300, 0)); b.paste(o(E8 + 'lafraid.png').crop((330, 90, 950, 760)).resize((330, 357)), (300, 364))
new = lambda: Image.new('RGB', (1536, 1024), g)
b = new(); logan(b); t = o('tielan_apron.png'); b.paste(t.crop((100, 20, 460, 1010)).resize((270, 742)), (640, 0)); b.paste(t.crop((560, 20, 900, 1010)).resize((255, 742)), (910, 0)); b.paste(t.crop((880, 60, 1536, 960)).resize((371, 509)), (1165, 0))
b.paste(o('set_yard_night.png').resize((420, 280)), (640, 744)); b.paste(o('set_yard_night.png').crop((0, 240, 420, 600)).resize((327, 280)), (1062, 744)); b.save(O + 'board_tl.png')
b = new(); logan(b); b.paste(o('siyu_ring.png').crop((720, 30, 1200, 1024)).resize((350, 725)), (640, 0)); b.paste(o('siyu_cage.png').crop((720, 20, 1400, 1024)).resize((490, 723)), (995, 0)); b.paste(o('set_yard_night.png').resize((435, 290)), (640, 730)); b.save(O + 'board_sy.png')
b = new(); logan(b); m = o('tiema.png'); b.paste(m.crop((40, 20, 440, 1010)).resize((300, 742)), (640, 0)); b.paste(m.crop((880, 60, 1536, 980)).resize((520, 729)), (950, 0)); b.paste(o('set_yard_night.png').resize((420, 280)), (640, 744)); b.save(O + 'board_tm.png')
