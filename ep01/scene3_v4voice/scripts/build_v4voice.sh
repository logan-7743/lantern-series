#!/bin/zsh
# TEST build: scene 3 with Logan's lines on ElevenLabs eleven_v4 (free tier: listening only).  Takes the shared render lock itself and always releases it.
cd "$(dirname "$0")"
PY=/private/tmp/claude-501/s/204119412458/scratchpad/illustrated/venv/bin/python
LOCK=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
N=scene3_v4voice
$PY audio.py ../audio/$N.wav > ../qc/build.log 2>&1 || { echo AUDIO_FAILED >> ../qc/build.log; exit 1; }
$PY subs.py ../$N.subs.json >> ../qc/build.log 2>&1 || { echo SUBS_FAILED >> ../qc/build.log; exit 1; }
until mkdir $LOCK 2>/dev/null; do sleep 0.3; done
trap 'rmdir $LOCK 2>/dev/null' EXIT INT TERM
{ $PY render.py ../$N.clean.noaudio.mp4 &&
  ffmpeg -y -v error -i ../$N.clean.noaudio.mp4 -i ../audio/$N.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../$N.clean.mp4 &&
  $PY captions.py ../$N.subs.json ../$N.clean.noaudio.mp4 ../audio/$N.wav ../$N.mp4 && echo DONE; } >> ../qc/build.log 2>&1 || echo RENDER_FAILED >> ../qc/build.log
rmdir $LOCK 2>/dev/null; trap - EXIT
