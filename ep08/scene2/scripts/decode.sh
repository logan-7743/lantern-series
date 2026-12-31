#!/bin/bash
# full decode + freezedetect + loudness of the final file under the shared lock (hold first)
ROOT=${LANTERN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/../../.." && pwd)}; TMPBASE=${LANTERN_TMP:-${TMPDIR:-/tmp}/lantern}
cd $ROOT; export PATH=/opt/homebrew/bin:$PATH; L=ep02/.render.lock; M=0
trap '[ $M = 1 ] && rmdir "$L"' EXIT
until [ ! -e ep02/.render.hold ] && mkdir "$L" 2>/dev/null; do sleep 2; done; M=1
F=ep08/scene2/scene2.mp4
ffmpeg -v error -i $F -f null - 2> ep08/scene2/qc/decode_errors.txt; echo "decode errors: $(wc -l < ep08/scene2/qc/decode_errors.txt)"
ffmpeg -hide_banner -i $F -vf "crop=1920:800:0:0,freezedetect=n=-60dB:d=0.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "freeze_|^ +I:|Peak:" 
ffmpeg -v error -i ep08/scene2/scene2.clean.mp4 -f null - 2>&1 | wc -l
