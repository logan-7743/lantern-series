# Milder row 13 (我想鹰！): this voice starts every 鹰 low and climbs, which reads as 赢.  Keep the take up to 想, then a short gap, then the level part of 鹰 from
# a separate take of the same voice (13i), so the word is high and level.  Writes audio/bili/13.wav + .mp3 and updates bili/lines.json.  usage: bili_splice.py
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import json, subprocess, wave, os, sys
import numpy as np
AU = _R + '/ep08/scene1/audio/bili/'; SR = 48000; VAR = sys.argv[1]
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
J = json.load(open(AU + 'lines.json')); Ji = json.load(open(VAR + 'lines.json'))['13i']
a, b = load(AU + '13.raw.mp3'), load(VAR + '13i.mp3'); T0, T1, GAP = 2.955, 0.845, 0.20
f = int(0.012 * SR); x = a[:int(T0 * SR)]; x[-f:] *= np.linspace(1, 0, f); y = b[int(T1 * SR):]; g = int(0.04 * SR); y[:g] *= np.linspace(0, 1, g) ** 1.5
z = np.concatenate([x, np.zeros(int(GAP * SR), np.float32), y])
with wave.open(AU + '13.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(z, -1, 1) * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', AU + '13.wav', '-b:a', '96k', AU + '13.mp3'], check=True)
d = J['13']; s = T0 + GAP - T1; k = [i for i, w in enumerate(d['words']) if w[2].startswith('鹰')][0]; w = [q for q in Ji['words'] if '鹰' in q[2]][0]
d['words'][k] = [round(T0 + GAP, 3), round(w[0] + w[1] - T1, 3), '鹰']; d['visemes'] = [v for v in d['visemes'] if v[0] < T0 - 0.02] + [[T0, 0]] + [[round(max(v[0], T1) + s, 3), v[1]] for v in Ji['visemes'] if v[0] > T1 - 0.08]
d['dur'] = round(len(z) / SR, 3); d['note'] = 'spliced: 鹰 from a second take'; json.dump(J, open(AU + 'lines.json', 'w'), ensure_ascii=False, indent=1); print(d['dur'], d['words'][k])
