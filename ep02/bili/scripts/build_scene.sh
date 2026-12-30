#!/bin/bash
# Build one scene of the Bilibili cut of episode 2.   usage: build_scene.sh N   (1, 2 or 3)
# Waits for the shared render lock, holds it for the whole build, releases it.  Writes only inside ep02/bili.
set -eu
export PATH=/opt/homebrew/bin:$PATH
N=$1; B=$(cd "$(dirname "$0")/.." && pwd); R=$(cd "$B/../.." && pwd); PY=${PY:-$R/venv/bin/python}; LOCK=$R/ep02/.render.lock
export BILI_TMP=${BILI_TMP:-${TMPDIR:-/tmp}/bili-ep02/}; T=${BILI_TMP}build$N; mkdir -p "$T" "$B/qc" "$B/scenes"
b() { nice "$PY" "$B/scripts/build.py" "$@"; }
b audio $N; b subs $N
MINE=0; trap 'if [ $MINE = 1 ]; then rmdir "$LOCK"; fi' EXIT
until mkdir "$LOCK" 2>/dev/null; do sleep 10; done; MINE=1
b render $N $T/video.mp4 | grep -v ^frame
DUR=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $T/video.mp4)
nice ffmpeg -y -v error -i $T/video.mp4 -i $B/audio/scene$N.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af apad -t $DUR -movflags +faststart $T/clean.mp4
b captions $N $T/clean.mp4 $B/audio/scene$N.wav $T/cap.mp4
mv $T/cap.mp4 $B/scenes/scene$N.mp4; mv $T/clean.mp4 $B/scenes/scene$N.clean.mp4; ln -sfn ../subs/scene$N.subs.json $B/scenes/scene$N.subs.json
rm $T/video.mp4; echo "DONE scene $N"
