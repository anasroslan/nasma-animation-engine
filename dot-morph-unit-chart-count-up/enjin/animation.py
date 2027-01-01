# DOT MORPH + UNIT CHART + COUNT UP. Animation penuh. Jangan ubah: tukar data dalam tetapan sahaja.
JENIS = ["bentuk", "susun", "carta", "fokus", "ganda", "penutup", "jual", "susut", "bahagi", "habis", "balang"]
FAMILI = ["Poppins:wght@700"]; FON = ["700 20px Poppins"]
CSS = ".kap{bottom:44px;left:36px;right:36px;font:700 31px/40px Poppins;color:#fff;background:#111c;border-radius:16px;padding:8px 14px}"
HTML = '<canvas id="cv" width="1080" height="1920"></canvas>'
SKRIP = ""
def tambah(t):      # font pengguna dalam pautan sendiri, supaya font yang tiada tebal tak rosakkan font lain
    global SKRIP
    n = t.FONT; f = n.replace(" ", "+")
    if not SKRIP: SKRIP = "".join(f'<link href="https://fonts.googleapis.com/css2?family={f}{w}&display=block" rel="stylesheet">' for w in ("", ":wght@500;700")); FON.extend([f'700 20px "{n}"', f'500 20px "{n}"'])
    return ""
def _n(t): return [round(k[0]/t.SATU_TITIK) for k in t.KATEGORI]
def periksa(t):
    tambah(t); o = []; n = _n(t); s = sum(n)
    if not 2 <= len(n) <= 6: o.append("KATEGORI mesti 2 hingga 6")
    if not 20 <= s <= 300: o.append(f"Jumlah titik {s}. Tukar SATU_TITIK supaya jadi 40 hingga 200")
    if min(n) < 1: o.append("Ada kategori yang terlalu kecil untuk satu titik. Cantumkan dengan kategori lain")
    for i, (k, q) in enumerate(zip(t.KATEGORI, n)):
        if abs(q*t.SATU_TITIK-k[0]) > t.SATU_TITIK*.51: o.append(f"Kategori {k[1]}: bilangan titik tak sama dengan nilai")
    for i, b in enumerate(t.BABAK, 1):
        if b["jenis"] == "fokus" and not -len(n) <= b.get("kategori", -1) < len(n): o.append(f"Babak {i}: kategori tiada")
        if b["jenis"] == "ganda" and b["bilangan"] < 2: o.append(f"Babak {i}: bilangan mesti 2 ke atas")
        z = t.BABAK[i]["mula"] if i < len(t.BABAK) else t.PANJANG
        if b["jenis"] in ("bahagi", "habis", "balang") and len(b.get("bahagian", [])) != 2: o.append(f"Babak {i}: bahagian mesti dua, contoh modal dan untung")
        if b["jenis"] == "bahagi" and sum(k[0] for k in b["bahagian"]) != b["jumlah"]: o.append(f"Babak {i}: dua bahagian mesti cukup {b['jumlah']}")
        for k in ("pecah", "ambil", "balik", "tamat"):
            if b.get(k) is not None and not b["mula"] < b[k] < z: o.append(f"Babak {i}: {k} mesti antara {b['mula']} dan {z}")
        if b.get("skrin") and len(b.get("saat", [])) != len(b["skrin"])-1: o.append(f"Babak {i}: saat mesti kurang satu daripada bilangan skrin")
        if b.get("masuk") and (len(b["masuk"]) != len(n) or not all(b["mula"] <= k < z for k in b["masuk"])): o.append(f"Babak {i}: masuk mesti satu saat untuk setiap kategori, dalam babak ni")
    return o
