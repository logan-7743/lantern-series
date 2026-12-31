#!/bin/bash
# freeze test on the final file, under the shared render lock
source "$(dirname "$0")/env.sh"; L=$S/../../ep02/.render.lock
until [ ! -e "$(dirname "$L")/.render.hold" ] && mkdir "$L" 2>/dev/null; do sleep 5; done; trap 'rmdir "$L"' EXIT
ffmpeg -hide_banner -nostats -i $S/scene4.clean.mp4 -an -vf freezedetect=n=0.001:d=0.4 -f null - 2>&1 | grep freeze; echo FREEZE_DONE
