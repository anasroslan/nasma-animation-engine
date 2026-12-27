# DROP REVEAL + TEXT BEHIND. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
import json, html as H, pathlib, warna
SINI = pathlib.Path(__file__).parent
CSS = r"""@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&family=Poppins:wght@500;600;700&display=block');
*{box-sizing:border-box;margin:0;padding:0}html,body{width:540px;height:960px;overflow:hidden}
body{}.sc{position:absolute;inset:0;overflow:hidden;display:none;background:#c9bfb2;isolation:isolate}.cam,.ly,.cy{position:absolute;inset:0}.cam canvas{position:absolute;left:0;width:540px;height:960px}
.sj .cam{filter:saturate(.86) brightness(1.02)}.hg .cam{filter:brightness(1.07) saturate(.93)}.hg .cy{background:radial-gradient(120% 70% at 85% 0,#ffe9c94d,transparent 70%);mix-blend-mode:soft-light}.sj .cy{background:linear-gradient(#8a94a01c,#5a606a14)}
.ly{mix-blend-mode:multiply}.wd{position:absolute;left:0;right:0;text-align:center;white-space:nowrap;font-family:'Playfair Display';font-weight:500;color:var(--wp);letter-spacing:-.015em;font-variant-numeric:lining-nums}.wd i{font-style:normal;display:inline-block;opacity:0}
canvas.pn{position:absolute;left:0;top:0;width:540px;height:960px}
.kp{position:absolute;left:0;right:0;top:50px;padding:0 28px;text-align:center;font:600 33px/43px Poppins;color:var(--wk);text-wrap:balance;z-index:60;display:none}.kp u{text-decoration:none;display:inline-block;white-space:pre}
#ov{position:absolute;left:0;top:0;width:540px;height:960px;z-index:50}
#lg{position:absolute;left:0;right:0;top:64px;text-align:center;opacity:0}#lg img{display:block;margin:0 auto;height:92px}#lg b{display:block;font:500 128px/136px 'Playfair Display';color:var(--wj);letter-spacing:-.02em;margin-top:-4px}#lg small{display:block;text-transform:uppercase;font:600 22px/30px Poppins;letter-spacing:.2em;text-indent:.2em;color:var(--wp)}
#nc{position:absolute;left:0;right:0;top:742px;text-align:center;font:600 34px/44px Poppins;color:var(--wk);opacity:0}#zc{position:absolute;left:80px;width:380px;height:86px;top:804px;border-radius:43px;background:var(--wj);font:700 31px/86px Poppins;text-align:center;opacity:0;box-shadow:0 14px 34px #0003}"""
JS = r"""const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),SM=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},OUT=(a,b,t)=>1-Math.pow(1-cl((t-a)/(b-a)),4),SP=(a,t,f=9,d=8)=>t<a?0:1-Math.exp(-d*(t-a))*Math.cos(f*(t-a)),L=(a,b,k)=>a+(b-a)*k,pad=n=>String(n).padStart(4,'0');
function rnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
const M=new Map(),im=async u=>{if(M.has(u))return M.get(u);const i=new Image();i.src=u;await i.decode();M.set(u,i);if(M.size>12)M.delete(M.keys().next().value);return i};
// klip setiap babak, satu gambar setiap 1/30 saat
const gerak=async t=>{for(const b of SC){if($('#'+b.id).style.display=='none')continue;const f=await im(`${b.f}/${pad(Math.min(b.n,1+Math.max(0,Math.floor((t-b.a)*30+.01))))}.jpg`),dy=b.dy;{const e=$('#c'+b.id);const g=e.getContext('2d');g.setTransform(1,0,0,1,0,0);g.drawImage(f,0,dy*2,1080,1920);if(dy){g.setTransform(1,0,0,-1,0,dy*2+1);g.drawImage(f,0,0,1080,1920)}}
 if(b.o&&b.o.n){const g=$('#k'+b.id).getContext('2d'),p=await im(`${b.o.f}/${pad(Math.min(b.o.n,1+Math.max(0,Math.floor((t-b.a)*30+.01))))}.webp`);g.clearRect(0,0,1080,1920);g.drawImage(p,0,b.o.y+dy*2)}}};
// tepi cecair: bulatan beralun
const tepi=(x,y,R,u,sd,k=1)=>{const p=[];for(let i=0;i<72;i++){const a=i/72*6.28318,w=1+k*(.055*Math.sin(a*3+sd+u*3)+.035*Math.sin(a*5-sd*2-u*4)+.018*Math.sin(a*9+u*5));p.push([x+Math.cos(a)*R*w,y+Math.sin(a)*R*w])}return p};
const D=p=>'M'+p.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join('L')+'Z',ov=$('#ov').getContext('2d');
// BENDA YANG JATUH: tambah bentuk baru di sini, kemudian tulis namanya dalam tetapan
const titisan=(x,y,s,st,c)=>{const g=ov;g.save();g.translate(x,y);g.scale(s*(1-st*.25),s*(1+st));g.beginPath();g.moveTo(0,-46);g.bezierCurveTo(7,-18,27,-4,27,16);g.arc(0,16,27,0,Math.PI);g.bezierCurveTo(-27,-4,-7,-18,0,-46);const G=g.createRadialGradient(7,24,2,0,8,46);G.addColorStop(0,c[2]);G.addColorStop(.45,c[1]);G.addColorStop(1,c[0]);g.globalAlpha=.94;g.shadowColor='#0004';g.shadowBlur=22;g.shadowOffsetY=10;g.fillStyle=G;g.fill();g.shadowColor='transparent';g.globalAlpha=.9;g.fillStyle=c[3];g.beginPath();g.ellipse(-11,6,4.5,11,.35,0,7);g.fill();g.globalAlpha=.55;g.strokeStyle=c[3];g.lineWidth=3;g.lineCap='round';g.beginPath();g.arc(0,16,19,.35,1.25);g.stroke();g.restore()};
const serbuk=(x,y,s,st,c)=>{const g=ov;g.save();for(let i=0;i<150;i++){const a=rnd(i)*6.283,r=Math.sqrt(rnd(i+300))*(26+st*20);g.globalAlpha=.3+.6*rnd(i+50);g.fillStyle=c[i%3];g.beginPath();g.arc(x+Math.cos(a)*r,y+Math.sin(a)*r-st*60*rnd(i+9),1+3*rnd(i+70),0,7);g.fill()}g.restore()};
const serpihan=(x,y,s,st,c)=>{const g=ov;g.save();g.translate(x,y);g.rotate(st*3);g.shadowColor='#0005';g.shadowBlur=20;g.shadowOffsetY=10;const G=g.createRadialGradient(-10,-12,4,0,0,46);G.addColorStop(0,c[2]);G.addColorStop(.7,c[1]);G.addColorStop(1,c[0]);g.fillStyle=G;g.beginPath();for(let i=0;i<40;i++){const a=i/40*6.283,r=42+2.5*Math.sin(a*9);g.lineTo(Math.cos(a)*r,Math.sin(a)*r)}g.fill();g.shadowColor='transparent';g.fillStyle=c[0];for(let i=0;i<9;i++){const a=i*2.4,r=8+i*3.1;g.beginPath();g.ellipse(Math.cos(a)*r,Math.sin(a)*r,5.5,4.2,a,0,7);g.fill()}g.restore()};
const butir=(x,y,R,u,a,kk,c,n,z)=>{const g=ov,q=tepi(x,y,R,u,a,kk);for(let i=0;i<n;i++){const v=q[Math.floor(rnd(i+a)*72)],o=(rnd(i+400)-.35)*46,dx=v[0]-x,dy=v[1]-y,m=Math.hypot(dx,dy)||1,r=z*(.35+rnd(i+800));g.save();g.translate(v[0]+dx/m*o+(rnd(i+33)-.5)*R*.09,v[1]+dy/m*o+(rnd(i+44)-.5)*R*.09);g.rotate(rnd(i+5)*6);g.fillStyle=c[i%3];g.beginPath();g.moveTo(-r,-r*.5);g.lineTo(r*.3,-r);g.lineTo(r,r*.3);g.lineTo(-r*.2,r);g.fill();g.restore()}};
const BENDA={titisan,serbuk,serpihan};
window.go=async t=>{
 ov.setTransform(2,0,0,2,0,0);ov.clearRect(0,0,540,960);
 SC.forEach((b,i)=>{const e=$('#'+b.id),on=t>=b.a&&t<b.b;e.style.display=on?'block':'none';if(!on)return;const z=L(b.z[0],b.z[1],SM(b.a,b.b,t)*.6+.4*cl((t-b.a)/(b.b-b.a)));$$('.cam_'+b.id).forEach(c=>c.style.transform=`scale(${z})`);e.style.zIndex=2+i;e.style.clipPath='none'});
 await gerak(t);
 for(const [a,x,y,j,s] of DR){const cair=JATUH=='titisan'||j=='air',c=j=='air'?AIR:WARNA,e=$('#'+s),dt=j=='terus'?1.15:.95;
  if(j!='terus'&&t>a-.42&&t<a){const k=(t-a+.42)/.42,yy=L(-70,y,k*k);(j=='air'?titisan:BENDA[JATUH])(x,yy,1,.35*k,c)}
  if(t<a||t>a+dt)continue;const k=(t-a)/dt,u=t-a,R=j=='terus'?L(6,1010,Math.pow(SM(0,1,k),1.5)):L(14,1010,Math.pow(k,1.7)),kk=1-.45*k,p=tepi(x,y,R,u,a,kk);e.style.clipPath=`path('${D(p)}')`;
  const g=ov;if(cair){
  const w=(j=='terus'?13:24)*(1-.35*k)*cl(u/.08),P=new Path2D(D(p)),P2=new Path2D(D(tepi(x,y,R+w*.9,u+.1,a,kk)));g.save();const both=new Path2D();both.addPath(P2);both.addPath(P);g.shadowColor='#3a200050';g.shadowBlur=26;g.shadowOffsetY=10;g.globalAlpha=j=='air'?.62:.80;const G=g.createLinearGradient(x-R,y-R,x+R,y+R);G.addColorStop(0,c[2]);G.addColorStop(.35,c[1]);G.addColorStop(.62,c[2]);G.addColorStop(1,c[0]);g.fillStyle=G;g.fill(both,'evenodd');g.shadowColor='transparent';
  g.globalAlpha=.85;g.strokeStyle=c[3];g.lineWidth=2.2;const q=tepi(x,y,R+w*.32,u,a,kk);for(const [s0,s1] of [[38,50],[52,55],[3,9]]){g.beginPath();q.slice(s0,s1).forEach((v,i)=>i?g.lineTo(...v):g.moveTo(...v));g.lineCap='round';g.stroke()}g.restore();
  }else butir(x,y,R,u,a,kk,c,JATUH=='serbuk'?900:260,JATUH=='serbuk'?3:8);
  // percikan kecil
  if(j!='terus')for(let i=0;i<9;i++){const an=-2.9+rnd(i+a)*2.7,v=230+rnd(i+a+9)*260,px=x+Math.cos(an)*v*u,py=y+Math.sin(an)*v*u+620*u*u,r=(3+rnd(i+4)*5)*(1-k);if(r>.4){g.globalAlpha=.9;g.fillStyle=c[1];g.beginPath();g.arc(px,py,r,0,7);g.fill();g.fillStyle=c[3];g.beginPath();g.arc(px-r*.3,py-r*.3,r*.3,0,7);g.fill()}}
  g.globalAlpha=1}
 // TEXT BEHIND: perkataan besar naik dari belakang orang
 WD.forEach(([s,a,b,k],n)=>{if($('#'+s).style.display=='none')return;const e=$('#w'+n),x=SM(b,b+.35,t);[...e.children].forEach((h,i)=>{const q=OUT(a+i*.055,a+.75+i*.055,t);let tr=`translateY(${(1-q)*150-x*40}px)`,op=cl(q*1.6)*(1-x);
   if(k=='melekit'){const d=SM(a+.9+rnd(i)*.5,a+2.9,t)*(.05+.16*rnd(i+7));tr+=` scaleY(${1+d})`;h.style.transformOrigin='50% 22%'}
   h.style.transform=tr;h.style.opacity=op});
  if(k=='bertompok'){const d=SM(a+.55,a+1.3,t);const g=[];for(let i=0;i<34;i++){const X=6+rnd(i+20)*88,Y=22+rnd(i+60)*52,r=5+rnd(i+90)*17;g.push(`radial-gradient(circle at ${X}% ${Y}%,rgba(0,0,0,${1-.8*d*(.5+.5*rnd(i))}) ${r*.5}px,#000 ${r}px)`)}e.style.webkitMaskImage=g.join(',');e.style.webkitMaskComposite='source-in'}
  if(k=='serap'){const d=SM(a+.8,a+2.2,t);e.style.color=`rgb(${[0,1,2].map(i=>cl(L(SERAP[0][i],SERAP[1][i],d),0,255))})`;e.style.filter=d<1?`drop-shadow(0 0 ${4*(1-d)}px ${WARNA[1]}88)`:'none'}});
 if(TP!==null){const a=TP,k=SP(a+.7,t,7,8);$('#lg').style.opacity=cl((t-a-.7)/.25);$('#lg').style.transform=`translateY(${(1-k)*31.6}px)`;const n=SP(a+1.69,t,8,8);$('#nc').style.opacity=cl((t-a-1.69)/.2);$('#nc').style.transform=`translateY(${(1-n)*26}px)`;const z=SP(a+2.1,t,8,7),d=1+.03*Math.sin(Math.max(0,t-a-3)*4.2);$('#zc').style.opacity=cl((t-a-2.1)/.15);$('#zc').style.transform=`translateY(${(1-z)*80}px) scale(${d})`}
 $$('.kp').forEach((e,i)=>{const [a,b]=KP[i],on=t>=a&&t<b;e.style.display=on?'block':'none';if(on)[...e.children].forEach((w,j)=>{const q=OUT(a+j*.09,a+.4+j*.09,t);w.style.opacity=q*(1-SM(b-.16,b,t));w.style.transform=`translateY(${(1-q)*14}px)`})});
};
Promise.all(['500 40px Poppins','600 40px Poppins','700 40px Poppins','500 40px "Playfair Display"'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))).then(()=>window.ok=1);"""

