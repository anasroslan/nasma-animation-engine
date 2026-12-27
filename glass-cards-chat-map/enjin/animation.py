# GLASS CARDS + CHAT + LIVE MAP. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
import json, html as H, pathlib, hashlib, base64
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
import warna, scan
SINI = pathlib.Path(__file__).parent; KERJA = SINI / "_kerja"
_ = lambda s: H.escape(str(s))
URI = lambda f: (SINI / f).resolve().as_uri()
CSS = r"""@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@500;700;800&family=Space+Grotesk:wght@700&family=Inter:wght@500;600;700&family=Roboto:wght@500;700&display=block');
*{box-sizing:border-box;margin:0;padding:0}html,body{width:540px;height:960px;overflow:hidden;background:#000}body{font-family:Poppins;color:#fff}.a{position:absolute}.c{left:0;right:0;text-align:center}
.bk{position:absolute;inset:0;display:none;overflow:hidden}.bk canvas,.bk .dp{position:absolute;inset:0;width:540px;height:960px}#gw,#ag{position:absolute;inset:0;pointer-events:none}#gw{z-index:40;opacity:0;background:linear-gradient(var(--g1),var(--g2))}#ag{z-index:41}
.os{position:absolute;right:8px;bottom:6px;font:500 13px/20px Roboto;color:#3c4043;background:#ffffffb0;padding:0 6px;border-radius:4px}
.gl{position:absolute;display:none;border-radius:var(--r);z-index:50;text-shadow:0 1px 6px var(--bg);box-shadow:inset 0 0 0 1.5px #ffffff59,inset 2px 3px 5px #ffffffa0,inset -3px -4px 8px #ffffff40,inset 0 0 34px #ffffff1c,0 22px 50px var(--bg)}
.gl:after{content:'';position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:linear-gradient(115deg,transparent 30%,#ffffff26 var(--s,40%),transparent calc(var(--s,40%) + 16%))}
.jd{left:0;right:0;top:20px;text-align:center;font:700 23px Poppins;white-space:nowrap}.nb{left:0;right:0;top:60px;text-align:center;font:700 74px/1.05 'Space Grotesk';letter-spacing:-.04em}.rg .nb{font-size:50px;top:96px}
.bt{bottom:20px;width:84px;height:54px;border-radius:27px;background:#ffffff30;box-shadow:inset 0 0 0 1.5px #ffffff50}.bt i{position:absolute;left:29px;top:25px;width:26px;height:4px;border-radius:2px;background:#fff}.bt i.v{transform:rotate(90deg)}
.ms{text-align:center;white-space:nowrap}.ms b{font:700 47px/88px 'Space Grotesk';letter-spacing:-.03em;display:inline-block}.ms small{font:700 21px Poppins;margin-left:8px}
.ut{left:0;right:0;top:70px;display:flex;justify-content:center;gap:12px}.ut .cw{height:92px;overflow:hidden}.ut b{display:block;font:700 84px/92px 'Space Grotesk';text-align:right}.ut span{font:700 32px/96px Poppins}
.sl{width:140px;height:64px;border-radius:24px;background:#ffffff24;box-shadow:inset 0 0 0 1.5px #ffffff38;text-align:center;font:700 23px/64px Poppins;white-space:nowrap}
.tb{left:28px;width:436px;height:70px;border-radius:35px;text-align:center;font:800 27px/70px Poppins;text-shadow:none}.tb span,.tb u{position:absolute;inset:0;text-decoration:none}.tb u{display:flex;justify-content:center;align-items:center;gap:8px;color:#fff}.tk path{stroke-dasharray:1;stroke-dashoffset:1}
.ln{position:absolute;width:140px;height:64px;border-radius:24px;z-index:3;background:linear-gradient(135deg,#ffffff3a,#ffffff10);box-shadow:inset 0 0 0 1.5px #ffffff80,inset 2px 3px 5px #ffffffc0,0 10px 24px #0004}
.jr{width:64px;height:64px;border-radius:50%;background:#ffffff70;box-shadow:0 0 0 3px #fff;z-index:5;opacity:0}
.pt{left:116px;top:26px;white-space:nowrap}.pt b{display:block;font:800 26px/38px Poppins}.pt small{display:block;font:700 20px/32px Poppins}
.ok{left:50%;margin-left:-20px;top:140px;width:40px;height:40px;border-radius:50%;background:#ffffff2e}.ok .tk{display:block}
.lg img{display:block;width:100%;height:100%;object-fit:contain}
.pw{position:absolute;left:0;right:0;top:0;overflow:hidden;display:none}.ph{position:absolute;transform-origin:50% 0;width:404px;height:830px;border-radius:58px;background:#0c0c0e;box-shadow:0 0 0 2px #55555c,0 24px 60px #0009}.sk{position:absolute;inset:11px;border-radius:47px;overflow:hidden;background:#efe7de}.hd{left:0;right:0;top:0;height:110px;background:#f7f7f7;border-bottom:1px solid #0002;color:#111;z-index:2}.pj{position:absolute;left:30px;top:13px;font:600 20px/26px Inter}
.cb{left:0;right:0;top:111px;bottom:0;background:url(WALL)}.ci{position:absolute;left:0;right:0;top:10px;display:flex;flex-direction:column;gap:12px;padding:0 16px}.tr{align-self:center;background:#fff;color:#54656f;font:600 15px/28px Inter;padding:0 13px;border-radius:9px;box-shadow:0 1px 1px #0002}
.bb{position:relative;max-width:322px;border-radius:12px;padding:8px 12px 7px;font:500 21.5px/28px Inter;color:#111b21;box-shadow:0 1px 1px #0003;overflow-wrap:anywhere}.bb em{float:right;font:500 15px/20px Inter;color:#667781;margin:9px 0 -3px 12px;white-space:nowrap}.ak{align-self:flex-end;background:#d9fdd3;border-top-right-radius:0;transform-origin:100% 0}.di{align-self:flex-start;background:#fff;border-top-left-radius:0;transform-origin:0 0}.ek{position:absolute;top:0}.ak .ek{right:-11px}.ak .ek path{fill:#d9fdd3}.di .ek{left:-11px;transform:scaleX(-1)}.di .ek path{fill:#fff}.ck{margin-left:4px;vertical-align:-1px;stroke:#8696a0}
.kp{position:absolute;left:0;right:0;bottom:56px;text-align:center;padding:0 34px;z-index:90;font:800 34px/54px Poppins;text-wrap:balance;display:none}.kp span{padding:4px 15px;border-radius:12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
#zq{left:0;right:0;top:716px;text-align:center;font:800 40px/50px Poppins;z-index:80;opacity:0}#zc{z-index:80;opacity:0;left:80px;width:380px;height:88px;top:790px;border-radius:44px;font:800 31px/88px Poppins;text-align:center;box-shadow:0 18px 40px #0005}"""
_d = '<g fill="none" stroke="#d9cdbd" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="20" r="8"/><path d="M52 12h20v14H60l-6 6v-6h-2zM100 14l6 12 12 1-9 8 3 12-12-7M20 62h22v14H20zM24 62v-5h14v5M74 60c-6 0-10 5-10 10h20c0-5-4-10-10-10zM74 70v8M108 66l14 14M122 66l-14 14M16 104c6-8 12 8 18 0s12 8 18 0M76 100h16v12a8 8 0 0 1-16 0zM92 103h5v6h-5M116 100v18M107 109h18"/></g>'
CSS = CSS.replace("WALL", "data:image/svg+xml;base64," + base64.b64encode(f'<svg xmlns="http://www.w3.org/2000/svg" width="136" height="130">{_d}</svg>'.encode()).decode())
TIK = '<svg class="tk" width="40" height="40" viewBox="0 0 40 40"><path d="M10 21L17 28L30 13" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>'
CK = '<svg class="ck" width="21" height="13" viewBox="0 0 22 13"><path d="M1 7l4 4 8-9M8 9l2 2 8-9" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
IKON = {   # tambah ikon baru di sini: garisan dalam kotak 64 x 64
 "penapis": '<path d="M14 14h36v36H14zM14 26h36M14 38h36M26 14v36M38 14v36"/>', "paip": '<path d="M10 14h36a8 8 0 0 1 0 12H18a8 8 0 0 0 0 12h28a8 8 0 0 1 0 12H10"/>', "tolok": '<circle cx="32" cy="34" r="20"/><path d="M32 34l9-9M20 40h24M32 8v6"/>',
 "bintang": '<path d="M32 10l7 14 15 2-11 11 3 15-14-7-14 7 3-15-11-11 15-2z"/>', "jam": '<circle cx="32" cy="32" r="21"/><path d="M32 19v13l9 6"/>', "rumah": '<path d="M10 32L32 13l22 19M16 28v23h32V28M27 51V39h10v12"/>', "titis": '<path d="M32 10c9 12 15 19 15 27a15 15 0 0 1-30 0c0-8 6-15 15-27zM25 38a7 7 0 0 0 6 7"/>',
 "gunting": '<circle cx="19" cy="46" r="7"/><circle cx="45" cy="46" r="7"/><path d="M23 40L42 12M41 40L22 12"/>', "alat": '<path d="M41 12a12 12 0 0 0-11 16L12 46l6 6 18-18a12 12 0 0 0 16-14l-8 7-7-2-2-7z"/>', "hati": '<path d="M32 52C10 38 10 27 12 21c4-9 16-8 20 1 4-9 16-10 20-1 2 6 2 17-20 31z"/>', "kotak": '<path d="M10 21l22-10 22 10v23L32 54 10 44zM10 21l22 10 22-10M32 31v23"/>', "gambar": '<rect x="11" y="14" width="42" height="36" rx="5"/><circle cx="24" cy="26" r="4"/><path d="M12 45l14-12 10 9 6-6 11 9"/>'}
