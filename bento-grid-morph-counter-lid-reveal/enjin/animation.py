# BENTO GRID MORPH + COUNTER + LID REVEAL. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
FAMILI = ["Anton", "Poppins:wght@500;700;800;900", "Playfair+Display:ital,wght@0,700;1,800"]; FON = ["400 90px Anton", "800 60px Poppins", "italic 800 70px 'Playfair Display'"]
JENIS = ["grid"]
CSS = """body{background:var(--latar)}#pt{position:absolute;inset:0;background:var(--latar)}.t{position:absolute;overflow:hidden;border-radius:38px;opacity:0}.k{position:absolute;left:50%;top:50%;width:400px;height:400px;margin:-200px}.t>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.n{font-family:Anton;text-transform:uppercase}.tul{display:flex;align-items:center;justify-content:center;text-align:center}.w{display:inline-block;margin:0 .13em}.stk{position:absolute;left:0;right:0;bottom:6px;text-align:center;font:800 40px/48px Poppins;white-space:nowrap}.stk b{font:400 62px/62px Anton}
.hb{position:absolute;left:20px;right:20px;top:150px;text-align:center;font:400 118px/132px Anton;border-radius:22px;letter-spacing:.02em;white-space:nowrap;opacity:0}.lg{position:absolute;left:0;right:0;top:2px;text-align:center;opacity:0}.lg img{height:92px;max-width:360px;object-fit:contain}.btn{font:800 27px/140px Poppins;text-align:center;white-space:nowrap}
.bg{position:absolute;left:50%;top:0;transform-origin:50% 50%;object-fit:contain}"""
HTML = '<div id="pt"></div>'
KOTAK = ["kira", "stok", "foto", "buka", "lari", "anyam", "bunga", "tulisan", "butang"]
def periksa(t):
    k = []
    for n, q in t.KOTAK.items():
        if q.get("jenis") not in KOTAK: k.append(f"KOTAK {n}: jenis mesti salah satu {', '.join(KOTAK)}")
    for i, b in enumerate(t.BABAK, 1):
        for n, q in b["grid"].items():
            if n not in t.KOTAK: k.append(f"Babak {i}: kotak '{n}' tiada dalam KOTAK")
            elif len(q) != 4 or q[0] < 0 or q[1] < 0 or q[0]+q[2] > 6 or q[1]+q[3] > 11: k.append(f"Babak {i}: kotak '{n}' {q} terkeluar dari petak 6 x 11")
        P = [(n, *q) for n, q in b["grid"].items() if len(q) == 4]
        for x in range(len(P)):
            for y in range(x):
                a, c = P[x], P[y]
                if a[1] < c[1]+c[3] and c[1] < a[1]+a[3] and a[2] < c[2]+c[4] and c[2] < a[2]+a[4]: k.append(f"Babak {i}: kotak '{a[0]}' tertindih '{c[0]}'")
    return k
def bunyi(t):
    o = [(b["mula"], "pop", .7) for b in t.BABAK]
    for q in t.KOTAK.values():
        P = q.get("titik") or []
        for (a, x), (b, y) in zip(P, P[1:]):
            n = min(14, int(abs(y-x))); d = min(b-a, 1.7) if q["jenis"] == "stok" else .7; s = a if q["jenis"] == "stok" else b
            if s < t.PANJANG: o += [(s+d*i/max(1, n), "tick", .45) for i in range(n)]
        if q.get("habis"): o.append((q["habis"][0]+.12, "cop", 1))
    for i, b in enumerate(t.BABAK):
        if any(t.KOTAK[n]["jenis"] == "buka" for n in b["grid"]) and b.get("tumpu"): o += [(b["tumpu"], "kertas", 1), (b["tumpu"]+.05, "pop", .8)]
        if b.get("tukar"): o.append((b["tukar"], "bilas", .3))
        if "jenama" in b.get("papar", ""): o.append((b["mula"]+.4, "bilas", .5))
    return o
