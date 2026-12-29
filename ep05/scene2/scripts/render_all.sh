#!/bin/bash
# Full render of ep05 scene 2 under the shared render lock: picture -> captions -> mux.   usage: render_all.sh
# The lock is removed on exit (including failure) only if this run created it.
S=/Users/loganbishop/Documents/Personal/lantern-series/ep05/scene2
PY=/private/tmp/claude-501/s/727487045136/scratchpad/e5s2/venv/bin/python   # own venv: the shared one in scratchpad/illustrated lost files to the tmp cleaner on Dec 29
T=/private/tmp/claude-501/s/727487045136/scratchpad/e5s2
LOCK=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
MINE=0
trap '[ "$MINE" = 1 ] && rmdir "$LOCK"; rm -f $T/LOCK_MINE' EXIT
until mkdir "$LOCK" 2>/dev/null; do sleep 5; done
MINE=1; date > $T/LOCK_MINE
cd $S; set -o pipefail
$PY scripts/render.py $T/video.mp4 || exit 1
$PY scripts/captions.py scene2.subs.json $T/video.mp4 audio/scene2.wav $T/cap.mp4 || exit 1
ffmpeg -y -v error -i $T/video.mp4 -i audio/scene2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $T/clean.mp4 || exit 1
mv $T/cap.mp4 scene2.mp4; mv $T/clean.mp4 scene2.clean.mp4
echo DONE; ls -la scene2.mp4 scene2.clean.mp4
