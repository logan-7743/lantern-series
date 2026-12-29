"""Contact sheets for the v4voice test: for each replaced line, 12 frames from 0.25 s before it to 0.45 s after its speech ends, plus a 1.5 s sheet of the whole clip.
usage: qc_v4voice.py <scene dir> <video> ; writes <scene dir>/qc/hd_line_<id>.jpg and v4_overview_N.jpg"""
import sys, os, json, math, numpy as np, cv2
SCN = os.path.abspath(sys.argv[1]) + '/'; sys.path.insert(0, SCN + 'scripts')
from times import *  # noqa
CFG = json.load(open(SCN + 'scripts/hd_lines.json'))
cap = cv2.VideoCapture(sys.argv[2]); fps = cap.get(5); n = int(cap.get(7))
def grab(t, w=640):
    cap.set(1, min(max(int(round(t * fps)), 0), n - 1)); ok, f = cap.read(); return cv2.resize(f, (w, w * 9 // 16))
def sheet(ts, labels, path, cols=4, w=640):
    h = w * 9 // 16; rows = math.ceil(len(ts) / cols); S = np.zeros((rows * (h + 22), cols * w, 3), np.uint8)
    for k, (t, lab) in enumerate(zip(ts, labels)):
        y, x = (k // cols) * (h + 22), (k % cols) * w; S[y:y + h, x:x + w] = grab(t, w)
        cv2.putText(S, lab, (x + 4, y + h + 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.imwrite(path, S, [cv2.IMWRITE_JPEG_QUALITY, 82])
for lid in CFG:
    a, b = L[lid] - 0.25, L[lid] + speech_end(lid) + 0.45; ts = list(np.linspace(a, b, 12))
    sheet(ts, [f'{lid} {t:.2f}s ({t - L[lid]:+.2f}) {shot_at(t)[0]}' for t in ts], SCN + f'qc/hd_line_{lid}.jpg')
ts = list(np.arange(0.75, n / fps, 1.5))
for p in range(0, len(ts), 30): sheet(ts[p:p + 30], [f'{t:.2f}s {shot_at(t)[0]}' for t in ts[p:p + 30]], SCN + f'qc/hd_overview_{p // 30}.jpg', cols=6, w=400)
