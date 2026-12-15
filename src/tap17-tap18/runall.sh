#!/bin/bash
# usage: runall.sh epA -> render scenes with 2 workers then build
cd "$(dirname "$0")"; EPN=$1
OUT=$(EP=$EPN python3 -c "import $EPN as e; print(e.CFG['out'])"); mkdir -p $OUT/scenes
N=$(EP=$EPN python3 -c "import $EPN, render as R; print(len(R.SCENES))")
w(){ for ((i=$1;i<N;i+=2)); do [ -f $OUT/scenes/s$(printf %02d $i).mp4 ] || EP=$EPN python3 $EPN.py scenes $i; done; }
w 0 & w 1 & wait
bash build.sh $EPN
