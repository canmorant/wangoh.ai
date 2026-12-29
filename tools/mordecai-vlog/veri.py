import json,re,subprocess,os,numpy as np,librosa,soundfile as sf
from senaryo import L
from plan import LINE,CRED,POL
import muzik
SR=44100
import sys
DIKEY='dikey' in sys.argv;KISA='kisa' in sys.argv;OUT=('veri-dikey'+('-kisa' if KISA else '')) if DIKEY else 'veri'
ATLA={8,10,14,18,21,25} if KISA else set()
IDX=[i for i in range(len(L)) if i not in ATLA]
W=[]
for i,x in enumerate(L):
    o=f'ses/p{i:02d}.wav'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f'ses/{i:02d}.wav'):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ses/{i:02d}.wav','-af','atempo=1.04,highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=10:release=140:makeup=1.5',"-ar",str(SR),"-ac","1",o],check=True)
    y,_=librosa.load(o,sr=SR); y,_=librosa.effects.trim(y,top_db=34); r=np.sqrt(np.mean(y[np.abs(y)>.02]**2)); W.append(np.clip(y*(.14/r),-.97,.97))
import dikey_x
FD='fotob' if DIKEY else 'foto'
L=[L[i] for i in IDX];W=[W[i] for i in IDX]
t=.25;lines=[];scenes=[];prev=None
for i,(x,y) in enumerate(zip(L,W)):
    if x['s']!=prev:
        if prev: t+=.45
        scenes.append(dict(k=x['s'],a=round(t-(.3 if prev else .25),3),i=len(scenes)));prev=x['s']
        if x['s'] not in('acilis','varis'): t+=.25
    b=t+len(y)/SR; ws=x['cap'].split();c=[len(w)+(4 if w[-1] in '.!?:' else 2 if w[-1]==',' else 0)+1.5 for w in ws];cs=np.cumsum([0]+c)/sum(c)
    g=0;n=0;out=[]
    for j,w in enumerate(ws):
        if n and (n+len(w)>(25 if DIKEY else 33) or (n>(11 if DIKEY else 14) and re.search('[.!?:,]$',ws[j-1]))): g+=1;n=0
        n+=len(w)+1;out.append(dict(t=w,a=round(t+cs[j]*(b-t),3),g=g))
    lines.append(dict(a=round(t,3),b=round(b,3),w=out,ex=x['ex'],s=x['s'],y=y));t=b+.2
dur=t+3.2;N=int(dur*SR);v=np.zeros(N)
for l in lines: i=int(l['a']*SR);v[i:i+len(l['y'])]+=l['y']
fr=int(dur*30)+2;hop=SR/30
amp=np.array([np.sqrt(np.mean(v[int(f*hop):int((f+1)*hop)]**2)) if int(f*hop)<N-9 else 0 for f in range(fr)]);amp=np.clip(amp/.24,0,1)**.8;amp[amp<.09]=0
amp=np.convolve(np.pad(amp,1),[.2,.6,.2],'valid')
shots=[]
for i,l in enumerate(lines):
    sc=[s for s in scenes if s['k']==l['s']][0]; first=i==0 or lines[i-1]['s']!=l['s']
    a=sc['a'] if first else l['a']-.1
    nx=lines[i+1]['a']-.1 if i+1<len(lines) and lines[i+1]['s']==l['s'] else (scenes[sc['i']+1]['a'] if sc['i']+1<len(scenes) else dur)
    fs=LINE[IDX[i]];k=len(fs)
    for j,f in enumerate(fs):
        s=dict(a=round(a+(nx-a)*j/k,3),b=round(a+(nx-a)*(j+1)/k,3),f=f'{FD}/{f}.jpg',cr=CRED[f],i=len(shots),arm=0,dark=f.startswith(('omoide','kabuki','akiba')))
        if DIKEY: s['x']=dikey_x.pos(f)
        if (IDX[i],j) in POL and not (DIKEY and IDX[i]==25): p=POL[(IDX[i],j)];s.update(pol=f'{FD}/{p[0]}.jpg',ph=p[1],self=p[2],arm=1);s['cr']+=(' · '+CRED[p[0]]) if CRED[p[0]]!=CRED[f] else ''
        shots.append(s)
T={'varis':['1. GÜN','Haneda'],'otel':['1. GÜN','Otel'],'shibuya':['1. GÜN','Shibuya'],'tocho':['1. GÜN','Shinjuku'],'omoide':['1. GÜN · AKŞAM','Omoide Yokocho'],'sensoji':['2. GÜN · 07.00','Senso-ji'],'tsukiji':['2. GÜN','Tsukiji'],'ueno':['2. GÜN','Ueno'],'yanaka':['2. GÜN','Yanaka'],'yemek':['MOLA','Ne yedim?'],'gun3':['3. GÜN','Yavaş Tokyo']}
H={k:v[0]+' · '+v[1] for k,v in T.items()};H.update(omoide='1. GÜN · Yokocho',acilis='TOKYO VLOG',kapanis='TOKYO · SON DURAK')
idx=lambda k:[i for i,l in enumerate(lines) if l['s']==k]
ue=idx('ueno');ye=idx('yemek');o=idx('otel');ka=idx('kapanis')
D=dict(dur=dur,amp=[round(float(x),3) for x in amp],shots=shots,scenes=scenes,lines=[{k:v for k,v in l.items() if k!='y'} for l in lines],titles=T,hud=H,stops=['varis','otel','shibuya','tocho','omoide','sensoji','tsukiji','ueno','yanaka','yemek','gun3','kapanis'],plugs=[[lines[ue[1]]['a']+.3,lines[ue[1]]['b']+.2],[lines[ye[3]]['a']+.2,lines[ye[3]]['b']+.2]],otelPhone=o[1],endLine=ka[2],endT=lines[ka[2]]['a'])
if DIKEY: m3=[s for s in shots if 'mus3' in s['f']][0];D['plugs'][0]=[m3['a']+.1,m3['b']-.1]
json.dump(D,open(OUT+'.json','w'),ensure_ascii=False)
m=muzik.muzik(dur);e=np.interp(np.arange(N)/SR,np.arange(fr)/30,np.convolve(amp>.05,np.ones(15)/15,'same'));m=m[:N]*(.27-.17*np.clip(e*1.6,0,1));m*=np.minimum(1,np.arange(N)/SR/.4)*np.clip((dur-np.arange(N)/SR)/2.5,0,1)
def add(t,x,g):
    i=int(max(0,t)*SR);x=x[:N-i];m[i:i+len(x)]+=x*g
wh,kl=muzik.whoosh(),muzik.klik()
for s in scenes[1:]: add(s['a']-.15,wh,.55)
for s in shots:
    if s.get('pol'): add(s['a'],kl,.8)
x=v+m;x=np.tanh(x*1.15)/1.02;sf.write(('ses' if OUT=='veri' else OUT)+'.wav',np.stack([x,x],1)*.92,SR)
print('süre',round(dur,1),'sahne',[(s['k'],s['a']) for s in scenes],'plan',len(shots))
