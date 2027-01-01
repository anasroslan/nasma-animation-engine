# RANSOM LETTERS + PAPER LAYERS + PRODUCT STACK. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
JENIS = ["bukit", "bingkai", "jalur", "susun", "bebas"]
FAMILI = ["Anton", "Playfair+Display:wght@800", "Poppins:wght@700;800", "Special+Elite", "Space+Grotesk:wght@700"]; FON = ["20px Anton", '800 20px "Playfair Display"', "800 20px Poppins", '20px "Special Elite"', '700 20px "Space Grotesk"']
CSS = """.bb{position:absolute;inset:0;overflow:hidden;display:none}.kp{position:absolute;filter:drop-shadow(0 5px 5px #0006)}.kp .in{position:absolute;inset:0}.stk{position:absolute;filter:drop-shadow(3px 0 0 #fffaf0) drop-shadow(-3px 0 0 #fffaf0) drop-shadow(0 3px 0 #fffaf0) drop-shadow(0 -3px 0 #fffaf0) drop-shadow(0 9px 7px #0007)}
.gr{position:absolute;left:0;top:0;z-index:16;filter:url(#gt) drop-shadow(0 3px 3px #0005)}.tt{text-align:center;white-space:nowrap}.kap{bottom:26px;font:700 28px/36px Poppins;color:#fff;background:#1a1210d9;border-radius:14px;padding:8px 14px;z-index:90}"""
HTML = '<div id="pt"></div><svg width="0" height="0" style="position:absolute"><filter id="gt"><feTurbulence id="tb" type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="1"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></svg>'
SKRIP = ""
def tambah(t):      # font pengguna dalam pautan sendiri, supaya font yang tiada tebal tak rosakkan font lain
    global SKRIP
    n = t.FONT_NOTA; f = n.replace(" ", "+")
    if not SKRIP: SKRIP = "".join(f'<link href="https://fonts.googleapis.com/css2?family={f}{w}&display=block" rel="stylesheet">' for w in ("", ":wght@700")); FON.extend([f'700 20px "{n}"'])
    return ""
def periksa(t):
    tambah(t); o = []
    for i, b in enumerate(t.BABAK, 1):
        for k in ("huruf", "huruf2"):
            if len(b.get(k) or "") > 10: o.append(f"Babak {i}: {k} paling panjang 10 huruf. Yang lebih letak dalam nota")
        if not b.get("gambar") and b["jenis"] != "bebas": o.append(f"Babak {i}: gambar belum ada")
        if b["jenis"] == "bebas" and not b.get("benda"): o.append(f"Babak {i}: benda belum ada")
        if b.get("koyak") and i == 1: o.append("Babak 1 tak boleh koyak, sebab tiada babak sebelum dia")
        z = t.BABAK[i]["mula"] if i < len(t.BABAK) else t.PANJANG
        for k in b.get("benda", []):
            if not any(k.get(x) for x in ("gambar", "nota", "huruf")): o.append(f"Babak {i}: setiap benda mesti ada gambar, nota atau huruf")
            if len(k.get("nota") or "") > 34: o.append(f"Babak {i}: nota '{k['nota']}' terlalu panjang, paling banyak 34 huruf")
            if not b["mula"] <= k.get("masuk", b["mula"]) < z: o.append(f"Babak {i}: masuk {k.get('masuk')} mesti antara {b['mula']} dan {z}")
        if len(b.get("nota") or "") > 34: o.append(f"Babak {i}: nota terlalu panjang, paling banyak 34 huruf")
        if b["jenis"] == "bukit" and len(b.get("lapisan", [1]*3)) != 3: o.append(f"Babak {i}: lapisan mesti 3 warna")
        if b["jenis"] == "susun" and not 1 <= b.get("bilangan", 6) <= 10: o.append(f"Babak {i}: bilangan mesti 1 hingga 10")
    return o
