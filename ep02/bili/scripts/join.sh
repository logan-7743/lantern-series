#!/bin/bash
# Join the three scenes into ep02-bili.mp4 / ep02-bili.clean.mp4 and export the captions, the same way the full cut is made.
set -eu
export PATH=/opt/homebrew/bin:$PATH
B=$(cd "$(dirname "$0")/.." && pwd); K=$B/../../skills/anime-scene/scripts; LOCK=$B/../.render.lock; S=$B/scenes
MINE=0; trap 'if [ $MINE = 1 ]; then rmdir "$LOCK"; fi' EXIT
until mkdir "$LOCK" 2>/dev/null; do sleep 10; done; MINE=1
nice sh $K/join_scenes.sh $B/ep02-bili.mp4 $S/scene1.mp4 $S/scene2.mp4 $S/scene3.mp4
nice sh $K/join_scenes.sh $B/ep02-bili.clean.mp4 $S/scene1.clean.mp4 $S/scene2.clean.mp4 $S/scene3.clean.mp4
python3 $K/export_srt.py $B/ep02-bili.mp4 $S/scene1.mp4 $S/scene2.mp4 $S/scene3.mp4
echo "DONE join"
