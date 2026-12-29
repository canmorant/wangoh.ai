// Paris grafik ekranları: G[k](t,L,w,h) -> svg.  t: sahne içi an, L: sahnedeki cümlelerin başlangıçları
const GO='#ffc857',KR='#fff6e3',RE='#ff5964',GR='#3ddc97',MA='#5aa9ff';
const _c=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),_p=(t,a,d=.45)=>_c((t-a)/d),_e=x=>1-(1-x)**3,_b=x=>{if(x<=0)return 0;if(x>=1)return 1;x--;return x*x*(2.7*x+1.7)+1};
const T_=(x,y,s,tx,o='')=>`<text x="${x}" y="${y}" font-family="I" font-weight="900" font-size="${s}" fill="${KR}" ${o}>${tx}</text>`;
const pop=(x,y,k,g)=>k<=.001?'':`<g transform="translate(${x} ${y}) scale(${k})">${g}</g>`;
const bas=(w,k,b,t)=>{const p=_e(_p(t,.1,.5));return `<g opacity="${p}" transform="translate(${(1-p)*-80} 0)"><rect x="0" y="0" width="${k.length*20+46}" height="50" rx="10" fill="${GO}"/>${T_(22,36,30,k,'style="fill:#14100a"')}${T_(0,132,b.length>19?66:78,b,'letter-spacing="-2"')}</g>`};
const kule=(x,y,s,c=KR)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="${c}"><path d="M-3-100h6l3 38 6 30 22 64H20Q12 8 0 8T-20 32H-34L-12-32-6-62Z"/><path d="M-15-34h30v7h-30zM-24-4h48v7h-48z"/></g>`;
const kar=(x,y,s)=>pop(x,y,s,`<circle r="34" fill="${RE}"/><path d="M-14-14L14 14M14-14L-14 14" stroke="#fff" stroke-width="9" stroke-linecap="round"/>`);
const yol=P=>'M'+P.map(p=>p.join(' ')).join('L');
const seine=(p,w=26)=>`<path d="${yol(PM.S)}" fill="none" stroke="${MA}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="${1-p}"/>`;
const G={
g_ulasim(t,L,w,h){const cx=w*.5,cy=h*(h<800?.68:.62),a=_p(t,.3,.5),dk=h<800;const R=dk?92:112;
 const ln=(x,y,col,t0,ad,alt,rz,dash)=>{const p=_e(_p(t,t0,.7));if(!p)return'';const X=x+(cx-x)*p,Y=y+(cy-y)*p,k=((t-t0)*.45)%1,mx=x+(cx-x)*k,my=y+(cy-y)*k,qx=x+(cx-x)*.42,qy=y+(cy-y)*.42;
  return `<path d="M${x} ${y}L${X} ${Y}" stroke="${col}" stroke-width="18" stroke-linecap="round" ${dash?'stroke-dasharray="4 34"':''}/>${!dash&&p>=1&&k<.8?`<rect x="${mx-23}" y="${my-15}" width="46" height="30" rx="10" fill="#fff"/>`:''}${pop(x,y,_b(_p(t,t0,.4)),`<circle r="30" fill="${col}" stroke="#fff" stroke-width="8"/>`)}`};
 const et=(x,y,col,t0,ad,rz,anc)=>pop(x,y,_b(_p(t,t0+.15,.45)),`<g text-anchor="${anc}">${T_(0,0,38,ad)}<rect x="${anc=='end'?-rz.length*25-44:0}" y="18" width="${rz.length*25+44}" height="68" rx="16" fill="${col}"/><text x="${anc=='end'?-22:22}" y="67" font-family="I" font-weight="900" font-size="42" fill="#fff">${rz}</text></g>`);
 const yy=dk?.49:.4,c=[w*.84,h*yy],o=[w*.66,h*.965],b=[w*.13,h*yy],t2=L[0]+(L[1]-L[0])*.56,t3=L[1];
 return bas(w,'HAVALİMANI','Şehre nasıl gidilir?',t)+ln(...c,'#4a8fd8',L[0]+.1)+ln(...o,'#8b4fd0',t2)+ln(...b,RE,t3,0,0,0,1)
 +pop(cx,cy,_b(a),`<circle r="${R}" fill="#16264a" stroke="${GO}" stroke-width="8"/>${kule(0,R*.18,R/118)}${T_(0,R*.72,R*.27,'PARİS','text-anchor="middle"')}`)
 +et(w-6,c[1]-128,'#4a8fd8',L[0]+.1,'Charles de Gaulle','RER B','end')+et(o[0]+56,o[1]-62,'#8b4fd0',t2,'Orly','METRO 14','start')+et(0,b[1]-128,RE,t3,'Beauvais','ŞEHİR DIŞI','start')},
g_takvim(t,L,w,h){const G7=['PZT','SAL','ÇAR','PER','CUM','CMT','PAZ'],cw=w/7,dk=h<800,t1=L[0]+(L[1]-L[0])*.38,t2=L[0]+(L[1]-L[0])*.66,t3=L[1];let s=bas(w,'KAPALI GÜNLER','Bu günlere dikkat!',t);
 const satir=(y,ad,gun,tt,i)=>{const hh=dk?96:118;let r=pop(0,y,_e(_p(t,.35+i*.15,.4)),T_(0,0,dk?42:48,ad));for(let j=0;j<7;j++){const k=_b(_p(t,.45+j*.05+i*.12,.35)),x=j*cw+cw/2,cy=y+30+hh/2,on=j==gun&&t>tt,sh=on?Math.sin((t-tt)*38)*Math.max(0,1-(t-tt)*2.4)*7:0;
   r+=pop(x+sh,cy,k,`<rect x="${-cw/2+7}" y="${-hh/2}" width="${cw-14}" height="${hh}" rx="20" fill="${on?RE:'#1d3159'}" stroke="${on?'#fff':'#38538a'}" stroke-width="${on?6:3}"/>${T_(0,on?-hh*.12:12,dk?32:35,G7[j],'text-anchor="middle"')}${on?T_(0,hh*.3,dk?21:22,'KAPALI','text-anchor="middle"'):''}`)}return r};
 s+=satir(h*.285,'Louvre',1,t1,0)+satir(h*.55,'Versailles Sarayı',0,t2,1);
 const k=_b(_p(t,t3,.5));s+=pop(w/2,h*.885,k,`<rect x="${-w/2}" y="${-h*.085}" width="${w}" height="${h*.17}" rx="28" fill="${GR}"/><g style="--k:1"><text x="${-w/2+36}" y="${dk?-4:-6}" font-family="I" font-weight="900" font-size="${dk?42:46}" fill="#06281a">Notre-Dame’ın içi</text><text x="${-w/2+36}" y="${dk?42:46}" font-family="I" font-weight="700" font-size="${dk?27:29}" fill="#06281a">Paralı “hızlı giriş” satana kanma</text><text x="${w/2-36}" y="${dk?20:22}" text-anchor="end" font-family="I" font-weight="900" font-size="${dk?58:58}" fill="#06281a">ÜCRETSİZ</text></g>`);return s},
g_semt(t,L,w,h){const sc=Math.min(w/1130,(h*(h<800?.63:.66))/890),ox=(w-1130*sc)/2,oy=h*.2,t2=L[1],hi={5:GO,6:GO,9:GO,11:RE};let s=bas(w,'NEREDE KALINIR?','Paris bir salyangoz',t),g='';
 const n=20*_c((t-.9)/(t2-1.6)),fin=_e(_p(t,t2,.5));
 for(let i=1;i<=20;i++){const a=PM.A[i],on=n>=i-1,h_=hi[i]&&t>(i==11?t2+(L.son-t2)*.62:t2+({5:.12,6:.2,9:.3}[i])*(L.son-t2));const f=h_?hi[i]:on?(fin?'#1f3666':`hsl(${215+i*3} 62% ${58-i*1.5}%)`):'#14213f';g+=`<path d="${a.d}" fill="${f}" stroke="#0b1224" stroke-width="7" stroke-linejoin="round"/>`}
 g+=seine(_e(_p(t,.4,1.2)),20);
 if(!fin||fin<1){const m=Math.max(1,Math.min(20,Math.floor(n)+1)),pt=[];for(let i=1;i<=m;i++)pt.push(PM.A[i].c);let q=`M${pt[0]}`;for(let i=1;i<pt.length;i++){const a=pt[i-1],b=pt[i];q+=`L${b[0]} ${b[1]}`}g+=`<path d="${q}" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round" stroke-linecap="round" opacity="${.85*(1-fin)}"/>`}
 for(let i=1;i<=20;i++){const c=PM.A[i].c,on=n>=i-1,h_=hi[i]&&t>(i==11?t2+(L.son-t2)*.62:t2+({5:.12,6:.2,9:.3}[i])*(L.son-t2)),k=on?(h_?1.35+Math.sin(t*7)*.05:1):0;g+=pop(c[0],c[1],k,`<circle r="38" fill="${h_?'#0b1224':'#0b1224cc'}"/>${T_(0,16,46,i,`text-anchor="middle" style="fill:${h_?hi[i]:'#fff'}"`)}`)}
 s+=`<g transform="translate(${ox} ${oy}) scale(${sc})">${g}</g>`;
 const y=h*.93,et=(x,c,a,b,k)=>pop(x,y,_b(_p(t,k,.45)),`<rect x="0" y="-52" width="${w*.485}" height="104" rx="22" fill="${c}"/><g style="fill:#14100a"><text x="24" y="-4" font-family="I" font-weight="900" font-size="40" fill="#14100a">${a}</text><text x="24" y="34" font-family="I" font-weight="700" font-size="27" fill="#14100a">${b}</text></g>`);
 return s+et(0,GO,'5 · 6 · 9','İlk ziyaret için dengeli',t2+.2)+et(w*.515,RE,'11','Yeme içme ve akşam hayatı',t2+(L.son-t2)*.62)},
g_plan(t,L,w,h){const yan=w>1400,gn=[['louvre','Louvre','Tuileries · Opéra'],['notre','Notre-Dame','Sainte-Chapelle · Lüksemburg Bahçesi'],['marais','Marais','Place des Vosges · Canal Saint-Martin'],['eyfel','Eyfel Kulesi','Invalides · Seine tekne turu'],['sacre','Montmartre','ya da Versailles: tam gün ayır']],C=[GO,'#ff8fa3',GR,MA,'#c79bff'];
 const mw=yan?w*.53:w,sc=Math.min(mw/1130,(yan?h*.74:h*.44)/890),ox=(mw-1130*sc)/2,oy=yan?h*.21:h*.145,at=i=>.7+i*.42;let s=bas(w,'KAYDET','5 günde Paris',t),g='';
 for(let i=1;i<=20;i++)g+=`<path d="${PM.A[i].d}" fill="#1a2d56" stroke="#0f1b38" stroke-width="5"/>`;g+=seine(_e(_p(t,.2,1)),24);
 const pt=gn.map(x=>PM.N[x[0]]);for(let i=1;i<5;i++){const p=_e(_p(t,at(i)-.2,.35));if(p)g+=`<path d="M${pt[i-1]}L${pt[i-1][0]+(pt[i][0]-pt[i-1][0])*p} ${pt[i-1][1]+(pt[i][1]-pt[i-1][1])*p}" stroke="#fff" stroke-width="9" stroke-dasharray="4 20" stroke-linecap="round"/>`}
 gn.forEach((x,i)=>{const k=_b(_p(t,at(i),.4)),pl=t>L[1]?1+.16*Math.max(0,Math.sin((t-L[1])*3-i*1.1)):1;g+=pop(pt[i][0],pt[i][1],k*pl*(yan?1.1:1.15),`<circle r="46" fill="${C[i]}" stroke="#0b1224" stroke-width="8"/>${T_(0,20,56,i+1,'text-anchor="middle" style="fill:#0b1224"')}`)});
 s+=`<g transform="translate(${ox} ${oy}) scale(${sc})">${g}</g>`;
 const y0=yan?h*.2:h*.625,rh=yan?h*.155:h*.075,x0=yan?w*.57:0,rw=yan?w*.43:w;
 gn.forEach((x,i)=>{const p=_e(_p(t,at(i)+.1,.4));if(p)s+=`<g opacity="${p}" transform="translate(${x0+(1-p)*120} ${y0+i*rh})"><rect width="${rw}" height="${rh-12}" rx="20" fill="#16264a"/><rect width="${yan?92:84}" height="${rh-12}" rx="20" fill="${C[i]}"/>${T_(yan?46:42,(rh-12)/2+17,48,i+1,'text-anchor="middle" style="fill:#0b1224"')}${T_(yan?116:106,(rh-12)/2-(yan?4:3),yan?42:37,x[1])}<text x="${yan?116:106}" y="${(rh-12)/2+(yan?34:28)}" font-family="I" font-weight="600" font-size="${yan?28:25}" fill="#b9c8e6">${x[2]}</text></g>`});
 const f=_p(t,at(4)+.6,.4);if(f){const m=26,k=60;s+=`<g fill="none" stroke="${GO}" stroke-width="9" stroke-linecap="round" opacity="${f*(.6+.4*Math.sin(t*5))}"><path d="M${-m} ${k-m}V${-m}H${k-m}M${w-k+m} ${-m}H${w+m}V${k-m}M${w+m} ${h-k+m}V${h+m}H${w-k+m}M${k-m} ${h+m}H${-m}V${h-k+m}"/></g>`}
 return s+T_(w,yan?h*.13:h*.075,yan?40:34,'wangoh.com',`text-anchor="end" style="fill:${GO}"`)}
};
const GS=(k,t,L,w,h)=>`<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" style="overflow:visible">${G[k](t,L,w,h)}</svg>`;