def bunyi(t):
    o = []
    for i, b in enumerate(t.BABAK):
        m = b["mula"]; j = b["jenis"]; n = len((b.get("huruf") or "")+(b.get("huruf2") or "").replace(" ", "")); o += [(m, "kertas", 1)]
        if b.get("koyak"): o += [(m+x, "kertas", 1.6) for x in (.05, .14, .24, .36)]
        for k in b.get("benda", []):
            a = k.get("masuk", m); o += [(a+.1, "tick" if k.get("huruf") else "kertas" if k.get("nota") else "pop", .9)]
            if k.get("keluar"): o += [(k["keluar"], "kertas", .7)]
        if j == "bebas": continue
        if j == "susun": q = b.get("bilangan", 6); o += [(m+.4+k*.125, "tick", 1.2) for k in range(n)]+[(m+.6+k*.25, "cop", .5) for k in range(q)]+[(m+2.15, "kertas", .9), (m+2.8, "kertas", .9), (m+3.1, "bilas", .7)]; continue
        if j == "bukit": o += [(m+x, "kertas", .7) for x in (.25, .37, .5)]
        if j == "bingkai": o += [(m+.12, "kertas", .7)]
        if j == "jalur": o += [(m+.15+k*.07, "kertas", .5) for k in range(6)]
        o += [(m+.72, "pop", 1)]+[(m+.87+k*.12, "tick", 1.2) for k in range(n)]
        if b.get("nota"): o += [(m+1.25, "kertas", .8)]
        if b.get("wap"): o += [(m+1.2, "desir", .4)]
    return o
