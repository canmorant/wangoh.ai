# bash hepsi.sh d|y : 4 parça paralel çizim (30 fps) + birleştirme
m=$1; if [ $m = d ]; then export W=1080 H=1920; O=mordecai-paris-dikey; R=9M; else export W=1920 H=1080; O=mordecai-paris-yatay; R=11M; fi
export P="paris-$m.html?v=veri-$m.json"; N=$(python3 -c "import json;print(int(json.load(open('veri-$m.json'))['dur']*30))"); K=$(( N/4+1 )); rm -f p$m*.mp4
for i in 0 1 2 3; do node kare.cjs $((i*K)) $(( (i+1)*K<N?(i+1)*K:N )) p$m$i.mp4 > l$m$i.log 2>&1 & done; wait
for i in 0 1 2 3; do echo "file p$m$i.mp4"; done > p$m.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i p$m.txt -i ses.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 21 -maxrate $R -bufsize 18M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.7:level=false -c:a aac -b:a 256k -shortest -movflags +faststart cikti/$O.mp4 && echo "HAZIR $O $N"; grep -h HATA l$m*.log | sort | uniq -c
