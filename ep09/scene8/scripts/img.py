# Azure gpt-image-2 helper for ep02 scene 1 (copied from ep01/scene6/scripts/img.py): both endpoints, 2 concurrent each, 429 backoff, spend log in gen/spend.log.
# usage: img.py jobs.json [--force]     jobs = [{out, prompt (text or @file), size, quality, bg, refs[], mask, fidelity}]
import os as _os, tempfile as _tf
_R = _os.environ.get('LANTERN_ROOT') or _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))      # the project, found from this file: ep09/sceneN/scripts/
_ENV = _os.environ.get('LANTERN_ENV') or _os.path.join(_os.path.dirname(_R), 'lantern-hsk', '.env.local'); _TMP = _os.environ.get('LANTERN_TMP') or _os.path.join(_tf.gettempdir(), 'lantern')
import os, sys, json, base64, time, threading, requests
from concurrent.futures import ThreadPoolExecutor
ENV = _ENV
CT = _R + '/ep09/scene8/'
cfg = {}
for l in open(ENV):
    if '=' in l and not l.startswith('#'):
        k, v = l.strip().split('=', 1); cfg[k] = v.strip().strip('"')
EPS = [(p, cfg[p + 'ENDPOINT'].rstrip('/'), cfg[p + 'KEY'], cfg[p + 'DEPLOYMENT']) for p in ('AZURE_IMAGE_', 'AZURE_IMAGE2_')]
API = '2025-04-01-preview'
SEM = [threading.Semaphore(2), threading.Semaphore(2)]
LOCK = threading.Lock()
# gpt-image-1 token prices ($/M): text in 5, image in 10, image out 40
def cost(u):
    d = u.get('input_tokens_details', {})
    return d.get('text_tokens', 0) * 5e-6 + d.get('image_tokens', 0) * 10e-6 + u.get('output_tokens', 0) * 40e-6

CAP = 1.55   # ep09 scene 8 image budget (USD)
EST = {'low': 0.03, 'medium': 0.10, 'high': 0.25}
def spent():
    p = CT + 'gen/spend.log'
    return sum(d.get('usd', 0) for d in map(json.loads, open(p)) if d.get('scene') == 'e9s8') if os.path.exists(p) else 0.0
PENDING = [0.0]

def _out(o): return o if o.startswith('/') else _R + '/' + o if o.startswith('ep09/') else CT + 'gen/' + o        # job files hold paths relative to the project root
def pick():
    while True:
        for i in (0, 1):
            if SEM[i].acquire(blocking=False): return i
        time.sleep(0.5)

def run(job):
    out = _out(job['out'])
    prompt = job['prompt']
    if prompt.startswith('@'): prompt = open(prompt[1:]).read().strip()
    with LOCK:
        e = EST.get(job.get('quality', 'medium'), 0.1)
        if spent() + PENDING[0] + e > CAP: print('BUDGET CAP, skip', job['out'], flush=True); return
        PENDING[0] += e
    try:
        _run(job, out, prompt)
    finally:
        with LOCK: PENDING[0] -= e

def _run(job, out, prompt):
    t0 = time.time()
    for attempt in range(120):
        i = pick()
        pfx, ep, key, dep = EPS[i]
        try:
            h = {'api-key': key}
            if job.get('refs'):
                url = f'{ep}/openai/deployments/{dep}/images/edits?api-version={API}'
                data = {'prompt': prompt, 'size': job.get('size', '1024x1536'), 'quality': job.get('quality', 'medium'), 'n': '1'}
                if job.get('bg'): data['background'] = job['bg']
                if job.get('fidelity'): data['input_fidelity'] = job['fidelity']
                files = [('image[]', (os.path.basename(r), open(r, 'rb'), 'image/png')) for r in job['refs']]
                if job.get('mask'): files.append(('mask', ('mask.png', open(job['mask'], 'rb'), 'image/png')))
                r = requests.post(url, headers=h, data=data, files=files, timeout=600)
            else:
                url = f'{ep}/openai/deployments/{dep}/images/generations?api-version={API}'
                body = {'prompt': prompt, 'size': job.get('size', '1536x1024'), 'quality': job.get('quality', 'medium'), 'n': 1}
                if job.get('bg'): body['background'] = job['bg']
                r = requests.post(url, headers=h, json=body, timeout=600)
        except requests.RequestException as e:
            SEM[i].release(); print('net err', job['out'], type(e).__name__, flush=True); time.sleep(10); continue
        SEM[i].release()
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(20 + 4 * min(attempt, 10)); continue
        break
    if r.status_code != 200:
        print('ERR', job['out'], r.status_code, r.text[:400], flush=True); return
    j = r.json()
    open(out, 'wb').write(base64.b64decode(j['data'][0]['b64_json']))
    u = j.get('usage', {})
    log = {'out': os.path.basename(out), 'size': job.get('size'), 'q': job.get('quality', 'medium'), 'edit': bool(job.get('refs')),
           'nrefs': len(job.get('refs') or []), 'usage': u, 'usd': round(cost(u), 4), 'scene': 'e9s8', 'sec': round(time.time() - t0), 'ep': pfx}
    with LOCK:
        open(CT + 'gen/spend.log', 'a').write(json.dumps(log) + '\n')
    print('ok', os.path.basename(out), round(cost(u), 3), round(time.time() - t0), flush=True)

if __name__ == '__main__':
    jobs = json.load(open(sys.argv[1])); force = '--force' in sys.argv
    jobs = [j for j in jobs if force or not os.path.exists(_out(j['out']))]
    with ThreadPoolExecutor(4) as ex: list(ex.map(run, jobs))
    tot = sum(json.loads(l).get('usd', 0) for l in open(CT + 'gen/spend.log')) if os.path.exists(CT + 'gen/spend.log') else 0
    n = sum(1 for _ in open(CT + 'gen/spend.log')) if os.path.exists(CT + 'gen/spend.log') else 0
    print(f'TOTAL images {n}  est ${tot:.2f}  e9s8 ${spent():.3f}')
