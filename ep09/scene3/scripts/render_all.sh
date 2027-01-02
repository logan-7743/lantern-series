#!/bin/bash
# Full render of Ep09 scene 3 under the shared render lock: picture -> captions -> mux.   usage: render_all.sh
# The lock is removed on exit (including failure) only if this run created it.
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
S=$ROOT/ep09/scene3
PY=$ROOT/venv/bin/python   # the project venv (the scratch venvs get cleaned away)
T=$TMPBASE/e9s3; mkdir -p $T; export PATH=/opt/homebrew/bin:$PATH
LOCK=$ROOT/ep02/.render.lock
MINE=0
trap '[ "$MINE" = 1 ] && rmdir "$LOCK"; rm -f $T/LOCK_MINE' EXIT
until [ ! -e "$(dirname "$LOCK")/.render.hold" ] && mkdir "$LOCK" 2>/dev/null; do sleep 5; done
MINE=1; date > $T/LOCK_MINE
cd $S
[ $(df -g . | awk 'NR==2{print $4}') -ge 5 ] || { echo 'less than 5 GB free: stopped'; exit 1; }
$PY scripts/render.py $T/video.mp4 2>&1 | tail -3 || exit 1
$PY scripts/captions.py scene3.subs.json $T/video.mp4 audio/scene3.wav $T/cap.mp4 2>&1 | tail -2 || exit 1
ffmpeg -y -v error -i $T/video.mp4 -i audio/scene3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $T/clean.mp4 || exit 1
mv $T/cap.mp4 scene3.mp4; mv $T/clean.mp4 scene3.clean.mp4
for f in scene3.mp4 scene3.clean.mp4; do echo "decode errors $f: $(ffmpeg -v error -i $f -f null - 2>&1 | wc -l)"; done; ffmpeg -hide_banner -i scene3.clean.mp4 -vf freezedetect=n=-60dB:d=0.5 -an -f null - 2>&1 | grep freeze
echo DONE; ls -la scene3.mp4 scene3.clean.mp4