JS = r"""
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),OB=k=>{k=cl(k)-1;return 2.2*k*k*k+1.2*k*k+1},WR=T.WARNA,NT=T.FONT_NOTA,KT=IMGS[T.KERTAS];
let sd=7;const R=()=>rnd(++sd*1.37),rb=(a,b)=>Math.round(a+R()*(b-a));
function koyak(n=26,j=2.2){const P=[],r=()=>R()*j;for(let i=0;i<=n;i++)P.push([i*100/n,r()]);for(let i=1;i<=n;i++)P.push([100-r(),i*100/n]);for(let i=1;i<=n;i++)P.push([100-i*100/n,100-r()]);for(let i=1;i<n;i++)P.push([r(),100-i*100/n]);return'polygon('+P.map(p=>p[0].toFixed(1)+'% '+p[1].toFixed(1)+'%').join()+')'}
function bukit(a,k,n=30){const P=[];for(let i=0;i<=n;i++)P.push([i*100/n,8+a*Math.sin(i/n*6.28*k+a)+R()*2.4+a]);return'polygon('+P.map(p=>p[0].toFixed(1)+'% '+p[1].toFixed(1)+'%').join()+',100% 100%,0% 100%)'}
function kertas(x,y,w,h,c,o={}){const cp=o.cp||koyak(),bg=`url("${KT}") 0 0/540px 960px,${c};background-blend-mode:multiply`;return`<div class="kp ${o.k||''}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;z-index:${o.z||1};--r:${o.r||0}deg">`+(o.t===false?'':`<div class="in" style="clip-path:${cp};background:#fffaf0;transform:scale(1.03)"></div>`)+`<div class="in" style='clip-path:${cp};background:${bg}'>${o.i||''}</div></div>`}
const FH=['Anton',"'Playfair Display'",'Poppins',"'Special Elite'","'Space Grotesk'"];
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;'),uk=document.createElement('canvas').getContext('2d');
let LTR='';const jauh=(a,b)=>{a=_hx(a);b=_hx(b);return Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])};
function huruf(s,y,z,bs){const HW=WR.huruf.filter(h=>!LTR||jauh(h[0],LTR)>60);if(!HW.length)HW.push(...WR.huruf);s=String(s||'');const n=s.length;if(!n)return'';const z0=z;z=Math.min(z,500/(n*.8)-5);const w=z*.8,x0=(540-n*(w+4))/2;y+=(z0-z)/2;return[...s].map((ch,i)=>{if(ch==' ')return'';const[b,f]=HW[(i+bs)%HW.length];return kertas(x0+i*(w+4),y+rb(-7,7)*z/104,w,z*1.08,b,{i:`<div style="font:800 ${z*.8}px/${z*1.1}px ${FH[(i*3+bs)%5]};color:${kon(f,b,3)};text-align:center">${esc(ch)}</div>`,cp:koyak(9,7),k:'hf',z:30,r:rb(-9,9),t:false})}).join('')}
function nota(s,y,z,o={}){if(!s)return'';s=esc(s);let f=o.f||44,ft=o.ft||NT;do{uk.font=`700 ${f}px "${ft}"`;if(uk.measureText(s).width<440)break;f-=1}while(f>20);const w=Math.max(o.mk||290,uk.measureText(s).width+64),h=o.h||86,c=o.c||WR.nota;return kertas(270-w/2,y,w,h,c,{i:`<div class="tt" style="font:700 ${f}px/${h-2}px '${ft}';color:${kon(o.w||WR.nota_tulis,c,4.5)}">${s}</div>`,k:o.k||'nt',z,r:o.r,t:o.t})}
const stk=(f,x,y,w,k,z=12,r=0)=>`<img class="stk ${k}" src="${IMGS[f]}" style="left:${x}px;top:${y}px;width:${w}px;z-index:${z};--r:${r}deg">`;
// gambar di tengah kawasan, lebar ikut tetapan dan tak lebih tinggi dari mh
function tengah(b,cy,w0,mh,r){const im=IM(b.gambar),w=Math.min(b.lebar||w0,mh*im.naturalWidth/im.naturalHeight),h=w*im.naturalHeight/im.naturalWidth;return stk(b.gambar,270-w/2,cy-h/2+(b.naik||0),w,'bj',10,r)}
// benda bebas: gambar, nota atau huruf di mana-mana, masuk dan keluar ikut saat dalam video
const sinar=(c,y)=>{let sr='';for(let a=0;a<18;a++){const p=q=>`${(1100*Math.cos(q/9*Math.PI)).toFixed(0)} ${(1100*Math.sin(q/9*Math.PI)).toFixed(0)}`;sr+=`<path d="M0 0L${p(a)}L${p(a+.55)}Z" fill="${c}"/>`}return`<svg class="sr2" style="position:absolute;left:0;top:0;overflow:visible;transform-origin:290px ${y+20}px" width="580" height="1000" viewBox="-290 ${-y-20} 580 1000">${sr}</svg>`};
function benda(b,i){return(b.benda||[]).map((k,j)=>{const x=k.x==null?270:k.x,y=k.y||480;let h='';
 if(k.gambar){const im=IM(k.gambar),w=k.lebar||260,hh=w*im.naturalHeight/im.naturalWidth;h=`<img class="stk" src="${IMGS[k.gambar]}" style="left:${270-w/2}px;top:${y-hh/2}px;width:${w}px">`;if(k.tangan){const kn=k.tangan=='kanan',ty=y+hh*.3,c1=WR.lengan||'#e2542a',c2=WR.kulit||'#c98a5b',G=(a,b)=>`<svg class="gr" width="540" height="960" style="left:0;top:0;overflow:visible;filter:drop-shadow(0 6px 6px #0006)"><g transform="translate(${270+(kn?1:-1)*(w/2-26)} ${ty}) scale(${kn?-1:1} 1)" stroke="#fffaf0" stroke-width="6" stroke-linejoin="round">${a}</g></svg>`;h=G(`<path d="M-150 -30L-62 -36L30 -14Q52 -6 46 12Q40 24 20 24L-62 40L-150 34Z" fill="${c2}"/><path d="M-700 -62L-112 -56L-106 -30L-112 -8L-105 18L-110 58L-700 66Z" fill="${c1}"/>`)+h+G(`<path d="M-58 -34Q-30 -58 2 -44Q26 -36 20 -22Q12 -12 -10 -18L-44 -8Z" fill="${c2}"/>`)}if(k.wap)h+=`<svg class="gr" width="540" height="960"><g transform="translate(0 ${y-hh/2-292})" fill="none" stroke="${WR.garis||'#fffaf0'}" stroke-width="8" stroke-linecap="round"><path pathLength="1" class="wp" d="M215 285c-22-24 20-40 0-66"/><path pathLength="1" class="wp" d="M262 278c-22-28 20-46 0-76"/><path pathLength="1" class="wp" d="M309 285c-22-24 20-40 0-66"/></g></svg>`}
 else if(k.huruf)h=huruf(k.huruf,y-(k.saiz||104)/2,k.saiz||104,i+j);
 else{const bt=k.butang;h=nota(k.nota,y-(k.tinggi||(bt?74:86))/2,14,{h:k.tinggi||(bt?74:86),mk:k.lebar||(bt?300:200),f:k.saiz||(bt?28:44),ft:bt?'Poppins':NT,c:bt?WR.butang:k.warna,w:bt?WR.butang_tulis:k.tulis,t:bt?false:undefined})}
 return`<div class="bd" data-j="${j}" style="position:absolute;left:${x-270}px;top:0;width:540px;height:960px;transform-origin:270px ${y}px;z-index:${45+j};visibility:hidden">${h}</div>`}).join('')}
function bina(b,i){const ls=b.latar||'#f4d9a0';LTR=ls;let h='';
 if(b.jenis=='bebas'){const y=b.bulatan_y||470,z=b.bulatan_saiz||420;h=kertas(-20,-20,580,1000,ls,{i:b.sinar?sinar(b.sinar,y):'',k:'lt'})+(b.bulatan?kertas(270-z/2,y-z/2,z,z,b.bulatan,{cp:'circle(49%)',k:'mt',z:3}):'')}
 if(b.jenis=='bukit'){const L=b.lapisan||['#8fae5a','#5f8a45','#35633c'];let sr='';for(let a=0;a<18;a++){const p=q=>`${(900*Math.cos(q/9*Math.PI)).toFixed(0)} ${(900*Math.sin(q/9*Math.PI)).toFixed(0)}`;sr+=`<path d="M0 0L${p(a)}L${p(a+.55)}Z" fill="${b.sinar||'#f2b632'}"/>`}
  const im=IM(b.gambar),w=Math.min(b.lebar||270,330*im.naturalWidth/im.naturalHeight),hh=w*im.naturalHeight/im.naturalWidth;
  h=kertas(-20,-20,580,640,ls,{i:`<svg class="sr" style="position:absolute;overflow:visible;left:0;top:0" width="580" height="640" viewBox="-290 -390 580 640">${sr}</svg>`,k:'lt'})+kertas(170,210,200,200,b.matahari||'#e2542a',{cp:'circle(49%)',k:'mt',z:3})+kertas(-30,430,600,560,L[0],{cp:bukit(9,1.6),k:'b1',z:4})+kertas(-30,520,600,480,L[1],{cp:bukit(7,2.3),k:'b2',z:6})+kertas(-30,630,600,380,L[2],{cp:bukit(6,1.3),k:'b3',z:9})+stk(b.gambar,270-w/2,728-hh+(b.naik||0),w,'bj',10,-3)+huruf(b.huruf,96,104,i)+nota(b.nota,800,14,{r:-3})}
 if(b.jenis=='bingkai')h=kertas(-20,-20,580,1000,ls,{k:'lt'})+kertas(60,250,420,440,b.bingkai||'#f2b632',{cp:koyak(18,5),k:'mt',z:3,r:5})+tengah(b,465,270,430,4)+huruf(b.huruf,96,104,i)+nota(b.nota,770,14,{r:3})+(b.panah===false?'':`<svg class="gr" width="540" height="960"><g fill="none" stroke="${WR.garis||'#fffaf0'}" stroke-width="7" stroke-linecap="round"><path class="gs" pathLength="1" d="M70 330C30 420 40 560 92 640M92 640L60 618M92 640L98 600"/><path class="gs" pathLength="1" d="M470 300C515 400 512 520 462 610M462 610L496 592M462 610L458 572"/></g></svg>`);
 if(b.jenis=='jalur'){h=kertas(-20,-20,580,1000,ls,{k:'lt'});for(let j=0;j<6;j++)h+=kertas(-40+j*4,300+j*118,620,70,b.jalur||'#f6ead6',{cp:koyak(30,6),k:'jl',z:2,r:j%2?-2:2});const im=IM(b.gambar),w=Math.min(b.lebar||240,430*im.naturalWidth/im.naturalHeight),hh=w*im.naturalHeight/im.naturalWidth,ty=525+(b.naik||0)-hh/2;h+=kertas(75,330,390,390,b.bulatan||'#f2b632',{cp:'circle(49%)',k:'mt',z:3})+tengah(b,525,240,430,-3)+huruf(b.huruf,60,118,i)+(b.huruf2?huruf(b.huruf2,800,118,i+2):nota(b.nota,790,14,{r:-2}))+(b.huruf2&&b.nota?nota(b.nota,722,15,{r:-2,h:70,f:36}):'')+(b.wap?`<svg class="gr" width="540" height="960"><g transform="translate(0 ${ty-290})" fill="none" stroke="${WR.garis||'#fffaf0'}" stroke-width="8" stroke-linecap="round"><path pathLength="1" class="gs" d="M205 285c-22-24 20-40 0-66"/><path pathLength="1" class="gs" d="M270 278c-22-28 20-46 0-76"/><path pathLength="1" class="gs" d="M335 285c-22-24 20-40 0-66"/></g></svg>`:'')}
 if(b.jenis=='susun'){const n=b.bilangan||6,br=[];let s=n,k=Math.ceil((Math.sqrt(8*n+1)-1)/2);while(s>0){const q=Math.min(k,s);br.push(q);s-=q;k=Math.max(1,k-1)}const im=IM(b.gambar),ar=im.naturalHeight/im.naturalWidth,bl=br.length,ruang=565,w=Math.min(bl>3||br[0]>3?500/br[0]/.92:170,(ruang/((bl-1)*.82+1))/ar),hh=w*ar;let z=0;
  h=`<div class="in" style='position:absolute;inset:0;background:url("${KT}") 0 0/540px 960px,${ls};background-blend-mode:multiply'></div>`;br.forEach((q,r)=>{for(let j=0;j<q;j++)h+=stk(b.gambar,270-w/2+(j-(q-1)/2)*w*.918,764-hh-r*hh*.82,w,'zk',5+z++)});h+=huruf(b.huruf,70,104,i+1)+nota(b.nota,770,40,{r:-2,k:'zn',h:84,mk:330})+(b.butang?nota(b.butang,872,41,{k:'zq',h:66,f:25,ft:'Poppins',c:WR.butang,w:WR.butang_tulis,r:1,t:false}):'')}
 return`<div class="bb" id="b${i}">${h}${benda(b,i)}</div>`}
window.sedia=async()=>{$('#pt').innerHTML=B.map(bina).join('');await Promise.all([...document.images].map(i=>i.decode()));
 // babak yang dikoyak: salin rupa akhir babak sebelum, jadi dua helai
 B.forEach((b,i)=>{if(!b.koyak||!i)return;const Tm=Math.floor(b.mula*FP-.5)/FP;satu(i-1,Tm,Math.round(Tm*FP));const P=[];for(let k=0;k<=24;k++)P.push([46+R()*9+(k%2)*1.5-k*.12,k*100/24]);const s=q=>q.map(p=>p[0].toFixed(1)+'% '+p[1].toFixed(1)+'%').join(),cp=[`polygon(0% 0%,${s(P)},0% 100%)`,`polygon(${s(P)},100% 100%,100% 0%)`];
  cp.forEach((c,q)=>{const d=document.createElement('div');d.className='hl';d.style.cssText=`position:absolute;inset:0;z-index:200;filter:drop-shadow(${q?-4:4}px 0 0 #fffaf0) drop-shadow(0 8px 10px #0008)`;const e=$('#b'+(i-1)),n=e.cloneNode(true);n.removeAttribute('id');n.style.cssText=`${e.style.cssText};display:block;clip-path:${c};transform:none`;d.append(n);$('#b'+i).append(d)});$('#b'+(i-1)).style.display='none'});
 await Promise.all([...document.images].map(i=>i.decode()))};
const RG={lt:['y',0,0],mt:['s',.12,0],b1:['up',.2,0],b2:['up',.32,0],b3:['up',.45,0],jl:['x',.15,.07],bj:['s',.7,0],hf:['d',.85,.12],nt:['x',1.25,0]};
function satu(i,Tm,n){const b=B[i],e=$('#b'+i),u=Tm-Math.floor(b.mula*FP+.001)/FP;e.style.display=u>=0?'block':'none';if(u<0)return;e.style.zIndex=i;
 if(b.pudar){const k=Math.round(cl((Tm-b.pudar)/.6)*4)/4;e.style.filter=k?`grayscale(${k*.95}) brightness(${1-k*.12})`:''}
 if(b.koyak)[...e.children].filter(x=>x.className=='hl').forEach((q,j)=>{const v=cl((u-.12)/.7),z=v*v*(3-2*v),d=j?1:-1;q.style.display=v<1?'block':'none';q.style.transform=`translate(${d*z*420}px,${z*z*260}px) rotate(${d*z*26}deg)`});
 [...e.children].filter(x=>x.className=='bd').forEach(q=>{const k=b.benda[+q.dataset.j],a=Tm-(k.masuk==null?b.mula:k.masuk),z=+q.dataset.j*17+i*91+n*7,v=OB((a+1/FP)/.375),o=k.keluar!=null?cl((Tm-k.keluar)/.375):0,D={kiri:[-560,0],kanan:[560,0],atas:[0,-900],bawah:[0,900]}[k.dari]||[0,0];let s=k.dari&&k.dari!='besar'?1:v,x=D[0]*(1-v),y=D[1]*(1-v);if(o){const E={kiri:[-600,0],kanan:[600,0],atas:[0,-950],bawah:[0,950]}[k.ke||k.dari]||[0,950];x+=E[0]*o*o;y+=E[1]*o*o}
  q.style.visibility=a>=-1e-6&&o<1?'visible':'hidden';let r=(k.sudut||0)+(rnd(z+2)-.5)*1.4+(1-v)*16;if(k.lambung&&a>.6){const g=n%4;y+=[0,-10,-5,2][g];r+=[0,2.4,-1,-2][g]}q.style.transform=`translate(${x+(rnd(z)-.5)*2.6}px,${y+(rnd(z+1)-.5)*2.6}px) rotate(${r}deg) scale(${s})`;
  q.querySelectorAll('.wp').forEach((p,w)=>{const c=cl((a-.4-w*.12)/.5);p.setAttribute('stroke-dasharray',`${c} 2`);p.style.opacity=c?1:0})});
 const jt=q=>`translate(${(rnd(q*7+n)-.5)*3}px,${(rnd(q*3+n*5)-.5)*3}px)`;
 if(b.jenis=='susun'){if(!b.koyak)e.style.transform=`translateY(${i?(1-cl(u/.375))*960:0}px)`;const Z=[...e.querySelectorAll('.zk')];Z.forEach((q,j)=>{const v=u-.5-j*.25;q.style.visibility=v>=0?'visible':'hidden';q.style.transform=jt(j)+` translateY(${v<=0?-190:v<=.13?-70:0}px) rotate(${(rnd(j+n)-.5)*3+(v<=.13?9:0)}deg)`});[...e.querySelectorAll('.hf')].filter(q=>!q.closest('.bd')).forEach((q,j)=>{const v=u-.375-j*.125;q.style.visibility=v>=0?'visible':'hidden';q.style.transform=jt(j+20)+` rotate(calc(var(--r) + ${v<=0?30:0}deg))`});const a=.6+Z.length*.25;[['.zn',a],['.zq',a+.65]].forEach(([s,a],j)=>{const q=e.querySelector(s);if(!q)return;const v=cl((u-a)/.375);q.style.visibility=v>0?'visible':'hidden';q.style.transform=jt(j+40)+` translateX(${(1-v)*(j?560:-560)}px) rotate(var(--r))`});return}
 const c={};[...e.querySelectorAll('.kp,.stk')].filter(q=>!q.closest('.bd')&&!q.closest('.hl')).forEach((q,x0)=>{const k=[...q.classList].find(x=>RG[x]),[m,st,sg]=RG[k],j=(c[k]=(c[k]||0)+1)-1,v=b.koyak&&k!='hf'?1:OB((u-st-j*sg)/(k=='lt'?.38:.36)),z=x0*13+n*7+i*91;let x=(rnd(z)-.5)*2.6,y=(rnd(z+1)-.5)*2.6,s=1,r=(rnd(z+2)-.5)*1.3;q.style.visibility=u-st-j*sg>0||(k=='lt'&&!i)||(b.koyak&&k!='hf')?'visible':'hidden';
  if(m=='y')y+=i?(1-v)*980:0;if(m=='s'){s=v;r+=(1-v)*50}if(m=='up')y+=(1-v)*520;if(m=='x')x+=(1-v)*(j%2?620:-620);if(m=='d'){y-=(1-v)*260;r+=(1-v)*70}
  if(k=='bj'&&u>1.1){const g=n%4;y+=[0,-9,-4,2][g];r+=[0,3.2,-1,-3][g]}q.style.transform=`translate(${x}px,${y}px) rotate(calc(var(--r) + ${r}deg)) scale(${s})`});
 const s2=[...e.querySelectorAll('.sr2')].find(x=>!x.closest('.hl'));if(s2)s2.style.transform=`rotate(${n*1.4}deg)`;const sr=e.querySelector('.sr');if(sr){sr.style.transform=`rotate(${n*2.5}deg)`;sr.style.transformOrigin='290px 390px'}
 e.querySelectorAll('.gs').forEach((p,j)=>{const k=cl((u-1.2-j*.12)/.5);p.setAttribute('stroke-dasharray',`${k} 2`);p.style.opacity=k?1:0})}
const FP=T.RENTAK||8;
async function lukis(t,i){const n=Math.floor(t*FP+.001),Tm=n/FP;$('#tb').setAttribute('seed',n%4);B.forEach((b,k)=>{if(k==i||(k==i-1&&t-B[i].mula<.5))satu(k,Tm,n);else $('#b'+k).style.display='none'})}
"""
