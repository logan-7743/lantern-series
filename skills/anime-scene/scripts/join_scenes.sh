#!/bin/sh
# Join finished scene files into one cut.  Usage: join_scenes.sh out.mp4 a.mp4 b.mp4 [c.mp4 ...]
# Re-encodes (H.264 + AAC) so scenes with slightly different streams still join cleanly.
# If the first input has no audio track (a caption-free "clean" render), the join is video only.
set -e
[ "$#" -ge 3 ] || { echo "usage: $0 out.mp4 in1.mp4 in2.mp4 [...]" >&2; exit 1; }
out=$1; shift
n=$#
has_audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$1" | head -1)
inputs=""; pads=""; i=0
for f in "$@"; do
  inputs="$inputs -i \"$f\""
  if [ -n "$has_audio" ]; then pads="${pads}[$i:v][$i:a]"; else pads="${pads}[$i:v]"; fi
  i=$((i+1))
done
if [ -n "$has_audio" ]; then
  eval ffmpeg -y -v error $inputs -filter_complex "'${pads}concat=n=${n}:v=1:a=1[v][a]'" \
    -map "'[v]'" -map "'[a]'" -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p \
    -c:a aac -b:a 192k -movflags +faststart "\"$out\""
else
  eval ffmpeg -y -v error $inputs -filter_complex "'${pads}concat=n=${n}:v=1:a=0[v]'" \
    -map "'[v]'" -c:v libx264 -crf 18 -preset fast -pix_fmt yuv420p -movflags +faststart "\"$out\""
fi
ffprobe -v error -show_entries format=duration -of csv=p=0 "$out"
