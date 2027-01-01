# A quick look: preview frames at given times, laid out on one sheet.   usage: pv.py OUT.jpg COLS t1,t2,...
import sys, os, glob, subprocess, tempfile
from PIL import Image
out, cols, ts = sys.argv[1], int(sys.argv[2]), sys.argv[3]; d = tempfile.mkdtemp()
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'render.py'), d + '/p', '--preview', ts], check=True)
fs = sorted(glob.glob(d + '/p_*.jpg')); w = 1920 // cols; h = w * 9 // 16; c = Image.new('RGB', (w * cols, h * ((len(fs) + cols - 1) // cols)))
for i, f in enumerate(fs): c.paste(Image.open(f).resize((w, h), Image.LANCZOS), ((i % cols) * w, (i // cols) * h))
c.save(out, quality=90)
