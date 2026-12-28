"""Build the listening reels. compare.mp3: for each line a low marker tone, then A (1 beep), B (2), C (3), D (4).
reel_<V>.mp3: all eight lines of one version in order. usage: reel.py [C-source]   (C-source = C or C2, default C)"""
import subprocess, os, sys, json
LAB = os.path.dirname(os.path.abspath(__file__)) + '/../'; A = LAB + 'audio/'
TMP = os.environ.get('REEL_TMP', '/private/tmp/claude-501/s/727487045136/scratchpad/reel/'); os.makedirs(TMP, exist_ok=True)
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def tone(n, f, name=None, d=0.11):
    p = TMP + (name or f'beep{n}') + '.wav'
    run('-f', 'lavfi', '-i', f"sine=frequency={f}:duration={d * n + 0.08 * (n - 1)}", '-af', f"volume=2.2,aeval='val(0)*lt(mod(t,{d + 0.08}),{d})',apad=pad_dur=0.22,adelay=150", '-ar', '24000', '-ac', '1', p); return p
def clip(name, pad=0.4):   # trim leading/trailing silence, level to the same loudness so volume is not what is being compared between engines
    p = TMP + name + '.wav'
    run('-i', A + name + '.mp3', '-af', f'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,apad=pad_dur={pad}', '-ar', '24000', '-ac', '1', p); return p
def cat(parts, out):
    lst = TMP + 'list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    run('-f', 'concat', '-safe', '0', '-i', lst, '-c:a', 'libmp3lame', '-b:a', '96k', out)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip())
SRC = {'A': 'A', 'B': 'B', 'C': json.load(open(LAB + 'c_choice.json'))['C'] if os.path.exists(LAB + 'c_choice.json') else 'C', 'D': 'D'}
B = {v: tone(i + 1, 880) for i, v in enumerate('ABCD')}
mark = tone(1, 330, 'mark', 0.45); gap = TMP + 'gap.wav'; run('-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '0.8', gap)
have = lambda n, v: os.path.exists(A + f'{n}_{SRC[v]}.mp3')
allp = []
for n in range(1, 9):
    allp.append(mark)
    for v in 'ABCD':
        if have(n, v): allp += [B[v], clip(f'{n}_{SRC[v]}')]
    allp.append(gap)
cat(allp, LAB + 'compare.mp3'); print('compare.mp3', round(dur(LAB + 'compare.mp3'), 1))
extra = [x for x in ('C2', 'D2', 'C') if x not in SRC.values()]
for v, s in list(SRC.items()) + [(x, x) for x in extra]:
    parts = []
    for n in range(1, 9):
        if os.path.exists(A + f'{n}_{s}.mp3'): parts += [B['A'], clip(f'{n}_{s}', 0.6)]
    if parts:
        name = f'reel_{v}.mp3' if v in SRC else f'reel_alt_{v}.mp3'; cat(parts, LAB + name); print(name, round(dur(LAB + name), 1))