KACA = r"""function kaca(e,w,h,r,bez,sk,blur){const v=document.createElement('canvas');v.width=w;v.height=h;const g=v.getContext('2d'),I=g.createImageData(w,h),cl=(x,a,b)=>Math.min(b,Math.max(a,x));for(let y=0;y<h;y++)for(let x=0;x<w;x++){const px=x-w/2,py=y-h/2,qx=Math.abs(px)-w/2+r,qy=Math.abs(py)-h/2+r,ax=Math.max(qx,0),ay=Math.max(qy,0),L=Math.hypot(ax,ay),d=-(L+Math.min(Math.max(qx,qy),0)-r);let nx=0,ny=0;if(L>0){nx=ax/L*Math.sign(px);ny=ay/L*Math.sign(py)}else if(qx>qy)nx=Math.sign(px);else ny=Math.sign(py);const k=d<bez?Math.pow(1-d/bez,2.2):0,o=(y*w+x)*4;I.data[o]=128-127*cl(nx*k,-1,1);I.data[o+1]=128-127*cl(ny*k,-1,1);I.data[o+2]=128;I.data[o+3]=255}g.putImageData(I,0,0);
 document.querySelector('#df').insertAdjacentHTML('beforeend',`<filter id="f${e.id}" x="0" y="0" width="${w}" height="${h}" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feGaussianBlur in="SourceGraphic" stdDeviation="${blur}" result="b"/><feImage href="${v.toDataURL()}" x="0" y="0" width="${w}" height="${h}" result="m"/><feDisplacementMap in="b" in2="m" scale="${sk}" xChannelSelector="R" yChannelSelector="G"/></filter>`);e.style.backdropFilter=`url(#f${e.id}) saturate(1.35) brightness(1.07)`}"""
