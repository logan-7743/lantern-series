# Row 12: the Episode 6 eyebrow pair under the gym's white light: the sunset orange is taken out in code (LAB statistics of the skin matched to the lit face on baishifu.png), the same map on both drawings.
import numpy as np, cv2
R = '/Users/loganbishop/Documents/Personal/lantern-series/ep07/'; G = R + 'scene2/gen/'
f = cv2.imread(R + 'ref/baishifu.png')[250 // 1:330, 1180:1330]; F = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1, 3); F = F[F[:, 0] > 110]
a = cv2.cvtColor(cv2.imread(R + 'ref/prev_brow_ep06.png'), cv2.COLOR_BGR2LAB).astype(np.float32); s = a[80:300, 250:760].reshape(-1, 3); s = s[s[:, 0] > 80]
fm, sm = np.median(F, 0), np.median(s, 0); print('target', fm, 'source', sm)
for src, out in (('prev_brow_ep06.png', 'brow'), ('prev_brow_raised_ep06.png', 'brow_u')):
    x = cv2.cvtColor(cv2.imread(R + 'ref/' + src), cv2.COLOR_BGR2LAB).astype(np.float32); L, k = x[..., 0], np.clip(x[..., 0] / sm[0], 0, 1.15)
    x[..., 0] = 255 * (L / 255) ** (np.log(fm[0] / 255) / np.log(sm[0] / 255))
    for c in (1, 2): x[..., c] = 128 + (x[..., c] - 128) * (fm[c] - 128) / (sm[c] - 128)
    cv2.imwrite(G + out + '.png', cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR))
