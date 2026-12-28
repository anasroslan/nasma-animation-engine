# 3D PHONE SCROLL + BUBBLE MORPH + PAGE ASSEMBLE. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
import json, html as H, pathlib, re
import numpy as np
import warna, skrin, wasap
SINI = pathlib.Path(__file__).parent
_ = lambda s: H.escape(str(s)).replace("\n", "<br>")
URI = lambda f: (SINI / f).resolve().as_uri()
W0, H0 = 382, 828                                   # saiz phone dalam bingkai 540 x 960
JENIS = {"notis", "senarai", "chat", "page", "bina", "foto", "penutup"}
LAPOR = []                                          # (babak, tulisan, kontra)
CSS = r"""*{box-sizing:border-box;margin:0;padding:0}html,body{width:540px;height:960px;overflow:hidden;background:#000}body{font-family:Poppins}.a{position:absolute}
.bk{position:absolute;inset:0;display:none;overflow:hidden}.km{position:absolute;left:0;top:0;width:540px;height:960px;transform-origin:0 0;will-change:transform}.km canvas{position:absolute;inset:0;width:540px;height:960px}
.ds{left:0;top:0;width:382px;height:800px;border-radius:46px;overflow:hidden;transform-origin:0 0}
.ls{inset:0;background:linear-gradient(160deg,var(--gelap),var(--jenama) 55%,var(--aksen));color:#fff}.nk{left:14px;right:14px;top:300px;height:104px;border-radius:26px;background:#fffffff0;color:#111}
.ap{position:absolute;left:18px;top:50%;width:62px;height:62px;margin-top:-31px}.nk b{position:absolute;left:96px;right:12px;top:18px;font:700 25px/34px Inter;white-space:nowrap}.nk span{position:absolute;left:96px;right:12px;top:52px;font:500 23px/32px Inter;white-space:nowrap}
.nf{left:35px;width:470px;height:112px;border-radius:30px;background:#fffffff5;box-shadow:0 24px 60px #0007;color:#111;z-index:30}.nf .ap{left:22px;width:68px;height:68px;margin-top:-34px}.nf b{position:absolute;left:108px;width:225px;top:20px;font:700 27px/36px Inter;white-space:nowrap}.nf span{position:absolute;left:108px;right:20px;top:56px;font:500 27px/36px Inter;white-space:nowrap}.nf em{position:absolute;right:22px;top:22px;font:500 18px/30px Inter;color:#6a6f75}
.lg{z-index:29;width:108px;height:108px;margin:-54px 0 0 -54px;border-radius:54px;background:#25d366;color:#06331a;font:800 58px/98px Inter;text-align:center;border:5px solid #fff;box-shadow:0 14px 34px #0008;display:none}
.phn{left:79px;top:92px;width:382px;height:828px;border-radius:60px;box-shadow:0 34px 80px #000b,0 6px 18px #0007;transform-origin:50% 0;z-index:20;opacity:0}.skr{inset:0;border-radius:52px;overflow:hidden;background:#0a0b0b}.frm{left:-18.67px;top:-18.67px;width:419.6px;height:865.9px;z-index:9;max-width:none}.sc{left:0;top:50px;width:382px;transform-origin:0 0;will-change:transform}
.jm{position:absolute;left:30px;top:13px;font:600 20px/26px Inter}
.ai{inset:0;background:var(--page)}.at{left:14px;right:14px;top:230px;text-align:center;font:700 31px/40px Poppins;color:#2b1a14}.kt{left:18px;right:18px;top:310px;height:262px;border-radius:30px;background:#fff;box-shadow:0 10px 30px #0002,inset 0 0 0 1.5px #0002;padding:24px;font:500 25px/34px Inter;color:#22201e}.kt i{display:inline-block;width:3px;height:27px;background:var(--jenama);vertical-align:-5px;margin-left:2px}.hn{right:36px;top:506px;width:50px;height:50px;border-radius:25px;background:var(--jenama);padding:12px}.tt{left:0;right:0;top:610px;text-align:center}.tt s{display:inline-block;width:16px;height:16px;border-radius:8px;background:var(--jenama);margin:0 5px}
.pg{inset:0;background:var(--page);overflow:hidden}.hr{left:0;right:0;top:0;height:312px;background:linear-gradient(160deg,var(--jenama),var(--gelap));color:var(--atas)}.h1{left:24px;top:58px;width:206px;height:134px;display:flex;align-items:center;font:800 39px/1.1 Poppins;letter-spacing:-.02em}.h2{left:24px;top:198px;width:206px;font:500 17px/24px Poppins}.h3{left:24px;top:254px;font:800 32px/40px Poppins;color:var(--harga);white-space:nowrap}.h3 small{font:600 17px Poppins;color:var(--atas)}
.bl{left:20px;right:20px;top:718px;height:70px;border-radius:35px;background:var(--jenama);color:var(--atas);font:800 28px/70px Poppins;text-align:center;box-shadow:0 10px 24px #0004;white-space:nowrap}
.pr{left:226px;top:56px;width:146px;height:242px;display:flex;align-items:center;justify-content:center}.pr img{max-width:100%;max-height:100%;filter:drop-shadow(0 12px 12px #0008)}
.ov{left:79px;top:92px;width:382px;height:828px;transform-origin:50% 0;z-index:21;opacity:0}.qz{overflow:hidden;display:none;width:420px;height:112px}.qa{inset:0;display:flex;align-items:center;justify-content:center;font:600 31px Inter;color:#111b21;white-space:nowrap}
.qb{left:20px;right:16px;top:5px;bottom:5px;display:flex;flex-direction:column;justify-content:center;color:#2a2320;font-size:20px}.qb.ad{right:88px}.qb b{font:800 1.2em/1.33 Poppins;color:var(--tajuk);white-space:nowrap}.qb i{font:500 1em/1.35 Poppins;font-style:normal}.qb div{display:flex;align-items:center;gap:3px;margin-top:4px}.qb div i{margin-left:12px;white-space:nowrap}.qb table{width:100%;border-collapse:collapse;font:500 1em/1.5 Poppins}.qb th{text-align:right;font-weight:800}.qg{z-index:6;opacity:0;object-fit:contain}
.pa,.pb{left:24px;right:24px;text-align:center;color:#fff;font-family:Poppins;font-weight:800;text-shadow:0 3px 22px #0009,0 1px 4px #000b;z-index:40;opacity:0}.pa{top:60px;font-size:43px;line-height:52px;letter-spacing:-.02em}.pb{top:796px;font-size:40px;line-height:52px}.pc{left:80px;width:380px;height:82px;top:854px;border-radius:41px;background:var(--aksen);color:var(--aksen2);font:800 32px/82px Poppins;text-align:center;box-shadow:0 18px 40px #0007;z-index:40;opacity:0;white-space:nowrap}
.kp{position:absolute;left:0;right:0;bottom:46px;text-align:center;padding:0 30px;z-index:60;font:800 34px/54px Poppins;text-wrap:balance;display:none}.kp span{padding:4px 15px;border-radius:12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}"""
JS = r"""
const $$=(s,e=document)=>[...e.querySelectorAll(s)],cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),SP=(a,t,f=9,d=7)=>t<a?0:1-Math.exp(-d*(t-a))*Math.cos(f*(t-a)),SM=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},L=(a,b,k)=>a+(b-a)*k,vis=(e,b)=>{e.style.display=b?'block':'none'},pad=n=>String(n).padStart(4,'0'),kini=(s,t)=>s.filter(x=>t>=x[0]).pop()||s[0];
const IM=new Map(),im=async u=>{if(IM.has(u))return IM.get(u);const i=new Image();i.src=u;await i.decode();IM.set(u,i);if(IM.size>10)IM.delete(IM.keys().next().value);return i};
// skrin phone dalam foto: 4 bucu -> matrix3d
function petak(e,w,h,q){const [a,b,c,d]=q,dx1=b[0]-c[0],dx2=d[0]-c[0],dx3=a[0]-b[0]+c[0]-d[0],dy1=b[1]-c[1],dy2=d[1]-c[1],dy3=a[1]-b[1]+c[1]-d[1],D=dx1*dy2-dx2*dy1,g=(dx3*dy2-dx2*dy3)/D,i=(dx1*dy3-dx3*dy1)/D;
 const m=[(b[0]-a[0]+g*b[0])/w,(b[1]-a[1]+g*b[1])/w,0,g/w,(d[0]-a[0]+i*d[0])/h,(d[1]-a[1]+i*d[1])/h,0,i/h,0,0,1,0,a[0],a[1],0,1];e.style.transform=`matrix3d(${m.map(v=>v.toFixed(9)).join()})`}
// kamera atas foto: [saat, x, y, zum, y skrin]. Titik (x, y) foto duduk di (270, y skrin)
const kamera=(K,t)=>{let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const a=K[i],b=K[i+1]||a,k=a==b?0:SM(a[0],b[0],t);return [L(a[1],b[1],k),L(a[2],b[2],k),a[3]*Math.pow(b[3]/a[3],k),L(a[4],b[4],k)]};
const letak=(x,y,z,sy)=>[Math.min(-3,Math.max(543-540*z,270-x*z)),Math.min(-3,Math.max(963-960*z,sy-y*z))];
const buih=(e,a,t,kanan,dulu)=>{const k=dulu?1:SP(a,t,9,10);e.style.opacity=dulu?1:cl((t-a)/.1);e.style.transformOrigin=kanan?'100% 100%':'0 100%';e.style.transform=`scale(${.6+.4*k})`};
// phone keluar dari satu titik dalam foto, berpusing dan duduk di tempat dia
const naik=(e,a,t,x,y,z,r,kel,A)=>{const k=1-Math.pow(1-cl((t-a)/1.0),3);e.style.opacity=cl((t-a)/.15)*(1-kel);e.style.transform=`translate(${L(A[0]-270,x,k)+(Math.sign(x)||0)*kel*330}px,${L(A[1]-191,y,k)-Math.sin(k*Math.PI)*36+(x?0:kel*70)}px) scale(${L(.24,z,k)}) perspective(1300px) rotateX(${(1-k)*46}deg) rotateY(${r*k}deg) rotateZ(${(1-k)*A[2]}deg)`};
const skrol=(e,S,u)=>{const c=e.querySelector('.sc'),w=1.9,g=1.2,had=Math.max(0,c.offsetHeight-778);let y=Math.min(had,S[0]);for(let i=1;i<S.length;i++)y=L(y,Math.min(had,S[i]),SM(w*i-g/2+.1,w*i+g/2+.1,u));c.style.transform=`translateY(${-y}px)`};
const isiJam=(e,s)=>$$('.jm',e).forEach(x=>x.textContent=s);
const ISI={
 foto(){},
 notis(b,e,t,q){const u=e.querySelector('.ls'),n=e.querySelector('.nf'),a=b.saat;if(u){const g=t>b.getar&&t<b.getar+2.4&&(t-b.getar)%1.05<.5?1:0,w=Math.sin(t*150);u.style.opacity=cl((t-b.getar)/.12);e.querySelector('.ds').style.marginLeft=g*w*1.2+'px'}
  const on=t>a;vis(n,on);if(!on)return;const k=SP(a,t,8,7),x=SM(b.b-.55,b.b-.15,t),z=letak(...q),c=b.pusat?[z[0]+b.pusat[0]*q[2],z[1]+b.pusat[1]*q[2]]:[270,900];n.style.opacity=cl((t-a)/.12)*(1-x);n.style.top=b.y+'px';n.style.transform=`translate(${(1-k)*(c[0]-270)}px,${(1-k)*(c[1]-b.y-56)}px) scale(${.3+.7*k})`},
 senarai(b,e,t,q){const R=$$('.rw',e),K=b.kira,ada=b.chat.filter(c=>t>=c[0]).length,bil=K?Math.round(L(K[2],K[3],cl((t-K[0])/(K[1]-K[0])))):ada;$$('.bil',e).forEach(x=>x.textContent=bil);
  R.forEach((r,i)=>{const a=b.chat[i][0],k=K?1:SP(a,t,7,9);let y=246;for(let j=i+1;j<R.length;j++)y+=82*(K?1:SM(b.chat[j][0],b.chat[j][0]+.28,t));r.style.top=y+'px';r.style.opacity=K?1:cl((t-a)/.12);r.style.transform=`translateY(${(1-k)*-40}px)`;r.style.zIndex=9-i;const h=!K&&t>a?1-SM(a+.3,a+1,t):0;r.style.background=`rgb(${L(11,22,h)},${L(11,62,h)},${L(11,42,h)})`;r.querySelector('u').textContent=K?1+Math.floor(Math.max(0,bil-K[2]+i)/R.length):1});
  isiJam(e,kini(b.jam,t)[1]);const g=e.querySelector('.lg');vis(g,!!K&&t>K[0]-.3);if(K){const s=(K[1]-K[0])/Math.max(1,K[3]-K[2]),lk=bil>K[2]?K[0]+s*(bil-K[2]-.5):K[0]-.3,z=SP(K[0]-.3,t,9,8),d=Math.sin(cl((t-lk)/.22)*Math.PI);let x=430,y=150;if(b.bucu){const o=letak(...q);x=o[0]+b.bucu[0]*q[2];y=o[1]+b.bucu[1]*q[2]}g.textContent=bil;g.style.left=cl(x,64,476)+'px';g.style.top=cl(y,64,880)+'px';g.style.transform=`scale(${z*(1+.2*d)})`}
  const p=e.querySelector('.phn');if(p){const k=SP(b.a,t,6,7),x=SM(b.b-.45,b.b,t);p.style.opacity=1;p.style.transform=`translateY(${(1-k)*800+x*900}px) scale(.86)`}},
 chat(b,e,t){const p=e.querySelector('.phn'),k=SP(b.a+.15,t,6,7),x=SM(b.b-.45,b.b,t);p.style.opacity=1;p.style.transform=`translate(${b.tepi?(1-k)*620:0}px,${(b.tepi?0:(1-k)*800)+x*900}px) scale(.82)`;$$('.bb',e).forEach((m,i)=>{const d=b.mesej[i];buih(m,d[0],t,d[1]=='aku',d[0]<=b.a)});isiJam(e,kini(b.jam,t)[1])},
 page(b,e,t){$$('.phn',e).forEach((p,i)=>{const [x,y,z,r,d]=b.kipas[i],a=b.a+.25+d;naik(p,a,t,x,y,z,r,b.kekal&&!i?0:SM(b.b-.6,b.b,t),b.asal);skrol(p,b.henti[i],t-a-.75)})},
 bina(b,e,t){const p=e.querySelector('.phn'),o=e.querySelector('.ov'),k=1-Math.pow(1-cl((t-b.a)/1.15),3),x=SM(b.b-.45,b.b,t);p.style.opacity=o.style.opacity=cl((t-b.a)/.28);p.style.transform=o.style.transform=`translate(${-x*620}px,${L(60,0,k)}px) scale(${L(.7,.84,k)})`;siap(b,e,t)},
 penutup(b,e,t){$$('.phn',e).forEach((p,i)=>{const [x,y,z,r,d]=b.kipas[i],a=b.a+.1+d;naik(p,a,t,x,y,z,r,0,b.asal);const o=p.nextElementSibling;if(o&&o.className=='a ov'){o.style.transform=p.style.transform;o.style.opacity=p.style.opacity;siap(b.bina,e,1e4)}else skrol(p,b.henti[i],t-a-1.1)});
  [['.pa',.9,-40],['.pb',1.7,40],['.pc',2.1,80]].forEach(([s,d,j])=>{const c=e.querySelector(s),a=b.a+d,k=SP(a,t,8,8),z=s=='.pc'?1+.03*Math.sin(Math.max(0,t-a-1)*4.2):1;c.style.opacity=cl((t-a)/.15);c.style.transform=`translateY(${(1-k)*j}px) scale(${z})`})}
};
// Page Assemble dan Bubble Morph
function siap(b,e,t){const Q=s=>e.querySelector(s),[p0,p1,tx]=b.prompt,c=Math.floor(cl((t-p0)/(p1-p0))*tx.length);Q('.kt span').textContent=tx.slice(0,c);Q('.kt i').style.opacity=c<tx.length||Math.floor(t*3)%2?1:0;const te=Math.sin(cl((t-p1-.15)/.25)*Math.PI);Q('.hn').style.transform=`scale(${1-.18*te})`;Q('.hn').style.opacity=c?1:.35;Q('.tt').style.opacity=SM(p1+.3,p1+.5,t);$$('.tt s',e).forEach((s,i)=>s.style.transform=`translateY(${-8*Math.max(0,Math.sin(t*11-i*.9))}px)`);
 const m=b.page,pg=Q('.pg'),pk=SM(m,m+.5,t);vis(pg,t>m);pg.style.clipPath=`inset(${(1-pk)*100}% 0 0 0)`;['.h1','.h2','.h3'].forEach((s,i)=>{const a=m+.4+i*.22,k=SP(a,t,8,8);Q(s).style.opacity=cl((t-a)/.15);Q(s).style.transform=`translateX(${(1-k)*-50}px)`});
 const pr=Q('.pr'),a0=m+.85,kb=SP(a0,t,7,6);pr.style.opacity=cl((t-a0)/.12);pr.style.transform=`translateY(${(1-kb)*-330}px) rotate(${(1-kb)*14}deg)`;
 $$('.qz',e).forEach((q,i)=>{const s=b.soal[i],a=s.a,on=t>a;vis(q,on);if(!on)return;const m=SM(a+1.0,a+1.45,t),z=SP(a,t,8,8),A=s.dari,B=s.ke,r=m+.05*Math.sin(cl((t-a-1.4)/.35)*Math.PI),v=A.map((p,i)=>L(p,B[i],r));q.style.cssText+=`;left:${v[0]}px;top:${v[1]}px;width:${v[2]}px;height:${v[3]}px;border-radius:${L(26,20,m)}px;background:#fff;box-shadow:0 ${L(22,4,m)}px ${L(46,14,m)}px rgba(0,0,0,${L(.45,.14,m)});transform:translateX(${(1-z)*(i%2?320:-320)}px) scale(${.6+.4*z});opacity:${cl((t-a)/.12)};z-index:${m<1?8:4}`;q.querySelector('.qa').style.opacity=1-SM(.15,.5,m);q.querySelector('.qb').style.opacity=SM(.55,1,m);
  const g=Q('.g'+i);if(g){const k=SP(a+1.35,t,8,8);g.style.opacity=cl((t-a-1.35)/.12);g.style.transform=`scale(${.4+.6*k})`}});
 const bl=Q('.bl'),a=b.butang,k=SP(a,t,8,8),d=Math.sin(cl((t-a-.6)/.3)*Math.PI);bl.style.opacity=cl((t-a)/.12);bl.style.transform=`translateY(${(1-k)*50}px) scale(${1+.05*d})`}
BK.forEach((b,i)=>{b.e=document.querySelector('#b'+i);b.k=b.e.querySelector('.km');if(b.skrin)petak(b.e.querySelector('.ds'),382,800,b.skrin)});
window.go=async t=>{
 for(const [i,b] of BK.entries()){const on=t>=b.a&&t<b.b+(BK[i+1]&&BK[i+1].pudar?.5:0);vis(b.e,on);if(!on)continue;b.e.style.opacity=b.pudar?SM(b.a,b.a+.5,t):1;
  const n=Math.min(b.n,1+Math.max(0,Math.floor((t-b.a)*30+.01)));if(b.kini!==n){b.k.querySelector('canvas').getContext('2d').drawImage(await im(`${b.f}/${pad(n)}.jpg`),0,0,1080,1920);b.kini=n}
  const q=kamera(b.kamera,t),o=letak(...q);b.k.style.transform=`translate(${o[0]}px,${o[1]}px) scale(${q[2]})`;b.k.style.filter=b.kabur?`blur(${b.kabur*(b.terus?1:SM(b.a+.3,b.a+1.2,t))}px)`:'none';ISI[b.jenis](b,b.e,t,q)}
 $$('.kp').forEach((e,i)=>{const [a,b]=KP[i],on=t>=a&&t<b;vis(e,on);if(on){const k=SP(a,t,8,10);e.style.opacity=cl((t-a)/.12)*(1-SM(b-.14,b,t));e.style.transform=`translateY(${(1-k)*22}px)`}});
};
// tulisan panjang dikecilkan sampai muat
function muat(){$$('.bk,.qz,.pg').forEach(e=>{e.dataset.d=e.style.display;e.style.display='block'});$$('.mt').forEach(e=>{let s=parseFloat(getComputedStyle(e).fontSize),n=0;while((e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+1&&e.classList.contains('mh'))&&n++<60){s*=.97;e.style.fontSize=s+'px'}});$$('.bk,.qz,.pg').forEach(e=>e.style.display=e.dataset.d)}
Promise.all(['700 40px Poppins','800 40px Poppins','500 20px Poppins','500 20px Inter','600 20px Inter','700 20px Inter','800 20px Inter'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>Promise.all([...document.images].map(i=>i.decode()))).then(()=>{muat();window.ok=1}).catch(e=>window.ralat='Gambar atau font tak dapat dimuat: '+e);"""

