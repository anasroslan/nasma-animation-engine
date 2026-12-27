# PHOTO PUSH-IN + CRUMB BURST + WORD RISE. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
import pathlib
JENIS = ["foto", "buka", "habis", "penutup"]
FAMILI = ["Poppins:wght@700;800"]; FON = ["800 20px Poppins"]
CSS = ".kap{display:none}"
HTML = '<canvas id="cv" width="1080" height="1920"></canvas>'
SINI = pathlib.Path(__file__).parent
def sedia(t):
    """Cecair menggelegak: 18 gambar berulang dibuat dari satu foto."""
    import cv2, numpy as np, hashlib
    o = {}
    for x in t.BABAK:
        g = x.get("gelora")
        if not g: continue
        f = (SINI/x["foto"]).resolve(); d = SINI/"_kerja"/("gelora-"+hashlib.md5(f"{f}{f.stat().st_mtime}{g}".encode()).hexdigest()[:8])
        if not (d/"17.jpg").exists():
            d.mkdir(parents=True, exist_ok=True); im = cv2.imdecode(np.fromfile(str(f), np.uint8), cv2.IMREAD_COLOR); s = min(1, 1296/im.shape[1]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); h, w = im.shape[:2]; hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); R = np.random.default_rng(3)
            m = np.zeros((h, w), np.float32); cx, cy = g["tengah"]; rx, ry = g["besar"]; cv2.ellipse(m, (int(cx*w), int(cy*h)), (int(rx*w), int(ry*h)), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 16)
            if g.get("kekal"):      # warna produk (hue 0 hingga 180) tak ikut bergerak
                a, b = g["kekal"]; e = ((hsv[..., 0] < b) & (hsv[..., 0] > a) & (hsv[..., 1] > 95) & (hsv[..., 2] > 125)).astype(np.uint8); e = cv2.morphologyEx(e, cv2.MORPH_OPEN, np.ones((13, 13), np.uint8)); e = cv2.morphologyEx(e, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8)); m = m*np.clip(1-1.15*cv2.GaussianBlur(cv2.dilate(e, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 6), 0, 1)
            yy, xx = np.mgrid[:h, :w].astype(np.float32); ph = [cv2.GaussianBlur(R.normal(size=(h, w)).astype(np.float32), (0, 0), q) for q in (9, 9, 14, 14)]; ph = [p/p.std() for p in ph]
            for k in range(18):
                a = 2*np.pi*k/18; dx = (np.sin(a)*ph[0]+np.cos(a)*ph[1])*6*m; dy = (np.sin(2*a)*ph[2]+np.cos(a)*ph[3])*6*m; q = cv2.remap(im, (xx+dx).astype(np.float32), (yy+dy).astype(np.float32), cv2.INTER_LINEAR).astype(np.float32); v = np.clip(q.mean(2)-120, 0, 135)/135*m*(.35+.35*np.sin(a+ph[0]*2.2)); cv2.imencode(".jpg", np.clip(q*(1+v[..., None]), 0, 255).astype(np.uint8), [1, 88])[1].tofile(str(d/f"{k:02d}.jpg"))
        o.update({f"{x['foto']}#{k}": d/f"{k:02d}.jpg" for k in range(18)})
    return o
def bunyi(t):
    o = []; b = t.BABAK
    for i, x in enumerate(b):
        m = x["mula"]; z = b[i+1]["mula"] if i+1 < len(b) else t.PANJANG; h = x.get("tumpu"); j = x["jenis"]; ks = x.get("kesan", [])
        if j == "foto" and "serdak" in ks: o += [(m, "cop", .5), (m, "desir", .9)]
        if j == "foto" and x.get("gelora"): o += [(m+.7*k, "desir", .5) for k in range(int((z-m)/.7))]
        if j == "buka": o += [(h or m+1.1, "cop", .7), (h or m+1.1, "desir", 1)]
        if j == "habis": o += [(m+((h or z)-m)*(.38+.05*k), "tick", .6) for k in range(12)]+[(h or z-.8, "ding", .4)]
        if j == "penutup": o += [(m+.1, "kertas", .4), (m+1.5, "pop", .5), (m+2.1, "ding", .4)]
    return o
JS = r"""
const cv=document.getElementById('cv'),c=cv.getContext('2d'),PI=Math.PI,sin=Math.sin,cos=Math.cos,exp=Math.exp,min=Math.min,max=Math.max,fl=Math.floor;
const cl=x=>min(1,max(0,x)),L=(a,b,k)=>a+(b-a)*k,E=(a,b,t)=>{const k=cl((t-a)/(b-a));return k*k*(3-2*k)},OUT=(a,b,t)=>1-Math.pow(1-cl((t-a)/(b-a)),4);
const W=T.WARNA,KR=W.cerah,KG=W.kuat,GL=_hx(W.gelap),gl=a=>`rgba(${GL.map(v=>Math.round(v*.35))},${a})`,HT='#1c0a04';
const mk=(w,h)=>{const q=document.createElement('canvas');q.width=w;q.height=h;return[q,q.getContext('2d')]};
// foto dipegang tangan: titik tumpuan (x,y) dalam foto, zum z, goyang halus. Foto apa-apa saiz dipotong tegak
function foto(im,fx,fy,z,o){o=o||{};const iw=im.naturalWidth,ih=im.naturalHeight,s=max(540/iw,960/ih),h=o.h===undefined?1:o.h,dx=(sin(TT*1.7)+sin(TT*2.9+1))*1.3*h,dy=(sin(TT*1.3+2)+sin(TT*3.3))*1.5*h,w=iw*s*z,H=ih*s*z;let x=270-fx*w+dx,y=480-fy*H+dy;const p=z<1.012?0:4;x=min(p,max(540-w-p,x));y=min(p,max(960-H-p,y));if(z<1.012){x=min(0,max(540-w,x));y=min(0,max(960-H,y))}c.save();if(o.a!==undefined)c.globalAlpha=o.a;if(o.f)c.filter=o.f;c.drawImage(im,x,y,w,H);c.restore();return[x,y,w,H]}
const [as,ax]=mk(200,200);{const g=ax.createRadialGradient(100,100,0,100,100,100);g.addColorStop(0,'rgba(255,250,240,.20)');g.addColorStop(.5,'rgba(255,250,240,.07)');g.addColorStop(1,'rgba(255,250,240,0)');ax.fillStyle=g;ax.fillRect(0,0,200,200)}
const wap=(X,Y,w,tg,k,n)=>{c.save();c.globalCompositeOperation='screen';for(let i=0;i<n;i++){const l=(TT*(.22+.12*rnd(i))+rnd(i+5))%1,x=X+(rnd(i+2)-.5)*w+sin(l*5+i*2+TT*.8)*26*l,y=Y-l*tg,s=60+150*l;c.globalAlpha=k*sin(l*PI);c.save();c.translate(x,y);c.rotate(i+TT*.3);c.scale(.55,1.25);c.drawImage(as,-s/2,-s/2,s,s);c.restore()}c.restore()};
const SD=T.SERDAK||['#d9953f','#f0c070','#b36f24','#e8ad55'];
const serdak=(e,X,Y,n,v)=>{if(e<0||e>.95)return;for(let i=0;i<n;i++){const a=-PI*(-.15+1.3*rnd(i)),q=v*(.25+.9*rnd(i+7)),x=X+cos(a)*q*e,y=Y+sin(a)*q*e+1000*e*e,s=(2+6*rnd(i+3));c.save();c.translate(x,y);c.rotate(i+e*(6+9*rnd(i)));c.fillStyle=SD[i%SD.length];c.shadowColor='rgba(40,15,0,.5)';c.shadowBlur=3;c.beginPath();c.moveTo(-s,-s*.5);c.lineTo(s*.8,-s*.7);c.lineTo(s,s*.4);c.lineTo(-s*.4,s*.7);c.closePath();c.fill();c.restore()}};
const gelap=(at,k)=>{const y=at=='atas'?0:960,g=c.createLinearGradient(0,y,0,at=='atas'?380:560);g.addColorStop(0,gl(min(1,.80*k)));g.addColorStop(.55,gl(min(1,.45*k)));g.addColorStop(1,gl(0));c.fillStyle=g;c.fillRect(0,at=='atas'?0:560,540,400)};
// ayat: satu perkataan naik satu masa. *bintang* jadi warna kuat
const ayat=(s,Y,f,a,col,o)=>{if(!s||u<a)return;o=o||{};const kk=o.keluar?1-E(o.keluar,o.keluar+.18,u):1;if(kk<=0)return;c.save();const Q=s.split(' ').map(q=>[q.replace(/\*/g,''),q.includes('*')]);let w,tot,sp;for(;;f--){c.font=`800 ${f}px Poppins`;w=Q.map(q=>c.measureText(q[0]).width);sp=f*.27;tot=w.reduce((p,q)=>p+q,0)+sp*(Q.length-1);if(tot<492||f<20)break}let x=270-tot/2;c.textAlign='left';Q.forEach(([q,kt],i)=>{const b=a+i*(o.d||.09),k=OUT(b,b+.4,u);c.save();c.beginPath();c.rect(0,Y-f*1.05,540,f*1.4);c.clip();c.globalAlpha=k*kk;c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=14;c.shadowOffsetY=3;c.fillStyle=kon(kt?KG:(col||KR),HT,4.5);c.fillText(q,x,Y+(1-k)*f);c.restore();x+=w[i]+sp});c.restore()};
const tulis=(b,a2)=>{const t=[].concat(b.teks||[]);if(!t[0])return;gelap('bawah',1.05);if(!t[1])ayat(t[0],820,66,.2);else if(b.ganti){ayat(t[0],806,60,.25,KR,{keluar:a2-.2});ayat(t[1],806,60,a2)}else{ayat(t[0],770,58,b.jenis=='buka'?.1:.08);ayat(t[1],850,74,a2,KG)}};
const amb=async(p,s)=>KLIP[p]?await klip(p,s):IM(p),pt=(a,d)=>a||d;
SC.foto={async f(b){const ks=b.kesan||[],k=u/DR,e=E(0,DR,u),A=pt(b.dari,[.5,.5,1.05]),Z=pt(b.ke,[A[0],A[1],A[2]*1.18]),h=ks.includes('hentak')?1+.11*exp(-u*9):1;const im=b.gelora?IM(b.foto+'#'+fl(TT*15)%18):await amb(b.foto,(b.klip_mula||0)+u),o={};if(ks.includes('kelabu')){const q=E(.1,1.2,u);o.f=`saturate(${L(.9,.25,q)}) brightness(${L(1,.68,q)})`}const R=foto(im,L(A[0],Z[0],k),L(A[1],Z[1],k),L(A[2],Z[2],e)*h,o),X=R[0]+R[2]*(b.pusat?b.pusat[0]:.5),Y=R[1]+R[3]*(b.pusat?b.pusat[1]:.48);if(ks.includes('wap'))wap(X,Y,b.gelora?330:150,b.gelora?420:260,b.gelora?1:.7,b.gelora?26:13);if(ks.includes('serdak'))serdak(u,X,Y,38,480);tulis(b,b.tumpu!=null?b.tumpu-b.mula:.62)}};
// dua foto, orang dan sudut sama. Bertukar pada tumpu
SC.buka={X:1.1,D:3.1,async f(b){const X=1.1,e=u-X,A=pt(b.dari,[.5,.46,1.22]);if(e<0)foto(await amb(b.foto,u),A[0],A[1],L(A[2],A[2]*1.1,E(0,X,u)));else{const R=foto(await amb(b.foto2,e),A[0],A[1],L(A[2]*1.16,A[2]*1.4,E(0,DR-X,e))*(1+.12*exp(-e*9))),x=R[0]+R[2]*(b.pusat?b.pusat[0]:.5),y=R[1]+R[3]*(b.pusat?b.pusat[1]:.46);const ks=b.kesan||['serdak','wap'];if(ks.includes('wap'))wap(x,y,130,330,1.1,18);if(ks.includes('serdak'))serdak(e,x,y,34,520)}tulis(b,X+.35)}};
// foto penuh dan foto kosong dari sudut yang sama. Barang hilang satu-satu ikut petak
SC.habis={X:2.75,D:4.0,async f(b){const a0=1.0,a1=2.75,k=u/DR,[N,M]=b.susun||[3,4],q=b.kawasan||[.05,.1,.95,.9],n=N*M,im=IM(b.penuh),[x,y,w,h]=foto(IM(b.kosong),.5,.5,L(1.0,1.05,k));const iw=im.naturalWidth,ih=im.naturalHeight;for(let i=0;i<n;i++){const od=(i*5+3)%n,s=a0+.05+(n%5?od:((i*7+3)%n))/n*(a1-a0-.1),al=1-cl((u-s)/.09);if(al<=0)continue;const X0=i%N?q[0]+(i%N)*(q[2]-q[0])/N:0,X1=i%N<N-1?q[0]+(i%N+1)*(q[2]-q[0])/N:1,r=fl(i/N),Y0=r?q[1]+r*(q[3]-q[1])/M:0,Y1=r<M-1?q[1]+(r+1)*(q[3]-q[1])/M:1;c.save();c.globalAlpha=al;c.drawImage(im,X0*iw,Y0*ih,(X1-X0)*iw,(Y1-Y0)*ih,x+X0*w,y+Y0*h,(X1-X0)*w+.4,(Y1-Y0)*h+.4);c.restore()}
 gelap('atas',1);gelap('bawah',1.1);if(b.kira){const[p,z]=b.kira,mt=s=>{const m=String(s).split(':');return m.length>1?+m[0]*60+ +m[1]:+s},jm=String(p).includes(':'),v=Math.round(L(mt(p),mt(z),E(a0,a1,u))/(jm?5:1))*(jm?5:1),s=jm?`${fl(v/60)}:${String(v%60).padStart(2,'0')}`:v+(b.unit?' '+b.unit:''),P=OUT(.1,.5,u);c.save();c.globalAlpha=P;c.translate(270,92);const pu=1+.08*exp(-max(0,u-a1)*8)*(u>a1?1:0);c.scale(pu,pu);c.textAlign='center';c.font='800 68px Poppins';const wd=max(300,c.measureText(s).width+60);c.fillStyle=gl(.78);c.beginPath();c.roundRect(-wd/2,-54,wd,108,24);c.fill();c.fillStyle=kon(u>a1?KG:KR,HT,4.5);c.fillText(s,0,24);c.restore()}
 const t=[].concat(b.teks||[]),t2=[].concat(b.teks2||[]);if(u<a1+.05||!t2[0])ayat(t[0],850,55,.25);else{ayat(t2[0],t2[1]?790:850,62,a1+.08);ayat(t2[1],866,72,a1+.25,KG)}}};
let kb=null;SC.penutup={f(b){const im=IM(b.gambar);if(!kb){const[q,x]=mk(540,960);x.filter='blur(14px) brightness(.42) saturate(1.1)';const s=max(660/im.naturalWidth,1173/im.naturalHeight);x.drawImage(im,270-im.naturalWidth*s/2,480-im.naturalHeight*s/2,im.naturalWidth*s,im.naturalHeight*s);kb=q}c.drawImage(kb,0,0,540,960);const p=OUT(0,.55,u);c.save();c.translate(0,(1-p)*80);c.globalAlpha=p;c.fillStyle=KR;c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=30;c.beginPath();c.roundRect(36,60,468,840,30);c.fill();c.shadowBlur=0;
 if(T.LOGO){const l=IM(T.LOGO);let w=214,h=w*l.naturalHeight/l.naturalWidth;if(h>158){h=158;w=h*l.naturalWidth/l.naturalHeight}c.drawImage(l,270-w/2,152-h/2,w,h)}else{c.fillStyle=kon(W.gelap,KR,4.5);c.textAlign='center';let f=52;do{c.font=`800 ${f}px Poppins`;f--}while(c.measureText(T.JENAMA).width>410);c.fillText(T.JENAMA,270,168)}
 c.save();c.beginPath();c.roundRect(60,250,420,268,20);c.clip();const z=L(1.0,1.10,u/5),F=b.tumpuan||[.5,.475],s=max(420/im.naturalWidth,268/im.naturalHeight)*1.12*z,w=im.naturalWidth*s,h=im.naturalHeight*s;c.drawImage(im,min(60,max(480-w,270-w*F[0])),min(250,max(518-h,384-h*F[1])),w,h);if(b.wap)wap(280,390,110,200,1,14);c.restore();c.restore();
 const y=(s,Y,f,a,col)=>{if(!s||u<a)return;const q=OUT(a,a+.4,u);c.save();c.globalAlpha=q;c.textAlign='center';c.fillStyle=kon(col,KR,4);do{c.font=`800 ${f}px Poppins`;f--}while(c.measureText(s).width>420);c.fillText(s,270,Y+(1-q)*24);c.restore()},t=[].concat(b.teks||[]);y(t[0],574,40,.7,W.gelap);y(t[1],624,48,.95,W.aksen);
 const ko=(s,a,Y,w,h,bg,f0,fc,pl)=>{const q=OUT(a,a+.4,u);if(q<=0||!s)return;c.save();c.globalAlpha=q;c.translate(270,Y);const v=(.85+.15*q)*pl;c.scale(v,v);c.fillStyle=bg;c.beginPath();c.roundRect(-w/2,-h/2,w,h,18);c.fill();c.fillStyle=kon(fc,bg,4.5);c.textAlign='center';let f=f0;do{c.font=`800 ${f}px Poppins`;f--}while(c.measureText(s).width>w-30);c.fillText(s,0,f*.36);c.restore()};ko(b.tawaran,1.5,712,340,92,KG,46,W.gelap,1);ko(b.butang,2.1,b.tawaran?824:760,420,78,W.aksen,24,KR,1+.018*max(0,sin((u-2.6)*4.2))*(u>2.6?1:0))}};
async function lukis(t,i,b){c.setTransform(2,0,0,2,0,0);c.globalAlpha=1;c.save();await SC[b.jenis].f(b);c.restore();for(let q=1;q<B.length;q++){if(B[q].kesan&&B[q].kesan.includes('hentak'))continue;const d=Math.abs(t-B[q].mula);if(d<.16){c.fillStyle=gl(1-d/.16);c.fillRect(0,0,540,960)}}}
"""
