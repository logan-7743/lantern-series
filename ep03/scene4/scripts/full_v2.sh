#!/bin/zsh
# usage: full_v2.sh <tag>   full render under the shared lock (one render at a time across agents), then mux + captions + QC sheets
cd /Users/loganbishop/Documents/Personal/lantern-series/ep03/scene4/scripts
PY=/private/tmp/claude-501/s/204119412458/scratchpad/illustrated/venv/bin/python
T=/private/tmp/claude-501/s/727487045136/scratchpad/s4tmp
LOCK=/Users/loganbishop/Documents/Personal/lantern-series/ep02/.render.lock
LOG=../qc/render_$1.log
DUR=$($PY -c "from times import T_END; print(round(T_END * 24) / 24)")
echo waiting $(date) > $LOG
until mkdir $LOCK 2>/dev/null; do sleep 20; done
echo locked $(date) >> $LOG
$PY render.py $T/video.mp4 >> $LOG 2>&1; echo rc $? >> $LOG
rmdir $LOCK; echo unlocked $(date) >> $LOG
ffmpeg -y -v error -i $T/video.mp4 -i ../audio/scene4.wav -c:v copy -c:a aac -b:a 192k -af apad=pad_dur=0.3 -t $DUR -movflags +faststart ../scene4.clean.mp4 >> $LOG 2>&1
$PY captions.py ../scene4.subs.json ../scene4.clean.mp4 ../audio/scene4.wav ../scene4.mp4 >> $LOG 2>&1
$PY qc_frames.py ../scene4.mp4 v2fin >> $LOG 2>&1
echo DONE $(date) >> $LOG