def _tamat(t, i): return t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
def periksa(t):
    s = []
    for i, b in enumerate(t.BABAK, 1):
        j = b.get("jenis", "foto"); z = _tamat(t, i-1)
        if j not in JENIS: s.append(f"Babak {i}: jenis '{j}' tak ada. Pilih: {', '.join(sorted(JENIS))}."); continue
        if not b.get("bahan"): s.append(f"Babak {i} tiada bahan (foto atau klip latar).")
        if j == "page" and not 1 <= len(b["page"]) <= 3: s.append(f"Babak {i}: page mesti satu hingga tiga gambar.")
        if j == "senarai" and not 1 <= len(b["chat"]) <= 6: s.append(f"Babak {i}: senarai chat satu hingga enam.")
        if j == "bina":
            if not 2 <= len(b["soalan"]) <= 4: s.append(f"Babak {i}: soalan mesti dua hingga empat.")
            a = [b["prompt"][0], b["prompt"][1], b["page_mula"]] + [q["saat"] for q in b["soalan"]] + [b["butang"][0]]
            if a != sorted(a) or a[0] < b["mula"] or a[-1] >= z: s.append(f"Babak {i}: masa prompt, page, soalan dan butang mesti ikut turutan dan habis sebelum {z}.")
        for f in [b.get("produk", {}).get("gambar")] + [q.get("gambar") for q in b.get("soalan", [])] + [p for p in b.get("page", []) if p != "bina"]:
            if f and not (SINI / f).exists(): s.append(f"Babak {i}: fail tak jumpa: {f}")
        if j == "penutup" and "bina" in b.get("page", []) and not any(x.get("jenis") == "bina" for x in t.BABAK[:i]): s.append("Penutup guna page 'bina', tapi tiada babak bina.")
    if t.BABAK[-1].get("jenis") != "penutup": s.append("Babak terakhir mesti jenis penutup.")
    return s
