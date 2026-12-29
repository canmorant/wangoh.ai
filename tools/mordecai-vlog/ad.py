from el import g
import concurrent.futures as cf,librosa,numpy as np
from faster_whisper import WhisperModel
V={'a':'Mordekay','b':'Mordekkay','c':'Mor-de-kay','d':'Morde Kay','e':'Mordekai','f':'Mordeckay','g':'Mordeqay'}
J=[(k,w,s) for k,w in V.items() for s in (5,9)]
def run(j):
    k,w,s=j;g(f'{k}{s}',f'ad/{k}{s}.wav',text=f'Selam, ben {w}!',seed=s,st=.6)
with cf.ThreadPoolExecutor(3) as e: list(e.map(run,J))
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4)
def ol(f,n=1):
    y,_=librosa.load(f,sr=16000);S,_=m.transcribe(y,language='tr',word_timestamps=True,beam_size=5);ws=[w for x in S for w in x.words];t=' '.join(w.word.strip() for w in ws)
    i=next((i for i,w in enumerate(ws) if w.word.strip().lower().startswith('ben')),len(ws)-2);a=ws[i].end;y=y[int(a*16000):int((a+1.3)*16000)]
    r=20*np.log10(np.sqrt(np.convolve(y**2,np.ones(160)/160,'same'))[::80]+1e-5);r-=r.max()
    on=np.where(r>-25)[0];r=r[on[0]:on[-1]+1];n=len(r);q=r[int(n*.4):int(n*.8)];d=int(np.argmin(q));lo=(q<-22).sum()*5
    return round(float(q.min()),1),lo,t
print('eski',ol('eski/02.wav'),'| simdiki',ol('ses/02.wav'))
for k,w,s in J: print(k,s,w,*ol(f'ad/{k}{s}.wav'),flush=True)
