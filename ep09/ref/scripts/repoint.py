# Used by start_scene.sh: point copied Episode 8 scene scripts at ep09/sceneN.   usage: repoint.py SCRIPTS_DIR N FROM CAP
# Episode 8's scripts already find the project from their own place (_R, $ROOT), so only names change.
import glob, os, re, sys
D, N, F, CAP = sys.argv[1:5]
def names(s):
    s = re.sub(rf'ep08/scene{F}(?!\d)', f'ep09/scene{N}', s)
    s = s.replace('ep08/ref/', 'ep09/ref/').replace('ep08/cand/', 'ep09/cand/').replace('ep08/sceneN', 'ep09/sceneN')
    s = re.sub(rf'ep08-scene{F}(?!\d)', f'ep09-scene{N}', s); s = re.sub(rf'e8s{F}(?!\d)', f'e9s{N}', s)
    s = re.sub(rf'(?i)(?<![a-z])ep(?:isode )?0?8 scene {F}(?!\d)', f'Ep09 scene {N}', s)
    s = re.sub(rf'(?<!ep0[1-8]/)(?<![a-z0-9])scene{F}(?!\d)', f'scene{N}', s).replace('第8集', '第9集')
    s = re.sub(r"ep08/(?=['\"])", 'ep09/', s)                                  # E = _R + '/ep08/'
    return re.sub(r'\bui8\b', 'ui9', s)                                        # ui9 has everything of ui8 and ui7
left = []
for p in sorted(glob.glob(D + '/*.py') + glob.glob(D + '/*.sh') + glob.glob(D + '/*.mjs')):
    b = os.path.basename(p)
    if b in ('f0.py', 'tts.mjs', 'stt.mjs'): continue                          # this episode's own, already right
    s = names(open(p, encoding='utf8').read())
    if b == 'img.py':
        s, k = re.subn(r'^CAP = .*$', f'CAP = {CAP}   # ep09 scene {N} image budget (USD)', s, flags=re.M)
        if k != 1: sys.exit('*** img.py: the CAP line was not found, budget NOT set')
    open(p, 'w', encoding='utf8').write(s)
    left += [f'{b}:{i}: {l.strip()[:150]}' for i, l in enumerate(s.split('\n'), 1) if re.search(r'/Users' + r'/|/private/' + r'tmp|ep08|e8s', l)]
bad = [l for l in left if '/Users' + '/' in l or '/private' + '/tmp' in l]
print(f'copied ep08/scene{F} -> ep09/scene{N}   cap US${CAP}'); print('--- still mentions ep08 (check each by hand: reading from ep08 is fine, writing is not):'); print('\n'.join(left) or 'none')
if bad: print('*** ABSOLUTE PATHS LEFT, fix before use:\n' + '\n'.join(bad)); sys.exit(1)