def saat(t):
    o = [t.PANJANG - .4]
    for i, b in enumerate(t.BABAK):
        z = _tamat(t, i); o += [b["mula"] + (z - b["mula"])*.55]
        if b.get("jenis") == "notis": o += [b["saat"] + 1.2]
        if b.get("jenis") == "page": o += [z - 1]
        if b.get("jenis") == "chat": o += [z - .7]
        if b.get("jenis") == "bina": o += [b["prompt"][1], b["page_mula"] + 1.5, b["soalan"][0]["saat"] + .7, b["soalan"][-1]["saat"] + .7, z - .6]
    r = []
    for x in sorted(o):
        if not r or x - r[-1] > .6: r.append(round(min(x, t.PANJANG - .1), 2))
    return r

def _isi(q):
    x = q["isi"]
    if isinstance(x, (list, tuple)) and x and x[0] == "tahap":
        n, had, ket = x[1:4]; bin_ = lambda on: f'<svg width="26" height="26" viewBox="0 0 26 26"><path d="M13 2l3.300 7.200 7.700.8-5.800 5.200 1.700 7.800L13 19l-6.900 4 1.700-7.800L2 10l7.700-.8z" fill="{"var(--jenama)" if on else "#d9d2ca"}"/></svg>'
        return "<div>" + "".join(bin_(i < n) for i in range(had)) + f"<i>{_(ket)}</i></div>"
    if isinstance(x, (list, tuple)): return "<table>" + "".join(f"<tr><td>{_(a)}</td><th>{_(b)}</th></tr>" for a, b in x) + "</table>"
    return f"<i>{_(x)}</i>"