LAPOR = []          # (babak, tulisan, warna, kontra) untuk semakan
def halaman(t, frame, orang):
    global LAPOR
    """t = modul tetapan, frame = {klip: (folder gambar, bilangan)}, orang = hasil scan dari orang.py"""
    B = t.BABAK; sc = []; wd = []; dr = []; badan = ""; tp = None; kp_gaya = []; LAPOR.clear()
    for i, b in enumerate(B):
        id = f"s{i+1}"; f, n = frame[b["klip"]]; akhir = i + 1 == len(B)
        tamat = 999 if akhir else B[i+1]["mula"] + (1.15 if B[i+1]["buka"][2] == "terus" else .95)
        sc.append(dict(id=id, a=b["mula"], b=t.PANJANG if akhir else tamat, z=b.get("zum", (1, 1)), dy=(dy := orang[i]["dy"] if i in orang else 0 if b.get("anjak") == "auto" else b.get("anjak", 0)), f=f, n=n))
        if akhir: sc[-1]["b"] = t.PANJANG + 1
        lt = warna.latar(f, n, dy)
        ada = [a for a in t.KAPSYEN if b["mula"] <= a[0] < (B[i+1]["mula"] if not akhir else 999)]
        if ada: kw, kl, kv, ks = warna.pilih(lt, 50, 136, t.WARNA_KAPSYEN, tetap=b.get("warna_kapsyen"), putih=t.WARNA_CERAH); LAPOR.append((i+1, "kapsyen", kw, kv)); kp_gaya += [f"color:{kw};text-shadow:{warna.bayang(kl, ks)}"]*len(ada)
        if b.get("buka"): dr.append([b["mula"], *b["buka"], id])
        if b.get("jenis") == "penutup" or not b.get("perkataan"):
            tutup = ""
            if b.get("jenis") == "penutup":
                tp = b["mula"]; logo = f'<img src="{(SINI/t.LOGO).resolve().as_uri()}">' if t.LOGO else ""
                # nama panjang dikecilkan, dan huruf berekor (g j p q y) diberi ruang di bawah
                nama = f' style="font-size:{min(128, 1000 // max(1, len(t.JENAMA)))}px;margin-bottom:{18 if set(t.JENAMA) & set("gjpqy") else 0}px"'
                w1, l1, v1, s1 = warna.pilih(lt, 64, 330, t.WARNA_JENAMA, 80, putih=t.WARNA_CERAH); w2, l2, v2, s2 = warna.pilih(lt, 742, 890, t.WARNA_KAPSYEN, 80, putih=t.WARNA_CERAH); LAPOR += [(i+1, "jenama", w1, v1), (i+1, "ajakan", w2, v2)]
                btn = t.WARNA_CERAH if warna.kontra(warna.rgb(t.WARNA_JENAMA), warna.np.median(lt[:, 160:179, 16:92].reshape(-1, 3), 0)) < 2.5 else t.WARNA_JENAMA
                tb = max((t.WARNA_CERAH, t.WARNA_KAPSYEN), key=lambda c: warna.kontra(warna.rgb(c), warna.rgb(btn))); LAPOR.append((i+1, "butang", tb, round(warna.kontra(warna.rgb(tb), warna.rgb(btn)), 1)))
                asal = w1 == t.WARNA_JENAMA.lower(); kecil = t.WARNA_PERKATAAN if asal else w1
                tutup = f'<div id="lg" style="text-shadow:{warna.bayang(l1, s1)}">{logo}<b{nama[:-1]};color:{w1}">{H.escape(t.JENAMA)}</b><small style="color:{kecil}">{H.escape(t.JENIS_PRODUK)}</small></div><div id="nc" style="color:{w2};text-shadow:{warna.bayang(l2, s2)}">{H.escape(t.AJAKAN)}</div><div id="zc" style="background:{btn};color:{tb}">{H.escape(t.BUTANG)}</div>'
            badan += f'<div class="sc" id="{id}"><canvas class="pn" id="c{id}" width="1080" height="1920"></canvas>{tutup}</div>'; continue
        ox, oy = b.get("pusat", (50, 40)); cam = f'class="cam cam_{id}" style="transform-origin:{ox}% {oy}%"'; og = orang.get(i); w = gaya_ly = ""
        if b.get("perkataan"):
            teks, _, _, naik, kesan = b["perkataan"]; sz, garis = og["saiz"], og["garis"]; sc[-1]["o"] = dict(f=og["f"], n=og["n"], y=og["y"])
            pw, pl, pv, ps = warna.pilih(lt, garis - sz*.75, garis - sz*.2, t.WARNA_PERKATAAN, tetap=b.get("warna_perkataan"), darab=True, putih=t.WARNA_CERAH); LAPOR.append((i+1, teks, pw, pv))
            w = f'<div class="wd" id="w{len(wd)}" style="color:{pw};text-shadow:{warna.bayang(pl, ps)};top:{round(garis-sz*1.02)}px;font-size:{sz}px;line-height:{round(sz*1.32)}px">' + "".join(f'<i>{H.escape(h) if h != " " else "&nbsp;"}</i>' for h in teks) + "</div>"
            gaya_ly = ' style="mix-blend-mode:normal"' if pl else ""
            wd.append([id, b["mula"] + naik, 999, "" if kesan == "serap" and pw != t.WARNA_PERKATAAN.lower() else kesan])
        badan += f'<div class="sc {dict(cerah="hg", suram="sj").get(b.get("cahaya"), "")}" id="{id}"><div {cam}><canvas id="c{id}" width="1080" height="1920"></canvas></div><div class="ly"{gaya_ly}>{w}</div>' + (f'<div {cam}><canvas id="k{id}" width="1080" height="1920"></canvas></div>' if og else "") + '<div class="cy"></div></div>'
    kp = "".join(f'<div class="kp" style="{g}">' + " ".join(f"<u>{H.escape(w)}</u>" for w in a.split()).replace(".</u> <u>", ".</u><br><u>").replace(",</u> <u>", ",</u><br><u>" if len(a) > 22 else ",</u> <u>") + "</div>" for (_, _, a), g in zip(t.KAPSYEN, kp_gaya))
    data = "".join(f"const {k}={json.dumps(v)};" for k, v in dict(SC=sc, WD=wd, DR=dr, KP=[k[:2] for k in t.KAPSYEN], WARNA=t.WARNA_BENDA, AIR=t.WARNA_AIR, SERAP=[[float(c) for c in warna.rgb(t.WARNA_PERKATAAN)+d] for d in (-22, 30)], JATUH=t.BENDA_JATUH, TP=tp).items())
    gaya = f":root{{--wp:{t.WARNA_PERKATAAN};--wk:{t.WARNA_KAPSYEN};--wj:{t.WARNA_JENAMA}}}"
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{gaya}</style></head><body>{badan}<canvas id="ov" width="1080" height="1920"></canvas>{kp}<script>{data}{JS}</script></body></html>'
