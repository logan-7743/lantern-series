# How much does the picture really move?  Optical flow between frames 0.5 s apart inside each shot (480x270), taken from an encoded file.
# Prints, per shot, the length and the median / 90th-percentile displacement in 1920-px terms per second, and every hold over MIN s where both stay under the limit.  usage: motion.py FILE.mp4
import sys, os, subprocess
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H = 480, 270; FPS = 24
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
d = np.abs(F[1:].astype(np.int16) - F[:-1]).mean((1, 2))
cuts = [0] + ([int(float(x)) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [])
if len(cuts) == 1:
    from times import SHOTS, T_END
    cuts = [int(np.ceil(t * FPS - 1e-6)) for _, t in SHOTS] + [len(F)]; names = [n for n, _ in SHOTS]
for n, a, b in zip(names, cuts, cuts[1:]):
    s = 6; v = []
    for i in range(a, b - s, 3):
        fl = cv2.calcOpticalFlowFarneback(F[i], F[i + s], None, 0.5, 4, 21, 3, 7, 1.5, 0); m = np.hypot(fl[..., 0], fl[..., 1]) * 4 * FPS / s
        v.append((np.median(m), np.percentile(m, 90)))
    v = np.array(v or [(0, 0)]); run = best = 0
    for q in v[:, 1]: run = run + 1 if q < 30 else 0; best = max(best, run)
    print(f'{n:9s} {a / FPS:6.2f} {(b - a) / FPS:5.2f}s  median {np.median(v[:, 0]):6.0f}  p90 {np.median(v[:, 1]):6.0f} px/s  longest slow run {best * 3 / FPS:4.2f}s', '<<<' if best * 3 / FPS >= 1.0 else '')
