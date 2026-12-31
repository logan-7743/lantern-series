#!/bin/bash
# Full render of ep07 scene 5 under the shared render lock: picture -> captions -> mux.   usage: render_all.sh
# The lock is removed on exit (including failure) only if this run created it.
S=/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene5
PY=/Users/loganbishop/Documents/Personal/lantern-series/venv/bin/python   # the project venv (the scratch venvs get cleaned away)
T=/private/tmp/claude-501/s/727487045136/scratchpad/e7s5/out; mkdir -p $T; export PATH=/opt/homebrew/bin:$PATH
LOCK=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
MINE=0
trap '[ "$MINE" = 1 ] && rmdir "$LOCK"; rm -f $T/LOCK_MINE' EXIT
HOLD=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.hold
until [ ! -e "$HOLD" ] && mkdir "$LOCK" 2>/dev/null; do sleep 5; done
MINE=1; date > $T/LOCK_MINE
cd $S
FREE=$(df -g . | tail -1 | awk '{print $4}'); [ "$FREE" -ge 3 ] || { echo "only ${FREE} GB free, not rendering"; exit 1; }
$PY scripts/render.py $T/video.mp4 2>&1 | tail -3; [ ${PIPESTATUS[0]} = 0 ] || exit 1
$PY scripts/captions.py scene5.subs.json $T/video.mp4 audio/scene5.wav $T/cap.mp4 2>&1 | tail -2; [ ${PIPESTATUS[0]} = 0 ] || exit 1
ffmpeg -y -v error -i $T/video.mp4 -i audio/scene5.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $T/clean.mp4 || exit 1
mv $T/cap.mp4 scene5.mp4; mv $T/clean.mp4 scene5.clean.mp4
rm -f $T/video.mp4
echo DONE; ls -la scene5.mp4 scene5.clean.mp4
