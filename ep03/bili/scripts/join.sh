#!/bin/bash
# Join the five soft scenes into ep03/bili/ep03-bili.mp4 (captions) and ep03-bili.clean.mp4.  Run only when all five are final.
B=$(cd "$(dirname "$0")/.." && pwd); J=$B/../../skills/anime-scene/scripts/join_scenes.sh
for n in 1 2 3 4 5; do [ -e $B/scene$n.bili.mp4 ] || { echo "scene $n soft cut missing: bash $B/scripts/build_scene.sh $n"; exit 1; }; done
bash $J $B/ep03-bili.mp4 $B/scene{1,2,3,4,5}.bili.mp4 && bash $J $B/ep03-bili.clean.mp4 $B/scene{1,2,3,4,5}.bili.clean.mp4
