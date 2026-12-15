#!/bin/bash
# usage: build.sh ep_xxx.py  -> scenes (2 workers), voice+music, cover, final.mp4 + final720.mp4
set -e
cd "$(dirname "$0")"; EP=$1
N=$(python3 $EP nscenes | tail -1)
OUT=$(python3 -c "import sys,re;s=open('$EP').read();print(re.search(r\"out='([^']+)'\",s).group(1))")
w(){ for ((i=$1;i<N;i+=2)); do [ -f $OUT/scenes/s$(printf %02d $i).mp4 ] || python3 $EP scenes $i; done; }
w 0 & w 1 & wait
python3 $EP audio
python3 $EP final
echo BUILD_DONE $EP
