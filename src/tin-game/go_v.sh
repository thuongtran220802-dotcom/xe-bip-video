ep=$1; n=$(python3 -c "import json;print(int(json.load(open('w/$ep.json'))['dur']*30))"); h=$(( (n/2)/60*60 ))
python3 main_v.py $ep 0 $h ${ep}_a.mp4 & python3 main_v.py $ep $h $n ${ep}_b.mp4 & wait
printf "file '${ep}_a.mp4'\nfile '${ep}_b.mp4'\n" > $ep.txt
python3 snd.py $ep && ffmpeg -y -v error -f concat -i $ep.txt -i w/${ep}_mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 160k -ar 44100 -movflags +faststart "$2" && echo DONE $ep