JS = r"""
const $=s=>document.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)],cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),SP=(a,t,f=9,d=7)=>t<a?0:1-Math.exp(-d*(t-a))*Math.cos(f*(t-a)),SM=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},L=(a,b,k)=>a+(b-a)*k,rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)},pad=n=>String(n).padStart(4,'0');
const IM=new Map(),im=async u=>{if(IM.has(u))return IM.get(u);const i=new Image();i.src=u;await i.decode();IM.set(u,i);if(IM.size>14)IM.delete(IM.keys().next().value);return i};
const tik=(p,a,t)=>p.style.strokeDashoffset=1-SM(a,a+.35,t),kini=(s,t)=>s.filter(x=>t>=x[0]).pop()||s[0];
const MASUK={bawah:[0,70],atas:[0,-90],kanan:[560,0],kiri:[-560,0]},KELUAR={atas:[0,-60],bawah:[0,60],kiri:[-560,0],kanan:[560,0]};
KD.forEach(k=>{k.e=$('#'+k.id);if(k.w)kaca(k.e,k.w,k.h,k.r,Math.min(46,k.r*.85),Math.min(110,k.h*.32+14),k.blur||5)});
const ag=$('#ag').getContext('2d');
const BUAT={
 masa(k,t){const s=k.kira;let x;if(s){const m=Math.round(L(s[2],s[3],SM(s[0],s[1],t)));x=[s[0],(((Math.floor(m/60)+11)%12)+1)+':'+String(m%60).padStart(2,'0'),k.teks[0][2]]}else x=kini(k.teks,t);const b=k.e.querySelector('b');b.textContent=x[1];k.e.querySelector('small').textContent=x[2]||'';b.style.transform=s||x[0]<=k.a+.01?'none':`translateY(${(1-SP(x[0],t,12,10))*-14}px)`},
 nilai(k,t){const [a,b]=k.tukar,n=Math.abs(k.ke-k.dari)/k.langkah,f=n&&b>a?(t-a)/(b-a)*n:0,i=Math.floor(cl(f,0,n)),on=f>0&&f<n?Math.sin((f%1)*3.1416):0;k.e.querySelector('.nb').textContent=+(k.dari+Math.sign(k.ke-k.dari)*i*k.langkah).toFixed(2)+k.unit;const e=$$('.bt',k.e)[k.ke>k.dari?1:0];e.style.transform=`scale(${1-.12*on})`;e.style.background=`rgba(255,255,255,${.19+.4*on})`},
 cincin(k,t){const v=L(k.dari,k.ke,SM(k.tukar[0],k.tukar[1],t)),p=cl((v-k.had[0])/(k.had[1]-k.had[0])),g=k.e.querySelector('.gg'),A=k.warna[0],B=k.warna[1],q=cl((p-.4)/.45);k.e.querySelector('.nb').textContent=Math.round(v)+k.unit;g.style.strokeDasharray=`${311*p*SM(k.a+.1,k.a+.9,t)} 999`;g.style.stroke=`rgb(${A.map((x,i)=>L(x,B[i],q))})`},
 undur(k,t){k.e.querySelector('.cr').style.transform=`translateY(${-92*SP(k.tukar,t,8,7)}px)`},
 tempah(k,t){const [p1,p2]=k.pilih,sl=$$('.sl',k.e);sl.forEach((e,i)=>{const on=k.pilih.some(p=>t>p[0]+.1&&p[1]==i);e.style.background=on?UTAMA:'#ffffff24';e.style.color=on?ATAS:'#fff';e.style.textShadow=on?'none':''});const X=i=>k.xy[i],ln=k.e.querySelector('.ln'),s0=X(0);let x=s0[0],y=s0[1],st=0;k.pilih.forEach(p=>{const z=SP(p[0]-.15,t,9,8);x=L(x,X(p[1])[0],z);y=L(y,X(p[1])[1],z);st+=Math.sin(cl((t-p[0]+.15)/.3)*3.1416)});ln.style.left=x+'px';ln.style.top=y+'px';ln.style.opacity=cl((t-p1[0]+.6)/.25);ln.style.transform=`scale(${1+.06*st},${1+.18*st})`;
  const b=k.e.querySelector('.tb'),a=k.tekan,ok=SM(a+.25,a+.55,t);b.style.background=ok>0?`rgb(${PUTIH.map((v,i)=>L(v,SIAP[i],ok))})`:`rgb(${PUTIH})`;b.style.transform=`scale(${1-.09*Math.sin(cl((t-a)/.24)*Math.PI)})`;b.querySelector('span').style.opacity=1-SM(a+.2,a+.35,t);b.querySelector('u').style.opacity=SM(a+.35,a+.55,t);tik(b.querySelector('.tk path'),a+.5,t);
  const j=k.e.querySelector('.jr');let o=0;[...k.pilih.map(p=>[p[0],X(p[1])[0]+70,X(p[1])[1]+32]),[a,246,k.by+35]].forEach(([a,x,y])=>{const d=t-a;if(d>-.45&&d<.4){o=cl((d+.45)/.2)*(1-SM(.15,.4,d));j.style.left=x-32+'px';j.style.top=y-32+'px';j.style.transform=`scale(${d<0?1.25-.35*cl((d+.45)/.45):.9+1.1*d})`}});j.style.opacity=o},
 notis(k,t){const n=k.teks;$$('.pt',k.e).forEach((e,i)=>{const a=i?SM(n[i][0],n[i][0]+.3,t):1,b=i+1<n.length?SM(n[i+1][0],n[i+1][0]+.3,t):0;e.style.opacity=a*(1-b)})},
 semak(k,t){const o=k.e.querySelector('.ok'),a=k.tukar;o.style.background=t>a?`rgb(${SIAP})`:'#ffffff2e';o.style.transform=`scale(${1+.25*Math.sin(cl((t-a)/.3)*3.1416)})`;tik(o.querySelector('path'),a,t)},
 chat(k,t){const p=k.e.querySelector('.ph'),q=SP(k.a,t,6,6),x=SM(k.b-.1,k.b+.45,t);p.style.transform=`translateY(${(1-q)*700+x*800}px) scale(${k.saiz})`;const B=$$('.ci>*',k.e);let tg=0;B.forEach((e,i)=>{const m=k.mesej[i],n=m[1]!='hari';e.style.opacity=cl((t-m[0])/.1);e.style.transform=n?`scale(${.6+.4*SP(m[0],t,9,10)})`:'none';if(t>m[0])tg=Math.max(tg,e.offsetTop+e.offsetHeight);const c=e.querySelector('.ck');if(c)c.style.stroke=k.mesej.some((y,j)=>j>i&&y[1]=='dia'&&t>y[0]-.6)||t>m[0]+.7?'#53bdeb':'#8696a0'});
  const lebih=Math.max(0,tg+20-k.tinggi);k.e.querySelector('.ci').style.transform=`translateY(${-lebih}px)`;k.e.querySelector('.pj').textContent=kini(k.jam,t)[1];const d=k.mesej.find(m=>m[1]=='dia'&&t>m[0]-.65&&t<m[0]);k.e.querySelector('.st').textContent=d?'typing...':k.mesej.some(m=>m[1]=='dia'&&t>=m[0]&&t<m[0]+1.2)?'online':'last seen today'},
 penutup(k,t){const a=k.a,q=SP(a+1.1,t,8,8);$('#zq').style.opacity=cl((t-a-1.1)/.2);$('#zq').style.transform=`translateY(${(1-q)*30}px)`;const z=SP(a+2.1,t,8,7),d=1+.035*Math.sin(Math.max(0,t-a-3)*4.2);$('#zc').style.opacity=cl((t-a-2.1)/.15);$('#zc').style.transform=`translateY(${(1-z)*90}px) scale(${d})`}
};
window.go=async t=>{
 for(const [i,b] of BK.entries()){const e=$('#b'+i),on=t>=b.a&&t<=b.b;e.style.display=on?'block':'none';if(!on)continue;const u=t-b.a;e.style.opacity=b.buka=='pudar'?SM(0,.5,u):1;e.style.clipPath=b.buka=='bulat'&&u<.9?`circle(${1000*Math.pow(SM(0,.85,u),1.4)}px at 270px 535px)`:'none';
  if(b.peta){const [a,z]=b.jalan,j=SM(a,z,t),d=LT*j,q=diLaluan(d),k=SM(a+(z-a)*.03,a+(z-a)*.92,t),zz=b.z0*Math.pow(1.55/b.z0,k),e2=SM(a,a+(z-a)*.45,t);lukisPeta(L(b.cx,q[0],e2),L(b.cy,q[1],e2),zz,270,L(528,565,k),d,t);continue}
  const z=L(b.z[0],b.z[1],cl(u/(b.b-b.a)));$$('.zz',e).forEach(c=>{c.style.transformOrigin=b.p[0]+'% '+b.p[1]+'%';c.style.transform=`scale(${z})`});
  const n=Math.min(b.n,1+Math.max(0,Math.floor(u*30+.01)));if(b.kini!==n){e.querySelector('canvas').getContext('2d').drawImage(await im(`${b.f}/${pad(n)}.jpg`),0,0,1080,1920);if(b.d){const g=e.querySelector('.dp').getContext('2d'),p=await im(`${b.d}/${pad(Math.min(b.dn,n))}.webp`);g.clearRect(0,0,1080,1920);g.drawImage(p,0,0,1080,1920)}b.kini=n}
  const s=b.siang;if(s){const v=SM(s[0],s[0]+.5,t)*(1-SM(s[0]+1,s[1],t));$$('.zz',e).forEach(c=>c.style.filter=`brightness(${1+.13*v}) saturate(${1-.32*v}) hue-rotate(${-4*v}deg)`)}}
 $('#gw').style.opacity=GELAP===null?0:SM(GELAP,GELAP+.6,t);
 // angin sejuk
 ag.clearRect(0,0,540,960);for(const [a,b,x1,x2,y0] of ANGIN){const u=SM(a,a+1,t)*(1-SM(b-.5,b,t));if(u<=0)continue;ag.lineCap='round';ag.filter='blur(7px)';for(let i=0;i<16;i++){const p=(t*.42+rnd(i))%1,xa=x1+rnd(i+20)*(x2-x1),ya=y0+p*330;ag.strokeStyle=`rgba(215,238,255,${u*.17*Math.sin(p*3.1416)})`;ag.lineWidth=15+rnd(i+5)*12;ag.beginPath();for(let v=0;v<=9;v++){const yy=ya+v*9,xx=xa-(yy-y0)*.18+7*Math.sin(yy*.045+i*2);v?ag.lineTo(xx,yy):ag.moveTo(xx,yy)}ag.stroke()}}
 KD.forEach((k,i)=>{const on=t>=k.a&&t<k.b+.5;k.e.style.display=on?'block':'none';if(!on)return;if(k.jenis!='chat'){const s=SP(k.a,t,8,8),x=SM(k.b,k.b+.42,t),m=MASUK[k.masuk],o=KELUAR[k.keluar];k.e.style.opacity=cl((t-k.a)/.16)*(1-x);k.e.style.transform=`translate(${(1-s)*m[0]+o[0]*x}px,${(1-s)*m[1]+o[1]*x}px) scale(${m[0]?1:.9+.1*s})`;k.e.style.setProperty('--s',(((t*30+i*37)%260)-60)+'%')}BUAT[k.jenis](k,t)});
 $$('.kp').forEach((e,i)=>{const [a,b]=KP[i],on=t>=a&&t<b;e.style.display=on?'block':'none';if(on){const k=SP(a,t,8,10);e.style.opacity=cl((t-a)/.12)*(1-SM(b-.14,b,t));e.style.transform=`translateY(${(1-k)*22}px)`}});
};
Promise.all(['700 40px Poppins','800 40px Poppins','700 40px "Space Grotesk"','500 20px Inter','700 20px Inter','500 16px Roboto','700 16px Roboto'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))).then(()=>window.ok=1);"""

