# still test of one or two finished source pictures before all keys exist.  usage: prtest.py out.jpg key[:x0,y0,x1,y1] ...
import sys, os; sys.argv, a = sys.argv[:1], sys.argv[1:]
src = open('render.py').read().split('exec(open')[0]; import glob
src = src.replace('IM = {k: rd(G + k', "KEYS = [k for k in KEYS if os.path.exists(G + k + '.png')]\nIM = {k: rd(G + k"); exec(src)
import ast
for n in ast.parse(open('prints.py').read()).body:
    if isinstance(n, ast.FunctionDef): exec(ast.unparse(n))
exec(open('prints.py').read().split('\nIM[')[0])
import re
for l in re.findall(r"^IM\[.*$", open('prints.py').read(), re.M):
    k = re.match(r"IM\['(\w+)'\]", l).group(1)
    if k in IM: exec(l)
ims = []
for s in a[1:]:
    k, _, b = s.partition(':'); im = IM[k]
    if b: x0, y0, x1, y1 = map(int, b.split(',')); im = im[y0:y1, x0:x1]
    im = cv2.resize(im, None, fx=900 / im.shape[0], fy=900 / im.shape[0]); ims.append(im)
Image.fromarray((np.clip(np.hstack(ims), 0, 1) * 255).astype(np.uint8)).save(a[0], quality=90)
