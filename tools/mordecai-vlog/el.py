import json,sys,subprocess,urllib.request as U,urllib.error,concurrent.futures as cf,time
from senaryo import L
V='tomkxGQGz4b1kE0EM722'
def g(i,out,text=None,seed=None,st=.45):
    d=dict(model_id='eleven_v4',text=text or L[i]['say'],language_code='tr',voice_settings=dict(stability=st,similarity_boost=.8),seed=seed or 1000+i)
    for _ in range(4):
        try:
            b=U.urlopen(U.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128',data=json.dumps(d).encode(),headers={'content-type':'application/json'}),timeout=90).read();break
        except urllib.error.HTTPError as e: h=e.read()[:300]; print(i,e.code,h,flush=True); time.sleep(4) if e.code in(429,500,502,503) else sys.exit(1)
    open('el/x%s.mp3'%i,'wb').write(b);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','el/x%s.mp3'%i,'-ac','1',out],check=True)
if __name__=='__main__':
    print(sum(len(x['say']) for x in L),'karakter')
    with cf.ThreadPoolExecutor(3) as e: list(e.map(lambda i:g(i,f'ses/{i:02d}.wav'),range(len(L))))
    print('tamam')