LAPOR = []          # (babak, tulisan, kontra)
JENIS = {"masa", "nilai", "cincin", "undur", "chat", "tempah", "notis", "senarai"}
def _tamat(t, i): return t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
def kad_semua(t):
    for i, b in enumerate(t.BABAK):
        for k in b.get("kad", []): yield i, b, k, k.get("tamat", _tamat(t, i))
def periksa(t):
    s = []
    for i, b in enumerate(t.BABAK):
        if not b.get("bahan") and b.get("jenis") not in ("peta", "penutup"): s.append(f"Babak {i+1} tiada bahan.")
        if b.get("jenis") == "peta" and not (SINI / b["peta"]).exists(): s.append(f"Babak {i+1}: buat fail peta dulu guna: python enjin/buat.py peta")
    for i, b, k, z in kad_semua(t):
        if k["jenis"] not in JENIS: s.append(f"Babak {i+1}: jenis kad '{k['jenis']}' tak ada.")
        if k["mula"] < b["mula"] or k["mula"] >= z: s.append(f"Babak {i+1}: masa kad {k['jenis']} di luar babak.")
    if t.BABAK[-1].get("jenis") != "penutup": s.append("Babak terakhir mesti jenis penutup.")
    return s
def saat(t):
    o = {round(t.PANJANG - .4, 2)}
    for i, b in enumerate(t.BABAK[:-1]): o.add(round(b["mula"] + (_tamat(t, i) - b["mula"])*.5, 2)); o.add(round(_tamat(t, i) - .15, 2))
    for i, b, k, z in kad_semua(t): o.add(round(z - .12, 2)); o |= {round(p[0] + .8, 2) for p in k.get("pilih", [])}
    r = []
    for x in sorted(o):
        if not r or x - r[-1] > .8: r.append(x)
    return r

