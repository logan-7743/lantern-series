#!/bin/bash
# Final checks on the encoded files under the shared lock: full decode, freezedetect, background check, frames.   usage: final_checks.sh
S=/Users/loganbishop/Documents/Personal/lantern-series/ep07/scene3; source $S/scripts/env.sh; cd $S
L=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
if [ -z "$HAVE_LOCK" ]; then until [ ! -e "$(dirname "$L")/.render.hold" ] && mkdir "$L" 2>/dev/null; do sleep 5; done; trap 'rmdir "$L"' EXIT; fi          # HAVE_LOCK=1: called by render_all.sh, which already holds the lock
for f in scene3.mp4 scene3.clean.mp4; do echo "decode $f errors:"; ffmpeg -nostdin -v error -i $f -f null - 2>&1 | wc -l; done
echo freeze; ffmpeg -nostdin -hide_banner -i scene3.clean.mp4 -vf freezedetect=n=-60dB:d=0.5 -an -f null - 2>&1 | grep freeze_
ffmpeg -nostdin -hide_banner -nostats -i scene3.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:"
for f in scene3.mp4 ../../ep06/scene3/scene3.mp4; do ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,sample_rate,channels,bit_rate,pix_fmt,duration -of compact $f; done
bash ../ref/scripts/check_scene.sh $S/scene3.mp4 $S/scene3.subs.json; echo "check exit $?"
$PY scripts/qc_frames.py scene3.mp4 fin
echo CHECKS_DONE
