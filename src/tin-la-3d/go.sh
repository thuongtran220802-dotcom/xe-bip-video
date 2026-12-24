#!/bin/bash
# Dùng: bash go.sh "Ten video khong dau"   (chạy trong thư mục tập, sau khi đã xem ảnh thử)
set -e
n=$(python3 -c "import re;s=open('render.py').read();print(len(eval(re.search(r'SEG=(\[.*\])',s).group(1))))")
(echo > /dev/tcp/127.0.0.1/8125) 2>/dev/null || { python3 -m http.server 8125 >/dev/null 2>&1 & sleep 1; }
a=();b=();for i in $(seq 0 $((n-1)));do [ $((i%2)) = 0 ] && a+=($i) || b+=($i);done
python3 render.py "${a[@]}" > r1.log 2>&1 & p=$!
python3 render.py "${b[@]}" > r2.log 2>&1; wait $p
: > l.txt;for i in $(seq 0 $((n-1)));do echo "file part$i.mp4" >> l.txt;done
python3 audio.py
ffmpeg -y -v error -i mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=11 -ar 44100 mixn.wav
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i mixn.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$1.mp4"
ffprobe -v error -show_entries format=duration,size "$1.mp4"
