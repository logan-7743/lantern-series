import os, json, urllib.request, urllib.error, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def envkey(path, name):
    for l in open(path):
        if l.startswith(name + '='): return l.split('=', 1)[1].strip().strip('"')
EK = envkey(os.path.join(HERE, '..', '..', '.env'), 'ELEVENLABS_API_KEY')
def get(url, h):
    try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60))
    except urllib.error.HTTPError as e: return {'HTTP': e.code, 'body': e.read()[:400].decode('utf8', 'replace')}
sub = get('https://api.elevenlabs.io/v1/user/subscription', {'xi-api-key': EK})
print({k: sub.get(k) for k in ['tier', 'character_count', 'character_limit', 'status', 'HTTP', 'body']})
m = get('https://api.elevenlabs.io/v1/models', {'xi-api-key': EK})
if isinstance(m, list):
    for x in m: print(x['model_id'], x.get('can_do_text_to_speech'), x.get('can_use_style'), x.get('requires_alpha_access'), x.get('max_characters_request_free_user'))
else: print(m)
v = get('https://api.elevenlabs.io/v2/voices?page_size=100', {'xi-api-key': EK})
for x in v.get('voices', []):
    l = x.get('labels') or {}
    print(x['voice_id'], x['name'], x.get('category'), l.get('gender'), l.get('age'), l.get('accent'), l.get('descriptive'), l.get('use_case'))
if 'voices' not in v: print(v)
AK = envkey('/Users/loganbishop/Documents/Personal/lantern-hsk/.env.local', 'AZURE_SPEECH_KEY'); AR = envkey('/Users/loganbishop/Documents/Personal/lantern-hsk/.env.local', 'AZURE_SPEECH_REGION')
vs = get(f'https://{AR}.tts.speech.microsoft.com/cognitiveservices/voices/list', {'Ocp-Apim-Subscription-Key': AK})
print('region', AR, 'voices', len(vs) if isinstance(vs, list) else vs)
for x in vs:
    if x.get('Gender') == 'Male' and ('Multilingual' in x['ShortName'] or 'HD' in x['ShortName']) and x['Locale'].startswith('en-US'):
        print(x['ShortName'], x.get('StyleList'), x.get('VoiceTag', {}).get('VoicePersonalities'), x.get('Status'))
