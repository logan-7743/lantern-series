#!/bin/bash
# Full render of ep05 scene 4 under the shared render lock: picture -> captions -> mux.   usage: render_all.sh
# The lock is removed on exit (including failure) only if this run created it.
S=/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene4
PY=/private/tmp/claude-501/s/727487045136/scratchpad/e5s4/venv/bin/python   # the shared venv in the brief lost its packages at midnight (tmp cleanup); this is a private copy with the same packages
T=/private/tmp/claude-501/s/727487045136/scratchpad/e5s4
LOCK=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
set -o pipefail
MINE=0
trap '[ "$MINE" = 1 ] && rmdir "$LOCK"; rm -f $T/LOCK_MINE' EXIT
until mkdir "$LOCK" 2>/dev/null; do sleep 5; done
MINE=1; date > $T/LOCK_MINE
cd $S
$PY scripts/render.py $T/video.mp4 2>&1 | tail -3 || exit 1
$PY scripts/captions.py scene4.subs.json $T/video.mp4 audio/scene4.wav $T/cap.mp4 2>&1 | tail -2 || exit 1
ffmpeg -y -v error -i $T/video.mp4 -i audio/scene4.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $T/clean.mp4 || exit 1
mv $T/cap.mp4 scene4.mp4; mv $T/clean.mp4 scene4.clean.mp4
echo DONE; ls -la scene4.mp4 scene4.clean.mp4
