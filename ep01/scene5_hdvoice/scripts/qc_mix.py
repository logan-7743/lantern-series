"""Mix check: integrated loudness, and the music stem (mix minus the sfx+dialogue stem) against the replaced lines.  usage: qc_mix.py <scene dir> <mix.wav>"""
import sys, os, json, subprocess, numpy as np
SCN = os.path.abspath(sys.argv[1]) + '/'; sys.path.insert(0, SCN + 'scripts')
from times import *  # noqa
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
mix = load(sys.argv[2]); stem_p = sys.argv[2].replace('.wav', '.sfx_dialogue.wav')
db = lambda x: round(float(20 * np.log10(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-9)), 1)
if os.path.exists(stem_p):
    stem = load(stem_p); n = min(len(mix), len(stem)); mus = (mix[:n] - stem[:n]).mean(1)
    k = 48000 * 4 // 10; r = np.array([np.sqrt(np.mean(mus[i:i + k] ** 2)) for i in range(0, len(mus) - k, k // 2)])
    print('music stem: loudest 400 ms window', round(float(20 * np.log10(r.max() + 1e-9)), 1), 'dBFS at', round(float(r.argmax() * 0.2), 1), 's')
for lid in json.load(open(SCN + 'scripts/hd_lines.json')):
    a, b = int(L[lid] * 48000), int((L[lid] + speech_end(lid)) * 48000); print(lid, 'mix level over the line', db(mix[a:b].mean(1)), 'dBFS')
