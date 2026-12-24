#!/bin/bash
# usage: vert.sh epA -> final_doc.mp4 (1080x1920, khung kiểu video luật giao thông) + final720.mp4 (720x1280) + cover_doc.png
set -e
EPN=$1; cd "$(dirname "$0")"
OUT=$(EP=$EPN python3 -c "import $EPN as e; print(e.CFG['out'])")
EP=$EPN python3 vert.py $EPN
ffmpeg -v error -y -i $OUT/final_doc.mp4 -vf scale=720:1280 -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k -movflags +faststart $OUT/final720.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT/final_doc.mp4)
ffmpeg -v error -y -ss $(python3 -c "print($D-0.75)") -i $OUT/final_doc.mp4 -frames:v 1 $OUT/cover_doc.png
echo VERT_DONE $EPN
