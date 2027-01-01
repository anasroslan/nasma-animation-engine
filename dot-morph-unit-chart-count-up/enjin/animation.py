# DOT MORPH + UNIT CHART + COUNT UP. Animation penuh. Jangan ubah: tukar data dalam tetapan sahaja.
JENIS = ["bentuk", "susun", "carta", "fokus", "ganda", "penutup"]
FAMILI = ["Poppins:wght@700"]; FON = ["700 20px Poppins"]
CSS = ".kap{bottom:40px;font:700 30px/38px Poppins;color:#fff;background:#111c;border-radius:16px;padding:8px 14px}"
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
    return o
def bunyi(t):
    o = []; n = sum(_n(t))
    for b in t.BABAK:
        m = b["mula"]; j = b["jenis"]
        if j == "bentuk": o += [(m+.1+i*.035, "tick", .5) for i in range(14)]
        if j == "susun": o += [(m, "kertas", .7)]+[(m+.7+i*.065, "tick", .6) for i in range(11)]
        if j == "carta": o += [(m, "kertas", .7)]+[(m+.45+i*.12, "pop", .8) for i in range(len(t.KATEGORI))]
        if j == "fokus": o += [(m, "kertas", .8), (m+.65, "ding", .7)]
        if j == "ganda": o += [(m+.05, "kertas", 1)]+[(m+.35+i*.06, "tick", .7) for i in range(16)]+[(m+1.35, "bilas", .9)]
        if j == "penutup": o += [(m, "kertas", .8), (m+.55, "pop", .7), (m+1.45, "bilas", .8)]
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
function satuGanda(t,i){const b=B[i],v=t-b.mula,D=akhir(i)-b.mula,out=i+1<B.length&&B[i+1].jenis!='penutup'?1-SM(D-.28,D-.02,v):1;
 if(b.tajuk)tx(b.tajuk,W/2,300,56,WR.tulis,(i?SM(.25,.65,v):OU(.1,.5,v))*out);
 // warna titik: mula diwarnakan dalam babak susun pertama
 const s0=B.findIndex(x=>x.jenis=='susun'),c0=s0>=0?B[s0].mula+.7:-1,ld=.65/N;
 const gd=B.findIndex((x,q)=>q<=i&&x.jenis=='ganda'),hl=gd>=0?1-SM(.2,.5,t-B[gd].mula):1;
 if(b.jenis=='carta')KT.forEach((q,k)=>{const a=SM(.35+k*.12,.85+k*.12,v)*out,x=tiang(k),y=1430-(baris(k)-1)*JT-JT*.5-24,nn=q.v*OU(.35+k*.12,1.15+k*.12,v),mk=LB-16;tx((b.depan||'')+nb(nn,q.v)+(b.unit||''),x,y,92,q.c,a,700,mk);let L=[];String(q.l).split(' ').forEach(p=>{g.font=`500 36px "${FB}"`;const c=L.length?L[L.length-1]+' '+p:p;if(L.length&&g.measureText(c).width>mk)L.push(p);else L.length?L[L.length-1]=c:L.push(c)});L.forEach((p,m)=>tx(p,x,1530+m*44,36,WR.tulis,a,500,mk));g.globalAlpha=a;g.fillStyle=WR.tulis;g.fillRect(x-Math.min(104,LB/2-14),1470,Math.min(208,LB-28),4);g.globalAlpha=1});
 if(hl>0){const fz=i;for(let d=0;d<N;d++){let x,y,r;let m0=0;while(m0<SS.length&&!SS[m0])m0++;[x,y,r]=SS[m0][d];if(m0==0){const q=OU(.02+rnd(d)*.45,.5+rnd(d)*.45,t);r*=q;y-=(1-q)*500}
  for(let n=m0+1;n<=fz;n++){if(!SS[n])continue;const jn=B[n].jenis,dl=jn=='susun'?((d%LJ)+(d/LJ|0))*.018:jn=='carta'?kat[d]*.10+rnd(d)*.16:rnd(d)*.2,m=SM(dl,dl+.62,t-B[n].mula),q=SS[n][d];if(m<=0)continue;const dx=q[0]-x,dy=q[1]-y,ar=Math.sin(m*PI)*(jn=='susun'?.16:.24)*(d%2?1:-1);x+=dx*m-dy*ar;y+=dy*m+dx*ar;r+=(q[2]-r)*m}
  const f=c0<0?1:SM(c0+d*ld,c0+.2+d*ld,t),pu=c0<0?1:1+.35*Math.sin(cl((t-c0-d*ld)/.25)*PI);g.globalAlpha=hl;if(f<1){g.fillStyle=WR.tulis;g.beginPath();g.arc(x,y,Math.max(0,r*pu),0,7);g.fill()}if(f>0){g.fillStyle=KT[kat[d]].c;g.beginPath();g.arc(x,y,Math.max(0,r*pu*f+.4),0,7);g.fill()}}g.globalAlpha=1}
 if(b.jenis=='fokus'){const q=KT[ix(b)];tx((b.depan||'')+nb(q.v*OU(.55,1.15,v),q.v)+(b.unit||''),W/2,1480,150,q.c,SM(.5,.75,v)*out)}
 if(b.jenis=='ganda'){let f=KL-1;for(let k=0;k<i;k++)if(B[k].jenis=='fokus')f=ix(B[k]);const co=b.warna||KT[f].c,n=Math.min(400,b.bilangan),lj=n<=60?cl(Math.ceil(Math.sqrt(n*1.1)),3,10):n<=240?20:25,jg=Math.min(170,960/lj),rr=jg*.42,br=Math.ceil(n/lj),jy=Math.min(n<=60?jg:jg*1.58,900/br),q=OU(.05,1.05,v);
  for(let d=0;d<n;d++){const u0=d%lj,w0=d/lj|0,X=W/2+(u0-(lj-1)/2)*jg,Y=981+(w0-(br-1)/2)*jy,m=SM(.05+rnd(d)*.25,.6+rnd(d)*.35,v),a=d*2.39996,r0=Math.sqrt(d/n)*330,x=W/2+Math.cos(a)*r0,y=900+Math.sin(a)*r0;g.globalAlpha=cl(m*4);g.fillStyle=co;g.beginPath();g.arc(x+(X-x)*m,y+(Y-y)*m,rr+4-4*m+Math.sin(cl((v-1-(u0+w0)*.02)/.3)*PI)*rr*.45,0,7);g.fill()}g.globalAlpha=1;
  tx(nb(b.bilangan*q,b.bilangan)+' '+(b.unit||''),W/2,330,64,WR.tulis,SM(.15,.45,v)*out);if(b.hasil!=null)tx((b.depan||'')+nb(b.hasil*OU(.35,1.35,v),b.hasil),W/2,1720,250,co,SM(.35,.6,v)*out,700,980);tx(b.label,W/2,1800,46,WR.tulis,SM(.95,1.25,v)*out,500)}}