def bunyi(t):
    o = []; n = sum(_n(t))
    for b in t.BABAK:
        m = b["mula"]; j = b["jenis"]
        if j == "jual": h = b.get("tamat", m+3)-m; o += [(m+.5+i*(h-.6)/12, "pop", .8) for i in range(12)]+[(m+h+.1, "bilas", .9)]
        if j == "susut": o += [(m+.9+i*.11, "tick", .7) for i in range(20)]+[(m+3.1, "berat", .7)]
        if j == "bahagi": o += [(m, "kertas", .8)]+[(m+.2+i*.07, "tick", .6) for i in range(12)]+[(b["pecah"], "kertas", 1), (b["pecah"]+.9, "pop", .8), (b["pecah"]+1.2, "ding", .8)]
        if j == "habis": o += [(b["ambil"]+i*.06, "tick", .7) for i in range(16)]+[(b["ambil"]+1.1, "berat", .7)]+([(b["balik"]+.2+i*.035, "pop", .7) for i in range(12)]+[(b["balik"]+1, "ding", .8)] if b.get("balik") else [])
        if j == "balang": o += [(m, "kertas", .8)]+[(m+.5+i*.06, "tick", .7) for i in range(24)]+[(m+2.1, "cop", .7), (m+2.3, "cop", .7)]
        if b.get("gambar") and j == "bentuk": o += [(m+.1, "pop", .9), (b.get("pecah", m+1.2), "kertas", 1)]; m = b.get("pecah", m+1.2)
        if j == "bentuk": o += [(m+.1+i*.035, "tick", .5) for i in range(14)]
        if j == "susun": o += [(m, "kertas", .7)]+[(m+.7+i*.065, "tick", .6) for i in range(11)]
        if j == "carta": o += [(m, "kertas", .7)]+[((b["masuk"][i] if b.get("masuk") else m+.35+i*.12)+.1, "pop", .8) for i in range(len(t.KATEGORI))]
        if j == "fokus": o += [(m, "kertas", .8), (m+.65, "ding", .7)]
        if j == "ganda": o += [(m+.05, "kertas", 1)]+[(m+.35+i*.06, "tick", .7) for i in range(16)]+[(m+1.35, "bilas", .9)]
        if j == "penutup" and b.get("skrin"): o += [(m, "kertas", .8), (m+.35, "pop", .9), (m+.8, "kertas", .8)]+[(k, "tick", 1) for k in b["saat"][:-1]]+[(b["saat"][-1]+.15, "ding", .8), (b.get("butang_masuk", m+1.4), "pop", .8)]
        elif j == "penutup": o += [(m, "kertas", .8), (m+.55, "pop", .7), (m+1.45, "bilas", .8)]
    return o
