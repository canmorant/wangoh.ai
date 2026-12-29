import sys,shutil,concurrent.futures as cf
from senaryo import L,HAZIR
from el import g
for i,f in HAZIR.items(): shutil.copy(f,f'ses/{i:02d}.wav')
I=[int(x) for x in sys.argv[1:]] or [i for i in range(len(L)) if i not in HAZIR]
with cf.ThreadPoolExecutor(3) as e: list(e.map(lambda i:g(i,f'ses/{i:02d}.wav',st=.5),I))
print(len(L),HAZIR,sum(len(L[i]['say']) for i in I),'karakter')
