# Bilibili soft cut builder.  Runs a scene's OWN render / caption code (ep03/sceneN/scripts, never edited) against softened copies of its drawings and
# swapped caption text.  Nothing inside ep03/scene1..5 is written.
#
#   build.py prep N                    rebuild bili/gen/sceneN/: softened copies of the drawings listed in soft_config.SOFT (+ their mouth patches),
#                                      symlinks to the scene's own files for everything else.  Always starts from the scene's CURRENT drawings.
#   build.py subs N                    bili/subs/sceneN.subs.json = the scene's subs with soft_config.CAPTION_SWAPS applied
#   build.py render N OUT.mp4 [--preview t1,t2,...]    the scene's render.py with its drawing folder pointed at bili/gen/sceneN/, on-screen card text
#                                      swapped (soft_config.RENDER_SWAPS) and soft_config.HOOKS[N] applied (camera / grade tweaks for the choke)
#   build.py captions N SUBS CLEAN WAV OUT             the scene's captions.py, with its temp folder moved so it cannot collide with the scene's own run
# build_scene.sh N does all of it under the shared render lock.
import sys, os, re, json, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import soft_config as CFG, soften
E = os.path.dirname(os.path.dirname(HERE)) + '/'            # .../ep03/
B = E + 'bili/'
TMP = os.environ.get('BILI_TMP', '/private/tmp/claude-501/s/727487045136/scratchpad/bili/')

def rd(p): return np.array(Image.open(p).convert('RGB')).astype(np.float32) / 255
def wr(p, a): Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)).save(p)

def prep(n):
    sc = f'scene{n}'; src = E + sc + '/gen/'; dst = B + 'gen/' + sc + '/'
    if os.path.isdir(dst): shutil.rmtree(dst)
    os.makedirs(dst)
    soft = {k.split('/', 1)[1]: v for k, v in CFG.SOFT.items() if k.startswith(sc + '/')}
    patches = {k.split('/', 1)[1]: v.split('/', 1)[1] for k, v in CFG.PATCH_BASE.items() if k.startswith(sc + '/')}
    done = []
    def mirror(rel):
        """files: softened copy or symlink.  'layers' and 'cand' are walked; any other folder is linked whole (the renderers do not read them)."""
        for name in sorted(os.listdir(src + rel)):
            p = src + rel + name; r = rel + name
            if os.path.isdir(p):
                if name in ('layers', 'cand'): os.makedirs(dst + r); mirror(r + '/')
                else: os.symlink(p, dst + r)
            elif r in soft:
                wr(dst + r, soften.apply_cfg(rd(p), soft[r])); done.append(r)
            elif rel == 'layers/' and name.endswith('.png') and name[:-4] in patches and patches[name[:-4]] in soft:
                base = rd(src + patches[name[:-4]]); pa = np.array(Image.open(p)).astype(np.float32) / 255
                x, y = map(int, open(p[:-4] + '.txt').read().split()); h, w = pa.shape[:2]
                comp = base.copy(); a = pa[..., 3:4]; comp[y:y + h, x:x + w] = comp[y:y + h, x:x + w] * (1 - a) + pa[..., :3] * a
                out = soften.apply_cfg(comp, soft[patches[name[:-4]]])[y:y + h, x:x + w]
                Image.fromarray((np.concatenate([out, pa[..., 3:4]], 2) * 255 + 0.5).astype(np.uint8), 'RGBA').save(dst + r); done.append(r)
            else: os.symlink(p, dst + r)
    mirror('')
    missing = [k for k in soft if not os.path.exists(src + k)]
    print(f'prep {sc}: softened {len(done)}: ' + ', '.join(done))
    if missing: print('  NOTE not present upstream (skipped): ' + ', '.join(missing))
    used = used_drawings(n)
    if used is not None:
        un = sorted(u for u in used if u not in soft and looks_bloody(src + u))
        if un: print('  CHECK these drawings are used by the render, have red on skin tones and no entry in soft_config.SOFT: ' + ', '.join(un))
    return dst

def used_drawings(n):
    """drawing files the scene's render.py names (KEYS / CAND), best effort; None if it cannot be read."""
    try: s = open(E + f'scene{n}/scripts/render.py').read()
    except OSError: return None
    names = set()
    m = re.search(r"^KEYS = \[(.*?)\]", s, re.S | re.M)
    if m: names |= {x + '.png' for x in re.findall(r"'([\w]+)'", m.group(1))}
    m = re.search(r"^CAND = \{(.*?)\}", s, re.S | re.M)
    if m: names |= {'cand/' + x + '.png' for x in re.findall(r":\s*'([\w]+)'", m.group(1))}
    return {x for x in names if os.path.exists(E + f'scene{n}/gen/' + x)}

