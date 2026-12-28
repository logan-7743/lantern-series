# v4 (Dec 27): row 45c 卧槽。 was generated as three takes on Lei's voice (045c_s serious, 045c_n no style, 045c_c cheerful).
# Copies the chosen take to audio/045c.mp3 + lines.json['045c'] and moves the takes to audio/audition/.   usage: pick045c.py [s|n|c]
import sys, json, shutil, os
AU = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/scene3/audio/'
pick = sys.argv[1] if len(sys.argv) > 1 else 's'
J = json.load(open(AU + 'lines.json'))
src = '045c_' + pick
if src in J:
    shutil.copy(AU + src + '.mp3', AU + '045c.mp3')
    d = dict(J[src]); d['file'] = '045c.mp3'; J['045c'] = d
for k in ('045c_s', '045c_n', '045c_c'):
    if os.path.exists(AU + k + '.mp3'): shutil.move(AU + k + '.mp3', AU + 'audition/v4_' + k + '.mp3')
    J.pop(k, None)
json.dump(J, open(AU + 'lines.json', 'w'), ensure_ascii=False, indent=1)
print('045c <-', src, J['045c']['dur'])
