# klip.py film mid@anahtar=orta_saniye ... : sahne kesmelerine göre temiz klip çıkarır
import subprocess,re,sys,os,shutil,json
from concurrent.futures import ThreadPoolExecutor as T
f=sys.argv[1];c=f'vid/{f}.cuts'
if not os.path.exists(c):
    e=subprocess.run(['ffmpeg','-i',f'vid/{f}.webm','-an','-vf',"scale=320:-2,select='gt(scene,0.22)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
    json.dump([0]+[float(x) for x in re.findall(r'pts_time:([\d.]+)',e)],open(c,'w'))
C=json.load(open(c))
def k(a):
    n,t=a.split('=');t=float(t);s=max(x for x in C if x<=t)+.1;e=min([x for x in C if x>t] or [t+5])-.12;s=max(s,t-(2.2 if n=='eyfel' else 3.4));e=min(e,s+6.8);d=f'kl/{f}_{n}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',f'{s:.3f}','-i',f'vid/{f}.webm','-t',f'{e-s:.3f}','-vf','fps=30,scale=-2:1440:flags=lanczos,unsharp=5:5:0.5','-q:v','3',d+'/%04d.jpg']);return n,round(s,2),round(e-s,2)
with T(3) as p: print(*p.map(k,sys.argv[2:]))
