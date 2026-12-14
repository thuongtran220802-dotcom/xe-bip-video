#!/bin/bash
# usage: finish.sh epA  -> redo cover clip + concat + mux (audio_voice.wav must exist)
set -e
EPN=$1; cd "$(dirname "$0")"
OUT=$(EP=$EPN python3 -c "import $EPN as e; print(e.CFG['out'])")
TOTAL=$(EP=$EPN python3 -c "import $EPN, render as R; print(R.TOTAL)")
EP=$EPN python3 -c "import $EPN as e, common as C; C.make_cover('$OUT/cover.png', *e.COVER)"
ffmpeg -v error -y -loop 1 -i $OUT/cover.png -t 1.5 -r 30 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p $OUT/scenes/cover.mp4
ffmpeg -v error -y -f concat -safe 0 -i $OUT/list.txt -c copy $OUT/video_noaudio.mp4
FADE=$(python3 -c "print($TOTAL-1.5)"); FULL=$(python3 -c "print($TOTAL+1.5)")
ffmpeg -v error -y -i $OUT/video_noaudio.mp4 -i $OUT/audio_voice.wav -map 0:v -map 1:a -c:v copy \
  -af "afade=t=out:st=$FADE:d=1.5,apad=whole_dur=$FULL" -c:a aac -b:a 192k -movflags +faststart -t $FULL $OUT/final.mp4
ffmpeg -v error -y -i $OUT/final.mp4 -vf scale=1280:720 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k -movflags +faststart $OUT/final720.mp4
echo FINISH_DONE $EPN
