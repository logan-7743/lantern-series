#!/bin/bash
# Final checks on the encoded files under the shared lock: full decode, freezedetect, background check, frames.   usage: final_checks.sh
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
S=$ROOT/ep08/scene5; source $S/scripts/env.sh; cd $S
L=$ROOT/ep02/.render.lock
if [ -z "$HAVE_LOCK" ]; then until [ ! -e "$(dirname "$L")/.render.hold" ] && mkdir "$L" 2>/dev/null; do sleep 5; done; trap 'rmdir "$L"' EXIT; fi          # HAVE_LOCK=1: called by render_all.sh, which already holds the lock
for f in scene5.mp4 scene5.clean.mp4; do echo "decode $f errors:"; ffmpeg -nostdin -v error -i $f -f null - 2>&1 | wc -l; done
echo freeze; ffmpeg -nostdin -hide_banner -i scene5.clean.mp4 -vf freezedetect=n=-60dB:d=0.5 -an -f null - 2>&1 | grep freeze_
ffmpeg -nostdin -hide_banner -nostats -i scene5.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -v ' t: ' | grep -E "I:|Peak:"
for f in scene5.mp4 ../../ep07/scene8/scene8.mp4; do ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,bit_rate,pix_fmt,duration -of compact $f; done
bash ../ref/scripts/check_scene.sh $S/scene5.mp4 $S/scene5.subs.json; echo "check exit $?"
$PY scripts/qc_frames.py scene5.mp4 fin
echo CHECKS_DONE
