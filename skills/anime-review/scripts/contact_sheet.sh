#!/bin/sh
# Contact sheet or single frames from a video.
#   contact_sheet.sh in.mp4 out.jpg                 about 36 frames spread across the file, 6x6
#   contact_sheet.sh in.mp4 out.jpg 2.0 6x6         one frame every 2.0 s, tiled 6 columns x 6 rows
#   contact_sheet.sh in.mp4 out.jpg at 51.3 56.6    specific times (seconds), side by side in a grid
set -e
[ "$#" -ge 2 ] || { echo "usage: $0 in.mp4 out.jpg [step grid | at t1 t2 ...]" >&2; exit 1; }
in=$1; out=$2; shift 2
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
if [ "${1:-}" = "at" ]; then
  shift
  tmp=$(mktemp -d); i=0; inputs=""
  for t in "$@"; do
    ffmpeg -y -v error -ss "$t" -i "$in" -frames:v 1 -vf scale=800:-2 "$tmp/f$i.jpg"
    inputs="$inputs -i $tmp/f$i.jpg"; i=$((i+1))
  done
  cols=2; [ "$i" -le 1 ] && cols=1
  rows=$(( (i + cols - 1) / cols ))
  if [ "$i" -eq 1 ]; then cp "$tmp/f0.jpg" "$out"
  else
    # shellcheck disable=SC2086
    ffmpeg -y -v error -pattern_type glob -i "$tmp/f*.jpg" -vf "tile=${cols}x${rows}" -frames:v 1 -q:v 3 "$out"
  fi
  rm -rf "$tmp"
else
  grid=${2:-6x6}
  cells=$(echo "$grid" | awk -Fx '{print $1*$2}')
  step=${1:-$(awk -v d="$dur" -v c="$cells" 'BEGIN{printf "%.3f", d/c}')}
  ffmpeg -y -v error -i "$in" -vf "fps=1/${step},scale=480:-2,tile=${grid}" -frames:v 1 -q:v 3 "$out"
fi
ffprobe -v error -show_entries stream=codec_type,duration -of compact "$in"
echo "wrote $out (video is ${dur}s)"
