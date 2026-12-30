# One attached image instead of three keeps a candidate at about US$0.08: both fighters in kit on top, the empty ring below.
from PIL import Image
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/ref/'
o = lambda f: Image.open(R + f + '.png').convert('RGB')
def fit(im, w, h):
    k = min(w / im.width, h / im.height); return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
s = Image.new('RGB', (1536, 1024), (190, 190, 193))
L, Y, G = o('logan_fight'), o('luye_fight'), o('set_ring')
x = 0
for im, b in ((L, (55, 10, 435, 1015)), (L, (985, 10, 1430, 640)), (Y, (75, 10, 465, 985)), (Y, (500, 10, 870, 1010)), (Y, (965, 10, 1425, 600))):
    c = fit(im.crop(b), 330, 640); s.paste(c, (x, 0 if c.height > 600 else 60)); x += c.width + 18
print(x); g = G.crop((0, 300, 1536, 1024)); g = g.resize((784, 370)); s.paste(g, (376, 654)); s.save('refs/refs_fighters.png')
