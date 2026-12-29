import re,json,time
from api import get
C={'omo':['Omoide-Yokochō, Shinjuku'],'shi':['Shibuya Crossing in 2024','Shibuya Crossing in 2023'],'shn':['Shibuya Crossing at night in the 2020s'],'man':['Views from the Tokyo Metropolitan Government Building No.1'],'toc':['Tokyo Metropolitan Government Building No.1 (1991)'],'hoz':['Hōzōmon'],'tsu':['Tempura Shinjuku Tsunahachi'],'ram':['Ramen in Tokyo'],'sob':['Soba in Tokyo','Kanda Matsuya'],'oko':['Okonomiyaki'],'mus':['Honkan (Tokyo National Museum)','Tokyo National Museum','Tokyo National Museum at night'],'aki':['Akihabara at night','Akihabara'],'han':['Haneda Airport Terminal 3','Tokyo International Airport'],'sky':['Tokyo at night']}
R={}
for k,cs in C.items():
    r=[]
    for c in cs:
        for p in get(c).get('query',{}).get('pages',{}).values():
            i=(p.get('imageinfo') or [None])[0]
            if not i or not re.search(r'\.(jpe?g|png)',i['url'],re.I): continue
            m=i.get('extmetadata',{});g=lambda x:re.sub('<[^>]+>','',m.get(x,{}).get('value','')).strip()
            if i['width']<1900 or i['width']<i['height']*1.2 or i['width']>i['height']*2.3: continue
            r.append(dict(t=p['title'],w=i['width'],h=i['height'],lic=g('LicenseShortName'),licurl=g('LicenseUrl'),a=g('Artist')[:90],date=g('DateTimeOriginal')[:10],th=i.get('thumburl'),u=i['url'],page=i['descriptionurl']))
        time.sleep(1)
        if len(r)>10: break
    R[k]=r;print(k,len(r),flush=True)
    K=json.load(open('kat.json'));K.update(R);json.dump(K,open('kat.json','w'),ensure_ascii=False,indent=0)
print('BİTTİ',flush=True)
