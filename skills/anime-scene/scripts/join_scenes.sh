#!/bin/sh
# Join finished scene files into one cut.  Usage: join_scenes.sh out.mp4 a.mp4 b.mp4 [c.mp4 ...]
# Re-encodes (H.264 + AAC) so scenes with slightly different streams still join cleanly.
set -e
[ "$#" -ge 3 ] || { echo "usage: $0 out.mp4 in1.mp4 in2.mp4 [...]" >&2; exit 1; }
out=$1; shift
n=$#
inputs=""; pads=""; i=0
for f in "$@"; do
  inputs="$inputs -i \"$f\""
  pads="${pads}[$i:v][$i:a]"
  i=$((i+1))
done
eval ffmpeg -y -v error $inputs -filter_complex "'${pads}concat=n=${n}:v=1:a=1[v][a]'" \
  -map "'[v]'" -map "'[a]'" -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart "\"$out\""
ffprobe -v error -show_entries format=duration -of csv=p=0 "$out"
