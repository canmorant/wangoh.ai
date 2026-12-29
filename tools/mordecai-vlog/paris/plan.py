import json,re
LINE=[['mid@eyfel','mid@tekne','louv13'],['mid@kopruust','mid@kalp','mid@pasta'],['mid@seine'],['cdg18','mid@metro'],['mid@kopru'],['mid@kopru'],['mid@bisiklet','mid@palais'],['mid@palais'],['mid@palais'],
['louv18','louv11'],['louv13'],['tuil21','tuil12','tuil9'],
['mid@cephe','mid@notre'],['sain4','sain7'],['luxe2','luxe18'],
['vosg9','mara9'],['cana18','cana20'],
['crois7','crois0'],['fala5','fala8'],['stea5','stea14'],['gal10'],['mid@gpalais'],
['eiff11','mid@eyfel'],['mid@ayak','eiff11'],['birh9','birh11'],['mid@seine','mid@tekne'],
['mont15','mont3'],['mont17'],['vers17','vers14'],
['mid@ufuk'],['mid@ufuk'],['mid@inval'],['mid@inval'],['mid@ufuk'],['eiff11']]
POL={(9,1):('louv11',"Louvre'dayım!",1),(12,1):('notr6','Notre-Dame karşımda!',1),(15,1):('mara9','Marais sokakları',1),(24,1):('birh14','Bir-Hakeim Köprüsü',1),(26,1):('mont3',"Sacré-Cœur'e çıktım!",1)}
MID='Film: Midsummer in Paris'

K=json.load(open('kat.json'));CRED={};INFO={}
MK='Video: Midsummer in Paris / CC BY 3.0'
def temiz(a):
    a=re.sub(r'\s+',' ',a).split(' on Flickr')[0];return re.sub(r'\(.*|https?\S+| from .*','',a).strip()[:34]
S=json.load(open('sec.json'))   # ad -> kat anahtarı (vosg, gal, ver, ver2, gar, cdg)
for f in sorted({x for l in LINE for x in l}|{p[0] for p in POL.values()}):
    if '@' in f: CRED[f]=MK;continue
    k,i=re.fullmatch(r'([a-z]+)(\d+)',S.get(f,f)).groups();x=K[k][int(i)];x['a2']=temiz(x['a']);INFO[f]=x;x["a2"]=x["a2"].replace("Photograph by ","").replace("_"," ") or re.sub(r"[()]","",x["a"]).strip().title()[:34];CRED[f]=("Temsilî görsel · " if k in("stea","gal","crois") else "")+f"Foto: {x['a2']} / {x['lic']}"
C={'mid@eyfel':19,'mid@tekne':30,'mid@kopruust':50,'mid@kalp':28,'mid@pasta':62,'mid@seine':18,'mid@metro':50,'mid@kopru':62,'mid@bisiklet':32,'mid@palais':62,'mid@gpalais':62,'mid@cephe':50,'mid@notre':46,'mid@vitray':14,'mid@ayak':42,'mid@ufuk':66,'mid@inval':55}
C.update(json.load(open('odak.json')) if __import__('os').path.exists('odak.json') else {})
def ODAK(f):
    import os
    if '@' not in f and not os.path.exists(f'fotob/{f}.jpg'): return 50
    from PIL import Image
    w,h=(16,9) if '@' in f else Image.open(f'fotob/{f}.jpg').size;v=1166/1613*h/w
    return round(min(100,max(0,(C.get(f,50)/100-v/2)/(1-v)*100)),1) if v<1 else 50
