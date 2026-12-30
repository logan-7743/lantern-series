#!/bin/bash
# Build one changed scene of the Bilibili cut of episode 1 (3, 4 or 5).   usage: build_scene.sh N
# Waits for the shared render lock, holds it for the whole build, releases it.  Writes only inside ep01/bili.
set -eu
export PATH=/opt/homebrew/bin:$PATH
N=$1; B=$(cd "$(dirname "$0")/.." && pwd); R=$(cd "$B/../.." && pwd); PY=${PY:-$R/venv/bin/python}; LOCK=$R/ep02/.render.lock
export BILI_TMP=${BILI_TMP:-/private/tmp/claude-501/s/727487045136/scratchpad/bili12/ep01/}; T=${BILI_TMP}build$N; mkdir -p "$T" "$B/qc" "$B/scenes"
b() { nice "$PY" "$B/scripts/build.py" "$@"; }
b audio $N; b subs $N
MINE=0; trap 'if [ $MINE = 1 ]; then rmdir "$LOCK"; fi' EXIT
until mkdir "$LOCK" 2>/dev/null; do sleep 10; done; MINE=1
b render $N $T/video.mp4 | grep -v ^frame
nice ffmpeg -y -v error -i $T/video.mp4 -i $B/audio/scene${N}_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $T/clean.mp4
b captions $N $T/clean.mp4 $B/audio/scene${N}_mix.wav $T/cap.mp4
mv $T/cap.mp4 $B/scenes/scene$N.mp4; mv $T/clean.mp4 $B/scenes/scene$N.clean.mp4; ln -sfn ../subs/scene$N.subs.json $B/scenes/scene$N.subs.json
rm $T/video.mp4; echo "DONE scene $N"
