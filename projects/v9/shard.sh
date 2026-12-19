#!/bin/bash
# v9 "The Last Ice Cream": contiguous frame range per shard -> render9.py (EXR + denoise passes) -> post9.py (OIDN, grade, caption) -> segment mp4
set -e; P=$PWD/projects/v9; mkdir -p out; export PATH=~/tools/blender:$PATH OIDN_DIR=~/tools/oidn
N=$FRAMES; [ "$LIMIT" != "0" ] && N=$LIMIT
A=$(( SHARD * N / SHARDS )); B=$(( (SHARD+1) * N / SHARDS - 1 ))
[ $A -gt $B ] && { echo empty; exit 0; }
ONLY=$(seq -s, $A $B); t0=$(date +%s)
cd $P && ONLY=$ONLY BUDGET=20000 blender -b park9.blend -P render9.py 2>&1 | grep -E "FRAME|PASS|Error|rror" > $OLDPWD/out/render_$SHARD.log || true
cd $OLDPWD; t1=$(date +%s)
O0=$A O1=$B python3 $P/post9.py > out/post_$SHARD.log 2>&1
t2=$(date +%s)
ffmpeg -v error -framerate 24 -start_number $A -i $P/post9/o_%04d.png -frames:v $((B-A+1)) -c:v libx264 -crf 10 -preset medium -pix_fmt yuv420p out/seg_$(printf %03d $SHARD).mp4
echo "shard $SHARD frames $A-$B render $((t1-t0))s post $((t2-t1))s cores $(nproc)" | tee out/time_$SHARD.log
