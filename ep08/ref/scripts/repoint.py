# Used by start_scene.sh: rewrite the copied Episode 7 scripts for ep08/sceneN, with no absolute path left.   usage: repoint.py SCRIPTS_DIR N FROM CAP
import glob, os, re, sys
D, N, F, CAP = sys.argv[1:5]
HOME = r'/Users/[^/\'"\s]+/Documents/Personal'; PROJ = HOME + '/lantern-series'; TMP = r'/private/tmp/[^\'"\s]*?/scratchpad'
HEAD = ("import os as _os, tempfile as _tf\n"
        "_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep08/sceneN/scripts/\n"
        "_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')\n")
def names(s):
    s = re.sub(rf'ep07/scene{F}(?!\d)', f'ep08/scene{N}', s); s = s.replace('ep07/ref/', 'ep08/ref/').replace('ep07-scene' + F, 'ep08-scene' + N)
    s = re.sub(rf'e7s{F}(?!\d)', f'e8s{N}', s); s = re.sub(rf'(?i)(?<![a-z])ep07 scene {F}(?!\d)', f'Ep08 scene {N}', s)
    s = re.sub(rf'(?<!ep0[1-7]/)scene{F}(?!\d)', f'scene{N}', s).replace('第7集', '第8集')
    return re.sub(r"(lantern-series/)ep07/(?=['\"])", r'\1ep08/', s)
left = []
for p in sorted(glob.glob(D + '/*.py') + glob.glob(D + '/*.sh')):
    if os.path.basename(p) == 'f0.py': continue
    s = names(open(p, encoding='utf8').read())
    if p.endswith('.py'):
        # the old character wording came from ep01/scripts/mkjobs.py, which has its own absolute paths: use this episode's wording.json
        s = re.sub(r"^exec\(open\(R \+ 'ep01/scripts/mkjobs\.py'\).*$", "ns.update(__import__('json').load(open(_R + '/ep08/ref/scripts/wording.json')))", s, flags=re.M)
        s = re.sub(rf"(['\"]){HOME}/lantern-hsk/\.env\.local\1", '_ENV', s)
        s = re.sub(rf"(f?)(['\"]){PROJ}(?=[/'\"])", r'_R + \1\2', s); s = re.sub(rf"(f?)(['\"]){TMP}(?=[/'\"])", r'_TMP + \1\2', s)
        if re.search(r'\b(_R|_ENV|_TMP)\b', s):
            m = re.match(r'(?:#.*\n|\s*\n)*(?:("""|\'\'\').*?\1.*\n)?', s, flags=re.S if s.lstrip('#').startswith('"""') else 0); s = s[:m.end()] + HEAD + s[m.end():]
        if os.path.basename(p) == 'img.py': s = re.sub(r'^CAP = .*$', f'CAP = {CAP}   # ep08 scene {N} image budget (USD)', s, flags=re.M)
    else:
        s = re.sub(PROJ, '$ROOT', s); s = re.sub(TMP, '$TMPBASE', s)
        if '$ROOT' in s or '$TMPBASE' in s:
            m = re.match(r'(?:#.*\n|\s*\n)*', s); s = s[:m.end()] + 'ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}\n' + s[m.end():]
        s = re.sub(r"(= )'\$TMPBASE([^']*)'", r"\1__import__('os').path.join(__import__('os').environ.get('LANTERN_TMP') or __import__('tempfile').gettempdir() + '/lantern') + '\2'", s)
    open(p, 'w', encoding='utf8').write(s)
    left += [f'{os.path.basename(p)}:{i}: {l.strip()[:150]}' for i, l in enumerate(s.split('\n'), 1) if re.search(r'/Users/|/private/tmp|ep07|Ep07|e7s', l)]
bad = [l for l in left if '/Users/' in l or '/private/tmp' in l]
print(f'copied ep07/scene{F} -> ep08/scene{N}   cap US${CAP}'); print('--- still mentions ep07 (check each by hand; reading from ep07 is fine, writing is not):'); print('\n'.join(left) or 'none')
if bad: print('*** ABSOLUTE PATHS LEFT, fix before use:\n' + '\n'.join(bad)); sys.exit(1)
