import json,time,re,os,urllib.request as U,urllib.parse as P,urllib.error
C={'sensoji':['Hōzōmon','Sensō-ji','Senso-ji'],'nakamise':['Nakamise'],'omoide':['Omoide Yokoch'],'kabukicho':['Kabukichō','Kabukicho'],'tocho':['Tokyo Metropolitan Government Building'],'ueno':['Ueno Park'],'museum':['Honkan','Tokyo National Museum'],'ameyoko':['Ameyoko','Ameya'],'yanaka':['Yanaka Ginza','Yanaka'],'kiyosumi':['Kiyosumi'],'shimokita':['Shimokitazawa'],'akiba':['Akihabara'],'haneda':['Tokyo International Airport','Haneda Airport'],'ramen':['Shōyu ramen','Ramen in'],'tempura':['Tempura'],'soba':['Zaru soba','Soba in'],'okonomiyaki':['Okonomiyaki'],'skyline':['Skylines of Tokyo','Tokyo at night','Night in Tokyo']}

def pre(p): return req(p,'https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',list='allcategories',acprefix=p,acprop='size',aclimit=60,acmin=8)))
def get(cat): return req(cat,'https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',generator='categorymembers',gcmtitle='Category:'+cat,gcmtype='file',gcmlimit=60,prop='imageinfo',iiprop='url|size|extmetadata',iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist|DateTimeOriginal',iiurlwidth=330)))
def req(cat,u):
    for _ in range(15):
        try: return json.load(U.urlopen(U.Request(u,headers={'User-Agent':'ClaudeCode/1.0 (https://claude.com/claude-code; small one-off attributed photo download)'}),timeout=60))
        except urllib.error.HTTPError as e: w=int(e.headers.get('retry-after') or 20)+1; print(cat,e.code,w,flush=True); time.sleep(w)
        except Exception as e: print(cat,e,flush=True); time.sleep(8)
    return {}
