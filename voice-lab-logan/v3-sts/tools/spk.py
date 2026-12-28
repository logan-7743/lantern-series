"""Same-person-ness: speaker embeddings (SpeechBrain ECAPA-TDNN trained on VoxCeleb) for each of the 18 lines in a set,
then cosine similarity between every pair of lines. 1.0 = identical voice print; the yardstick rows show what two
different stock voices score. Also a cruder check with no model: distance between long-term MFCC averages.
usage: <venv with torch+speechbrain>/python spk.py set=dir/prefix ...   -> ../identity.json"""
import sys, os, json, subprocess, itertools
import numpy as np, torch
from speechbrain.inference.speaker import EncoderClassifier
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..'); SRC = os.path.normpath(LAB + '/../v3-episode')
sys.path.insert(0, SRC + '/tools'); from episode import LINES, name
NAMES = [name(s, r) for s, r, *_ in LINES]; SR = 16000
enc = EncoderClassifier.from_hparams('speechbrain/spkrec-ecapa-voxceleb', savedir=os.environ.get('SB_CACHE', '/tmp/sb'), run_opts={'device': 'cpu'})
def load(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()
def emb(x):
    x = x / (np.abs(x).max() + 1e-9) * 0.5   # level-normalise so loudness is not part of the comparison
    e = enc.encode_batch(torch.from_numpy(x)[None]).squeeze().numpy(); return e / np.linalg.norm(e)
def mfcc_mean(x):   # crude: mean of 13 MFCCs (c1..c13, c0 dropped) over frames with energy
    from scipy.fftpack import dct
    n = 400; h = 160; fr = np.lib.stride_tricks.sliding_window_view(x, n)[::h] * np.hanning(n); P = np.abs(np.fft.rfft(fr, 512)) ** 2
    mel = lambda f: 2595 * np.log10(1 + f / 700); pts = 700 * (10 ** (np.linspace(mel(60), mel(7600), 28) / 2595) - 1); bins = np.minimum(np.floor(512 * pts / 16000).astype(int), 256)
    fb = np.zeros((26, 257))
    for i in range(26):
        a, b, c = bins[i], bins[i + 1], bins[i + 2]; fb[i, a:b] = np.linspace(0, 1, b - a, endpoint=False); fb[i, b:c] = np.linspace(1, 0, c - b, endpoint=False)
    E = np.log(P @ fb.T + 1e-10); keep = E.mean(1) > E.mean(1).max() - 6; return dct(E[keep], norm='ortho')[:, 1:14].mean(0)
if __name__ == '__main__':
    SETS = dict(a.split('=', 1) for a in sys.argv[1:]); EM = {}; MF = {}
    for k, pre in SETS.items():
        X = [load(pre + n + '.mp3') for n in NAMES]; EM[k] = np.array([emb(x) for x in X]); MF[k] = np.array([mfcc_mean(x) for x in X])
    def within(E):
        S = E @ E.T; iu = np.triu_indices(len(E), 1); p = S[iu]; c = E.mean(0); c /= np.linalg.norm(c); tc = E @ c
        return dict(mean_pair=round(float(p.mean()), 3), median_pair=round(float(np.median(p)), 3), worst_pair=round(float(p.min()), 3), p10_pair=round(float(np.percentile(p, 10)), 3),
                    mean_to_centroid=round(float(tc.mean()), 3), worst_line=NAMES[int(tc.argmin())], worst_line_to_centroid=round(float(tc.min()), 3), to_centroid={n: round(float(v), 3) for n, v in zip(NAMES, tc)})
    allmf = np.concatenate(list(MF.values())); sd = allmf.std(0)
    def mf_within(M):
        Z = M / sd; d = [np.linalg.norm(Z[i] - Z[j]) for i, j in itertools.combinations(range(len(Z)), 2)]; return dict(mean_pair_dist=round(float(np.mean(d)), 2), worst_pair_dist=round(float(np.max(d)), 2))
    out = {'model': 'speechbrain/spkrec-ecapa-voxceleb (ECAPA-TDNN), cosine similarity of 192-dim embeddings, one per line, silence trimmed, peak-normalised', 'within': {}, 'across': {}, 'same_line': {}, 'mfcc_crude': {}}
    for k in SETS: out['within'][k] = within(EM[k]); out['mfcc_crude'][k] = mf_within(MF[k])
    for a, b in itertools.combinations(SETS, 2):
        S = EM[a] @ EM[b].T; off = S[~np.eye(len(NAMES), dtype=bool)]
        out['across'][f'{a} vs {b}'] = dict(mean_pair_different_lines=round(float(off.mean()), 3), mean_same_line=round(float(np.diag(S).mean()), 3))
    from episode import LINES
    out['lines_2.5s_or_longer'] = {}; out['scene_level'] = {}; XS = {k: [load(pre + n + '.mp3') for n in NAMES] for k, pre in SETS.items()}
    first = next(iter(SETS)); long = [i for i, x in enumerate(XS[first]) if len(x) / SR >= 2.5]
    for k in SETS:
        e = EM[k][long]; p = (e @ e.T)[np.triu_indices(len(e), 1)]; out['lines_2.5s_or_longer'][k] = dict(n=len(long), mean_pair=round(float(p.mean()), 3), worst_pair=round(float(p.min()), 3))
        sc = np.array([emb(np.concatenate([XS[k][i] for i, l in enumerate(LINES) if l[0] == s])) for s in range(1, 6)]); p = (sc @ sc.T)[np.triu_indices(5, 1)]
        out['scene_level'][k] = dict(note='one embedding per scene (all of that scene\'s lines joined), 10 scene pairs', mean_pair=round(float(p.mean()), 3), worst_pair=round(float(p.min()), 3))
    if 'sts_liam' in SETS:   # settings test: match of each version to the centroid of the OTHER 17 default-converted lines
        out['settings'] = {}; d = os.path.dirname(SETS['sts_liam']) + '/'; v3 = SETS[first]
        for n in ('s3r12', 's3r04', 's5r15'):
            c = np.delete(EM['sts_liam'], NAMES.index(n), 0).mean(0); c /= np.linalg.norm(c)
            for key, f in [('v3:' + n, v3 + n), ('liam_' + n, d + 'liam_' + n)] + [(f'liam_{t}_{n}', d + f'liam_{t}_{n}') for t in ('stab90sim95', 'stab50sim100', 'stab20sim75', 'vc2')]:
                out['settings'][key] = round(float(emb(load(f + '.mp3')) @ c), 2)
    json.dump(out, open(os.environ.get('SPK_OUT', LAB + '/identity.json'), 'w'), ensure_ascii=False, indent=1)
    for k, v in out['within'].items(): print(k, {x: y for x, y in v.items() if x != 'to_centroid'}, out['mfcc_crude'][k])
    for k, v in out['across'].items(): print(k, v)
