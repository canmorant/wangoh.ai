import plan,re,os,concurrent.futures as cf
from indir import al
def f(k):
    x=plan.INFO[k];p=f'fotob/{k}.jpg'
    if os.path.exists(p): return
    if x['w']>3840: u=re.sub(r'/\d+px-','/3840px-',x['th'])
    else: u=re.sub(r'/\d+px-','/1920px-',x['th'])
    if not al(u,p,6): print('olmadı',k,x['w'])
with cf.ThreadPoolExecutor(2) as e: list(e.map(f,plan.INFO))
