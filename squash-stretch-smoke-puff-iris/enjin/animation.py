# SQUASH & STRETCH + SMOKE PUFF + IRIS WIPE. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
JENIS = ["pagi", "terbang", "isi", "masak", "hentak", "habis", "penutup"]
FAMILI = ["Poppins:wght@700;800;900"]; FON = ["900 40px Poppins", "800 40px Poppins"]
CSS = """.kap,.kp{font:800 41px/50px Poppins;paint-order:stroke fill;stroke-linejoin:round;filter:drop-shadow(0 4px 0 #0003)}.kap{bottom:44px}.kp{position:absolute;left:24px;right:24px;text-align:center;opacity:0;white-space:nowrap}
#hg{top:746px;line-height:66px;font-weight:900}#kp90{top:812px;line-height:38px}#zc{position:absolute;opacity:0;left:48px;width:444px;height:74px;bottom:26px;border-radius:40px;font:800 25px/66px Poppins;text-align:center;white-space:nowrap;overflow:hidden}"""
HTML = '<canvas id="cv" width="1080" height="1920"></canvas><div class="kp" id="hg"></div><div class="kp" id="kp90"></div><div id="zc"></div>'
def periksa(t): return [f"{n} perlu '{k}'" for n, d, k in (("PEMBELI", t.PEMBELI, "gembira"), ("PEMBELI", t.PEMBELI, "terkejut"), ("PENJUAL", t.PENJUAL, "lambai"), ("PENJUAL", t.PENJUAL, "tekan"), ("PRODUK", t.PRODUK, "utuh"), ("PRODUK", t.PRODUK, "isi")) if not d.get(k)]
def bunyi(t):
    o = []; b = t.BABAK
    for i, x in enumerate(b):
        m = x["mula"]; z = b[i+1]["mula"] if i+1 < len(b) else t.PANJANG; h = x.get("tumpu", m+1); j = x["jenis"]
        if j == "pagi": o += [(m+.05, "pop", .4), (h, "cop", .7), (h, "desir", .8)]+([(x["tumpu2"], "cop", .8), (x["tumpu2"], "desir", 1)] if x.get("tumpu2") else [])
        if j == "terbang": o += [(m+.05, "desir", 1), (m+.6, "desir", .7), (m+1.95, "pop", .4)]
        if j == "isi": o += [(m+.15, "pop", .5)]+[(m+(h-m)*(.34+.031*k), "tick", .6) for k in range(9)]+[(m+(h-m)*k, "cop", .5) for k in (.65, .78, .92)]+[(h, "cop", .9)]
        if j == "masak": o += [(m+.25, "ding", .5)]+[(m+.62+.18*k, "desir", .8) for k in range(3)]
        if j == "hentak": o += [(m+(h-m)*.26, "berat", .8), (m+(h-m)*.26, "cop", .9), (h, "cop", .9), (h, "pop", .6), (h+.2, "bilas", .5)]
        if j == "habis": o += [(m+(h-m)*(.31+.06*k), "pop", .35) for k in range(11)]+[(h, "cop", .9)]
        if j == "penutup": o += [(m+.2, "pop", .4)]+[(m+.7+.09*k, "tick", .6) for k in range(6)]+[(m+1.25, "cop", .5), (m+2.2, "ding", .4)]
    return o
