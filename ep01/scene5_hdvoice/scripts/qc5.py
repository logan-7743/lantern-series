# Post-render QC sheets for scene 5: 1 fps sheet, both sides of every cut, open-mouth frames per talking shot, luma/strobe check.
import sys, os, math, subprocess, numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
from times import *  # noqa
V = sys.argv[1]; Q = os.path.dirname(V) + '/qc/'
cap = cv2.VideoCapture(V); fps = cap.get(5); F = []
while True:
    ok, f = cap.read()
    if not ok: break
    F.append(cv2.resize(f, (480, 270)))
n = len(F); print('frames', n, 'fps', fps, 'dur', n / fps)
def sheet(idx, labels, path, cols=6):
    rows = math.ceil(len(idx) / cols); S = np.zeros((rows * 290, cols * 480, 3), np.uint8)
    for k, (i, lab) in enumerate(zip(idx, labels)):
        y, x = (k // cols) * 290, (k % cols) * 480; S[y:y + 270, x:x + 480] = F[min(i, n - 1)]
        cv2.putText(S, lab, (x + 4, y + 285), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
    cv2.imwrite(path, S, [cv2.IMWRITE_JPEG_QUALITY, 80])
idx = [int(t * fps) for t in range(int(n / fps) + 1)]
for p in range(0, len(idx), 36): sheet(idx[p:p + 36], [f'{i / fps:.1f}s' for i in idx[p:p + 36]], Q + f'sheet_1fps_{p // 36}.jpg')
cuts = [s[1] for s in SHOTS[1:]]; ci, cl = [], []
for (nm, t) in SHOTS[1:]:
    k = math.ceil(t * fps - 1e-6); ci += [k - 1, k]; cl += [f'{(k - 1) / fps:.2f} end', f'{k / fps:.2f} {nm}']
for p in range(0, len(ci), 36): sheet(ci[p:p + 36], cl[p:p + 36], Q + f'sheet_cuts_{p // 36}.jpg')
# luma / strobing
Y = np.array([cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).mean() for f in F])
print('first frame luma', round(Y[0], 1), 'min luma', round(Y.min(), 1), 'at', round(Y.argmin() / fps, 2))
d = np.abs(np.diff(Y)); big = np.where(d > 40)[0]
print('luma jumps > 40:', [(round(i / fps, 2), round(d[i], 1)) for i in big])
flick = [i for i in range(1, n - 1) if (Y[i] - Y[i - 1]) * (Y[i + 1] - Y[i]) < 0 and min(abs(Y[i] - Y[i - 1]), abs(Y[i + 1] - Y[i])) > 25]
print('1-frame flicker (impact frames expected):', [round(i / fps, 2) for i in flick])