def _depan(t, i, b, f, n, saat):
    """Potongan orang (dan perabot) yang duduk di depan phone. saat: senarai masa untuk semak sahaja."""
    h = b["hadapan"]
    if h != "auto": return str((SINI / h).resolve()), 1
    p = scan.fail(f); titik = b.get("hadapan_titik", []); d = KERJA / "depan" / (p.name + hashlib.md5(repr(titik).encode()).hexdigest()[:6]); d.mkdir(parents=True, exist_ok=True)
    perlu = range(1, n+1) if saat is None else sorted({min(n, 1 + int((x - b["mula"])*30 + .01)) for x in saat if b["mula"] <= x <= _tamat(t, i) + .95}); perlu = [k for k in perlu if not (d / f"{k:04d}.webp").exists()]
    if perlu:
        simpan = lambda k, im, m: scan.tulis(d / f"{k:04d}.webp", scan.bersih(im, m), [cv2.IMWRITE_WEBP_QUALITY, 90])
        with scan.Pengimbas() as s, ThreadPoolExecutor(4) as e:
            kerja = []
            for k in perlu:
                im = scan.baca(p / f"{k:04d}.jpg"); m = scan.utama(s.topeng(im))
                for q in titik: m = np.maximum(m, scan.utama(s.topeng(im, (q[0]/540, q[1]/960))))
                kerja.append(e.submit(simpan, k, im, m))
                while len(kerja) > 8: kerja.pop(0).result()
            [w.result() for w in kerja]
        print(f"babak {i+1}: siap potong {len(perlu)} gambar untuk bahagian depan", flush=True)
    return d, n

