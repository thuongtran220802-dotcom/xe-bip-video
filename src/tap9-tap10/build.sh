#!/bin/bash
# usage: build.sh epA  -> renders scenes, audio, voice, cover, final mp4
set -e
EPN=$1; cd "$(dirname "$0")"
OUT=$(EP=$EPN python3 -c "import $EPN as e; print(e.CFG['out'])")
TOTAL=$(EP=$EPN python3 -c "import $EPN, render as R; print(R.TOTAL)")
mkdir -p $OUT/scenes
N=$(EP=$EPN python3 -c "import $EPN, render as R; print(len(R.SCENES))")
for ((i=0;i<N;i++)); do
  [ -f $OUT/scenes/s$(printf %02d $i).mp4 ] || EP=$EPN python3 $EPN.py scenes $i
done
EP=$EPN python3 audio.py
EP=$EPN python3 voice.py
EP=$EPN python3 -c "import $EPN as e, common as C; C.make_cover('$OUT/cover.png', *e.COVER)"
ffmpeg -v error -y -loop 1 -i $OUT/cover.png -t 1.5 -r 30 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p $OUT/scenes/cover.mp4
( for ((i=0;i<N;i++)); do echo "file 'scenes/s$(printf %02d $i).mp4'"; done; echo "file 'scenes/cover.mp4'" ) > $OUT/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $OUT/list.txt -c copy $OUT/video_noaudio.mp4
FADE=$(python3 -c "print($TOTAL-1.5)")
FULL=$(python3 -c "print($TOTAL+1.5)")
ffmpeg -v error -y -i $OUT/video_noaudio.mp4 -i $OUT/audio_voice.wav -map 0:v -map 1:a -c:v copy \
  -af "afade=t=out:st=$FADE:d=1.5,apad=whole_dur=$FULL" -c:a aac -b:a 192k -movflags +faststart -t $FULL $OUT/final.mp4
ffmpeg -v error -y -i $OUT/final.mp4 -vf scale=1280:720 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k -movflags +faststart $OUT/final720.mp4
echo BUILD_DONE $EPN