JS = r"""
const cv=document.getElementById('cv'),c=cv.getContext('2d'),PI=Math.PI,sin=Math.sin,cos=Math.cos,abs=Math.abs,exp=Math.exp,min=Math.min,max=Math.max;
const cl=x=>min(1,max(0,x)),L=(a,b,k)=>a+(b-a)*k,E=(a,b,t)=>{const k=cl((t-a)/(b-a));return k*k*(3-2*k)},OUT=(a,b,t)=>1-Math.pow(1-cl((t-a)/(b-a)),3),IN=(a,b,t)=>Math.pow(cl((t-a)/(b-a)),2.4);
const LT=(a,b,t)=>{const k=cl((t-a)/(b-a));return k<=0?0:k>=1?1:1-exp(-6.5*k)*cos(9.5*k)};          // masuk melantun
const WR=T.WARNA,MR=WR.gelap,KG=kon(WR.kuat,WR.gelap,4),KR=kon(WR.cerah,WR.gelap,6),UP=s=>String(s).toUpperCase(),PB=T.PEMBELI,PJ=T.PENJUAL,PR=T.PRODUK,a1=o=>Object.values(o)[0],P0=PR.utuh;
const NAMA={'ad-gembira':PB.gembira,'ad-gigit':PB.gigit||PB.gembira,'ad-angin':PB.terkejut,'ad-hampa':PB.hampa||PB.terkejut,'ad-kunyah':PB.puas||PB.gembira,'ad-sorak':PB.sorak||PB.gembira,'mt-lambai':PJ.lambai,'mt-tuang':PJ.tuang||PJ.lambai,'mt-tekan':PJ.tekan,'mt-lap':PJ.lap||PJ.lambai,'mt-sudip':PJ.masak||PJ.lambai,'mt-tunjuk':PJ.tunjuk||PJ.lambai,'p-dulang':T.PROP.dulang,'p-kuali':T.PROP.periuk,'p-jam':T.PROP.jam,'jalan':T.LATAR.luar,'dapur':T.LATAR.dalam,'siang':T.LATAR.siang||T.LATAR.dalam,'karipap-1':P0,'karipap-2':PR.penuh||P0,'karipap-kosong-kiri':PR.kiri,'karipap-kosong-kanan':PR.kanan,'karipap-mentah':PR.mentah||P0,'inti-timbun':PR.timbun,'doh':PR.alas,'logo':T.LOGO};
const im=n=>IM(n.startsWith('kentang-')?PR.isi[(+n.slice(8)-1)%PR.isi.length]:NAMA[n]);
let CX=0,CY=0,CZ=1,CR=0;
function kamera(z,x,y,r){c.translate(270,480);c.scale(z,z);c.rotate(r||0);c.translate(-270+x,-480+y)}
// lukis watak dari bawah-tengah; bengkok = bahagian atas lagging macam kartun; v0..v1 = sebahagian tinggi sahaja
function spr(n,x,y,h,o){o=o||{};const m=typeof n=='string'?im(n):n,W=m.naturalWidth,Hh=m.naturalHeight,w=h*W/Hh,sx=(o.sx||1)*(o.flip?-1:1),sy=o.sy||1,b=o.b||0,a=o.v0||0,z=o.v1||1,ax=o.ax==null?.5:o.ax;c.save();c.translate(x,y);c.rotate(o.r||0);c.scale(sx,sy);if(o.a!=null)c.globalAlpha*=o.a;
 if(!b){c.drawImage(m,0,a*Hh,W,(z-a)*Hh,-w*ax,-h*(1-a),w,h*(z-a))}
 else{const N=54;for(let i=0;i<N;i++){const p=a+(z-a)*i/N,q=min(z,a+(z-a)*(i+1)/N+.004);const k=1-(p+q)/2;c.drawImage(m,0,p*Hh,W,(q-p)*Hh,-w*ax+b*k*k,-h*(1-p),w,h*(q-p))}}c.restore()}
// objek berpusat di tengah (karipap, kentang)
function obj(n,x,y,w,r,sx,sy,a){let m=im(n);if(!m){const sb=n.endsWith('kiri')?0:n.endsWith('kanan')?1:-1;if(sb<0)return;m=IM(P0);const W=m.naturalWidth/2,H=m.naturalHeight,R=H/W;let h=w*R;if(h>w*1.25){h=w*1.25;w=h/R}c.save();c.translate(x,y);c.rotate(r||0);c.scale(sx||1,sy||1);c.drawImage(m,sb*W,0,W,H,-w/2,-h/2,w,h);c.restore();return}let h=w*m.naturalHeight/m.naturalWidth;if(h>w*1.05){const k=w*1.05/h;h*=k;w*=k}c.save();c.translate(x,y);c.rotate(r||0);c.scale(sx||1,sy||1);if(a!=null)c.globalAlpha*=a;c.drawImage(m,-w/2,-h/2,w,h);c.restore()}
function bayang(x,y,rx,ry,a){c.save();c.translate(x,y);c.scale(1,ry/rx);const g=c.createRadialGradient(0,0,0,0,0,rx);g.addColorStop(0,`rgba(60,20,10,${a})`);g.addColorStop(.6,`rgba(60,20,10,${a*.55})`);g.addColorStop(1,'rgba(60,20,10,0)');c.fillStyle=g;c.beginPath();c.arc(0,0,rx,0,7);c.fill();c.restore()}
const hid=(d,k,f)=>d<0?0:exp(-k*d)*cos(f*d);                                              // getaran pegas selepas hentakan
const pose=(d,q)=>({sx:1-q*hid(d,7,21),sy:1+q*hid(d,7,21)});                               // setiap tukar pose: regang lepas tu kecut
// kepulan asap kartun
function asap(x,y,d,s,sd){if(d<0||d>.5)return;const k=OUT(0,.5,d),z=1-IN(.12,.5,d);const B=[];for(let i=0;i<9;i++){const a=i/9*2*PI+rnd(i+sd)*.6;B.push([x+cos(a)*s*(.35+.75*k)*(.8+.4*rnd(i+sd+9)),y+sin(a)*s*(.28+.55*k)*(.8+.4*rnd(i+sd+19)),s*(.34+.22*rnd(i+sd+5))*z])}
 c.fillStyle=MR;B.forEach(b=>{c.beginPath();c.arc(b[0],b[1],max(0,b[2]+3.2*min(1,z*3)),0,7);c.fill()});c.fillStyle=KR;B.forEach(b=>{c.beginPath();c.arc(b[0],b[1],max(0,b[2]),0,7);c.fill()});c.fillStyle='#f2dcb6';B.forEach(b=>{c.beginPath();c.arc(b[0]+b[2]*.22,b[1]+b[2]*.25,max(0,b[2]*.5),0,7);c.fill()})}
// garisan hentakan
function pancar(x,y,d,r0,r1,n,w,col){if(d<0||d>.42)return;const a=OUT(0,.3,d),b=OUT(.1,.42,d);c.lineCap='round';for(let p=0;p<2;p++){c.strokeStyle=p?(col||KR):MR;c.lineWidth=p?w:w+6;for(let i=0;i<n;i++){const q=i/n*2*PI+.2,R=r1*(i%2?1:.78);if(b>=.98)continue;c.beginPath();c.moveTo(x+cos(q)*L(r0,R,b),y+sin(q)*L(r0,R,b)*.9);c.lineTo(x+cos(q)*L(r0,R,a),y+sin(q)*L(r0,R,a)*.9);c.stroke()}}}
// angin: lingkaran jalur dari lubang karipap ke muka
function angin(x0,y0,x1,y1,d,dur,n,sd){if(d<0||d>dur)return;c.lineCap='round';for(let p=0;p<2;p++)for(let i=0;i<n;i++){const s=rnd(i+sd)*dur*.55,k=(d-s)/(dur*.45);if(k<0||k>1)continue;const o=(i-(n-1)/2)*30,h=k,t0=max(0,h-.5),pt=t=>{const X=L(x0,x1,t)+o*(.4+1.7*t)*.9,Y=L(y0,y1,t)+sin(t*7+i*2)*16+o*.25;return[X,Y]};c.strokeStyle=p?KR:MR;c.lineWidth=(p?6:11)*sin(PI*min(.98,max(.04,k)));c.beginPath();for(let j=0;j<=14;j++){const q=pt(L(t0,h,j/14));j?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])}
  const e=pt(h),r=10+8*rnd(i);if(i%2==0)c.arc(e[0],e[1]-r,r,PI/2,PI/2-4.4*min(1,k*1.6),true);c.stroke()}}
// tulisan kartun, huruf masuk satu-satu
function tulis(s,x,y,sz,d,o){o=o||{};if(d<0||!s)return;s=UP(s);c.save();c.font='900 100px Poppins';sz=min(sz,min(2*x,2*(540-x),480)/c.measureText(s).width*96);c.translate(x,y);c.rotate(o.r||0);c.font=`900 ${sz}px Poppins`;c.lineJoin='round';const W=[...s].map(q=>c.measureText(q).width),T=W.reduce((a,b)=>a+b,0);const a=o.keluar?1-IN(o.keluar,o.keluar+.16,d):1;c.scale(a,a);if(a>.01)for(let p=0;p<3;p++){let X=-T/2;[...s].forEach((q,i)=>{const k=LT(i*.035,i*.035+.55,d);if(k>0){c.save();c.translate(X+W[i]/2,(1-k)*30+(o.g?sin(d*40+i)*o.g*exp(-d*2):0));c.scale(k,k);c.textAlign='center';if(p<2){c.strokeStyle=p?MR:'#0004';c.lineWidth=sz*.2;c.strokeText(q,0,p?0:6);if(p){c.fillStyle=MR;c.fillText(q,0,sz*.055)}}else{c.fillStyle=o.w||KG;c.fillText(q,0,0)}c.restore()}X+=W[i]})}c.restore()}
function kentang(i,x,y,s,r){obj('kentang-'+(1+((i%8)+8)%8),x,y,s,r)}
function latar(n,z,x,y,g){c.save();if(g)c.filter=g;c.drawImage(im(n),270-270*z+x,480-480*z+y,540*z,960*z);c.restore()}
function sinar(x,y,t,a){c.save();c.globalAlpha*=a;c.translate(x,y);c.rotate(t*.12);for(let i=0;i<18;i++){c.fillStyle=i%2?campur(WR.kuat,'#ffffff',.18):WR.kuat;c.beginPath();c.moveTo(0,0);c.arc(0,0,1100,i/18*2*PI,(i+1)/18*2*PI+.004);c.fill()}c.restore()}
function iris(x,y,r){c.save();c.fillStyle=MR;c.beginPath();c.rect(-10,-10,560,980);c.arc(x,y,max(0,r),0,2*PI,true);c.fill('evenodd');c.strokeStyle=KG;if(r>2&&r<900){c.lineWidth=7;c.beginPath();c.arc(x,y,r,0,7);c.stroke()}c.restore()}
function jam(x,y,r,h,go){c.save();c.translate(x,y);c.rotate(go||0);const m=im('p-jam');c.drawImage(m,-r,-r,2*r,2*r);c.lineCap='round';c.strokeStyle=MR;for(let i=0;i<12;i++){const a=i/12*2*PI;c.lineWidth=i%3?3:6;c.beginPath();c.moveTo(cos(a)*r*.7,sin(a)*r*.7);c.lineTo(cos(a)*r*.6,sin(a)*r*.6);c.stroke()}
 const a=h/12*2*PI-PI/2,b=(h%1)*2*PI-PI/2;c.lineWidth=9;c.beginPath();c.moveTo(0,0);c.lineTo(cos(a)*r*.36,sin(a)*r*.36);c.stroke();c.lineWidth=6;c.beginPath();c.moveTo(0,0);c.lineTo(cos(b)*r*.54,sin(b)*r*.54);c.stroke();c.fillStyle='#c9403d';c.beginPath();c.arc(0,0,7,0,7);c.fill();c.restore()}
function papan(x,y,w,r,tali){const h=w*.80;c.save();c.translate(x,y-tali);c.rotate(r);c.translate(0,tali);c.lineCap='round';for(const s of[-1,1]){c.strokeStyle=MR;c.lineWidth=10;c.beginPath();c.moveTo(s*w*.32,-tali-40);c.lineTo(s*w*.32,0);c.stroke();c.strokeStyle='#d9a45f';c.lineWidth=5;c.stroke()}
 const R=(e,q,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(-w/2-e,-e,w+2*e,h+2*e,q);c.fill()};R(17,30,MR);R(12.5,26,'#b8703a');R(3,17,MR);R(0,14,KR);c.fillStyle='#f3dfb8';c.beginPath();c.roundRect(0-w/2,h-16,w,16,[0,0,14,14]);c.fill();const m=im('logo');if(m){let lw=w*.86,lh=lw*m.naturalHeight/m.naturalWidth;if(lh>h*.88){lw*=h*.88/lh;lh=h*.88}c.drawImage(m,-lw/2,(h-lh)/2-4,lw,lh)}else{const q=T.JENAMA.split(' '),z=q.length>1?[q.slice(0,Math.ceil(q.length/2)).join(' '),q.slice(Math.ceil(q.length/2)).join(' ')]:q;c.fillStyle=MR;c.textAlign='center';let f=62;do{c.font=`900 ${f}px Poppins`;f--}while(max(...z.map(x=>c.measureText(x).width))>w*.84);z.forEach((x,i)=>c.fillText(x,0,h/2+(i-(z.length-1)/2)*f*1.1+f*.32))}c.restore()}
function meja(yo){c.save();c.beginPath();c.rect(-60,614+yo,660,500);c.clip();latar('dapur',1.1,0,-68.5+yo+22);c.restore()}   // tepi belakang meja di y=594+yo
const MJ=yo=>latar('dapur',1.1,0,-46.5+yo);

const goncang=(a,k)=>{const d=u-a;if(d<0||d>.5)return;const e=exp(-d*9)*k;c.translate(sin(d*95)*e,cos(d*80)*e)};
function adam(n,x,y,h,t0,o){o=o||{};const d=u-t0,p=pose(d,o.q==null?.10:o.q),nf=sin(u*3.1)*.006;spr(n,x,y,h,{...o,sx:p.sx*(o.sx||1)*(1-nf),sy:p.sy*(o.sy||1)*(1+nf),b:(o.b||0)+hid(d,5,15)*(o.g==null?14:o.g)+sin(u*2.2)*3})}

SC.pagi={X:1.75,D:4.7,f(b){            // ---- pagi, karipap gebu, dibuka: angin
 const X=1.75,Y=b.tumpu2?masa(TB,b.tumpu2)[0]:99,e=u-X,AN=(b.kesan||'angin')=='angin',tl=[].concat(b.tulis||[]),f=u-Y;goncang(X,9);goncang(Y,15);const z=L(1.0,1.05,E(0,1.4,u))+.04*OUT(X,X+.3,u);kamera(z,0,L(-14,-14,0),0);latar('jalan',1.08,-14+u*3,-10);
 if(e<0){const a=E(1.25,1.5,u),lm=cl(1-u/.01);const jk=IN(1.2,1.42,u)-OUT(1.5,1.62,u)*1;                       // ambil lajak ke belakang, lepas tu ngap
   const g=u>=1.42,bx=250+jk*22;adam(g?'ad-gigit':'ad-gembira',bx,1010,690,g?1.42:-.12,{r:-.03*jk*2,q:.09});
   const ky=g?L(650,618,OUT(1.42,1.6,u)):694-14*abs(sin(u*4.2))-jk*-26,kx=g?L(300,296,1):342-jk*6,p=.05*sin(u*8.4);
   if(!g){c.save();c.globalAlpha=.75;c.globalCompositeOperation='lighter';const q=c.createRadialGradient(kx,ky,20,kx,ky,190);q.addColorStop(0,'#ffcf5caa');q.addColorStop(1,'#ffcf5c00');c.fillStyle=q;c.fillRect(kx-200,ky-200,400,400);c.restore()}
   obj('karipap-1',kx,ky,g?232:262,-.06+p*.5,1+p,1-p);
   if(!g)for(let i=0;i<3;i++){const l=(u*.6+i/3)%1;c.save();c.globalAlpha=sin(l*PI)*.9;c.lineCap='round';for(let q=0;q<2;q++){c.strokeStyle=q?KR:MR;c.lineWidth=q?5:10;c.beginPath();for(let j=0;j<=10;j++){const y=ky-95-l*46-j*4.6,x=kx+18+i*46+sin(j*.55+u*5+i)*8;j?c.lineTo(x,y):c.moveTo(x,y)}c.stroke()}c.restore()}}
 else{const bb=OUT(0,.3,e),w=f<0?0:OUT(0,.35,f),gg=max(exp(-max(0,e)*1.6),f>0?exp(-f*1.1)*1.3:0);
   pancar(270,690,e,120,330,12,8);pancar(270,690,f,140,420,14,9);if(AN){angin(215,690,70,400,e,1.2,4,3);angin(215,690,60,330,f,1.35,5,40);angin(330,690,500,300,f,1.35,4,60)}adam('ad-angin',290+bb*16+w*26,L(1010,1000,bb),L(690,640,bb)*(1-.05*w),f<0?X:Y,{r:.05*bb+.09*w+sin(u*47)*.008*gg,q:.16,b:26*gg+sin(u*31)*5*gg,g:30});
      const gp=OUT(0,.28,e),n=hid(e,6,20)*.12,n2=f<0?0:hid(f,5,19)*.16,up=sin(u*3)*5;const cx=L(20,128,gp)+n2*60;bayang(270,862,230,26,.22);asap(270,668,e,74,2);asap(270,650,f,92,31);
   obj('karipap-kosong-kiri',270-cx,730+up,L(150,252,gp),-.10-.05*sin(u*2.6)-n2*.6,1+n+n2,1-n-n2);obj('karipap-kosong-kanan',270+cx,734-up,L(150,252,gp),.10+.05*sin(u*2.4)+n2*.6,1+n+n2,1-n-n2);
   for(let i=0;i<16;i++){const dd=i<8?e:f;if(dd<0||dd>1)continue;const a=-PI*rnd(i+3),v=260+240*rnd(i+8);c.fillStyle=MR;c.save();c.translate(270+cos(a)*v*dd,690+sin(a)*v*dd+520*dd*dd);c.rotate(i+dd*9);const q=5+4*rnd(i);c.beginPath();c.ellipse(0,0,q+2.5,q*.6+2.5,0,0,7);c.fill();c.fillStyle='#e9a24a';c.beginPath();c.ellipse(0,0,q,q*.6,0,0,7);c.fill();c.restore()}
   if(f<0)tulis(tl[0],150,300,68,e-.05,{r:.10,w:KR,g:5,keluar:1.15});else tulis(tl[1],262,214,92,f-.02,{r:-.05,w:KR,g:9})}
}};
SC.terbang={D:2.6,f(b){       // ---- karipap kosong terbang macam belon
 kamera(1.05,0,-14,0);latar('jalan',1.08,-2,-10);const w=LT(0,.6,u);const J=q=>{const k=cl(q/1.95),a=2.6+k*7.6,r=L(120,250,k);return[285+cos(a)*r*(1-.2*k),L(740,-130,Math.pow(k,.9))+sin(a)*r*.42]};if(u<2.1){c.lineCap='round';for(let p=0;p<2;p++){for(let j=1;j<26;j++){const q=u-j*.022;if(q<0)break;const a=J(q),b=J(q+.022);c.strokeStyle=p?KR:MR;c.lineWidth=(p?0:6)+15*(1-j/26);c.beginPath();c.moveTo(a[0],a[1]);c.lineTo(b[0],b[1]);c.stroke()}}
}
 adam('ad-hampa',262,L(1080,1010,OUT(0,.25,u)),690,.0,{q:.10,flip:0,r:-.02*sin(u*2)});
 // mata ikut: karipap berpusing keliling, tinggalkan jejak
 if(u<2.1){  const a=J(u),b=J(u+.02),g=Math.atan2(b[1]-a[1],b[0]-a[0]);obj('karipap-kosong-kiri',a[0],a[1],L(235,150,u/2)*(1+.06*sin(u*60)),g+PI,1.05,1-.06*sin(u*60))}
 tulis(b.tulis,130,236,54,u-.5,{r:-.1,w:KR,g:4,keluar:1.1});
 const r=u<1.95?1200:L(620,130,OUT(1.95,2.2,u))*(1-IN(2.36,2.55,u));iris(338,468,r);
}};
SC.isi={X:4.82,D:5.7,f(b){       // ---- Mak Teh isi sampai susah nak tutup
 const PS=[3.12,3.78,4.42,4.82];PS.forEach((a,i)=>goncang(a,i==3?9:5));const zz=L(1,1.06,E(1.2,3,u));kamera(zz,0,L(0,-12,E(1.2,3,u)),0);MJ(0);
 const dg=LT(.12,1.25,u),nk=IN(1.05,1.4,u);if(u<1.42)papan(270,L(-330,30,dg)-nk*420,296,.10*hid(u-.3,2.2,7),140);
 const n=u<1.3?'mt-lambai':u<3.0?'mt-tuang':u<5.02?'mt-tekan':'mt-lap';
 const rise=u<1.3?LT(.35,1.05,u):1;
 // pekan: badan turun, karipap melawan balik
 let tk=0,lw=0;if(u>=3){PS.forEach(a=>{const d=u-a;if(d>-.16&&d<0)lw+=sin((d+.16)/.16*PI)*.6;if(d>=0)tk+=(d<.16?1:exp(-(d-.16)*9)*cos((d-.16)*13))*(d<.05?d/.05:1)});tk=max(-.5,min(1,tk))}
 if(n=='mt-tekan'){PS.forEach(a=>pancar(272,690,u-a,190,330,12,7));meja(0)}
 else{const h=n=='mt-tuang'?500:n=='mt-lap'?478:436;adam(n,n=='mt-tuang'?300:n=='mt-lap'?270:262,L(1180,712,rise)-(n=='mt-lambai'?14*abs(sin(u*5))*cl(u-.9):0),h,n=='mt-tuang'?1.3:n=='mt-lap'?5.02:-1,{q:.10,r:n=='mt-tuang'?.03*sin(u*14):n=='mt-lambai'?.02*sin(u*9):0});meja(0)}
 // doh + inti (foto)
 if(u<3.06&&u>.5){const d=LT(.7,1.3,u);bayang(270,716,200*d,44,.30);obj('doh',270,L(500,704,OUT(.7,.92,u)),345*d,0,1,.36);
  const k=E(1.75,2.95,u);if(k>.02&&PR.timbun){bayang(270,712,125*k,30,.35);obj('inti-timbun',270,706-34*k,215*Math.pow(k,.5),0,1+.03*sin(u*30)*(1-k),L(.25,.52,k))}
  for(let i=0;i<30;i++){const a=1.42+i*.046,q=u-a;if(q<0||q>.42)continue;kentang(i,316+(rnd(i)-.5)*44-q*90+q*(rnd(i+5)-.5)*90,338+q*300+1350*q*q,40+14*rnd(i+3),i+q*9)}}
 if(u>=3.0){const d=u-3.0,sl=u>4.82,w=min(312,300*im('karipap-mentah').naturalWidth/im('karipap-mentah').naturalHeight),ty=L(1,.70,max(0,tk))*(1+.12*max(0,-tk))*(1+.05*lw),tx=1+.17*max(0,tk)-.05*max(0,-tk),bs=sl?hid(u-4.98,5,17)*.10:0;asap(272,690,d,130,7);if(sl)asap(272,720,u-4.86,120,17);bayang(272,768,185*tx,32,.42);
  const kh=w*im('karipap-mentah').naturalHeight/im('karipap-mentah').naturalWidth;c.save();c.translate(272,774);c.scale(tx-bs,(ty+bs)*1.06);obj('karipap-mentah',0,-kh/2,w,0,1,1);c.restore();
  PS.forEach((a,i)=>{for(let j=0;j<7;j++){const q=u-a;if(q<0||q>1)continue;const sd=j%2?1:-1,vx=sd*(150+190*rnd(i*9+j)),vy=-(330+260*rnd(i*9+j+4));kentang(j+i,272+sd*120+vx*q,700+vy*q+1050*q*q,34+16*rnd(j+i),j+q*11)}})
  }
 if(n=='mt-tekan'){const y=686+tk*22-lw*22;spr(n,272,y,505,{sx:1+.05*tk,sy:1-.06*tk+.05*lw,b:sin(u*44)*1.6*(tk>.3?1:0)});
  c.lineCap='round';for(let i=0;i<4;i++){const l=(u*1.9+i*.25)%1,a=-PI*(.16+.68*i/3);const x=262+cos(a)*(112+l*55),y2=300+sin(a)*(105+l*55);c.save();c.translate(x,y2);c.rotate(a+PI/2);c.scale(1-l,1-l);c.fillStyle=MR;c.beginPath();c.ellipse(0,0,9,14,0,0,7);c.fill();c.fillStyle='#bfe8ee';c.beginPath();c.ellipse(0,0,5.5,10.5,0,0,7);c.fill();c.restore()}}
 c.setTransform(2,0,0,2,0,0);if(u<.62)iris(270,440,1000*OUT(0,.62,u));
}};
SC.masak={X:2.35,D:3.3,f(b){       // ---- 6 pagi, masuk kuali
 kamera(L(1.0,1.07,E(0,3.2,u)),0,-8*E(0,3,u),0);[.62,.80,.98].forEach(a=>goncang(a,4));goncang(2.35,8);MJ(0);const kl=LT(.05,.7,u);if(b.jam!=null)jam(424,190,86*kl,b.jam,(u>.5&&u<1.5?sin(u*60)*.07:0));
 if(b.jam!=null&&u>.5&&u<1.5)pancar(424,190,(u-.5)%.34,100,140,12,5,KG);
 const lo=u-2.35,an=IN(2.12,2.33,u)-OUT(2.35,2.45,u);adam('mt-sudip',232,712+an*20,L(470,470,1),lo>0?2.35:-.3,{q:.09,r:.03*sin(u*3)-(lo>0?.05*exp(-lo*3):0)+an*.03,b:-an*14});meja(0);
 const wx=300,wy=812+an*10-(lo>0?18*exp(-lo*6)*abs(cos(lo*14)):0),h=296,w=h*im('p-kuali').naturalWidth/im('p-kuali').naturalHeight,ox=wx,oy=wy-h*.645,rx=w*.325,ry=h*.165;bayang(wx,wy-12,210,28,.35);spr('p-kuali',wx,wy,h,{});
 c.save();c.beginPath();c.rect(-100,-200,800,oy+200);c.ellipse(ox,oy,rx*1.0,ry*1.0,0,0,PI);c.lineTo(ox-rx,oy);c.closePath();c.clip('nonzero');
 const T=[.40,.58,.76];T.forEach((a,i)=>{const d=u-a;if(d<0)return;const px=ox+[-72,70,0][i],py=oy+[-6,-2,20][i];let y,m=OUT(a+.45,a+1.15,u);if(d<.22)y=L(oy-560,py,d/.22);else{const q=d-.22;y=py+30*exp(-q*5)*sin(q*13)*1.2+4*sin(u*5+i*2)}
  let sc=1,r=.12*sin(u*3+i*2)+(d<.22?-(1-d/.22)*2:0);if(i==2&&lo>0)return;if(m<1)obj('karipap-mentah',px,y,132,r,1,1,1);if(m>0)obj('karipap-1',px,y,138,r,1,1,m)});c.restore();
 T.forEach((a,i)=>{const d=u-a-.2,px=ox+[-72,70,0][i];for(let j=0;j<8;j++){if(d<0||d>.6)break;const an2=-PI*(.15+.7*rnd(i*8+j)),v=230+190*rnd(i*8+j+3),x=px+cos(an2)*v*d,y=oy+sin(an2)*v*d+700*d*d,z=(9+6*rnd(j))*(1-d/.65);c.fillStyle=MR;c.beginPath();c.arc(x,y,z+3,0,7);c.fill();c.fillStyle=b.cecair||'#f7b52c';c.beginPath();c.arc(x,y,z,0,7);c.fill()}});
 for(let i=0;i<14;i++){if(u<.7)break;const l=(u*1.7+rnd(i))%1,a=rnd(i+4)*2*PI,x=ox+cos(a)*rx*.86,y=oy+sin(a)*ry*.7-l*10;c.fillStyle='#8a4b0c';c.beginPath();c.arc(x,y,(3+6*l)*1.25,0,7);c.fill();c.fillStyle='#ffe08a';c.beginPath();c.arc(x,y,3+6*l,0,7);c.fill()}
 for(let i=0;i<4;i++){if(u<.9)break;const l=(u*.5+i/4)%1;c.save();c.globalAlpha=sin(l*PI)*.85*cl((u-.9)*3);c.lineCap='round';for(let q=0;q<2;q++){c.strokeStyle=q?KR:MR;c.lineWidth=q?7:12;c.beginPath();for(let j=0;j<=12;j++){const y=oy-40-l*120-j*6,x=ox-110+i*73+sin(j*.5+u*4+i)*11;j?c.lineTo(x,y):c.moveTo(x,y)}c.stroke()}c.restore()}
 if(lo>0){const k=lo,x=L(ox,270,cl(k/.5)),y=oy-1150*k+520*k*k,w2=138*(1+4.2*k*k);pancar(ox,oy-20,lo,60,170,10,7,KG);obj('karipap-1',x,y,w2,-k*9,1,1)}
}};
SC.hentak={X:1.32,D:3.6,f(b){       // ---- karipap Mak Teh: berat, penuh
 const tl=[].concat(b.tulis||[]),D=.34,X=1.32,e=u-X;goncang(D,17);goncang(X,13);const hk=OUT(X,X+.25,u);kamera(1.03+.03*hk,0,-14,0);latar('jalan',1.08,-10,-10);if(e>=0){c.save();sinar(270,680,u*3,.92*hk);c.restore()}
 if(e<0){const d=u-D,sq=d<0?0:hid(d,4.5,13),g=u>=1.08;const jk=IN(.9,1.06,u)-OUT(1.08,1.18,u);pancar(342,694,d,170,430,14,10,KG);asap(70,850,d,70,3);asap(480,850,d,70,13);adam(g?'ad-gigit':'ad-gembira',250,1010+(d>0?34*sq:0),690,g?1.08:-1,{q:.09,sy:1-(d>0?.17*sq:0),sx:1+(d>0?.11*sq:0),r:-.05*jk});
  const y=d<0?L(-200,694,Math.pow(cl(u/D),1.6)):g?L(650,622,OUT(1.08,1.24,u)):694+34*sq+(1-cos(0))*0;const rr=d<0?-1.2*(1-u/D):0;if(d<0){c.lineCap='round';for(let p=0;p<2;p++)for(let i=-2;i<3;i++){c.strokeStyle=p?KR:MR;c.lineWidth=p?6:11;c.beginPath();c.moveTo(342+i*46,y-110-20*abs(i));c.lineTo(342+i*46,y-260-40*(i&1));c.stroke()}}
  obj('karipap-1',g?298:342,y,g?242:286,rr-.05,1+(d>0?.14*sq:-.05),1-(d>0?.16*sq:-.08));tulis(tl[0],270,190,92,d-.02,{r:-.07,g:10,keluar:.62})}
 else{pancar(270,690,e,120,420,16,10);adam('ad-kunyah',270,L(1010,960,OUT(0,.3,e)),L(690,640,OUT(0,.3,e)),X,{q:.15,g:20,sy:1+.012*sin(u*17),r:.03*sin(u*4)});
  const g=OUT(0,.3,e),n=hid(e,6,20)*.14,m=im('karipap-2'),W=m.naturalWidth,Hh=m.naturalHeight,up=sin(u*3)*5;bayang(270,862,235,26,.30);asap(270,670,e,80,5);
  for(let i=0;i<26;i++){const a=-PI*(.04+.92*rnd(i+2)),v=330+430*rnd(i+12),q=e;if(q>1.5)break;const z=44+30*rnd(i+5);kentang(i,270+cos(a)*v*q,670+sin(a)*v*q*1.12+640*q*q,z,i+q*(5+4*rnd(i)))}
  const bh=(k,x,y,w,r)=>{const sw=W/2,h=w*Hh/sw;c.save();c.translate(x,y);c.rotate(r);c.scale(1+n,1-n);c.drawImage(m,k*sw,0,sw,Hh,-w/2,-h/2,w,h);c.restore()};bh(0,270-L(40,130,g),735+up,L(170,262,g),-.08-.03*sin(u*2.6));bh(1,270+L(40,130,g),738-up,L(170,262,g),.08+.03*sin(u*2.4));
  for(let i=0;i<9;i++){const q=(e*.75+rnd(i))%1;kentang(i+3,60+rnd(i+9)*420,-40+q*1050,30+18*rnd(i),i+q*6)}
  for(let i=0;i<4;i++){const l=(u*.8+i/4)%1,x=270+(i<2?-1:1)*(150+i%2*36),y=430-l*90;c.save();c.translate(x,y);c.scale(sin(l*PI)*1.1,sin(l*PI)*1.1);c.rotate(sin(u*3+i)*.3);for(let p=0;p<2;p++){c.fillStyle=p?'#e5484a':MR;const q=p?1:1.38;c.beginPath();c.moveTo(0,13*q);c.bezierCurveTo(-26*q,-5*q,-12*q,-22*q,0,-8*q);c.bezierCurveTo(12*q,-22*q,26*q,-5*q,0,13*q);c.fill()}c.restore()}
  tulis(tl[1],270,166,104,e-.05,{r:-.05,g:8})}
}};
SC.habis={X:3.05,D:4.4,f(b){       // ---- pukul 6, pukul 9 dah habis
 const HB=3.05,d=u-HB;goncang(HB,12);kamera(L(1,1.05,E(0,3,u)),0,-10*E(0,3,u),0);const h0=b.dari,h1=b.ke<b.dari?b.ke+12:b.ke,hr=u<.8?h0:u<HB?L(h0,h1,E(.8,2.75,u)):h1;MJ(0);const sg=E(1.0,2.6,u);if(sg>0){c.save();c.globalAlpha=sg;latar('siang',1.1,0,-46.5);c.restore()}
 const p=LT(.05,.6,u);jam(270,150,108*p*(1+(u>.8&&u<2.8?.025*sin(u*34):0)),hr,u>.8&&u<2.8?.05*sin(u*30):0);const hb=d>=0;adam(hb?'mt-tunjuk':'mt-lambai',hb?L(268,352,OUT(0,.25,d)):268,712,440,hb?HB:-1,{q:.10,flip:0,r:.02*sin(u*8)});
 const ah=d>.12;if(ah){const k=OUT(.12,.42,d);spr('ad-hampa',L(-190,112,k),L(760,724,k),400,{flip:1,r:.05*hid(d-.4,4,12),b:-20*hid(d-.4,4,12)})}
 meja(0);if(sg>0){c.save();c.beginPath();c.rect(-60,614,660,500);c.clip();c.globalAlpha=sg;latar('siang',1.1,0,-46.5);c.restore()}const wd=500,h=wd*im('p-dulang').naturalHeight/im('p-dulang').naturalWidth;bayang(270,800,250,36,.4);const bn=u>.8&&u<2.9?3*abs(sin(u*22)):0;spr('p-dulang',270,816-bn,h,{sy:1+(d>0?.06*hid(d,6,18):0)});
 const od=[4,9,0,6,2,8,5,10,1,7,3];let id=0;const BR=[[3,-50],[4,2],[4,58]];BR.forEach(([n,dy],q)=>{for(let j=0;j<n;j++){const me=id++,i=od.indexOf(me),a=.95+i*.185,k=u-a,x=270+(j-(n-1)/2)*(q==0?98:q==1?96:92),y=688+dy;const e=LT(.05+me*.03,.5+me*.03,u);if(e<=0)continue;if(k<0){bayang(x,y+26,52*e,13,.35);obj('karipap-1',x,y-bn*1.4,108*e,.05*sin(me*5),1,1)}else if(k<.5){const sd=me%2?1:-1,q2=k<.08?-k*60:0;const xx=x+sd*(k<.08?q2:Math.pow((k-.08),1.5)*1900),yy=y-(k<.08?0:(k-.08)*560);if(k>.1){c.lineCap='round';for(let pp=0;pp<2;pp++){c.strokeStyle=pp?KR:MR;c.lineWidth=pp?5:10;for(let z=-1;z<2;z++){c.beginPath();c.moveTo(xx-sd*70,yy+z*20+18);c.lineTo(xx-sd*150,yy+z*20+60);c.stroke()}}}obj('karipap-1',xx,yy,108,sd*k*3,1,1);asap(x,y+6,k-.06,34,me)}}});
 if(hb)tulis(b.tulis,290,730,112,d-.02,{r:-.06,g:9});
}};
SC.penutup={f(b){// ---- jenama dan tawaran
 kamera(1,0,0,0);latar('jalan',1.12,-10,-30+u*2);c.fillStyle='rgba(255,236,190,.22)';c.fillRect(0,0,540,960);const q=LT(.05,1.1,u);papan(270,L(-330,52,q),288,.10*hid(u-.3,2.2,7)+.008*sin(u*2),150);
 const a=LT(.45,1.15,u),bz=LT(.6,1.3,u);adam('mt-tunjuk',L(-240,142,a),618,340,-1,{flip:1,r:.018*sin(u*3.2)});adam('ad-sorak',L(780,402,bz),618-16*abs(sin(u*4.6))*cl(u-1.2),318,-1,{r:.02*sin(u*4.6)});
 // kaunter gerai
 const kn1=WR.aksen,kn2=campur(kn1,'#000000',.08),kn3=campur(kn1,'#000000',.22);const ky=L(400,0,OUT(0,.4,u));c.save();c.translate(0,ky);c.fillStyle=MR;c.fillRect(-10,582,560,400);c.fillStyle='#fbe9c4';c.fillRect(-10,587,560,150);c.fillStyle=MR;c.fillRect(-10,737,560,5);for(let i=0;i<10;i++){c.fillStyle=i%2?kn2:kn1;c.fillRect(i*54,742,54,300)}for(let i=0;i<=10;i++){c.fillStyle=kn3;c.fillRect(i*54-1.5,742,3,300)}c.restore();
 const wd=430,h=wd*im('p-dulang').naturalHeight/im('p-dulang').naturalWidth,tr=LT(.3,.9,u);bayang(270,722,220*tr,24,.35);c.save();c.translate(270,730);c.scale(tr,tr);spr('p-dulang',0,0,h,{});c.restore();
 const KP=[[-92,-46],[0,-60],[92,-46],[-54,2],[54,2],[0,-112]];[1,0,2,5,3,4].forEach((m,i)=>{const[x,y]=KP[m],k=u-.7-i*.09;if(k<0)return;const f=min(1,k/.2),w=hid(k-.2,8,22)*(k>.2?1:0);obj('karipap-1',270+x,L(y+100,y+640,f*f),150,.06*sin(m*4)+(1-f)*2,1+.14*w,1-.14*w)});
}};

async function lukis(t,i,b){c.setTransform(2,0,0,2,0,0);c.globalAlpha=1;c.filter='none';c.clearRect(0,0,540,960);c.save();SC[b.jenis].f(b);c.restore();const p=b.jenis=='penutup',tx=[].concat(b.teks||[]);
 [['hg',b.tawaran,1.25,40],['kp90',tx.join(' '),1.7,30],['zc',b.butang,2.15,120]].forEach(([id,s,a,dy])=>{const e=document.getElementById(id);if(!p||!s){e.style.opacity=0;return}if(e.textContent!=s){e.textContent=s;let f=id=='hg'?58:id=='zc'?25:30;do{e.style.fontSize=f+'px';f--}while(e.scrollWidth>e.clientWidth+1&&f>14)}const k=LT(a,a+.7,u);e.style.opacity=u>a?1:0;e.style.transform=`translateY(${(1-k)*dy}px) scale(${(.7+.3*k)*(id=='zc'?1+.018*sin(max(0,u-2.8)*5):1)})`})}
{const e=document.createElement('style');e.textContent=`.kap,.kp{color:${KR};-webkit-text-stroke:11px ${MR}}#hg{color:${KG}}#zc{background:${KG};border:4px solid ${MR};color:${kon(MR,KG,4.5)};box-shadow:0 6px 0 ${MR}}`;document.head.append(e)}
"""
