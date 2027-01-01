#!/bin/bash
# Captions only (the picture is unchanged): scene1.clean.mp4 -> scene1.mp4, under the shared lock, then a full decode of both files.
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
source "$(dirname "$0")/env.sh"; L=$ROOT/ep02/.render.lock; cd $S
until [ ! -e "$(dirname $L)/.render.hold" ] && mkdir "$L" 2>/dev/null; do sleep 5; done; trap 'rmdir "$L"' EXIT
$PY scripts/captions.py scene1.subs.json scene1.clean.mp4 audio/scene1.wav $T/cap.mp4 || exit 1
mv $T/cap.mp4 scene1.mp4
for f in scene1.clean.mp4 scene1.mp4; do echo "$f errors: $(ffmpeg -nostdin -v error -i $f -f null - 2>&1 | wc -l)"; done
ffmpeg -nostdin -hide_banner -i scene1.mp4 -vf "freezedetect=n=0.0003:d=0.7" -an -f null - 2>&1 | grep -E "freeze_(start|dur)|frame=" | tail -12
