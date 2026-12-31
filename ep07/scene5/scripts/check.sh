#!/bin/bash
# full decode of the final files under the render lock + format + loudness of the encoded audio.   usage: check.sh
source "$(dirname "$0")/env.sh"; L=$S/../../ep02/.render.lock
until [ ! -e "$S/../../ep02/.render.hold" ] && mkdir "$L" 2>/dev/null; do sleep 5; done; trap 'rmdir "$L"' EXIT
for f in scene5.mp4 scene5.clean.mp4; do
  echo "== $f decode errors: $(ffmpeg -v error -i $S/$f -f null - 2>&1 | wc -l)"
  ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,r_frame_rate,nb_read_packets,sample_rate,channels,duration -of compact $S/$f
done
ffmpeg -hide_banner -nostats -i $S/scene5.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -14
echo "== still pictures longer than 0.5 s"; ffmpeg -hide_banner -nostats -i $S/scene5.clean.mp4 -an -vf "crop=1900:820:10:140,freezedetect=n=0.0015:d=0.5" -f null - 2>&1 | grep freeze_ ; echo "== end"