def halaman(t, frame, saat=None):
    LAPOR.clear(); W = warna; K = lambda a, b: W.kontra(W.rgb(a), W.rgb(b)); BAB = t.BABAK
    pilih = lambda latar, *c: next((x for x in c if x and K(x, latar) >= 4.5), max(("#ffffff", "#17120f"), key=lambda x: K(x, latar)))
    J = t.WARNA_JENAMA; gelap = W.hexa(W.rgb(J)*.7); atas = pilih(J, t.WARNA_PAGE, "#ffffff"); harga = pilih(J, t.WARNA_AKSEN, atas); aks2 = pilih(t.WARNA_AKSEN, gelap, J); tajuk = pilih("#ffffff", J, gelap)
    LAPOR.extend([(0, "atas warna jenama", round(K(atas, J), 1)), (0, "harga", round(K(harga, J), 1)), (0, "butang penutup", round(K(aks2, t.WARNA_AKSEN), 1)), (0, "tajuk kad", round(K(tajuk, "#ffffff"), 1))])
    FR = URI("iphone-frame.webp"); aplikasi = wasap.WA
    def phone(isi, z=20): return f'<div class="a phn" style="z-index:{z}"><div class="a skr">{isi}</div><img class="a frm" src="{FR}"></div>'
    def skrol(f, z, jam="10:02"):
        import cv2
        im = cv2.imdecode(np.fromfile(str((SINI / f).resolve()), np.uint8), 1); c = im[2:26, im.shape[1]//3:im.shape[1]*2//3].reshape(-1, 3).mean(0)[::-1]; w = W.hexa(c); tinggi = im.shape[0]*W0/im.shape[1]
        return phone(f'<div class="a" style="inset:0;background:{w}"></div><img class="a sc" src="{URI(f)}"><div class="a" style="left:0;right:0;top:0;height:50px;background:{w}">{wasap.bar(pilih(w, "#ffffff", "#111111"), jam)}</div>', z), tinggi
    def bina(b):
        P = b["produk"]; n = len(b["soalan"]); g = 14; tg = (702 - 326 - g*(n-1))/n; js = []; q_ = ""
        for i, q in enumerate(b["soalan"]):
            y = 326 + i*(tg + g); js.append(dict(a=q["saat"], dari=[-26, y + tg/2 - 43 + 8, 434, 86], ke=[16, y, 350, tg]))
            q_ += f'<div class="a qz" style="height:{tg:.1f}px"><div class="a qa mt">{_(q["tanya"])}</div><div class="a qb{" ad" if q.get("gambar") else ""} mt mh" style="max-width:314px"><b>{_(q["tajuk"])}</b>{_isi(q)}</div></div>'
            if q.get("gambar"): q_ += f'<img class="a qg g{i}" src="{URI(q["gambar"])}" style="left:292px;top:{y+4}px;width:66px;height:{tg-8}px">'
        ph = phone(f'<div class="a ai"><div class="a" style="left:0;right:0;top:0;height:46px">{wasap.bar("#222", b.get("jam", "10:05"))}</div><div class="a at mt">{_(b.get("sapa", "Nak buat apa hari ni?"))}</div><div class="a kt mt mh"><span></span><i></i></div><div class="a hn"><svg width="26" height="26" viewBox="0 0 26 26"><path d="M13 22V5M6 12l7-7 7 7" fill="none" stroke="{atas}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="a tt"><s></s><s></s><s></s></div></div><div class="a pg"><div class="a" style="left:0;right:0;top:0;height:46px;z-index:3">{wasap.bar(atas, b.get("jam_siap", "10:06"))}</div><div class="a hr"><div class="a h1 mt mh"><div>{_(P["nama"])}</div></div><div class="a h2">{_(P.get("ayat", ""))}</div><div class="a h3">{_(P.get("harga", ""))} <small>{_(P.get("saiz", ""))}</small></div></div><div class="a bl mt">{_(b["butang"][1])}</div></div>')
        return ph + f'<div class="a ov"><div class="a pr"><img src="{URI(P["gambar"])}"></div>{q_}</div>', dict(prompt=list(b["prompt"]), page=b["page_mula"], soal=js, butang=b["butang"][0])
    KIPAS = {1: [[0, 30, .8, 0, 0]], 2: [[-112, 60, .62, 24, 0], [112, 60, .62, -24, .25]], 3: [[0, 30, .74, 0, 0], [-172, 92, .62, 30, .28], [172, 92, .62, -30, .45]]}
    TUTUP = {1: [[0, 96, .64, 0, 0]], 2: [[-104, 130, .56, 20, 0], [104, 130, .56, -20, .25]], 3: [[0, 96, .64, 0, 0], [-169, 150, .54, 30, .28], [169, 150, .54, -30, .45]]}
    bk = []; badan = ""; terakhir = None
    for i, b in enumerate(BAB):
        j = b.get("jenis", "foto"); a, z = b["mula"], _tamat(t, i); f, n = frame[i]; isi = ""; dalam = ""; d = {}
        q4 = skrin.bucu(f, b["skrin"]) if b.get("skrin") else None
        if q4: d.update(skrin=q4, pusat=[float(v) for v in np.mean(q4, 0)], bucu=[q4[1][0] - 4, q4[1][1] - 4])
        if j == "notis":
            nm, ay = b["notis"]; d.update(saat=b["saat"], getar=b.get("getar", b["saat"] - .3), y=b.get("y", 356))
            if q4: dalam = f'<div class="a ls"><div class="a" style="left:0;right:0;top:70px;text-align:center;font:600 26px Inter">{_(b.get("tarikh", ""))}</div><div class="a" style="left:0;right:0;top:98px;text-align:center;font:600 104px/110px Inter;letter-spacing:-4px">{_(b.get("jam", "9:12"))}</div><div class="a nk"><div class="ap">{aplikasi}</div><b class="mt">{_(nm)}</b><span class="mt">{_(ay)}</span></div></div>'
            isi = f'<div class="a nf"><div class="ap">{aplikasi}</div><b class="mt">{_(nm)}</b><span class="mt">{_(ay)}</span><em>{_(b.get("bila", "sekarang"))}</em></div>'
        elif j == "senarai":
            c = [list(x) for x in b["chat"]]; s = wasap.senarai(c); d.update(chat=c, kira=b.get("kira"), jam=[[a, b["jam"]]] if b.get("jam") else [[x[0], x[3]] for x in c]); isi = '<div class="a lg"></div>'
            if q4: dalam = s
            else: isi += phone(s)
        elif j == "chat":
            m = b["mesej"]; d.update(mesej=[[x[0], x[1]] for x in m], jam=b.get("jam") or [[x[0], re.sub(r"\s.*", "", x[3])] for x in m], tepi=b.get("masuk") == "tepi"); isi = phone(wasap.chat(b["nama"], m, URI))
        elif j == "page":
            P = [skrol(x, 20 - k, b.get("jam", "10:02")) for k, x in enumerate(b["page"])]; isi = "".join(x[0] for x in P); kali = max(2, min(5, int((z - a - 1.4)/1.9) + 1)); d.update(kipas=KIPAS[len(P)], henti=b.get("henti") or [[round(k*min(h - 778, 640*(kali-1))/(kali-1)) for k in range(kali)] for _x, h in P], kekal=b.get("kekal", True) and i+1 < len(BAB) and BAB[i+1].get("jenis") == "bina")
        elif j == "bina": isi, x = bina(b); d.update(x); terakhir = b
        elif j == "penutup":
            P = b.get("page", []); H_ = []
            for k, x in enumerate(P):
                if x == "bina": h, y = bina(terakhir); d["bina"] = y; H_.append([0]); isi += h.replace('style="z-index:20"', 'style="z-index:22"').replace('class="a ov"', 'class="a ov" style="z-index:23"')
                else: h, y = skrol(x, 21 - k); isi += h; H_.append([0, round(min(y - 778, 700)), round(min(y - 778, 1400))])
            d.update(kipas=TUTUP.get(len(P), []), henti=H_); isi += f'<div class="a pa mt">{_(b["atas"])}</div><div class="a pb mt">{_(t.AJAKAN)}</div><div class="a pc mt">{_(t.BUTANG)}</div>'
        A = b.get("asal"); d["asal"] = [*(A or (270, 860)), b.get("condong", -54 if A else 0)]
        kam = [list(x) + [480]*(5 - len(x)) for x in b.get("kamera", [(a, 270, 480, 1.03), (z, 270, 480, 1.12)])]
        bk.append(dict(jenis=j, a=a, b=z if i+1 < len(BAB) else z + 9, f=f, n=n, kamera=kam, kabur=b.get("kabur", 0), pudar=b.get("buka") == "pudar" and i > 0, terus=i > 0 and BAB[i-1].get("kabur", 0) > 0, **d))
        badan += f'<div class="bk" id="b{i}" style="z-index:{i}"><div class="km"><canvas width="1080" height="1920"></canvas>{f"<div class=\'a ds\'>{dalam}</div>" if q4 else ""}</div>{isi}</div>'
    kp = ""
    for k in t.KAPSYEN:
        lt, tl = (t.KAPSYEN_WATAK if len(k) > 3 else t.KAPSYEN_CERITA); tl = pilih(lt, tl); kp += f'<div class="kp"><span style="background:{lt}f2;color:{tl}">{_(k[2])}</span></div>'; LAPOR.append((0, "kapsyen", round(K(tl, lt), 1)))
    LAPOR[:] = list(dict.fromkeys(LAPOR)); data = "".join(f"const {k}={json.dumps(v, ensure_ascii=False)};" for k, v in dict(BK=bk, KP=[k[:2] for k in t.KAPSYEN]).items()).replace("</", "<\\/")
    return f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&family=Poppins:wght@500;600;700;800&display=block" rel="stylesheet"><style>{CSS}{wasap.CSS}:root{{--jenama:{J};--gelap:{gelap};--aksen:{t.WARNA_AKSEN};--aksen2:{aks2};--page:{t.WARNA_PAGE};--atas:{atas};--harga:{harga};--tajuk:{tajuk}}}</style></head><body>{badan}{kp}<script>{data}{JS}</script></body></html>'
