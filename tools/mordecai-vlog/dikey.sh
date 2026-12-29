for V in veri-dikey-kisa:mordecai-tokyo-dikey-reels veri-dikey:mordecai-tokyo-dikey-tam; do O=${V%%:*};F=${V##*:}.mp4
n=$(python3 -c "import json;print(int(json.load(open('$O.json'))['dur']*30))"); rm -f dseg*
for i in 0 1 2 3; do W=1080 H=1920 P="dikey.html?v=$O.json" node kare.cjs $((n*i/4)) $((n*(i+1)/4)) dseg$i.mp4 > dseg$i.log 2>&1 & done; wait; grep -h HATA dseg*.log|sort|uniq -c; tail -qn1 dseg*.log
printf "file 'dseg%d.mp4'\n" 0 1 2 3 > dl.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i dl.txt -i $O.wav -c:v libx264 -preset fast -crf 22 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.84:level=false" -c:a aac -b:a 192k -shortest -movflags +faststart $F; echo cikis $?
ffprobe -v error -show_entries stream=width,height,nb_frames -show_entries format=duration,size -of compact $F
ffmpeg -hide_banner -i $F -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:"|tail -2
ffmpeg -hide_banner -i $F -vf "scale=180:-1,blackdetect=d=0.2,freezedetect=n=0.0005:d=0.5" -an -f null - 2>&1 | grep -E "black_start|freeze_start"|head
ffmpeg -y -loglevel error -i $F -vf "fps=1/8,scale=216:-1,tile=9x3" -frames:v 1 o-$O.png; echo HAZIR $F; done
