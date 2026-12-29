import urllib.request as U,urllib.error,time,os,json,re
from vindir import N,UA
import hashlib,urllib.parse as P
def g(u,p,big=0):
    for n in range(14):
        try:
            b=U.urlopen(U.Request(u,headers={'User-Agent':UA}),timeout=400).read();open(p,'wb').write(b);print('ok',p,len(b)//1024,'KB',flush=True);time.sleep(1.2);return True
        except urllib.error.HTTPError as e:
            print(p,e.code,flush=True)
            if e.code!=429: return False
            time.sleep(max(45,int(e.headers.get('retry-after') or 0)+5))
        except Exception as e: print(p,e,flush=True);time.sleep(20)
    return False
SEC='cdg18 vers17 vers14 birh14 louv11 louv13 louv18 notr0 notr6 sain4 sain5 sain7 eiff11 eiff20 birh9 birh11 birh14 mont3 mont15 mont17 mont2 tuil9 tuil21 tuil12 luxe2 luxe18 mara9 mara2 mara12 cana18 cana20 crois7 crois0 crois8 fala5 fala8 fala2 fala11 stea3 stea5 stea14 stea7'.split()
if __name__=='__main__':

    K=json.load(open('kat.json'))
    for f in SEC:
        k,i=re.fullmatch(r'([a-z]+)(\d+)',f).groups();x=K[k][int(i)];p=f'fotob/{f}.jpg'
        if not os.path.exists(p): g(re.sub(r'/\d+px-','/3840px-' if x['w']>3840 else '/1920px-',x['th']),p)
    os.system('python3 topla.py')
    for k in ():
        f=N[k].replace(' ','_');h=hashlib.md5(f.encode()).hexdigest();q=P.quote(f)
        r='720p.vp9' if k=='mona' else '1080p.vp9'
        if not os.path.exists(f'vid/{k}.webm') and not g(f'https://upload.wikimedia.org/wikipedia/commons/transcoded/{h[0]}/{h[:2]}/{q}/{q}.{r}.webm',f'vid/{k}.webm') and k=='mona': g(f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}',f'vid/{k}.webm')
    print('IND2 BİTTİ')
