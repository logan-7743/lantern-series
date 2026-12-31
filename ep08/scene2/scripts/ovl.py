# does any card, ring, call label, list or message bubble share pixels with a visible caption?  Caption area = what captions.py really draws: found by comparing scene2.mp4 with scene2.clean.mp4.  usage: ovl.py
import sys, json, subprocess; sys.argv = ['render.py']
exec(open('render.py').read().split("if __name__ == '__main__':")[0])
cues = json.load(open(S3 + 'scene2.subs.json'))['cues']
def box(l): a = l[..., 3] > 0.05; ys, xs = np.where(a); return xs.min(), ys.min(), xs.max(), ys.max()
def grab(f, t): p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', S3 + f, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; return np.frombuffer(p, np.uint8).reshape(H, W, 3).astype(int)
caps = []
for c in cues:
    t = (c['start'] + c['end']) / 2; d = np.abs(grab('scene2.mp4', t) - grab('scene2.clean.mp4', t)).max(2) > 90; ys, xs = np.where(d); caps.append((c['start'], c['end'], (xs.min(), ys.min(), xs.max(), ys.max()), c['zh']))
end_of = lambda n: shot_end(n)
els = [('card 2.5', CARD5, end_of('lei5'), box(CARD5_)), ('card 2.8', CARD8, end_of('sun8'), box(CARD8_)), ('card 2.9', CARD9, end_of('offer'), box(CARD9_)), ('card 2.16', CARD16, end_of('horror'), box(CARD16_)), ('client list', LIST6, JOY7, (0, 0, W, H)),
       ('call name', LEI3, LEI3B, (70, 62, 262, 134)), ('call name', LEI5, LIST6, (70, 62, 262, 134))]
for i, tr in enumerate(READ10):
    e = READ10[i + 1] if i < 2 else SUN10
    for t in (tr, (tr + e) / 2, e - 0.05):
        _, M = cam(IM['tube'], 'tube', V('tube', t), t); q = [pt(M, *LAB(u, (v + i * 270) / 1200)) for u in (.03, .97) for v in (265, 535)]; els.append((f'ring {i}', tr, e, (min(p[0] for p in q), min(p[1] for p in q), max(p[0] for p in q), max(p[1] for p in q))))
for n, z0, top0, w0, dz, dy in (('msg', MSG18, 14, 860, .02, 15), ('msg2', MSG18B, -330, 1180, .03, 26)):
    e = shot_end(n); ui = np.array(UI_MSG).astype(int); rows = np.where((ui[:, :].min(2) < 90).any(1))[0]; bot = rows.max() + 45      # last ink row of the last bubble + its padding
    k = w0 * (1 + dz * (e - z0)) / (UW + 44); els.append((n + ' last bubble', z0, e, (520, 0, 1400, top0 + (bot + 22) * k + 12)))
bad = 0
for n, a, b, r in els:
    for s, e, q, zh in caps:
        if a < e and s < b:
            hit = r[0] < q[2] and q[0] < r[2] and r[1] < q[3] and q[1] < r[3]; bad += hit; print(f"{'OVERLAP' if hit else 'ok     '} {n:16s} bottom {r[3]:6.0f} | caption top {q[1]} {zh}")
print('overlaps', bad)