const rr=(x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},PZ=(a,t)=>t<a?0:1-Math.exp(-8*(t-a))*Math.cos(9*(t-a));
function tutup(b,v){const k=SM(0,.75,v)*2300;if(k<=0)return;g.save();g.beginPath();g.arc(540,1660,k,0,7);g.clip();g.fillStyle=WR.penutup;g.fillRect(0,0,W,H);const L=[].concat(b.teks||[]),a=OU(.5,1,v);L.forEach((s,i)=>tx(s,540,700+i*156+(1-a)*80,124,WR.penutup_tulis,a,700,960,WR.penutup));
 if(T.LOGO){const im=IM(T.LOGO),s=Math.min(420/im.width,220/im.height),q=OU(.9,1.4,v);g.globalAlpha=q;g.drawImage(im,540-im.width*s/2,700+L.length*156+20,im.width*s,im.height*s);g.globalAlpha=1}
 if(b.butang&&v>1.4){const q=PZ(1.4,v),Y=1468+(1-q)*300;g.fillStyle=WR.penutup_tulis;g.font='700 54px Poppins';const w=Math.max(640,g.measureText(b.butang).width+120);rr(540-w/2,Y,w,152,80);g.fillStyle=kon(WR.penutup,WR.penutup_tulis,4);g.textAlign='center';g.fillText(b.butang,540,Y+95)}g.restore()}
// dua gambar dicampur supaya gerakan nampak licin
async function lukis(t,i){KV.globalAlpha=1;satu(t,i);KV.drawImage(buf,0,0);const q=t+1/90;if(q<akhir(i)){satu(q,i);KV.globalAlpha=.5;KV.drawImage(buf,0,0);KV.globalAlpha=1}}
"""
