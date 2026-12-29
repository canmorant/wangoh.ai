import numpy as np,sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100;rng=np.random.default_rng(4)
def lp(x,f,t='low'): return sosfilt(butter(2,f,t,fs=SR,output='sos'),x)
def muzik(d):
    bpm=96;b=60/bpm;n=int(d*SR)+SR*3;L=np.zeros(n);D=np.zeros(n)
    def add(o,t,x):
        i=int(t*SR)
        if i<n: o[i:i+len(x)]+=x[:n-i]
    hz=lambda m:440*2**((m-69)/12)
    def tone(m,l,a=.1,h=(1,.35,.12),dec=2.2):
        t=np.arange(int(l*SR))/SR;return a*sum(c*np.sin(2*np.pi*hz(m)*(j+1)*t+.002*np.sin(30*t)) for j,c in enumerate(h))*np.exp(-dec*t)*np.minimum(1,t/.006)*np.minimum(1,(l-t)/.02)
    ak=[[53,60,64,67,72],[52,59,62,67,71],[50,57,60,65,69],[48,55,59,64,67]]
    pen=[72,74,76,79,81,84]
    t=np.arange(int(.28*SR))/SR;kick=np.sin(2*np.pi*(48*t+22*(1-np.exp(-28*t))/2.8))*np.exp(-13*t)*.5
    t=np.arange(int(.16*SR))/SR;sn=(lp(rng.standard_normal(len(t)),1500,'high')*.16+np.sin(2*np.pi*190*t)*.12)*np.exp(-24*t)
    t=np.arange(int(.05*SR))/SR;hh=lp(rng.standard_normal(len(t)),7000,'high')*.07*np.exp(-75*t)
    for bar in range(int(d/(4*b))+2):
        T=bar*4*b;c=ak[bar%4]
        for off in (0,2.5): [add(L,T+(off+j*.03)*b,tone(m,1.9*b,.05)) for j,m in enumerate(c[1:])]
        for off in (0,1.5,2,3.5): add(L,T+off*b,tone(c[0]-12,.7*b,.17,(1,.25),3))
        if bar%8>1:
            for q in range(8):
                if rng.random()<.42: add(L,T+q*.5*b,tone(rng.choice(pen),.8*b,.04,(1,.1,.25),5))
        if bar%16!=15:
            for off in (0,2,2.5): add(D,T+off*b,kick)
            for off in (1,3): add(D,T+off*b,sn)
            for q in range(8): add(D,T+(q*.5+(.06 if q%2 else 0))*b,hh*(1 if q%2 else .6))
    x=lp(L,4200)+D;return (x/np.abs(x).max()*.9)[:int(d*SR)]
def whoosh():
    t=np.arange(int(.5*SR))/SR;e=np.sin(np.pi*t/.5)**2;x=lp(rng.standard_normal(len(t)),2600);return lp(x,350,'high')*e*.5
def klik():
    x=np.zeros(int(.2*SR))
    for o in (0,.075): 
        k=np.arange(int(.03*SR))/SR;x[int(o*SR):int(o*SR)+len(k)]+=lp(rng.standard_normal(len(k)),2000,'high')*np.exp(-170*k)
    return x*.5
