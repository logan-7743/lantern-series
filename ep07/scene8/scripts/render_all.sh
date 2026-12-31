#!/bin/bash
# Full render of ep07 scene 8 under the shared render lock: picture -> captions -> mux.   usage: render_all.sh
# The lock is removed on exit (including failure) only if this run created it.
S=/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene8
PY=/Users/loganbishop/Documents/Personal/lantern-series/venv/bin/python   # the project venv (the scratch venvs get cleaned away)
T=/private/tmp/claude-501/s/727487045136/scratchpad/e7s8; mkdir -p $T; export PATH=/opt/homebrew/bin:$PATH
LOCK=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
MINE=0
trap '[ "$MINE" = 1 ] && rmdir "$LOCK"; rm -f $T/LOCK_MINE' EXIT
until [ ! -e "$(dirname "$LOCK")/.render.hold" ] && mkdir "$LOCK" 2>/dev/null; do sleep 5; done
MINE=1; date > $T/LOCK_MINE
cd $S
$PY scripts/render.py $T/video.mp4 2>&1 | tail -3 || exit 1
$PY scripts/captions.py scene8.subs.json $T/video.mp4 audio/scene8.wav $T/cap.mp4 2>&1 | tail -2 || exit 1
ffmpeg -y -v error -i $T/video.mp4 -i $T/cap.mp4 -map 0:v -map 1:a -c copy -movflags +faststart $T/clean.mp4 || exit 1
mv $T/cap.mp4 scene8.mp4; mv $T/clean.mp4 scene8.clean.mp4
echo DONE; ls -la scene8.mp4 scene8.clean.mp4
