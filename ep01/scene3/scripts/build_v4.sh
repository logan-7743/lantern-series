#!/bin/zsh
# v4 pass (Dec 27): rebuild scene 3 outputs.  Run under the shared render lock.  usage: build_v4.sh
set -e
cd "$(dirname "$0")"
PY=/private/tmp/claude-501/s/204119412458/scratchpad/illustrated/venv/bin/python
$PY audio.py ../audio/scene3.wav
$PY render.py ../scene3.clean.noaudio.mp4 > ../qc/render_v4.log
ffmpeg -y -v error -i ../scene3.clean.noaudio.mp4 -i ../audio/scene3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../scene3.clean.mp4
$PY subs.py subs.json > /dev/null; cp subs.json ../scene3.subs.json
$PY captions.py ../scene3.subs.json ../scene3.clean.noaudio.mp4 ../audio/scene3.wav ../scene3.mp4 >> ../qc/render_v4.log
echo DONE >> ../qc/render_v4.log
