# sahne girişlerini yeniden çizip bitmiş videoya yerleştirir: yama.py d|y
import json,subprocess as s,os,sys
from concurrent.futures import ThreadPoolExecutor as T
m=sys.argv[1];d=m=='d';F='cikti/mordecai-paris-'+('dikey' if d else 'yatay')+'.mp4'
D=json.load(open(f'veri-{m}.json'));A=[int(x['a']*30) for x in D['scenes'] if x['k']!='g_plan'];A[0]=0
e=dict(os.environ,W='1080' if d else '1920',H='1920' if d else '1080',P=f'paris-{m}.html?v=veri-{m}.json')
def c(a): s.run(['node','kare.cjs',str(a),str(a+20),f'y{m}{a}.mp4'],env=e,check=True,stdout=s.DEVNULL)
with T(4) as p: list(p.map(c,A))
s.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'p{m}.txt','-c','copy',f'p{m}.mp4'],check=True)
f='[0:v]settb=1/30,setpts=N[b0];';l='b0'
for i,a in enumerate(A): f+=f'[{i+1}:v]settb=1/30,setpts=N+{a}[c{i}];[{l}][c{i}]overlay=eof_action=pass:format=yuv420[b{i+1}];';l=f'b{i+1}'
q=['ffmpeg','-y','-loglevel','error','-i',f'p{m}.mp4'];[q.extend(['-i',f'y{m}{a}.mp4']) for a in A]
q+=['-i',F,'-filter_complex',f[:-1],'-map',f'[{l}]','-map',f'{len(A)+1}:a','-r','30','-c:v','libx264','-preset','medium','-crf','21','-maxrate','9M' if d else '11M','-bufsize','18M','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy','-movflags','+faststart',F.replace('.mp4','-son.mp4')]
s.run(q,check=True);print('YAMA TAMAM',F)
