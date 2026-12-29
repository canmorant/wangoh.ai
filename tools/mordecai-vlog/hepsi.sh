bash son.sh; F=mordecai-tokyo-vlog-elevenlabs.mp4
ffmpeg -y -loglevel error -i mordecai-tokyo-vlog.mp4 -c:v libx264 -preset fast -crf 23 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -af alimiter=limit=0.84:level=false -movflags +faststart $F; echo cikis $?
ffprobe -v error -show_entries stream=nb_frames,width -show_entries format=duration,size -of compact $F
ffmpeg -hide_banner -i $F -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:"|tail -2
ffmpeg -hide_banner -i $F -vf "scale=320:-1,blackdetect=d=0.2,freezedetect=n=0.0005:d=0.5" -an -f null - 2>&1 | grep -E "black_start|freeze_start"|head
ffmpeg -y -loglevel error -i $F -vf "fps=1/10,scale=400:-1,tile=6x4" -frames:v 1 o.png; echo HEPSI
