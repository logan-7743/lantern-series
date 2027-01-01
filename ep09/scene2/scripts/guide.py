# Pose guides for the two right-hand punches: a flat code-drawn mannequin, near (right) arm in red, far (left) arm in blue. Only used as a reference picture for the image model.
import os as _os
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))
from PIL import Image, ImageDraw
def limb(d, pts, w, c):
    d.line(pts, fill=c, width=w, joint='curve')
    for x, y in pts: d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=c)
def guide(name, head, sh, hip, knees, feet, near, far, tilt=0):
    im = Image.new('RGB', (1536, 1024), (225, 225, 225)); d = ImageDraw.Draw(im); d.rectangle([0, 775, 1536, 1024], fill=(190, 200, 215))
    d.line([(1020, 20), (1020, 220)], fill=(120, 90, 60), width=10); d.rounded_rectangle([945, 215, 1090, 610], 50, fill=(185, 155, 115))
    limb(d, far, 40, (60, 110, 220))
    limb(d, [hip, knees[1], feet[1]], 62, (120, 120, 130)); limb(d, [feet[1], (feet[1][0] + 62, feet[1][1] + 12)], 34, (120, 120, 130))
    limb(d, [hip, knees[0], feet[0]], 66, (80, 80, 90)); limb(d, [feet[0], (feet[0][0] + 55, feet[0][1] + 14)], 34, (80, 80, 90))
    limb(d, [sh, hip], 120, (150, 150, 155)); x, y = head; d.ellipse([x - 46, y - 58, x + 46, y + 58], fill=(235, 200, 170)); d.polygon([(x + 42, y - 8), (x + 62, y + 10), (x + 42, y + 18)], fill=(235, 200, 170))
    limb(d, near, 44, (215, 40, 40)); x, y = near[-1]; d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=(130, 10, 10))
    im.save(_R + f'/ep09/scene2/gen/raw/{name}.png')
guide('g_upper', (805, 330), (790, 440), (750, 640), ((690, 780), (850, 770)), ((600, 905), (835, 895)), [(800, 425), (845, 560), (930, 400)], [(790, 430), (835, 500), (850, 385)])
guide('g_over', (775, 345), (745, 440), (700, 640), ((640, 780), (830, 760)), ((535, 905), (820, 895)), [(755, 415), (815, 255), (945, 375)], [(750, 440), (800, 520), (825, 405)])