JS = r"""
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),SP=(a,t,f=9,d=8)=>t<a?0:1-Math.exp(-d*(t-a))*Math.cos(f*(t-a)),SM=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},L=(a,b,k)=>a+(b-a)*k,BT=60/112;
const W=T.WARNA,wr=x=>W[x]||x,IDS=Object.keys(T.KOTAK),EL={};document.documentElement.style.setProperty('--latar',W.latar);
const U=81.6,OX=28,OY=30,box=q=>q&&[OX+q[0]*U+5,OY+q[1]*U+5,q[2]*U-10,q[3]*U-10];
const TT0=q=>{const T=q.titik;return T.map(x=>x[1])};
IDS.forEach(id=>{const q=T.KOTAK[id],e=document.createElement('div'),bg=wr(q.warna||'gelap');e.className='t';e.id='t-'+id;e.style.background=bg;const j=q.jenis,tx=atas(bg);let h='';
 if(j=='kira'){const v=TT0(q),a=Math.min(...v),z=Math.max(...v);q.a=a;let d='';for(let i=a;i<=z;i++)d+=`<div style="font-size:${z>99?190:262}px;line-height:286px">${i}</div>`;h=`<div class="k n" style="color:${kon(W.latar,bg,3)};text-align:center"><div style="height:286px;overflow:hidden;margin-top:6px"><div class="gl">${d}</div></div><div style="font:800 54px/64px Poppins;text-transform:none;white-space:nowrap">${q.ayat}</div></div>`}
 if(j=='stok'){const[x,y]=q.ayat.split('{n}');h=`<div class="k"><img class="bg" src="${IMG_(q.gambar)}"><div class="stk" style="color:${kon(W.latar,bg,4)}">${x}<b class="sn">0</b>${y||''}</div><div class="hb" style="color:${kon(W.latar,W.utama,3)};background:${W.utama}">${q.cop||'HABIS'}</div><div class="lg">${T.LOGO?`<img src="${IMG_(T.LOGO)}">`:`<div style="font:italic 800 66px/80px 'Playfair Display';color:${kon(W.latar,bg,4)};white-space:nowrap"><span class="nj">${T.JENAMA}</span></div>`}</div></div>`}
 if(j=='foto')h=[].concat(q.gambar).map((g,i)=>`<img class="g${i}" src="${IMG_(g)}">`).join('');
 if(j=='buka')h=`<img class="dl" src="${IMG_(q.dalam)}"><img class="lr" src="${IMG_(q.luar)}"><img class="td" src="${IMG_(q.luar)}" style="clip-path:${q.bentuk=='kotak'?'inset('+(q.saiz||'12% 10%')+' round 24px)':'circle('+(q.saiz||'38.9%')+' at 50% 50%)'}">`;
 if(j=='lari')h='<div class="k">'+[...Array(9)].map(()=>`<div class="tt" style="position:absolute;width:150px;height:118px;background:url('${IMG_(q.gambar)}') center/contain no-repeat"></div>`).join('')+'</div>';
 if(j=='anyam'){const a=wr(q.warna2||'hijau'),A=[campur(a,'#000000',.12),campur(a,'#ffffff',.12)],D=[campur(a,'#ffffff',.42),campur(a,'#ffffff',.26)];let s='';for(let i=0;i<6;i++)s+=`<rect x="${50+i*50}" y="50" width="46" height="300" rx="6" fill="${A[i%2]}"/>`;for(let j=0;j<6;j++)for(let i=0;i<6;i++)if((i+j)%2)s+=`<rect class="jm" data-i="${i}" data-j="${j}" x="${50+i*50}" y="${50+j*50}" width="50" height="46" fill="${D[j%2]}"/>`;h=`<div class="k"><svg width="400" height="400"><g transform="rotate(45 200 200) translate(200 200) scale(.86) translate(-200 -200)">${s}</g></svg></div>`}
 if(j=='bunga')h='<div class="k">'+[...Array(9)].map((_,i)=>`<svg class="bq" style="position:absolute;left:${(i%3)*134}px;top:${(i/3|0)*134}px" width="134" height="134" viewBox="-67 -67 134 134"><g>${[0,45,90,135].map(a=>`<path d="M0-58C20-30 20-14 0 0C-20-14-20-30 0-58M0 58C20 30 20 14 0 0C-20 14-20 30 0 58" transform="rotate(${a})" fill="${i%2?W.kuat:campur(bg,'#ffffff',.72)}"/>`).join('')}<circle r="13" fill="${bg}"/></g></svg>`).join('')+'</div>';
 if(j=='tulisan')e.classList.add('tul');if(j=='butang'){e.classList.add('btn');e.style.color=tx;h=q.ayat}
 e.innerHTML=h;document.body.append(e);EL[id]=e});
function IMG_(p){return IMGS[p]}
const TP={};window.sedia=()=>{Q('.nj').forEach(e=>{let f=66;const p=document.createElement('span');p.textContent=T.JENAMA;document.body.append(p);do{p.style.cssText=`position:absolute;visibility:hidden;white-space:nowrap;font:italic 800 ${f}px/80px 'Playfair Display'`;f-=2}while(p.offsetWidth>410&&f>20);e.parentNode.style.fontSize=(f+2)+'px';p.remove()});        // setiap tulisan dikecilkan sampai muat dalam kotak dia
 const m=IDS.find(k=>T.KOTAK[k].jenis=='tulisan');B.forEach((b,n)=>{if(!b.tulisan)return;const id=IDS.find(k=>T.KOTAK[k].jenis=='tulisan'&&b.grid[k]);if(!id)return;const q=box(b.grid[id]),p=document.createElement('div');document.body.append(p);let f=b.saiz||98;for(;f>16;f-=1){p.style.cssText=`position:absolute;visibility:hidden;width:${q[2]}px;font:800 ${f}px/${Math.round(f*1.16)}px Poppins;letter-spacing:-.03em;padding:0 14px;text-align:center;text-wrap:balance`;p.innerHTML=b.tulisan.split(' ').map(x=>`<span class="w">${x}</span>`).join('');if(p.scrollHeight<=q[3]-22&&p.scrollWidth<=q[2]+1)break}TP[n]=f;p.remove()});
 IDS.forEach(id=>{const q=T.KOTAK[id],e=EL[id];if(q.jenis=='stok'){const im=IM(q.gambar),i=e.querySelector('.bg'),r=im.naturalWidth/im.naturalHeight,h=Math.min(300,340/r);i.style.height=h+'px';i.style.width=h*r+'px';i.style.marginLeft=-h*r/2+'px';i.style.top=(302-h)/2+'px'}if(q.jenis=='butang'){let f=30;do{e.style.font=`800 ${f}px/${2*U-10}px Poppins`;e.innerHTML=`<span>${q.ayat}</span>`;f--}while(e.firstElementChild.getBoundingClientRect().width>440&&f>14)}})};
const tin=(T,v)=>{if(T.length<2)return T[0][1];let i=0;while(i<T.length-2&&v>=T[i+1][0])i++;const a=T[i],b=T[i+1];return L(a[1],b[1],cl((v-a[0])/(b[0]-a[0])))};
async function lukis(t,n,b){const q0=b.mula-.06,P=n?B[n-1].grid:{},Q0=b.grid,pp=b.papar||'stok',pl=n?(B[n-1].papar||'stok'):pp;
 IDS.forEach((k,j)=>{const e=EL[k],A=box(P[k]),C1=box(Q0[k]);
  if(!C1){if(A&&t<q0+.22){const o=cl((t-q0)/.2);e.style.opacity=1;e.style.zIndex=0;const cx=A[0]+A[2]/2,cy=A[1]+A[3]/2,z=1-o*o;e.style.left=cx-A[2]/2*z+'px';e.style.top=cy-A[3]/2*z+'px';e.style.width=A[2]*z+'px';e.style.height=A[3]*z+'px'}else e.style.opacity=0;return}
  const w=n?SP(q0+(j%4)*.03,t):SP(.02+j*.05,t,9,8),F=A||[C1[0]+C1[2]/2,C1[1]+C1[3]/2,0,0],r=F.map((q,i)=>q+(C1[i]-q)*w),jn=T.KOTAK[k].jenis;
  e.style.opacity=w>.01||A?1:0;e.style.zIndex=jn=='tulisan'?4:2;e.style.left=r[0]+'px';e.style.top=r[1]+'px';e.style.width=Math.max(0,r[2])+'px';e.style.height=Math.max(0,r[3])+'px';
  const c=e.querySelector('.k');if(c){const m=(jn=='lari'||jn=='bunga')?Math.max(r[2],r[3])/400:Math.min(r[2],r[3])/400*(jn=='anyam'?1:.95);c.style.transform=`scale(${Math.max(.01,m)})`}});
 for(const k of IDS){const e=EL[k],q=T.KOTAK[k],on=Q0[k];if(!on&&!P[k])continue;const j=q.jenis;
  if(j=='tulisan'&&on&&b.tulisan){const bg=wr(b.warna||'gelap'),fg=b.huruf?kon(wr(b.huruf),bg,4):kontra(W.latar,bg)>=4?W.latar:atas(bg),at=b.keluar||b.mula+.1,fs=TP[n];e.style.background=bg;e.style.color=fg;e.innerHTML=`<div style="font:800 ${fs}px/${Math.round(fs*1.16)}px Poppins;letter-spacing:-.03em;padding:0 14px;text-wrap:balance">`+b.tulisan.split(' ').map((x,i)=>{const k=SP(at+i*.13,t,9,9);return`<span class="w" style="opacity:${t>at+i*.13?1:0};transform:translateY(${(1-k)*46}px) rotate(${(1-k)*6}deg)">${x}</span>`}).join('')+'</div>'}
  if(j=='kira'){let v=q.titik[0][1];q.titik.forEach(([a,x],i)=>{if(i)v=L(v,x,SM(a,a+.85,t))});e.querySelector('.gl').style.transform=`translateY(${-286*(v-q.a)}px)`;const[g0,g1]=q.amaran||[1e9,1e9],g=SM(g0,g0+.5,t)*(1-SM(g1,g1+.1,t));e.style.background=g?campur(wr(q.warna),'#7a0000',.55*g):wr(q.warna);e.firstElementChild.style.translate=`${g*Math.sin(t*60)*4*Math.exp(-Math.max(0,t-g0-.4)*3)}px 0`}
  if(j=='stok'){const[h0,h1]=q.habis||[1e9,1e9],v=Math.round(tin(q.titik,t)),h=t>h0&&t<h1,bg=wr(q.warna),B0=e.querySelector('.bg'),sn=e.querySelector('.sn'),hb=e.querySelector('.hb'),lg=e.querySelector('.lg');sn.textContent=v;e.querySelector('.stk').style.opacity=h||pp!='stok'?0:1;B0.style.filter=h?'grayscale(1) brightness(.55)':'none';const z=SP(h0+.12,t,12,10);hb.style.opacity=h&&t>h0+.12?1:0;hb.style.transform=`rotate(-8deg) scale(${L(2.4,1,z)})`;sn.style.color=kon(v<10?W.utama:W.kuat,bg,3.2);e.style.background=h?campur(W.gelap,'#ffffff',.06):bg;
   const ts=SP(b.mula-.05,t,7,7),big=(pl=='produk'?1:0)+((pp=='produk'?1:0)-(pl=='produk'?1:0))*cl(ts),l=(pl=='jenama'?1:0)+((pp=='jenama'?1:0)-(pl=='jenama'?1:0))*ts;B0.style.transform=`translateY(${big*46+l*98}px) rotate(${5*Math.sin(t*5.9)*Math.exp(-((t%(3*BT))*1.7))*(h?0:1)}deg) scale(${1+big*.18-l*.10})`;const g=SP(b.mula+.4,t,8,8);lg.style.opacity=pp=='jenama'&&t>b.mula+.4?1:0;lg.style.transform=`scale(${.6+.4*g})`}
  if(j=='buka'){const o0=on&&b.tumpu?b.tumpu:(B.slice(n+1).find(x=>x.grid[k]&&x.tumpu)||{tumpu:n&&P[k]&&B[n-1].tumpu||1e9}).tumpu,o=cl((t-o0)/.62),z=1.04,a=t<o0?1.6*Math.sin((t-o0+.75)*46)*SM(o0-.75,o0-.45,t):0,dl=e.querySelector('.dl'),lr=e.querySelector('.lr'),td=e.querySelector('.td'),kk=o*o*(3-2*o);dl.style.transform=lr.style.transform=`scale(${z})`;lr.style.opacity=t<o0+.03?1:0;td.style.opacity=t>o0-.85&&o<1?1:0;td.style.transform=`translate(${a+kk*330}px,${-170*Math.sin(kk*2.2)-kk*330}px) rotate(${a*.8+kk*75}deg) scale(${z*(1+.35*Math.sin(kk*1.57))})`;td.style.filter=`drop-shadow(0 ${10+40*kk}px ${8+20*kk}px #0008)`}
  if(j=='foto'){const d=t-b.mula,z=`scale(${on?1.05+.14*SM(0,3.8,d):1.12})`;e.querySelectorAll('img').forEach((x,i)=>{x.style.transform=z;if(i)x.style.opacity=b.tukar?SM(b.tukar,b.tukar+.2,t):0})}
  if(j=='lari')e.querySelectorAll('.tt').forEach((x,i)=>{const r=i/3|0,X=((i%3)*190+(r%2?-1:1)*t*120+57000)%570-150;x.style.left=X+'px';x.style.top=(-2+r*138)+'px';x.style.transform=`rotate(${(r%2?-1:1)*t*95+i*40}deg)`});
  if(j=='anyam'){let m=n;while(m&&B[m-1].grid[k])m--;const g0=B[m].mula+.3;e.querySelectorAll('.jm').forEach(x=>{const i=+x.dataset.i,j=+x.dataset.j,kk=cl((t-g0-j*.11-(j%2?5-i:i)*.028)/.12);x.setAttribute('width',50*kk);if(j%2)x.setAttribute('x',50+i*50+50*(1-kk))})}
  if(j=='bunga')e.querySelectorAll('g').forEach((x,i)=>x.setAttribute('transform',`rotate(${45*Math.floor(t/BT+i*.33)+45*(1-Math.pow(1-cl(((t/BT+i*.33)%1)*2.2),4))}) scale(${1+.08*Math.sin(t*5+i)})`))}}
"""
