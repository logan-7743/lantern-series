"""Shared helpers for the v3 episode test. ElevenLabs eleven_v3 via the with-timestamps endpoint.
Key is read from lantern-series/.env (ELEVENLABS_API_KEY) and never printed. Existing takes are never regenerated unless force=True."""
import os, json, base64, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(os.path.join(HERE, '..')); TAKES = os.path.join(LAB, 'takes')
KEY = next(l.split('=', 1)[1].strip() for l in open(os.path.join(LAB, '..', '..', '.env')) if l.startswith('ELEVENLABS_API_KEY='))
VOICES = {'Liam': 'TX3LPaxmHKxFdv7VOQHJ', 'Will': 'bIHbv24MWmeRgasZH58o', 'Harry': 'SOYHLrjzK2X1ezoPC6cr'}
MODEL = 'eleven_v3'
RQ = os.path.join(LAB, 'requests.json'); TS = os.path.join(LAB, 'timestamps.json')
def _load(p): return json.load(open(p)) if os.path.exists(p) else {}
def _save(p, d): json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
def balance():
    r = urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers={'xi-api-key': KEY})
    for a in range(6):
        try: s = json.load(urllib.request.urlopen(r, timeout=60)); return s['character_limit'] - s['character_count']
        except urllib.error.HTTPError as e:
            if e.code != 429 or a == 5: raise
            time.sleep(8 * (a + 1))
FLOOR = 1500; START = 9248   # balance read from the API before the first call of this test
def ledger():   # the API's count lags behind, so also keep our own sum of the cost headers
    return START - sum(int(r.get('credits') or 0) for r in _load(RQ).values())
def gen(name, text, voice='Liam', stability=0.5, force=False, **extra):
    """Generate one take -> takes/<name>.mp3; record the request and the character timings. Returns True if a call was made."""
    out = os.path.join(TAKES, name + '.mp3'); R = _load(RQ)
    if os.path.exists(out) and name in R and 'error' not in R[name] and not force: return False
    left = min(balance(), ledger())
    if left - len(text) < FLOOR: raise SystemExit(f'STOP: {left} credits left, would go under {FLOOR}')
    body = {'text': text, 'model_id': MODEL, 'voice_settings': {'stability': stability}}; body.update(extra)
    url = f'https://api.elevenlabs.io/v1/text-to-speech/{VOICES[voice]}/with-timestamps?output_format=mp3_44100_128'
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    try:
        resp = urllib.request.urlopen(req, timeout=240); d = json.load(resp)
        if force and os.path.exists(out) and name in R:   # keep the replaced take
            n = 1
            while os.path.exists(os.path.join(TAKES, f'{name}_old{n}.mp3')): n += 1
            os.rename(out, os.path.join(TAKES, f'{name}_old{n}.mp3')); R[f'{name}_old{n}'] = R[name]
            T = _load(TS); T[f'{name}_old{n}'] = T.get(name); _save(TS, T)
        open(out, 'wb').write(base64.b64decode(d['audio_base64']))
        R[name] = {'endpoint': 'POST ' + url, 'voice': voice, 'request': body, 'credits': resp.headers.get('character-cost'), 'request_id': resp.headers.get('request-id')}
        T = _load(TS); T[name] = d.get('alignment'); _save(TS, T)
        print('made', name, 'cost', resp.headers.get('character-cost'), flush=True)
    except urllib.error.HTTPError as e:
        R[name] = {'request': body, 'voice': voice, 'error': f'{e.code} ' + e.read()[:500].decode('utf8', 'replace')}; print('FAIL', name, R[name]['error'], flush=True)
    _save(RQ, R); time.sleep(2.5); return True
