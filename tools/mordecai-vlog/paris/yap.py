# vlog.html / dikey.html -> paris-y.html / paris-d.html
import re
for src,out,dk in (('../v/vlog.html','paris-y.html',0),('../v/dikey.html','paris-d.html',1)):
    s=open(src).read()
    def r(a,b,n=None):
        global s
        assert a in s,(out,a[:70]); s=s.replace(a,b)
    if not dk: r("fetch('veri.json')","fetch(new URLSearchParams(location.search).get('v')||'veri-y.json')")
    r('Tokyo planım','Paris planım');r('Tokyo Gezi Rehberi: japonya/tokyo','Paris Gezi Rehberi: fransa/paris')
    r('<script>\nconst $','<script src=harita.js></script><script src=grafik.js></script><script>\nconst $')
    r('</style>','#cap span{white-space:nowrap}#gr{inset:0;background:radial-gradient(circle at 70% 20%,#1b2f5c,#0b1224 65%);overflow:hidden}#gs{position:absolute}#gy{position:absolute;inset:-60px;background-image:radial-gradient(#ffffff12 3px,transparent 3.5px);background-size:54px 54px}#wp{top:-5%;height:110%;width:130%;left:-15%;background:#ffc857;display:flex;align-items:center;justify-content:center;font:900 '+('250' if dk else '270')+'px I;letter-spacing:-12px;color:#0b1224;white-space:nowrap}#wp:before,#wp:after{content:"";position:absolute;top:0;bottom:0;width:60px;background:#ff5964}#wp:before{left:-60px}#wp:after{right:-60px;background:#5aa9ff}</style>')
    r('<div id=vig class=a></div>','<div id=vig class=a></div>'+('' if not dk else ''))
    # grafik katmanı karakterin arkasında
    ch='<div id="sol"></div><div id=ch class=a></div>' if dk else '<div id=ch class=a></div>'
    r(ch,('<div id="sol"></div>' if dk else '')+'<div id=gr class=a><div id=gy></div><div id=gs></div></div><div id=ch class=a></div>')
    r('<div id=fl class=a></div>','<div id=wp class=a></div><div id=fl class=a></div>')
    # bere
    r("const {m=0,bl=0,ex='happy',arm=0,look=0,tilt=0,br=0}=o;","const {m=0,bl=0,ex='happy',arm=0,look=0,tilt=0,br=0,be=0}=o;")
    r("${eye(384)}${eye(516)}","${be?'<path d=\"M262 214Q250 120 380 74Q470 34 600 78Q700 116 652 196Q640 214 612 206Q450 150 300 226Q272 236 262 214Z\" fill=#c62839 /><path d=\"M286 226Q440 142 626 206\" stroke=#8f1a28 stroke-width=16 fill=none stroke-linecap=round /><path d=\"M470 60q4-24 16-30\" stroke=#8f1a28 stroke-width=11 fill=none stroke-linecap=round /><path d=\"M340 116Q430 74 520 82\" stroke=#e2606d stroke-width=9 fill=none opacity=.7 stroke-linecap=round />':''}${eye(384)}${eye(516)}")
    r("br:amp,t})","br:amp,t,be:k=='montmartre'||k=='kapanis'})")
    r("{ex:'happy',m:.3,arm:1,wave:1,t:s.i}","{ex:'happy',m:.3,arm:1,wave:1,t:s.i,be:k=='montmartre'}")
    # video kareleri
    r("if($('b0').getAttribute('src')!=s.f)$('b0').src=s.f;","{const f=s.v?`${s.f}/${String(Math.min(s.n,1+Math.floor(dt*30))).padStart(4,'0')}.jpg`:s.f;if($('b0').getAttribute('src')!=f)$('b0').src=f}const gz=k[0]=='g'&&k[1]=='_';")
    r("D.shots.map(x=>x.f)","D.shots.filter(x=>!x.v).map(x=>x.f)")
    r("k!='kapanis'&&k!='otel'","k!='kapanis'&&k!='otel'&&k[1]!='_'")
    # Eyfel açılışı: kelimeyle birlikte netleşsin
    r("(s.dark?'brightness(.8)'","(k=='eyfel'&&t<D.eyfel?`blur(26px) brightness(${.35+.1*Math.sin(t*9)}) `:'')+(s.dark?'brightness(.8)'")
    r("vis($('fl'),(s.i&&f)*.75)","vis($('fl'),Math.max((s.i&&f)*.75,k=='eyfel'&&t>=D.eyfel?1-P(t,D.eyfel,D.eyfel+.4):0,D.foto.some(x=>t>=x&&t<x+.3)?.8*(1-P(t,...(q=>[q,q+.3])(D.foto.find(x=>t>=x&&t<x+.3)))):0))")
    r("T&&t>=sc.a?eo(P(st,.25,.65))","T&&t>=(k=='eyfel'?D.eyfel:sc.a)?eo(P(st,.25,.65))")
    r('vis($(\'title\'),to)','vis($(\'title\'),D.shots.some(x=>x.pol&&t>=x.a-.05&&t<x.b)?0:to)')
    r('ent=bk(P(st,.05,.5));','ent=(e=>e>1?1+(e-1)*.12:e)(bk(P(st,.05,.5)));')
    # grafikler + geçiş paneli
    W,H=(1080,1920) if dk else (1920,1080)
    g=f"""
 vis($('gr'),gz?1:0);$('sol')&&($('sol').style.display=gz?'none':'block');let gone=0;
 if(gz){{const ls=D.lines.filter(x=>x.s==k),LL=ls.map(x=>x.a-sc.a);LL.son=ls.at(-1).b-sc.a;if(LL.length<2)LL.push(LL.son);const pn=k=='g_plan';
  const w={('960' if dk else "pn?1740:1010")},h={("pn?1060:880" if dk else "pn?770:740")},x={('60' if dk else 'pn?90:850')},y={('340' if dk else '118')};
  if(!pn||{('1' if dk else '1')}){{$('gs').style.cssText=`left:${{x}}px;top:${{y}}px;transform:translate(${{Math.sin(t*1.1)*5}}px,${{Math.sin(t*1.5)*5}}px)`;$('gs').innerHTML=GS(k,st,LL,w,h)}}
  $('gy').style.transform=`translate(${{(t*14)%54}}px,${{(t*9)%54}}px)`;gone=pn?eo(P(st,.0,.05)):0;
  {("$('ch').style.left='90px';$('ch').style.transform=`translateY(${(1-ent)*900+55+Math.sin(t*2.6)*5-amp*9}px) scale(.56)`;" if dk else "$('ch').style.left='-70px';")}}}
 $('ch').style.visibility=gone?'hidden':'visible';
 {{const N=D.scenes[sc.i+1],near=N&&N.a-t<.3?N:st<.34&&sc.i?sc:null,u=near?t-near.a:0,pp=near?cl((u+.3)/.64):0,wp=near&&D.panel[near.k];vis($('wp'),wp?1:0);if(wp){{const e=pp<.5?2*pp*pp:1-2*(1-pp)**2;$('wp').textContent=wp;$('wp').style.transform=`translateX(${{(1-2*e)*{int(W*1.25)}}}px) skewX(-10deg)`}}}}
"""
    r(" // altyazı\n",g+" // altyazı\n") if ' // altyazı\n' in s else None
    # sağ/sol, altyazı, bitiş düzeltmeleri
    r("right=sc.i%2==1&&k!='kapanis'","right=(sc.i%2==1||k=='acilis')&&k!='kapanis'" if not dk else "right=sc.i%2==1&&k!='kapanis'")
    if dk:
        r("if(en>.5)$('cap').style.opacity=0;","$('cap').style.top=gz&&k!='g_plan'?'1530px':'1452px';if(en>.5)$('cap').style.opacity=0;")
        r("$('cr').style.left='60px';","$('cr').style.top=gz&&k!='g_plan'?'1705px':'';if(en)$('ch').style.transform+=` translateY(${en*110}px)`;$('cr').style.left='60px';")
    else: r("?';left:90px;right:auto","?`;left:${k=='eyfel'?560:90}px;right:auto`+'")
    # altyazı konumu yatayda g_ sahnesinde de sağda; plan ekranında ortada
    if not dk: r("$('cap').style.left=right?'50px':'800px';$('cap').style.right=right?'800px':'50px';","$('cap').style.left=k=='g_plan'?'100px':right?'50px':'800px';$('cap').style.right=k=='g_plan'?'100px':right?'800px':'50px';")
    r("$('cr').textContent=en>.5?'':s.cr||''","$('cr').textContent=en>.5?'':gz?(k=='g_takvim'||k=='g_ulasim'?'Bilgi: wangoh.com, Ağustos 2026 · Gitmeden önce resmî siteden kontrol edin':'Şematik harita: Wangoh · İlçe sınırları yaklaşıktır'):s.cr||''")
    r("foto/site.png","foto/site.png")
    open(out,'w').write(s)
