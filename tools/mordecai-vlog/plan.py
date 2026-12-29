LINE=[['shi3','shi33'],['sensoji0','omo8','man4'],['haneda0'],['haneda30','haneda10'],['man12'],['man14'],['shn21'],['shi33','shi3'],['shn24'],['shi12'],['shibuya3','shn0'],['toc9','toc6'],['man8','man0'],['omo8'],['omo6','omo2'],['kabukicho12','kabukicho16'],['sensoji0','hoz15'],['nakamise9','hoz24'],['hoz12'],['tsukiji12'],['tsukiji8','tsukiji16'],['tsukiji0'],['ueno24','mus3'],['ameyoko20','ameyoko16'],['yanaka12','yanaka18'],['yanaka24'],['ram10','sob9'],['ram4','ram5'],['tsu3'],['sob0'],['oko8','oko18'],['omo1'],['kiyosumi24','kiyosumi0'],['shimokita28','shimokita14'],['akiba6','akiba8'],['shn0','man6'],['man4'],['shn0']]
POL={(8,0):('shi3','Shibuya kavşağındayım!',1),(12,1):('toc9','Ücretsiz manzara',1),(15,1):('kabukicho12','Kabukicho neonları',1),(18,0):('hoz15','Senso-ji'"'"'deyim!',1),(20,1):('tsukiji12','Tsukiji Dış Çarşı',1),(23,1):('ameyoko20','Ameyoko çarşısı',1),(25,0):('yanaka18','Yanaka kedileri',0),(33,1):('shimokita7','Shimokitazawa sokakları',1),(34,1):('akiba6','Akihabara!',1)}
import json,re
R=json.load(open('kat.json'));CRED={};INFO={}
for f in sorted({x for l in LINE for x in l}|{p[0] for p in POL.values()}):
    k,i=re.fullmatch(r'([a-z]+)(\d+)',f).groups();x=R[k][int(i)];a=re.sub(r'\s+',' ',x['a']).split(' on Flickr')[0];a=re.sub(r'\(.*|https?\S+| from .*','',a).strip()[:34];x['a2']=a;INFO[f]=x;CRED[f]=f"Foto: {a} / {x['lic']}"
if __name__=='__main__':
    from indir import al;import os
    for f,x in INFO.items():
        print(f,'|',x['t'][5:60],'|',x['a2'],'|',x['lic'],'|',x['date'],x['w'],flush=True)
        if not os.path.exists(f'foto/{f}.jpg'): al(re.sub(r'/\d+px-','/1920px-',x['th']),f'foto/{f}.jpg',4)
