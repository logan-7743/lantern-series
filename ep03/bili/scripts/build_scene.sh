#!/bin/bash
# Build (or rebuild) the Bilibili soft cut of one scene of episode 3.   usage: build_scene.sh N        (N = 1..5)
# Scenes with nothing to soften (soft_config.PASSTHROUGH) are not rendered: sceneN.bili*.mp4 become links to the full-cut files.
# Otherwise: softened drawings -> swapped subs -> the scene's own render under the shared render lock -> mux its own audio -> its own captions.
# Outputs: ep03/bili/sceneN.bili.mp4 (captions) and ep03/bili/sceneN.bili.clean.mp4.  Nothing inside ep03/sceneN is written.
set -u
N=$1
E=$(cd "$(dirname "$0")/../.." && pwd)                      # .../ep03
B=$E/bili; S=$E/scene$N
PY=${PY:-/private/tmp/claude-501/s/204119412458/scratchpad/illustrated/venv/bin/python}
export BILI_TMP=${BILI_TMP:-/private/tmp/claude-501/s/727487045136/scratchpad/bili/}
T=${BILI_TMP}build$N; mkdir -p "$T"
LOCK=$E/../ep02/.render.lock
LOG=$B/qc/build_scene$N.log; mkdir -p $B/qc
if $PY -c "import sys; sys.path.insert(0, '$B/scripts'); import soft_config as c; sys.exit(0 if $N in c.PASSTHROUGH else 1)"; then
  ln -sfn ../scene$N/scene$N.mp4 $B/scene$N.bili.mp4; ln -sfn ../scene$N/scene$N.clean.mp4 $B/scene$N.bili.clean.mp4
  echo "scene $N: nothing to soften, linked to the full cut"; exit 0
fi
{
echo "== build scene $N $(date)"
$PY $B/scripts/build.py prep $N || exit 1
$PY $B/scripts/build.py subs $N || exit 1
MINE=0; trap '[ "$MINE" = 1 ] && rmdir "$LOCK"' EXIT
echo "waiting for the render lock $(date)"
until mkdir "$LOCK" 2>/dev/null; do sleep 20; done
MINE=1; echo "locked $(date)"
$PY $B/scripts/build.py render $N $T/video.mp4 | grep -v "^frame" ; RC=${PIPESTATUS[0]}
rmdir "$LOCK"; MINE=0; echo "unlocked $(date) rc=$RC"
[ "$RC" = 0 ] || exit 1
DUR=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $T/video.mp4)
ffmpeg -y -v error -i $T/video.mp4 -i $S/audio/scene$N.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af apad -t $DUR -movflags +faststart $T/clean.mp4 || exit 1
$PY $B/scripts/build.py captions $N $B/subs/scene$N.subs.json $T/clean.mp4 $S/audio/scene$N.wav $T/cap.mp4 || exit 1
rm -f $B/scene$N.bili.mp4 $B/scene$N.bili.clean.mp4
mv $T/cap.mp4 $B/scene$N.bili.mp4; mv $T/clean.mp4 $B/scene$N.bili.clean.mp4; rm -rf "$T" ${BILI_TMP}caps$N
echo "DONE $(date)"; ls -la $B/scene$N.bili.mp4 $B/scene$N.bili.clean.mp4
} 2>&1 | tee -a $LOG
exit ${PIPESTATUS[0]}
