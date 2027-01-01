#!/bin/bash
# Checks on the finished file, under the shared render lock (full decodes).   usage: run_checks.sh OUT.txt
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
S=$ROOT/ep09/scene2; R=$ROOT; export PATH=/opt/homebrew/bin:$PATH
LOCK=$R/ep02/.render.lock; MINE=0; trap '[ "$MINE" = 1 ] && rmdir "$LOCK"' EXIT
until [ ! -e "$R/ep02/.render.hold" ] && mkdir "$LOCK" 2>/dev/null; do sleep 5; done; MINE=1
cd $S; { bash $R/ep09/ref/scripts/check_scene.sh $S/scene2.mp4 $S/scene2.subs.json; echo "background exit $?"
for f in scene2.mp4 scene2.clean.mp4; do echo "$f decode errors: $(ffmpeg -nostdin -v error -i $f -f null - 2>&1 | wc -l)"; done
ffmpeg -nostdin -hide_banner -nostats -i scene2.mp4 -vf freezedetect=n=0.0005:d=1.5 -af ebur128=peak=true -f null - 2>&1 | grep -E 'freeze_|^ +(I|Peak):'
echo 'still for over 0.5 s:'; ffmpeg -nostdin -hide_banner -nostats -i scene2.clean.mp4 -an -vf freezedetect=n=0.0005:d=0.5 -f null - 2>&1 | grep -E 'freeze_'
for f in scene2.mp4 scene2.clean.mp4 $R/ep08/scene8/scene8.mp4; do ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels:format=duration -of compact $f; done; } > "$1" 2>&1
