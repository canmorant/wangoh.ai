# Wangoh'un kendi şematik Paris haritası: şehir kapıları + ilçe merkezleri + Seine; sınırlar yaklaşıktır.
import sys,json,re,math;sys.path.insert(0,'pyx')
from shapely.geometry import Polygon,LineString,MultiPoint,Point
from shapely.ops import voronoi_diagram,split,unary_union
LO=2.249;P=lambda la,lo:((lo-LO)*math.cos(math.radians(48.857))*10000,(48.9045-la)*10000)
K=[(48.838,2.2555),(48.848,2.2565),(48.8625,2.2675),(48.8715,2.275),(48.878,2.2815),(48.8857,2.2915),(48.8945,2.3125),(48.8987,2.329),(48.9007,2.3445),(48.9014,2.359),(48.9012,2.386),(48.889,2.3975),(48.877,2.4085),(48.865,2.4145),(48.8535,2.4155),(48.847,2.416),(48.835,2.411),(48.830,2.402),(48.8265,2.391),(48.8205,2.370),(48.8182,2.360),(48.8162,2.344),(48.8215,2.325),(48.8265,2.305),(48.8315,2.287),(48.8335,2.268)]
M={1:(48.8626,2.3363),2:(48.8683,2.3431),3:(48.8629,2.36),4:(48.8543,2.3576),5:(48.8445,2.3507),6:(48.8491,2.3329),7:(48.8562,2.3122),8:(48.8727,2.3126),9:(48.8771,2.3375),10:(48.8761,2.3607),11:(48.8591,2.3801),12:(48.8396,2.3950),13:(48.8283,2.3623),14:(48.8331,2.3265),15:(48.8401,2.2929),16:(48.8604,2.2705),17:(48.8873,2.3068),18:(48.8926,2.3444),19:(48.8871,2.3848),20:(48.8634,2.4012)}
S=[(48.8325,2.262),(48.8375,2.2700),(48.8463,2.2775),(48.8530,2.2865),(48.8558,2.2885),(48.8602,2.2930),(48.8632,2.3010),(48.8639,2.3135),(48.8634,2.3195),(48.8600,2.3303),(48.8583,2.3375),(48.8567,2.3420),(48.8530,2.3475),(48.8505,2.3535),(48.8480,2.3595),(48.8435,2.3665),(48.8375,2.3745),(48.8330,2.3815),(48.8255,2.3925)]
N=dict(louvre=(48.8606,2.3376),notre=(48.8530,2.3499),marais=(48.8590,2.3620),eyfel=(48.8584,2.2945),sacre=(48.8867,2.3431))
SOL={5,6,7,13,14,15}
out=Polygon([P(*k) for k in K]).buffer(28,join_style=1).buffer(-14)
sp=[P(*s) for s in S];sp=[(sp[0][0]-90,sp[0][1]+60)]+sp+[(sp[-1][0]+90,sp[-1][1]+100)]
a,b=sorted(split(out,LineString(sp)).geoms,key=lambda g:g.area)[-2:]
sag,sol=(a,b) if a.contains(Point(P(*M[18]))) else (b,a)
A={}
for bank,ids in((sag,[i for i in M if i not in SOL]),(sol,sorted(SOL))):
    pts={i:Point(P(*M[i])) for i in ids}
    for c in voronoi_diagram(MultiPoint(list(pts.values())),envelope=out.buffer(300)).geoms:
        i=next(i for i in ids if c.contains(pts[i]));g=c.intersection(bank)
        g=max(g.geoms,key=lambda x:x.area) if hasattr(g,'geoms') else g
        g=g.buffer(-9,join_style=1).buffer(9,join_style=1);q=g.representative_point() if not g.contains(pts[i]) else pts[i]
        c2=g.centroid if g.contains(g.centroid) else q
        A[i]=dict(d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in g.exterior.coords)+'Z',c=[round(c2.x,1),round(c2.y,1)])
assert len(A)==20
pr=lambda p:[round(v,1) for v in P(*p)]
json.dump
open('harita.js','w').write('// Wangoh özgün şematik haritası (harita.py). İlçe sınırları yaklaşıktır.\nconst PM='+json.dumps(dict(A=A,S=[[round(x,1),round(y,1)] for x,y in sp[1:-1]],N={k:pr(v) for k,v in N.items()}))+';')
print(out.bounds)
