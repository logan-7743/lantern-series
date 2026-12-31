# Composite reference sheets (drawn sheets only) so that one attached image carries several characters.  -> gen/refs/castA.png (clothes of rows 1-10), castB.png (fight kit, rows 11-18)
from PIL import Image
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/ref/'; G = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3/gen/refs/'
def tile(f, box, w=512, h=512, bg=(200, 200, 200)):
    im = Image.open(R + f).convert('RGB').crop(box); k = min(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    t = Image.new('RGB', (w, h), bg); t.paste(im, ((w - im.width) // 2, (h - im.height) // 2)); return t
def sheet(name, ts):
    s = Image.new('RGB', (1536, 1024), (200, 200, 200))
    for i, t in enumerate(ts): s.paste(t, (512 * (i % 3), 512 * (i // 3)))
    s.save(G + name)
sheet('castA.png', [tile('logan_hoodie.png', (860, 0, 1536, 676)), tile('luye.png', (900, 0, 1536, 636)), tile('siyu_ring.png', (680, 20, 1130, 470)),
                    tile('logan_hoodie.png', (60, 0, 860, 1024)), tile('luye.png', (60, 0, 900, 1024)), tile('siyu_cage.png', (600, 20, 1240, 1000))])
sheet('castB.png', [tile('logan_fight.png', (110, 10, 370, 270)), tile('luye_fight.png', (900, 0, 1536, 636)), tile('siyu_ring.png', (680, 20, 1130, 470)),
                    tile('logan_fight.png', (40, 0, 420, 1024)), tile('luye_fight.png', (40, 0, 900, 1024)), tile('baishifu.png', (1010, 0, 1536, 526))])
sheet('castC.png', [tile('logan_hoodie.png', (860, 0, 1536, 676)), tile('luye_fight.png', (900, 0, 1536, 636)), tile('baishifu.png', (1010, 0, 1536, 526)),
                    tile('logan_fight.png', (40, 0, 420, 1024)), tile('luye_fight.png', (40, 0, 900, 1024)), tile('baishifu.png', (30, 0, 420, 1024))])
