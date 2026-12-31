#!/bin/bash
# New sound on the finished pictures, no new encode of the video (shared render lock).   usage: remux.sh
. "$(dirname "$0")/env.sh"; LOCK=$ROOT/ep02/.render.lock; MINE=0; trap '[ "$MINE" = 1 ] && rmdir "$LOCK"' EXIT
until [ ! -e "$ROOT/ep02/.render.hold" ] && mkdir "$LOCK" 2>/dev/null; do sleep 5; done; MINE=1
for f in scene9 scene9.clean; do ffmpeg -nostdin -y -v error -i $S/$f.mp4 -i $S/audio/scene9.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -r 24 -shortest -movflags +faststart $T/$f.new.mp4 && mv $T/$f.new.mp4 $S/$f.mp4; done
