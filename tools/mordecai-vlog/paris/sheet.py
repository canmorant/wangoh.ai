import json,sys,os,concurrent.futures as cf
from PIL import Image,ImageDraw
from indir import al
K=json.load(open('kat.json'));I=[(k,i) for k in sys.argv[2:] for i in range(min(24,len(K.get(k,[]))))]
def f(q):
    k,i=q;p=f'th/{k}{i}.jpg'
    if not os.path.exists(p): al(K[k][i]['th'],p,2)
with cf.ThreadPoolExecutor(3) as e: list(e.map(f,I))
c=Image.new('RGB',(8*260,-(-len(I)//8)*200));d=ImageDraw.Draw(c)
for n,(k,i) in enumerate(I):
    x,y=n%8*260,n//8*200
    try: m=Image.open(f'th/{k}{i}.jpg').convert('RGB');m.thumbnail((256,178));c.paste(m,(x,y))
    except Exception: pass
    d.text((x+2,y+180),f"{k}{i} {K[k][i]['lic'][:12]} {K[k][i]['w']}",fill='white')
c.save(sys.argv[1])