JS = r"""
const cv=document.getElementById('cv'),KV=cv.getContext('2d'),W=1080,H=1920,PI=Math.PI;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),SM=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*t*(t*(6*t-15)+10)},OU=(a,b,t)=>1-Math.pow(1-cl((t-a)/(b-a)),4);
const KT=T.KATEGORI.map(k=>({v:k[0],n:Math.round(k[0]/T.SATU_TITIK),l:k[1],c:k[2]})),AK=[0];KT.forEach((k,i)=>AK.push(AK[i]+k.n));
const N=AK[AK.length-1],kat=[];KT.forEach((k,i)=>{for(let j=0;j<k.n;j++)kat.push(i)});
const WR=T.WARNA,FB=T.FONT,buf=document.createElement('canvas');buf.width=W;buf.height=H;const g=buf.getContext('2d');
const nb=(v,ak)=>{const d=(String(ak).split('.')[1]||'').length;return v.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d})};
// tulisan: kecil sendiri kalau melebihi lebar mk
function tx(s,x,y,z,col,al,w,mk,bg){al=cl(al);if(al<=0||!s)return;g.globalAlpha=al;g.textAlign='center';mk=mk||960;do{g.font=`${w||700} ${z}px "${FB}"`;if(g.measureText(s).width<=mk)break;z-=2}while(z>18);g.fillStyle=kon(col,bg||WR.latar,z>60?2.6:3);g.fillText(s,x,y);g.globalAlpha=1}
// susunan titik setiap babak: [x, y, jejari]
function huruf(s){const v=document.createElement('canvas');v.width=540;v.height=400;const q=v.getContext('2d');let z=250;do{q.font=`700 ${z}px "${FB}"`;z-=4}while(q.measureText(s).width>500);q.textAlign='center';q.fillText(s,270,200+z*.36);const d=q.getImageData(0,0,540,400).data;let P=[],st=6;
 for(;st<60;st+=.25){P=[];let r=0;for(let y=st/2;y<400;y+=st*.87,r++)for(let x=(r%2)*st/2;x<540;x+=st)if(d[((y|0)*540+(x|0))*4+3]>140)P.push([x*2,y*2+430]);if(P.length<=N)break}
 const a=P.length;while(P.length<N)P.push([...P[(P.length*37)%a]]);P.sort((p,q)=>p[0]-q[0]);return P.map(p=>[p[0],p[1],Math.min(20,st*.86)])}
const LJ=N<=100?10:N<=196?14:18,JG=Math.min(92,920/LJ),grid=()=>[...Array(N)].map((_,i)=>[W/2+(i%LJ-(LJ-1)/2)*JG,560+(i/LJ|0)*JG,JG*.435]);
const KL=KT.length,LB=1040/KL,tiang=k=>20+LB*(k+.5),MX=Math.max(...KT.map(k=>k.n)),GL=Math.max(3,Math.ceil(MX/15),Math.min(3,3)),JT=Math.min(66,(LB-50)/GL,990/Math.ceil(MX/GL)),baris=k=>Math.ceil(KT[k].n/GL);
const carta=()=>{const o=[];KT.forEach((q,k)=>{for(let j=0;j<q.n;j++)o.push([tiang(k)+(j%GL-(GL-1)/2)*JT,1430-(j/GL|0)*JT,JT*.425])});return o};
const fokus=f=>{const S=carta(),n=KT[f].n,sp=Math.min(50,340/Math.sqrt(n));return S.map((p,i)=>{if(kat[i]!=f)return[p[0],2250+rnd(i)*300,p[2]];const j=i-AK[f],r=Math.sqrt(j+.5)*sp,a=j*2.39996;return[W/2+Math.cos(a)*r,900+Math.sin(a)*r,sp*.44]})};
const ix=b=>{const k=b.kategori==null?-1:b.kategori;return k<0?KL+k:k};let SS=[];
window.sedia=async()=>{SS=B.map(b=>b.jenis=='bentuk'?huruf(b.perkataan):b.jenis=='susun'?grid():b.jenis=='carta'?carta():b.jenis=='fokus'?fokus(ix(b)):null)};
const akhir=i=>i+1<B.length?B[i+1].mula:T.PANJANG;
function satu(t,i){const b=B[i],v=t-b.mula,D=akhir(i)-b.mula;g.globalAlpha=1;g.fillStyle=WR.latar;g.fillRect(0,0,W,H);g.fillStyle=WR.tulis+'12';for(let k=0;k<24;k++)g.fillRect(0,80*k,W,1.5);
 if(b.jenis=='penutup'&&i){satuGanda(t,i-1)}else satuGanda(t,i);
 if(b.jenis=='penutup')tutup(b,v)}
function satuGanda(t,i){if(SENDIRI[B[i].jenis]){SENDIRI[B[i].jenis](B[i],t,akhir(i));return}const b=B[i],v=t-b.mula,D=akhir(i)-b.mula,out=i+1<B.length&&B[i+1].jenis!='penutup'?1-SM(D-.28,D-.02,v):1;
 if(b.gambar&&b.jenis=='bentuk'){const pc=b.pecah||b.mula+1.2,q=PZ(b.mula,t),k=q*(1-SM(pc,pc+.3,t));gbr(b.gambar,540,900,760*k,(1-q)*.4,1)}
 if(b.tajuk)tx(b.tajuk,W/2,300,56,WR.tulis,(i?SM(.25,.65,v):OU(.1,.5,v))*out);
 // warna titik: mula diwarnakan dalam babak susun pertama
 const s0=B.findIndex(x=>x.jenis=='susun'),c0=s0>=0?B[s0].mula+.7:-1,ld=.65/N;
 const gd=B.findIndex((x,q)=>q<=i&&x.jenis=='ganda'),hl=gd>=0?1-SM(.2,.5,t-B[gd].mula):1;
 if(b.jenis=='carta')KT.forEach((q,k)=>{const k0=b.masuk?b.masuk[k]-b.mula:.35+k*.12,a=SM(k0,k0+.5,v)*out,x=tiang(k),y=1430-(baris(k)-1)*JT-JT*.5-24,nn=q.v*OU(k0,k0+.8,v),mk=LB-16;tx((b.depan||'')+nb(nn,q.v)+(b.unit||''),x,y,92,q.c,a,700,mk);let L=[];String(q.l).split(' ').forEach(p=>{g.font=`500 36px "${FB}"`;const c=L.length?L[L.length-1]+' '+p:p;if(L.length&&g.measureText(c).width>mk)L.push(p);else L.length?L[L.length-1]=c:L.push(c)});L.forEach((p,m)=>tx(p,x,1530+m*44,36,WR.tulis,a,500,mk));g.globalAlpha=a;g.fillStyle=WR.tulis;g.fillRect(x-Math.min(104,LB/2-14),1470,Math.min(208,LB-28),4);g.globalAlpha=1});
 if(hl>0){const fz=i;for(let d=0;d<N;d++){let x,y,r;let m0=0;while(m0<SS.length&&!SS[m0])m0++;[x,y,r]=SS[m0][d];{const b0=B[m0],pc=b0.gambar?(b0.pecah||b0.mula+1.2):b0.mula,q=OU(.02+rnd(d)*.45,.5+rnd(d)*.45,t-pc);r*=q;if(b0.gambar){x=540+(rnd(d*3)-.5)*520*(1-q)+(x-540)*q;y=900+(rnd(d*5)-.5)*300*(1-q)+(y-900)*q}else y-=(1-q)*500}
  for(let n=m0+1;n<=fz;n++){if(!SS[n])continue;const jn=B[n].jenis,dl=jn=='susun'?((d%LJ)+(d/LJ|0))*.018:jn=='carta'?kat[d]*.10+rnd(d)*.16:rnd(d)*.2,m=SM(dl,dl+.62,t-B[n].mula),q=SS[n][d];if(m<=0)continue;const dx=q[0]-x,dy=q[1]-y,ar=Math.sin(m*PI)*(jn=='susun'?.16:.24)*(d%2?1:-1);x+=dx*m-dy*ar;y+=dy*m+dx*ar;r+=(q[2]-r)*m}
  const f=c0<0?1:SM(c0+d*ld,c0+.2+d*ld,t),pu=c0<0?1:1+.35*Math.sin(cl((t-c0-d*ld)/.25)*PI);g.globalAlpha=hl;if(f<1){g.fillStyle=WR.tulis;g.beginPath();g.arc(x,y,Math.max(0,r*pu),0,7);g.fill()}if(f>0){g.fillStyle=b.masuk?campur(KT[kat[d]].c,WR.latar,.74*SM(.5,1,v)*(1-SM(b.masuk[kat[d]]-b.mula-.1,b.masuk[kat[d]]-b.mula+.3,v))):KT[kat[d]].c;g.beginPath();g.arc(x,y,Math.max(0,r*pu*f+.4),0,7);g.fill()}}g.globalAlpha=1}
 if(b.jenis=='fokus'){const q=KT[ix(b)];tx((b.depan||'')+nb(q.v*OU(.55,1.15,v),q.v)+(b.unit||''),W/2,1480,150,q.c,SM(.5,.75,v)*out)}
 if(b.jenis=='ganda'){let f=KL-1;for(let k=0;k<i;k++)if(B[k].jenis=='fokus')f=ix(B[k]);const co=b.warna||KT[f].c,n=Math.min(400,b.bilangan),lj=n<=60?cl(Math.ceil(Math.sqrt(n*1.1)),3,10):n<=240?20:25,jg=Math.min(170,960/lj),rr=jg*.42,br=Math.ceil(n/lj),jy=Math.min(n<=60?jg:jg*1.58,900/br),q=OU(.05,1.05,v);
  for(let d=0;d<n;d++){const u0=d%lj,w0=d/lj|0,X=W/2+(u0-(lj-1)/2)*jg,Y=981+(w0-(br-1)/2)*jy,m=SM(.05+rnd(d)*.25,.6+rnd(d)*.35,v),a=d*2.39996,r0=Math.sqrt(d/n)*330,x=W/2+Math.cos(a)*r0,y=900+Math.sin(a)*r0;g.globalAlpha=cl(m*4);g.fillStyle=co;g.beginPath();g.arc(x+(X-x)*m,y+(Y-y)*m,rr+4-4*m+Math.sin(cl((v-1-(u0+w0)*.02)/.3)*PI)*rr*.45,0,7);g.fill()}g.globalAlpha=1;
  tx(nb(b.bilangan*q,b.bilangan)+' '+(b.unit||''),W/2,330,64,WR.tulis,SM(.15,.45,v)*out);if(b.hasil!=null)tx((b.depan||'')+nb(b.hasil*OU(.35,1.35,v),b.hasil),W/2,1720,250,co,SM(.35,.6,v)*out,700,980);tx(b.label,W/2,1800,46,WR.tulis,SM(.95,1.25,v)*out,500)}}
const rr=(x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},PZ=(a,t)=>t<a?0:1-Math.exp(-8*(t-a))*Math.cos(9*(t-a));
function tutup(b,v){const k=SM(0,.75,v)*2300;if(k<=0)return;g.save();g.beginPath();g.arc(540,1660,k,0,7);g.clip();g.fillStyle=WR.penutup;g.fillRect(0,0,W,H);if(b.skrin){produk(b,v);g.restore();return}const L=[].concat(b.teks||[]),a=OU(.5,1,v);L.forEach((s,i)=>tx(s,540,700+i*156+(1-a)*80,124,WR.penutup_tulis,a,700,960,WR.penutup));
 if(T.LOGO){const im=IM(T.LOGO),s=Math.min(420/im.width,220/im.height),q=OU(.9,1.4,v);g.globalAlpha=q;g.drawImage(im,540-im.width*s/2,700+L.length*156+20,im.width*s,im.height*s);g.globalAlpha=1}
 if(b.butang&&v>1.4){const q=PZ(1.4,v),Y=1468+(1-q)*300;g.fillStyle=WR.penutup_tulis;g.font='700 54px Poppins';const w=Math.max(640,g.measureText(b.butang).width+120);rr(540-w/2,Y,w,152,80);g.fillStyle=kon(WR.penutup,WR.penutup_tulis,4);g.textAlign='center';g.fillText(b.butang,540,Y+95)}g.restore()}
// penutup dengan produk sebenar: ikon keluar dulu, skrin terbuka dari ikon tu, kemudian skrin bertukar ikut `saat`
function butang(b,v,Y0){const m=b.butang_masuk!=null?b.butang_masuk-b.mula:1.4;if(!b.butang||v<=m)return;const q=PZ(m,v),Y=Y0+(1-q)*300;g.fillStyle=WR.penutup_tulis;g.font='700 54px Poppins';const w=Math.max(640,g.measureText(b.butang).width+120);rr(540-w/2,Y,w,140,80);g.fillStyle=kon(WR.penutup,WR.penutup_tulis,4);g.textAlign='center';g.fillText(b.butang,540,Y+89)}
function produk(b,v){const F=b.skrin,S=F.map((_,i)=>i?b.saat[i-1]-b.mula:0);let n=0;while(n+1<F.length&&v>=S[n+1])n++;const a=IM(F[n]),s=Math.min(720/a.width,1310/a.height),w=a.width*s,h=a.height*s,bk=OU(.75,1.3,v),Y=300+h/2,t0=[].concat(b.teks||[])[0]||'';
 g.font=`700 70px "${FB}"`;const tw=Math.min(700,g.measureText(t0).width),im=b.ikon&&IM(b.ikon),iw=116,X0=540-(iw+28+tw)/2,q=PZ(.3,v),pd=SM(.7,1.15,v);
 if(bk>0){g.save();g.globalAlpha=cl(bk*3);const k=.16+.84*bk,y=900+(Y-900)*bk;g.translate(540,y);g.scale(k,k);g.shadowColor='#0007';g.shadowBlur=60;g.shadowOffsetY=24;g.fillStyle='#111';g.beginPath();g.roundRect(-w/2-8,-h/2-8,w+16,h+16,26);g.fill();g.shadowColor='transparent';g.beginPath();g.roundRect(-w/2,-h/2,w,h,20);g.clip();g.imageSmoothingQuality='high';g.drawImage(a,-w/2,-h/2,w,h);
  if(b.tonjol){const[x1,y1,x2,y2]=b.tonjol,z=S[F.length-1]+.15,o=OU(z,z+.4,v);if(o>0){g.globalAlpha=o;g.strokeStyle=b.warna_tonjol||'#ffb400';g.lineWidth=9;g.beginPath();g.roundRect(-w/2+x1*w,-h/2+y1*h,(x2-x1)*w*o,(y2-y1)*h,14);g.stroke()}}g.restore()}
 if(im){const z=(300+(iw-300)*pd)*q,ix0=540+(X0+iw/2-540)*pd,iy=900+(196-900)*pd;g.globalAlpha=1;g.imageSmoothingQuality='high';g.drawImage(im,ix0-z/2,iy-z*im.height/im.width/2,z,z*im.height/im.width)}
 const ta=SM(1,1.35,v);if(ta>0){g.globalAlpha=ta;g.textAlign='left';g.fillStyle=kon(WR.penutup_tulis,WR.penutup,3);let fz=70;do{g.font=`700 ${fz}px "${FB}"`;fz-=2}while(g.measureText(t0).width>tw+1);g.fillText(t0,X0+iw+28,221);g.globalAlpha=1}
 butang(b,v,300+h+60)}
// BABAK CERITA. Duit atas skrin sentiasa sama dengan bilangan yang ditunjuk
function gbr(f,x,y,w,r,al){if(w<=1||al<=0)return;const im=IM(f),h=w*im.height/im.width;g.save();g.globalAlpha=cl(al);g.translate(x,y);g.rotate(r||0);g.drawImage(im,-w/2,-h/2,w,h);g.restore()}
const bt=(x,y,r,c,al)=>{if(al<=0||r<=0)return;g.globalAlpha=cl(al);g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.globalAlpha=1};
const dt=(b,n)=>(b.depan||'')+nb(n,Math.round(n))+(b.unit||''),petak=d=>[190+d%3*350,800+(d/3|0)*225];
const TP=(d,k)=>{const x=k?795:285;return[x+(d%8-3.5)*50,1330-(d/8|0)*50]};      // dua longgokan
const SENDIRI={
 jual(b,t,z){const v=t-b.mula,N=12,a=.5,s=((b.tamat||b.mula+3)-b.mula-.6)/12,ot=1-SM(z-.3,z-.02,t),n=Math.round(b.jumlah*cl((v-a)/(N*s+.1)));tx(b.tajuk,540,250,60,WR.tulis,OU(.1,.5,v)*ot);tx(dt(b,n),540,530,260,b.warna||KT[KL-1].c,OU(.1,.5,v));
  for(let d=0;d<N;d++){const[x,y]=petak(d),p=a+d*s,q=PZ(.05+d*.03,v),k=SM(p,p+.22,v);gbr(b.gambar,x,y,300*q*(1-k),Math.sin(d*2)*.08,1);for(let j=0;j<7;j++){const f=cl((v-p-j*.02)/.5);if(f>0&&f<1){const e=f*f*(3-2*f);bt(x+(540+(j-3)*40-x)*e+Math.sin(j*2.4)*70*(1-e)*Math.min(1,f*5),y+(560-y)*e+Math.cos(j*2.4)*70*(1-e)*Math.min(1,f*5),16,b.warna||KT[KL-1].c,Math.min(1,(1-f)*5))}}}},
 susut(b,t,z){const v=t-b.mula,c=b.warna||KT[KL-1].c,q=SM(.9,3.1,v),n=Math.round(b.jumlah*(1-q)),y=530+330*SM(0,.5,v),ot=1-SM(z-.3,z-.02,t),hb=SM(3,3.3,v);tx(b.tajuk,540,420,64,WR.tulis,SM(.3,.7,v)*ot);tx(dt(b,n),540+Math.sin(t*50)*7*(q>0&&q<1?1:0),y+60,260,campur(c,b.habis||'#c8401f',hb),ot);
  for(let d=0;d<90;d++){const p=.9+d*.0235,f=v-p;if(f>0&&f<1.3)bt(540+(rnd(d)-.5)*620+(rnd(d+9)-.5)*120*f,y+70+f*f*1100,12+rnd(d*3)*8,c,1-SM(.9,1.3,f))}},
 bahagi(b,t,z){const v=t-b.mula,S=b.bahagian,pc=b.pecah-b.mula,M=SM(pc,pc+.9,v),A=S[0][0]/b.satu,N=b.jumlah/b.satu,sp=SS.slice(0,B.indexOf(b)).filter(x=>x).pop(),f0=AK[KL-1],ot=1;tx(b.tajuk,540,300,64,WR.tulis,SM(.2,.6,v)*(1-SM(pc-.3,pc,v)));tx(b.tajuk2,540,300,64,WR.tulis,SM(pc+.2,pc+.6,v));tx(dt(b,b.jumlah*OU(.1,1.1,v)),540,1560,230,WR.tulis,SM(.1,.4,v)*(1-SM(pc-.2,pc+.15,v)));
  for(let d=0;d<N;d++){const k=d<A?0:1,j=k?d-A:d,G=[540+(d%20-9.5)*49,560+(d/20|0)*78],q=SM(rnd(d)*.35,.6+rnd(d)*.4,v),a=d*2.39996,rd=Math.sqrt(d/N)*330,o=sp&&f0+d<sp.length?sp[f0+d]:[540+Math.cos(a)*rd,900+Math.sin(a)*rd,0],P=TP(j,k),m=SM(pc+rnd(d)*.3,pc+.6+rnd(d)*.3,v);let x=o[0]+(G[0]-o[0])*q,y=o[1]+(G[1]-o[1])*q;x+=(P[0]-x)*m;y+=(P[1]-y)*m-Math.sin(m*PI)*60;bt(x,y,o[2]?o[2]+(20.5-o[2])*q:20.5*q,campur(KT[KL-1].c,S[k][2],M),1)}
  S.forEach((s,k)=>{const a=SM(pc+.6+k*.35,pc+1+k*.35,v),x=k?795:285;tx(dt(b,s[0]*OU(pc+.6+k*.35,pc+1.5+k*.35,v)),x,1500,132,s[2],a,700,480);tx(s[1],x,1575,50,WR.tulis,a,500,470)})},
 habis(b,t,z){const v=t-b.mula,S=b.bahagian,a0=b.ambil-b.mula,A=S[0][0]/b.satu,C=S[1][0]/b.satu,q=SM(a0,a0+1.1,v),gn=SM(a0+1.5,a0+1.9,v),ot=1-SM(z-.3,z-.02,t);tx(b.tajuk,540,300,64,WR.tulis,SM(.1,.5,v)*(1-SM(a0+1.3,a0+1.5,v)));
  for(let d=0;d<A;d++){const P=TP(d,0),f=v-a0-(A-d)/A*.9;bt(P[0]+(f>0?(rnd(d)-.5)*400*f:0),P[1]+(f>0?f*f*1500-f*260:0),20.5,S[0][2],(f>.9?0:1)*(1-gn))}for(let d=0;d<C;d++){const P=TP(d,1),f=v-a0+.7-(C-d)/C*.9;bt(P[0]+(f>0?(rnd(d+5)-.5)*400*f:0),P[1]+(f>0?f*f*1500-f*260:0),20.5,S[1][2],(f>.9?0:1)*(1-gn))}
  S.forEach((s,k)=>{{const q2=k?SM(a0-.7,a0+.4,v):q;tx(dt(b,Math.round(s[0]*(1-q2))),k?795:285,1500,132,campur(s[2],'#c8401f',q2),1-gn,700,480)}tx(s[1],k?795:285,1575,50,WR.tulis,1-gn,500,470)});
  if(gn>0&&b.gambar){const bl=b.balik?SM(b.balik-b.mula,b.balik-b.mula+.3,v):0;tx(b.tajuk2,540,300,64,WR.tulis,gn*ot*(1-bl));tx(b.depan+'0',540,530,200,'#c8401f',gn*ot*(1-bl));if(bl){tx(b.tajuk3,540,300,64,WR.tulis,bl*ot);tx(dt(b,S[0][0]),540,530,200,S[0][2],bl*ot)}const im=IM(b.gambar);for(let d=0;d<12;d++){const[x,y]=petak(d),p=PZ(a0+1.55+d*.05,v);if(p<=0)continue;g.save();g.translate(x,y);g.rotate(Math.sin(d*2)*.08);g.globalAlpha=.2*cl(p)*ot;g.filter='grayscale(1)';const w=300*Math.min(1.1,p);g.drawImage(im,-w/2,-w*im.height/im.width/2,w,w*im.height/im.width);g.restore();if(b.balik)gbr(b.gambar,x,y,300*PZ(b.balik-b.mula+.15+d*.035,v),Math.sin(d*2)*.08,ot)}}},
 balang(b,t,z){const v=t-b.mula,S=b.bahagian;tx(b.tajuk,540,300,72,WR.tulis,SM(.2,.6,v));S.forEach((s,k)=>{const x=k?795:285,n=s[0]/b.satu,q=PZ(k*.12,v),X=x-205,Y=640+(1-q)*900,tut=PZ(2.05+k*.2,v);g.lineWidth=12;g.strokeStyle=WR.tulis;g.fillStyle='#ffffff66';g.beginPath();g.roundRect(X,Y,410,740,[50,50,70,70]);g.fill();g.stroke();
   for(let d=0;d<n;d++){const px=x+(d%8-3.5)*45,py=Y+690-(d/8|0)*45,f=cl((v-.45-d*.013-k*.1)/.4),e=f*f;if(f>0)bt(px,Y-250+(py-Y+250)*e,19.5,s[2],1)}
   const ty=Y-62-(1-tut)*500;if(tut>0){g.fillStyle=WR.tulis;rr(x-190,ty,380,58,18)}
   const la=SM(.5+k*.12,.9+k*.12,v);tx(s[1],x,1490,58,WR.tulis,la,700,460);tx(dt(b,s[0]),x,1600,104,s[2],la,700,460)})}};
// dua gambar dicampur supaya gerakan nampak licin
async function lukis(t,i){KV.globalAlpha=1;satu(t,i);KV.drawImage(buf,0,0);const q=t+1/90;if(q<akhir(i)){satu(q,i);KV.globalAlpha=.5;KV.drawImage(buf,0,0);KV.globalAlpha=1}}
"""
