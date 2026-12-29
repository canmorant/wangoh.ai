import re,json,time,os
from api import get
C=dict(vosg=['Place des Vosges (Paris)'],gal=['Galettes bretonnes','Galettes'],gar=['Exterior of the Palais Garnier','Palais Garnier façade'])
R=json.load(open('kat.json')) if os.path.exists('kat.json') else {}
done=json.load(open('done.json')) if os.path.exists('done.json') else []
for k,cs in C.items():
  for c in cs:
    if c in done or (k!='vid' and len(R.get(k,[]))>14): continue
    for p in get(c).get('query',{}).get('pages',{}).values():
        i=(p.get('imageinfo') or [None])[0]
        if not i: continue
        i['url']=i['url'].split('?')[0]
        v=re.search(r'\.(webm|ogv|mpg)$',i['url'],re.I);im=re.search(r'\.(jpe?g|png)$',i['url'],re.I)
        m=i.get('extmetadata',{});g=lambda x:re.sub(r'\s+',' ',re.sub('<[^>]+>','',m.get(x,{}).get('value',''))).strip()
        if k=='vid' and not v or k!='vid' and not im: continue
        if im and (i['width']<1900 or i['width']<i['height']*1.15 or i['width']>i['height']*2.2): continue
        if v and i['height']<700: continue
        l=g('LicenseShortName')
        if not re.search(r'CC|Public|Attribution',l) or 'NC' in l: continue
        R.setdefault(k,[]).append(dict(t=p['title'],w=i['width'],h=i['height'],size=i.get('size'),dur=i.get('duration'),lic=l,licurl=g('LicenseUrl'),a=g('Artist')[:90],date=g('DateTimeOriginal')[:10],th=i.get('thumburl'),u=i['url'],page=i['descriptionurl'],cat=c))
    done.append(c);json.dump(R,open('kat.json','w'),ensure_ascii=False,indent=0);json.dump(done,open('done.json','w'))
    print(k,c,len(R.get(k,[])),flush=True);time.sleep(8)
print('BİTTİ')
