# Version D: ElevenLabs eleven_v3 with audio tags, via the with-timestamps endpoint (returns character timings).
# Free tier, for listening only: not licensed for publishing. Reads ELEVENLABS_API_KEY from lantern-series/.env, never prints it.
# Skips takes that already exist, so re-running never spends credits twice.   usage: el.py
import os, json, base64, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.join(HERE, '..'); AUD = os.path.join(LAB, 'audio')
KEY = next(l.split('=', 1)[1].strip() for l in open(os.path.join(LAB, '..', '.env')) if l.startswith('ELEVENLABS_API_KEY='))
VOICE = ('TX3LPaxmHKxFdv7VOQHJ', 'Liam - Energetic, Social Media Creator (premade, young American male)')
MODEL = 'eleven_v3'
D = {  # take 1: emotion tags only
 1: "[cheerful] 对！胸毛！[proudly] 我有很大的胸毛！",
 2: "[scared, small voice] 没有。[hesitant] 我……害怕。",
 3: "[in pain, through gritted teeth] Above. 上 is up. [frustrated] I KNEW that one.",
 4: "[angry] [shouting] 不卖！",
 5: "[exhausted] [fading] 听……懂……",
 6: "[panicked] 右……右是哪边？！",
 7: "[flat, defeated] 丝雨……[sad] 灯……死了。",
 8: "[cocky] [smug] And here's your free hat back.",
}
# take 2 (D2): same, plus an accent tag on the Chinese lines, to see whether the learner accent can be asked for
D2 = {n: (t if n in (3, 8) else '[strong American accent] ' + t) for n, t in D.items()}
RF = os.path.join(LAB, 'el_results.json'); R = json.load(open(RF)) if os.path.exists(RF) else {}
for ver, lines in (('D', D), ('D2', D2)):
    for n, text in lines.items():
        name = f'{n}_{ver}'; out = os.path.join(AUD, name + '.mp3')
        if os.path.exists(out) and name in R: print('have', name); continue
        req_body = {'text': text, 'model_id': MODEL, 'voice_settings': {'stability': 0.5}}
        url = f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE[0]}/with-timestamps?output_format=mp3_44100_128'
        req = urllib.request.Request(url, data=json.dumps(req_body).encode(), headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
        try:
            resp = urllib.request.urlopen(req, timeout=180); d = json.load(resp)
            open(out, 'wb').write(base64.b64decode(d['audio_base64']))
            al = d.get('alignment'); na = d.get('normalized_alignment')
            R[name] = {'endpoint': 'POST ' + url, 'voice': VOICE[1], 'request': req_body, 'credits_header': resp.headers.get('character-cost'),
                       'alignment': al, 'normalized_alignment_chars': len(na['characters']) if na else None}
            print('made', name, 'chars timed:', len(al['characters']) if al else None, 'cost', resp.headers.get('character-cost'))
        except urllib.error.HTTPError as e:
            R[name] = {'request': req_body, 'error': f'{e.code} ' + e.read()[:400].decode('utf8', 'replace')}; print('FAIL', name, R[name]['error'])
        json.dump(R, open(RF, 'w'), ensure_ascii=False, indent=1); time.sleep(1.5)
