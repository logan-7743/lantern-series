#!/bin/bash
# Full render of Ep09 scene 2 under the shared render lock: picture -> captions -> mux.   usage: render_all.sh
# The lock is removed on exit (including failure) only if this run created it.
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
S=$ROOT/ep09/scene2
PY=$ROOT/venv/bin/python   # the project venv (the scratch venvs get cleaned away)
T=$TMPBASE/e9s2; mkdir -p $T; export PATH=/opt/homebrew/bin:$PATH
LOCK=$ROOT/ep02/.render.lock
MINE=0
trap '[ "$MINE" = 1 ] && rmdir "$LOCK"; rm -f $T/LOCK_MINE' EXIT
until [ ! -e "$(dirname "$LOCK")/.render.hold" ] && mkdir "$LOCK" 2>/dev/null; do sleep 5; done
MINE=1; date > $T/LOCK_MINE
cd $S
FREE=$(df -g . | tail -1 | awk '{print $4}'); echo "free: $FREE GB"; [ "$FREE" -ge 5 ] || { echo 'under 5 GB free, stopping'; exit 1; }
$PY scripts/card_overlap.py scene2.subs.json || exit 1
$PY scripts/render.py $T/video.mp4 2>&1 | tail -3 || exit 1
$PY scripts/captions.py scene2.subs.json $T/video.mp4 audio/scene2.wav $T/cap.mp4 2>&1 | tail -2 || exit 1
ffmpeg -y -v error -i $T/video.mp4 -i $T/cap.mp4 -map 0:v -map 1:a -c copy -movflags +faststart $T/clean.mp4 || exit 1
mv $T/cap.mp4 scene2.mp4; mv $T/clean.mp4 scene2.clean.mp4
echo DONE; ls -la scene2.mp4 scene2.clean.mp4
