until grep -q BİTTİ tts3.log || ! pgrep -f tts3.py >/dev/null; do sleep 2; done; tail -2 tts3.log
tts/bin/python veri.py | cut -c1-14; n=$(python3 -c "import json;print(int(json.load(open('veri.json'))['dur']*30))"); echo kare $n; s=$(date +%s)
for i in 0 1 2 3; do node kare.cjs $((n*i/4)) $((n*(i+1)/4)) seg$i.mp4 > seg$i.log 2>&1 & done; wait
grep -h HATA seg*.log | sort | uniq -c; tail -qn1 seg*.log; printf "file 'seg%d.mp4'\n" 0 1 2 3 > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i ses.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart mordecai-tokyo-vlog.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames -show_entries format=duration,size -of compact mordecai-tokyo-vlog.mp4; echo süre $(( $(date +%s)-s ))
