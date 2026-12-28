"""Pass an existing v3 take through ElevenLabs speech-to-speech (voice changer) to one fixed target voice.
Key is read from lantern-series/.env and never printed. Source takes come from ../../v3-episode/takes and are never regenerated.
usage: sts.py <tag> <voice> [stability similarity_boost] [--model m] [--only s3r12,s3r04,...]
  -> ../takes/<tag>_<take>.mp3, logged in ../requests.json"""
import os, sys, json, time, uuid, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.normpath(HERE + '/..'); SRC = os.path.normpath(LAB + '/../v3-episode')
sys.path.insert(0, SRC + '/tools')
from episode import LINES, name
KEY = next(l.split('=', 1)[1].strip() for l in open(os.path.join(LAB, '..', '..', '.env')) if l.startswith('ELEVENLABS_API_KEY='))
VOICES = {'liam': 'TX3LPaxmHKxFdv7VOQHJ', 'harry': 'SOYHLrjzK2X1ezoPC6cr', 'chris': 'iP95p4xoKVk53GoZ742B', 'will': 'bIHbv24MWmeRgasZH58o'}
FLOOR = 1500; START = 5740; RQ = LAB + '/requests.json'
def _load(): return json.load(open(RQ)) if os.path.exists(RQ) else {}
def balance():
    r = urllib.request.Request('https://api.elevenlabs.io/v1/user/subscription', headers={'xi-api-key': KEY})
    for a in range(6):
        try: s = json.load(urllib.request.urlopen(r, timeout=60)); return s['character_limit'] - s['character_count']
        except urllib.error.HTTPError as e:
            if e.code != 429 or a == 5: raise
            time.sleep(8 * (a + 1))
def convert(tag, take, voice, settings=None, model='eleven_multilingual_sts_v2', est=250):
    out = f'{LAB}/takes/{tag}_{take}.mp3'; R = _load(); k = f'{tag}_{take}'
    if os.path.exists(out) and k in R and 'error' not in R[k]: return False
    left = min(balance(), START - sum(int(r.get('credits') or 0) for r in R.values()))   # the API's count lags, so keep our own sum too
    if left - est < FLOOR: raise SystemExit(f'STOP: {left} credits left, a call could go under {FLOOR}')
    audio = open(f'{SRC}/takes/{take}.mp3', 'rb').read(); b = uuid.uuid4().hex; parts = []
    fields = {'model_id': model}
    if settings: fields['voice_settings'] = json.dumps(settings)
    for n, v in fields.items(): parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n'.encode())
    parts.append(f'--{b}\r\nContent-Disposition: form-data; name="audio"; filename="{take}.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode() + audio + b'\r\n'); parts.append(f'--{b}--\r\n'.encode())
    url = f'https://api.elevenlabs.io/v1/speech-to-speech/{VOICES[voice]}?output_format=mp3_44100_128'
    req = urllib.request.Request(url, data=b''.join(parts), headers={'xi-api-key': KEY, 'Content-Type': f'multipart/form-data; boundary={b}'})
    rec = {'endpoint': 'POST ' + url, 'voice': voice, 'source': f'v3-episode/takes/{take}.mp3', 'fields': fields}
    try:
        resp = urllib.request.urlopen(req, timeout=240); open(out, 'wb').write(resp.read())
        rec.update(credits=resp.headers.get('character-cost'), request_id=resp.headers.get('request-id'), balance_before=left)
        print('made', k, 'cost', rec['credits'], flush=True)
    except urllib.error.HTTPError as e:
        rec['error'] = f'{e.code} ' + e.read()[:600].decode('utf8', 'replace'); print('FAIL', k, rec['error'], flush=True)
    R = _load(); R[k] = rec; json.dump(R, open(RQ, 'w'), ensure_ascii=False, indent=1); time.sleep(2.5)
    if 'error' in rec: raise SystemExit('stopped on the first error')
    return True
if __name__ == '__main__':
    a = sys.argv[1:]; model = 'eleven_multilingual_sts_v2'; only = None
    if '--model' in a: i = a.index('--model'); model = a[i + 1]; del a[i:i + 2]
    if '--only' in a: i = a.index('--only'); only = a[i + 1].split(','); del a[i:i + 2]
    tag, voice = a[0], a[1]; settings = {'stability': float(a[2]), 'similarity_boost': float(a[3])} if len(a) > 3 else None
    print('balance before', balance())
    for s, r, *_ in LINES:
        n = name(s, r)
        if only is None or n in only: convert(tag, n, voice, settings, model)
    print('balance after', balance())
