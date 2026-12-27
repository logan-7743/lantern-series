# ElevenLabs sound-effect test (free tier, for listening only: not licensed for publishing).  Reads ELEVENLABS_API_KEY from lantern-series/.env.
# Skips files that already exist, so re-running never spends credits twice.   usage: gen.py
import os, json, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
KEY = next(l.split('=', 1)[1].strip() for l in open(os.path.join(HERE, '..', '..', '.env')) if l.startswith('ELEVENLABS_API_KEY='))
Q = " High-quality, professionally recorded foley sound effect, close microphone, no music, no voices."
JOBS = {   # name: (prompt, seconds, loop, prompt_influence)
    'stamp_b':   ("A heavy wooden-handled rubber stamp slammed down once onto a sheet of paper on a desk, single solid thump." + Q, 1.0, False, 0.6),
    'bowl':      ("A full ceramic noodle bowl set down once on a wooden table, single soft clunk." + Q, 1.0, False, 0.6),
    'fork':      ("A metal fork placed down once on a wooden table with a small bright ring." + Q, 1.0, False, 0.6),
    'slurp':     ("One short slurp of noodles from a bowl." + Q, 1.2, False, 0.6),
    'splash':    ("A face dropping into a bowl of noodle soup: one wet thick splash with a dull ceramic thud, then a few drips." + Q, 2.0, False, 0.6),
    'scribble':  ("A ballpoint pen scribbling a few quick strokes on a paper napkin." + Q, 1.0, False, 0.6),
    'stool':     ("A tired person dropping heavily onto a small plastic stool, a creak and a thump." + Q, 1.0, False, 0.6),
    'shop_amb':  ("Quiet outdoor noodle stall at night in a Chinese city: soup pot simmering, faint distant traffic, occasional far-off clink of bowls. "
                  "Steady background ambience, no speech, no music.", 12.0, True, 0.5),
    'gym_amb':   ("Inside a boxing gym: steady room tone with distant heavy bag thuds and a ventilation fan. Background ambience, no speech, no music.", 8.0, True, 0.5),
}
for name, (text, dur, loop, pi) in JOBS.items():
    out = os.path.join(HERE, name + '.mp3')
    if os.path.exists(out): print('have', name); continue
    body = json.dumps({'text': text, 'duration_seconds': dur, 'loop': loop, 'prompt_influence': pi}).encode()
    req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128', data=body,
                                 headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    try:
        data = urllib.request.urlopen(req, timeout=120).read(); open(out, 'wb').write(data); print('made', name, len(data))
    except urllib.error.HTTPError as e:
        print('FAIL', name, e.code, e.read()[:300].decode('utf8', 'replace'))
