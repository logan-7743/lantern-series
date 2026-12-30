#!/bin/bash
# Copy the corrected Episode 6 pipeline into ep07/sceneN and point every path at it.   usage: start_scene.sh N FROM CAP     e.g. start_scene.sh 5 3 3.60
# Without the path change the copied scripts WRITE INTO ep06. Refuses to run if ep07/sceneN/scripts exists.
set -e
R=/Users/loganbishop/Documents/Personal/lantern-series; N=$1; F=$2; CAP=$3
[ -n "$CAP" ] || { echo "usage: start_scene.sh N FROM CAP"; exit 2; }
D=$R/ep07/scene$N; [ -e $D/scripts ] && { echo "$D/scripts exists, stopping"; exit 1; }
mkdir -p $D/{scripts,gen/layers,gen/raw,gen/crops,gen/rejected,audio/bili,prompts,qc}
cp $R/ep06/scene$F/scripts/*.{py,sh,mjs} $D/scripts/ 2>/dev/null || true
cp $R/ep06/scene$F/scripts/lines.src.json $D/scripts/lines.src.example.json      # format example only: write your own lines.src.json
cd $D/scripts
/usr/bin/sed -i '' -e "s#ep06/scene$F#ep07/scene$N#g" -e "s#ep06/ref/#ep07/ref/#g" -e "s#lantern-series/ep06/'#lantern-series/ep07/'#g" -e "s#e6s$F#e7s$N#g" \
  -e "s#ep06 scene $F#ep07 scene $N#g" -e "s#Ep06 SCENE $F#Ep07 SCENE $N#g" -e "s#ep06-scene$F#ep07-scene$N#g" -e "s#scene$F#scene$N#g" -e "s#第6集#第7集#g" *.py *.sh *.mjs
/usr/bin/sed -i '' -e "s#^CAP = .*#CAP = $CAP   \# ep07 scene $N image budget (USD)#" img.py
# every speaking character of the episode in the voice table (rate and style are NOT defaults: give them per line in lines.src.json, see ref/cast.json)
$R/venv/bin/python - $D/scripts/tts.mjs <<'PY'
import re, sys
p = sys.argv[1]; s = open(p).read()
V = "const V = { an: ['en-US-BrianMultilingualNeural'], si: ['zh-CN-XiaochenNeural'], bai: ['zh-CN-YunyangNeural', null, '-16%'], luye: ['zh-CN-YunxiaoMultilingualNeural'], attendant: ['zh-CN-XiaoyiNeural', null, '-4%'], desk7: ['zh-CN-XiaomengNeural', null, '+12%'], rex: ['en-US-Davis:DragonHDLatestNeural'] }"
N = "const NAME = { an: '安守仁', si: '丝雨', bai: '白师父', luye: '陆野', attendant: '乘务员', desk7: '前台', rex: 'Rex' }"
s, a = re.subn(r"^const V = .*$", lambda m: V, s, flags=re.M); s, b = re.subn(r"^const NAME = .*$", lambda m: N, s, flags=re.M)
open(p, 'w').write(s); print('voice table replaced:', a, b)
PY
echo "copied ep06/scene$F -> $D"; echo "--- lines that still mention ep06 (check each by hand):"; grep -n "ep06\|Ep06\|e6s" *.py *.sh *.mjs | cut -c1-170 || true
grep -n "^CAP" img.py
