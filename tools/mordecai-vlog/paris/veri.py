import json,re,subprocess,os,numpy as np,librosa,soundfile as sf
from senaryo import L
from plan import LINE,CRED,POL,ODAK
import muzik
SR=44100
import sys
DIKEY='dikey' in sys.argv;KISA='kisa' in sys.argv;OUT='veri-d' if DIKEY else 'veri-y'
ATLA=set()
IDX=[i for i in range(len(L)) if i not in ATLA]
W=[]
for i,x in enumerate(L):
    o=f'ses/p{i:02d}.wav'
    if not os.path.exists(o) or os.path.getmtime(o)<os.path.getmtime(f'ses/{i:02d}.wav'):
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'ses/{i:02d}.wav','-af','atempo=1.04,highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=10:release=140:makeup=1.5',"-ar",str(SR),"-ac","1",o],check=True)
    y,_=librosa.load(o,sr=SR); y,_=librosa.effects.trim(y,top_db=34); r=np.sqrt(np.mean(y[np.abs(y)>.02]**2)); W.append(np.clip(y*(.14/r),-.97,.97))
FD='fotob'
L=[L[i] for i in IDX];W=[W[i] for i in IDX]
t=.25;lines=[];scenes=[];prev=None
for i,(x,y) in enumerate(zip(L,W)):
    if x['s']!=prev:
        if prev: t+=.45
        scenes.append(dict(k=x['s'],a=round(t-(.3 if prev else .25),3),i=len(scenes)));prev=x['s']
        if x['s'] not in('acilis','varis') and x['s'][1]!='_': t+=.25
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
        s=dict(a=round(a+(nx-a)*j/k,3),b=round(a+(nx-a)*(j+1)/k,3),f=f'{FD}/{f}.jpg',cr=CRED[f],i=len(shots),arm=0,x=ODAK(f) if DIKEY else 50,dark=0)
        if '@' in f: s.update(v=1,f='kl/'+f.replace('@','_'),n=len(os.listdir('kl/'+f.replace('@','_'))),w=8)
        if (i,j) in POL: p=POL[(i,j)];s.update(pol=f'{FD}/{p[0]}.jpg',ph=p[1],self=p[2],arm=1);s['cr']+=(' · '+CRED[p[0]]) if CRED[p[0]]!=CRED[f] else ''
        shots.append(s)
T={'louvre':['1. GÜN','Louvre'],'adalar':['2. GÜN','Notre-Dame'],'marais':['3. GÜN','Marais'],'yemek':['MOLA','Ne yedim?'],'eyfel':['4. GÜN','Eyfel Kulesi'],'montmartre':['5. GÜN','Montmartre']}
H={k:v[0]+' · '+v[1] for k,v in T.items()};H.update(acilis='PARİS VLOG',varis='PARİS · Varış',g_ulasim='PARİS · Ulaşım',otel='PARİS · Otel',g_takvim='PARİS · Bilet',g_semt='PARİS · Semtler',g_plan='PARİS · Plan',kapanis='PARİS · SON DURAK')
idx=lambda k:[i for i,l in enumerate(lines) if l['s']==k]
ye=idx('yemek');lo=idx('louvre');o=idx('otel');ka=idx('kapanis');ey=idx('eyfel')
kelime=lambda i,w:next(x['a'] for x in lines[i]['w'] if x['t'].startswith(w))
D=dict(dur=dur,amp=[round(float(x),3) for x in amp],shots=shots,scenes=scenes,lines=[{k:v for k,v in l.items() if k!='y'} for l in lines],titles=T,hud=H,stops=['varis','otel','louvre','adalar','marais','yemek','eyfel','montmartre','g_semt','g_plan','kapanis'],plugs=[[lines[ye[3]]['a']+.1,lines[ye[3]]['b']+.3]],otelPhone=o[0],endLine=ka[1],endT=lines[ka[1]]['a'],eyfel=kelime(ey[0],'Eyfel')-.05,panel=dict(louvre='1. GÜN',adalar='2. GÜN',marais='3. GÜN',yemek='MOLA',eyfel='4. GÜN',montmartre='5. GÜN',g_plan='KAYDET!'),foto=[lines[idx('g_plan')[0]]['b']-.25])
json.dump(D,open(OUT+'.json','w'),ensure_ascii=False)
m=muzik.muzik(dur);e=np.interp(np.arange(N)/SR,np.arange(fr)/30,np.convolve(amp>.05,np.ones(15)/15,'same'));m=m[:N]*(.27-.17*np.clip(e*1.6,0,1));m*=np.minimum(1,np.arange(N)/SR/.4)*np.clip((dur-np.arange(N)/SR)/2.5,0,1)
def add(t,x,g):
    i=int(max(0,t)*SR);x=x[:N-i];m[i:i+len(x)]+=x*g
wh,kl=muzik.whoosh(),muzik.klik()
for s in scenes[1:]: add(s['a']-.15,wh,.55)
for s in shots:
    if s.get('pol'): add(s['a'],kl,.8)
def pop(f,d=.16):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+f*.6*t*t))*np.exp(-22*t)*.35
for s in scenes:
    a=s['a'];ll=[l for l in lines if l['s']==s['k']]
    if s['k']=='g_ulasim': [add(q,pop(f),.7) for q,f in ((ll[0]['a'],520),(ll[0]['a']+(ll[1]['a']-ll[0]['a'])*.56,620),(ll[1]['a'],330))]
    if s['k']=='g_takvim': d=ll[1]['a']-ll[0]['a'];[add(q,np.concatenate([pop(150,.3)]),1.6) for q in (ll[0]['a']+d*.38,ll[0]['a']+d*.66)];add(ll[1]['a'],pop(780,.3),.8)
    if s['k']=='g_semt': n=ll[1]['a']-a-1.6;[add(a+.9+n*i/20,pop(300+i*28,.09),.35) for i in range(20)]
    if s['k']=='g_plan': [add(a+.7+i*.42,pop(420+i*70),.7) for i in range(5)];add(ll[0]['b']-.25,kl,1.1)
# Eyfel açılışı: yükselen uğultu + vuruş
e0=D['eyfel'];n=int(1.3*SR);tt=np.arange(n)/SR;add(e0-1.3,muzik.lp(np.random.default_rng(2).standard_normal(n),1800)*(tt/1.3)**2,.35);tt=np.arange(int(.9*SR))/SR;add(e0,np.sin(2*np.pi*(46*tt+14*(1-np.exp(-20*tt))))*np.exp(-5*tt),.7)
x=v+m;x=np.tanh(x*1.15)/1.02;sf.write('ses.wav',np.stack([x,x],1)*.92,SR)
print('süre',round(dur,1),'sahne',[(s['k'],s['a']) for s in scenes],'plan',len(shots))