def looks_bloody(p):
    """rough flag only: saturated red sitting right next to fair skin tones (not the maroon tracksuit, which borders dark cloth)."""
    import cv2
    a = rd(p); R, G, Bc = a[..., 0], a[..., 1], a[..., 2]
    red = ((G < R * 0.5) & (R > 0.3) & (R - G > 0.18)).astype(np.uint8)
    skin = ((R > 0.5) & (G > R * 0.62) & (G < R * 0.8) & (Bc > R * 0.4) & (Bc < R * 0.65)).astype(np.uint8)
    near = cv2.dilate(skin, np.ones((9, 9), np.uint8)) & red
    n, lab, st, _ = cv2.connectedComponentsWithStats(red)
    big = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 6000])        # the tracksuit
    return int((near & ~big).sum()) > 60

def subs(n):
    sc = f'scene{n}'; d = json.load(open(E + f'{sc}/{sc}.subs.json'))
    swaps = CFG.CAPTION_SWAPS.get(n, {}); hit = set(); tg = set(d.get('targets', []))
    for c in d['cues']:
        s = swaps.get(c['zh'])
        if not s: continue
        hit.add(c['zh']); tg |= set(s.get('targets', [])); tg -= set(s.get('untarget', []))
        c['zh'], c['py'], c['en'] = s['zh'], s['py'], s['en']
        toks = []
        for part in s['tokens'].split(' ; '):
            f = part.split('|'); t = {'t': f[0]}
            if len(f) > 1: t['p'] = f[1]
            if len(f) > 2: t['e'] = f[2]
            if f[0] in tg: t['target'] = True
            toks.append(t)
        c['tokens'] = toks
    d['targets'] = sorted(tg); d['id'] = d.get('id', sc) + '-bili'
    os.makedirs(B + 'subs', exist_ok=True); out = B + f'subs/{sc}.subs.json'
    json.dump(d, open(out, 'w'), ensure_ascii=False, indent=1)
    miss = [k for k in swaps if k not in hit]
    print(f'subs {sc}: {len(hit)} cue(s) swapped -> {out}')
    if miss: sys.exit('ERROR caption line(s) to swap were not found in the scene subs (did the script change?): ' + ' / '.join(miss))
    return out

def _swapped(n, src, what):
    for old, new in CFG.RENDER_SWAPS.get(n, []) if what == 'render' else []:
        if src.count(old) != 1: sys.exit(f'ERROR scene{n}/scripts/render.py: expected exactly one occurrence of {old!r}, found {src.count(old)} (upstream changed: update soft_config.RENDER_SWAPS)')
        src = src.replace(old, new)
    return src

def render(n, argv):
    sd = E + f'scene{n}/scripts/'; path = sd + 'render.py'
    bg = B + f'gen/scene{n}/'
    if not os.path.isdir(bg): sys.exit('run "build.py prep %d" first' % n)
    sys.path.insert(0, sd)
    import times
    times.G = bg                                          # every module of the scene does "from times import *": they all see the softened folder
    src = _swapped(n, open(path).read(), 'render')
    mark = "\nif __name__ == '__main__':"
    i = src.index(mark)
    ns = {'__name__': 'render_soft', '__file__': path}
    exec(compile(src[:i], path, 'exec'), ns)
    assert ns['G'] == bg, 'the scene render did not pick up the softened drawing folder'
    hook = CFG.HOOKS.get(n)
    if hook: hook(ns)
    ns['__name__'] = '__main__'; sys.argv = ['render.py'] + argv
    exec(compile('\n' * src[:i].count('\n') + src[i:], path, 'exec'), ns)

def captions(n, argv):
    path = E + f'scene{n}/scripts/captions.py'; src = open(path).read()
    tmp = TMP + f'caps{n}/'; os.makedirs(tmp, exist_ok=True)
    src, k = re.subn(r"(?m)^TMP = .*$", f"TMP = {tmp!r}", src)
    assert k == 1, 'captions.py: TMP line not found'
    sys.argv = ['captions.py'] + argv
    exec(compile(src, path, 'exec'), {'__name__': '__main__', '__file__': path})

if __name__ == '__main__':
    cmd, n = sys.argv[1], int(sys.argv[2])
    if cmd == 'prep': prep(n)
    elif cmd == 'subs': subs(n)
    elif cmd == 'render': render(n, sys.argv[3:])
    elif cmd == 'captions': captions(n, sys.argv[3:])
    else: sys.exit(__doc__ or 'usage: build.py prep|subs|render|captions N ...')