def halaman(t, frame, saat=None):
    LAPOR.clear(); W = warna; J = W.rgb(t.WARNA_JENAMA); PUTIH = np.array([255., 255, 255]); B = t.BABAK
    cerah = W.terang(J) > .3                                             # jenama warna cerah (kuning, pastel): kad gelap neutral, warna jenama jadi aksen
    gelap = np.array([34., 34, 36])*.88 + J*.12 if cerah else J.copy()
    while W.kontra(PUTIH, gelap) < 9: gelap *= .94                       # warna kad: warna jenama yang digelapkan
    utama = J.copy()
    if not cerah:
        while W.kontra(PUTIH, utama) < 4.5: utama = utama*.97
    atas = gelap if cerah else PUTIH; atas_putih = gelap if cerah else utama   # tulisan atas warna jenama, dan tulisan atas butang putih
    rg = lambda c, a: f"rgba({','.join(str(int(min(255, x))) for x in c)},{a:.2f})"
    latar_b = {}
    def latar(i, x, y, w, h):
        if B[i].get("jenis") == "peta": return np.array([244., 242, 238])
        if i not in frame: return gelap
        if i not in latar_b: latar_b[i] = W.latar(*frame[i], 0)
        g = latar_b[i][:, max(0, y//5):max(1, (y+h)//5), max(0, x//5):max(1, (x+w)//5)].reshape(-1, 3); return np.percentile(g, 80, 0) if len(g) else gelap
    kad = []; html = []; n = 0
    logo = lambda s, k="": f'<div class="lg {k}" style="width:{s}px;height:{s}px;{f"background:{t.LOGO_LATAR};border-radius:{s*.24:.0f}px;padding:{s*.12:.0f}px;" if t.LOGO_LATAR else ""}"><img src="{URI(t.LOGO)}"></div>' if t.LOGO else ""
    def tambah(i, k, a, z, w, h, r, isi, kelas="", js=None, dx=0):
        nonlocal n; x, y = k["pos"]; x += dx; id = f"k{n}"; n += 1; lt = latar(i, x, y, w, h); al = .64
        while al < .93 and W.kontra(PUTIH, gelap*al + lt*(1-al)) < 5.2: al += .04
        LAPOR.append((i+1, k["jenis"], round(W.kontra(PUTIH, gelap*al + lt*(1-al)), 1)))
        kad.append(dict(id=id, jenis=k["jenis"], a=a, b=z, w=w, h=h, r=r, masuk=k.get("masuk", "bawah"), keluar=k.get("keluar", "atas"), **(js or {})))
        html.append(f'<div class="gl {kelas}" id="{id}" style="--r:{r}px;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:linear-gradient(135deg,{rg(gelap*1.12, al)},{rg(gelap*.8, al)} 45%,{rg(gelap*1.25, al)})">{isi}</div>'); return kad[-1]
    muat = lambda s, had, asal: min(asal, round(asal*had/max(1, len(str(s)))))     # tulisan panjang dikecilkan
    lapis = [""]*len(B)
    for i, b, k, z in kad_semua(t):
        j = k["jenis"]; a = k["mula"]; tk = k.get("tukar", (0, 0))
        if j == "masa": tambah(i, k, a, z, k.get("lebar", 214), 88, 30, '<b></b><small></small>', "ms", dict(teks=k["teks"], kira=k.get("kira")))
        elif j == "nilai": tambah(i, k, a, z, 236, 222, 40, f'<div class="a jd" style="font-size:{muat(k["tajuk"],15,23)}px">{_(k["tajuk"])}</div><div class="a nb"></div><div class="a bt" style="left:26px"><i></i></div><div class="a bt" style="right:26px"><i></i><i class="v"></i></div>', "", dict(dari=k["dari"], ke=k["ke"], tukar=tk, unit=k.get("unit", ""), langkah=k.get("langkah", 1)))
        elif j == "cincin": tambah(i, k, a, z, 236, 222, 40, f'<div class="a jd" style="font-size:{muat(k["tajuk"],15,23)}px">{_(k["tajuk"])}</div><svg class="a" style="left:38px;top:46px" width="160" height="160" viewBox="0 0 160 160"><circle cx="80" cy="80" r="66" fill="none" stroke="#ffffff30" stroke-width="12" stroke-dasharray="311 999" stroke-linecap="round" transform="rotate(135 80 80)"/><circle class="gg" cx="80" cy="80" r="66" fill="none" stroke-width="12" stroke-dasharray="0 999" stroke-linecap="round" transform="rotate(135 80 80)"/></svg><div class="a nb"></div>', "rg", dict(dari=k["dari"], ke=k["ke"], tukar=tk, unit=k.get("unit", ""), had=k["had"], warna=[list(W.rgb(c)) for c in k.get("warna", ("#5cc8ff", "#ff6a3c"))]))
        elif j == "undur": tambah(i, k, a, z, 320, 190, 40, f'<div class="a jd" style="font-size:{muat(k["tajuk"],20,25)}px">{_(k["tajuk"])}</div><div class="a ut"><div class="cw"><div class="cr"><b>{_(k["dari"])}</b><b>{_(k["ke"])}</b></div></div><span>{_(k.get("unit",""))}</span></div>', "", dict(tukar=k["tukar"]))
        elif j == "notis": tambah(i, k, a, z, 488, 124, 38, f'<div class="a" style="left:24px;top:25px;width:74px;height:74px;border-radius:21px;background:{W.hexa(utama)};padding:11px;color:{W.hexa(atas)};font:800 42px/52px Poppins;text-align:center;text-shadow:none">{logo(52) or _(t.JENAMA[:1])}</div>' + "".join(f'<div class="a pt"><b style="font-size:{muat(x[1],23,26)}px">{_(x[1])}</b><small>{_(x[2])}</small></div>' for x in k["teks"]), "", dict(teks=k["teks"]))
        elif j == "senarai":
            N = len(k["isi"]); lb = 156 if N == 3 else 200 if N == 2 else 220; x0 = (540 - (lb*N + 14*(N-1)))//2
            for q, (s, ik, nm) in enumerate(k["isi"]): tambah(i, dict(k, pos=(x0 + q*(lb+14), k.get("y", 566))), a + q*.14, z, lb, 196, 34, f'<svg class="a" style="left:{lb/2-32}px;top:24px" width="64" height="64" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">{IKON[ik]}</svg><div class="a c" style="top:98px;font:700 {muat(nm,8*lb/156,25)}px/36px Poppins">{_(nm)}</div><div class="a ok">{TIK}</div>', "", dict(tukar=s)); kad[-1]["jenis"] = "semak"
        elif j == "tempah":
            r1, r2 = k["baris1"], k["baris2"]; XY = [(28 + q%3*148, 98 + q//3*74) for q in range(len(r1))]; y2 = 98 + (-(-len(r1)//3))*74 + 10; XY += [(28 + q%3*148, y2 + q//3*74) for q in range(len(r2))]; by = y2 + (-(-len(r2)//3))*74 + 10
            btx = W.hexa(atas_putih); tambah(i, k, a, z, 492, by + 90, 44, f'<div class="a" style="left:28px;top:24px;display:flex;align-items:center;gap:14px;font:800 {muat(t.JENAMA,11,32)}px/50px Poppins">{logo(50)}{_(t.JENAMA)}</div><div class="a" style="right:30px;top:38px;font:700 20px Poppins">{_(k.get("tajuk", t.JENIS_PRODUK))}</div>' + "".join(f'<div class="a sl" style="left:{x}px;top:{y}px;font-size:{muat(s,9,23)}px">{_(s)}</div>' for s, (x, y) in zip([*r1, *r2], XY)) + f'<div class="ln"></div><div class="a tb" style="top:{by}px;color:{btx}"><span>{_(k["butang"])}</span><u>{TIK}{_(k["siap"])}</u></div><div class="a jr"></div>', "", dict(pilih=k["pilih"], tekan=k["tekan"], xy=XY, by=by, blur=8)); LAPOR.append((i+1, "butang", round(min(W.kontra(PUTIH, atas_putih), W.kontra(atas, utama)), 1)))
        elif j == "chat":
            x, y = k.get("pos", (270, 120)); s = k.get("saiz", .72); bawah = k.get("bawah", 960); id = f"k{n}"; n += 1
            isi = "".join(f'<div class="tr">{_(m[2])}</div>' if m[1] == "hari" else f'<div class="bb {"ak" if m[1] == "aku" else "di"}"><svg class="ek" width="12" height="15" viewBox="0 0 12 15"><path d="M0 0H12C10 6 5 10 0 13Z"/></svg>{_(m[2])}<em>{_(m[3])}{CK if m[1] == "aku" else ""}</em></div>' for m in k["mesej"])
            kad.append(dict(id=id, jenis="chat", a=a, b=z, saiz=s, mesej=k["mesej"], jam=sorted([[m[0], str(m[3]).split(" ")[0]] for m in k["mesej"] if m[1] != "hari"] + [list(q) for q in k.get("jam", [])]), tinggi=min(697, (bawah - y)/s - 122 - (150 if b.get("hadapan") else 0))))
            lapis[i] += f"""<div class="pw" id="{id}" style="height:{bawah}px"><div class="ph" style="left:{x-202}px;top:{y}px"><div class="sk"><div class="a hd"><b class="pj"></b><span class="a" style="left:131px;top:11px;width:112px;height:30px;border-radius:15px;background:#000"></span>
<svg class="a" style="right:20px;top:18px" width="72" height="18" viewBox="0 0 72 18"><path d="M1 16v-4M6 16V9M11 16V6M16 16V3" stroke="#111" stroke-width="3.2" stroke-linecap="round"/><rect x="42" y="3" width="25" height="13" rx="4" fill="none" stroke="#1119" stroke-width="1.4"/><rect x="44" y="5" width="17" height="9" rx="2.4" fill="#111"/><path d="M69.5 8v3" stroke="#1119" stroke-width="2"/><path d="M24 8a9 9 0 0 1 12 0M27 12a5 5 0 0 1 6 0" fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round"/></svg>
<svg class="a" style="left:14px;top:66px" width="14" height="24" viewBox="0 0 14 24"><path d="M12 2L2 12l10 10" fill="none" stroke="#111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg><svg class="a" style="left:38px;top:55px" width="46" height="46" viewBox="0 0 52 52"><circle cx="26" cy="26" r="26" fill="#cfd6dc"/><circle cx="26" cy="20" r="9" fill="#fff"/><path d="M8 45c2-11 9-15 18-15s16 4 18 15a26 26 0 0 1-36 0" fill="#fff"/></svg>
<div class="a" style="left:94px;top:52px;font:700 {muat(k["nama"],20,19)}px/27px Inter;letter-spacing:-.3px;white-space:nowrap">{_(k["nama"])}</div><div class="a st" style="left:94px;top:79px;font:500 15px/20px Inter;color:#667781"></div>
<svg class="a" style="right:16px;top:68px" width="69" height="22" viewBox="0 0 82 26"><rect x="2" y="5" width="22" height="16" rx="4.5" fill="none" stroke="#111" stroke-width="2.4"/><path d="M24 12l8-5v12l-8-5" fill="none" stroke="#111" stroke-width="2.4" stroke-linejoin="round"/><path d="M60 4c-3 1-4 4-3 7 2 6 6 10 12 12 3 1 6 0 7-3l-6-4-3 2c-2-1-4-3-5-5l2-3z" fill="none" stroke="#111" stroke-width="2.4" stroke-linejoin="round"/></svg></div><div class="a cb"><div class="ci">{isi}</div></div></div></div></div>"""
    bk = []; badan = ""; peta = None; gw = None; angin = []
    for i, b in enumerate(B):
        z = _tamat(t, i) + (.95 if i+1 < len(B) else 1); jenis = b.get("jenis")
        if b.get("angin"): x1, x2, y0 = b["angin"]; angin.append([b["mula"] + 1.6, _tamat(t, i) + .3, x1, x2, y0])
        if jenis == "peta":
            peta = json.loads((SINI / b["peta"]).read_text(encoding="utf-8")); X, Y = peta["L"][::2], peta["L"][1::2]; bw, bh = max(X)-min(X)+1, max(Y)-min(Y)+1
            bk.append(dict(a=b["mula"], b=z, buka=b.get("buka", "pudar"), peta=1, jalan=b["jalan"], z0=min(1.4, 420/bw, 440/bh), cx=(min(X)+max(X))/2, cy=(min(Y)+max(Y))/2 + 0)); badan += f'<div class="bk" id="b{i}" style="z-index:{i}"><canvas id="pt"></canvas><div class="os">© OpenStreetMap</div></div>'; continue
        if jenis == "penutup":
            gw = b["mula"] - .5; k = dict(jenis="penutup", pos=(60, 250), masuk="bawah")
            tambah(i, k, b["mula"], t.PANJANG + 9, 420, 420, 60, f'<div class="a" style="top:44px;left:135px">{logo(150)}</div><div class="a c" style="top:{206 if t.LOGO else 130}px;font:800 {muat(t.JENAMA,8,76)}px/84px Poppins;letter-spacing:-.03em">{_(t.JENAMA)}</div><div class="a c" style="top:{300 if t.LOGO else 226}px;font:700 {muat(t.JENIS_PRODUK,18,34)}px/46px Poppins">{_(t.JENIS_PRODUK)}</div>')
            bk[-1]["b"] = t.PANJANG + 9
            if not b.get("bahan"): continue
        f, m = frame[i]; d = {}
        if b.get("hadapan"):
            p, dn = _depan(t, i, b, f, m, saat)
            if isinstance(p, str): q = KERJA / "depan" / (pathlib.Path(p).stem + "-fail"); q.mkdir(parents=True, exist_ok=True); im = scan.baca(p, cv2.IMREAD_UNCHANGED); scan.tulis(q / "0001.webp", cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 95]); p = q
            d = dict(d=p.as_uri(), dn=dn)
        bk.append(dict(a=b["mula"], b=z, buka=b.get("buka", "pudar") if i else "", f=f, n=m, z=b.get("zum", (1, 1.07)), p=b.get("pusat", (50, 50)), siang=b.get("siang"), **d))
        badan += f'<div class="bk" id="b{i}" style="z-index:{i}"><canvas class="zz" width="1080" height="1920"></canvas>{lapis[i]}{"<canvas class=\'dp zz\' width=1080 height=1920></canvas>" if d else ""}</div>'
    kl = W.rgb(t.WARNA_KAPSYEN_LATAR); ktx = PUTIH if W.kontra(PUTIH, kl) >= 4.5 else np.array([20., 20, 20]); LAPOR.append((0, "kapsyen", round(W.kontra(ktx, kl), 1)))
    kp = "".join(f'<div class="kp"><span style="background:{rg(kl, .92)};color:{W.hexa(ktx)}">{_(a)}</span></div>' for *_x, a in t.KAPSYEN)
    data = "".join(f"const {k}={json.dumps(v, ensure_ascii=False)};" for k, v in dict(BK=bk, KD=kad, KP=[k[:2] for k in t.KAPSYEN], GELAP=gw, ANGIN=angin, UTAMA=W.hexa(utama), ATAS=W.hexa(atas), SIAP=[24, 140, 84], PUTIH=[255, 255, 255]).items()).replace("</", "<\\/")
    pj = (SINI / "peta.js").read_text(encoding="utf-8").replace("M=null", "M=" + json.dumps(peta, ensure_ascii=False, separators=(",", ":"))) if peta else ""
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}:root{{--bg:{rg(gelap*.6, .5)};--g1:{rg(gelap*.75, .86)};--g2:{rg(gelap*1.5, .9)}}}</style></head><body><svg width="0" height="0" style="position:absolute"><defs id="df"></defs></svg>{badan}<div id="gw"></div><canvas id="ag" width="540" height="960"></canvas>{"".join(html)}<div class="a" id="zq" style="text-shadow:0 2px 14px var(--bg)">{_(t.AJAKAN)}</div><div class="a" id="zc" style="background:{W.hexa(utama) if cerah else "#fff"};color:{W.hexa(atas_putih)}">{_(t.BUTANG)}</div>{kp}<script>{data}{pj}{KACA}{JS}</script></body></html>'
