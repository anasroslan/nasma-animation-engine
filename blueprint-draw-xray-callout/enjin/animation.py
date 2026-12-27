# BLUEPRINT DRAW + X-RAY CALLOUT. Animation penuh. Jangan ubah: tukar bahan dalam tetapan sahaja.
import json, html as H, pathlib, hashlib
import numpy as np, cv2
import warna, scan
SINI = pathlib.Path(__file__).parent; KERJA = SINI / "_kerja"
_ = lambda s: H.escape(str(s)); URI = lambda f: (SINI / f).resolve().as_uri()
CSS = r"""@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@500;700;800&display=block');
*{box-sizing:border-box;margin:0;padding:0}html,body{width:540px;height:960px;overflow:hidden;background:#000}.a{position:absolute}.c{left:0;right:0;text-align:center}
#vw{inset:0;overflow:hidden}#vf{position:absolute;inset:0;width:540px;height:960px}
.gr{left:0;top:0}.gr path{fill:none;stroke:#fff;stroke-width:4;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 3px #0009)}
.tg{font:800 21px/36px Poppins;background:#fff;color:var(--pg);padding:0 12px;border-radius:7px;white-space:nowrap}
#bp,#fw{inset:0;overflow:hidden}
.kp{left:0;right:0;text-align:center;padding:0 38px;z-index:60;font:800 33px/50px Poppins;text-wrap:balance}.kp span{background:#fff;color:var(--pg);padding:3px 13px;border-radius:8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}.k1 span{background:var(--pg);color:#fff}
.it,.bg{left:0;top:0;filter:drop-shadow(0 0 1.2px #fff) drop-shadow(0 0 1.2px #fff) drop-shadow(0 8px 9px #0006)}.ix{left:0;top:0;filter:drop-shadow(0 5px 7px #0004)}
.lb{width:180px;text-align:center;font:700 19px/24px Poppins;color:#fff}
.art{overflow:visible}.art path{fill:none;stroke:#fff;stroke-linejoin:round;stroke-linecap:round}#a2 path{stroke:var(--pg)}
.dm path{fill:none;stroke:var(--uk);stroke-width:3.5;stroke-linecap:round}.dt{font:800 27px/34px Poppins;color:var(--uk);white-space:nowrap}
#ln{left:-20px;right:-20px;height:5px;background:#fff;box-shadow:0 0 22px 7px #ffffffaa,0 0 80px 26px var(--gl)}
#gp{inset:0}#ft{filter:drop-shadow(0 26px 22px #0005)}
.cl{left:0;top:0}.cl path{fill:none;stroke:var(--lb);stroke-width:3.5}.cl circle{fill:var(--lb);stroke:#fff;stroke-width:2.5}.cp{font:800 23px/40px Poppins;background:var(--lb);color:var(--lt);padding:0 13px;border-radius:9px;white-space:nowrap}
#lg{left:0;right:0;top:92px;height:104px;display:flex;justify-content:center;align-items:center;gap:18px}#lg img{height:104px;max-width:150px;object-fit:contain}#lg b{letter-spacing:-.04em;color:var(--jn);white-space:nowrap}#sl{top:742px;padding:0 30px;font:700 28px/42px Poppins;color:var(--jn);text-wrap:balance}#zc{left:90px;width:360px;height:80px;top:822px;border-radius:40px;font:800 29px/80px Poppins;text-align:center;background:var(--bt);color:var(--btt)}"""
JS = r"""const $=s=>document.querySelector(s),A=s=>[...document.querySelectorAll(s)],cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),SM=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*t*(t*(6*t-15)+10)},O=(a,b,t)=>1-Math.pow(1-cl((t-a)/(b-a)),4),lp=(a,b,k)=>a+(b-a)*k;
const dash=(p,k)=>{p.style.strokeDasharray=k>=1?'none':`${k} 2`;p.style.opacity=k>0?1:0},op=(e,v)=>{if(!e)return;e.style.opacity=v;e.style.visibility=v>0?'':'hidden'};
const cv=$('#vf').getContext('2d'),its=A('.it'),ixs=A('.ix'),lbs=A('.lb'),bgs=A('.bg'),kps=A('.kp'),k1=A('#a1 .gk'),g1=A('#a1 .gd'),dm=A('.dm path'),dts=A('.dt'),cls=A('.cl'),cps=A('.cp'),CY=Y0+H2/2;let kini='';
const klip=async(f,n)=>{const u=`${f}/${String(n).padStart(4,'0')}.jpg`;if(u===kini)return;const m=new Image();m.src=u;await m.decode();cv.drawImage(m,0,0,1080,1920);kini=u};
const letak=(e,x,y,s,r,w,h)=>e.style.transform=`translate(${x-w/2}px,${y-h/2}px) rotate(${r}deg) scale(${s})`;
$('#gp').style.transformOrigin=`270px ${CY}px`;
window.go=async t=>{
 // 1. klip orang, garisan ikut tepi produk
 const c=C.find(c=>t>=c.a&&t<c.b);op($('#vw'),c?1:0);if(c){await klip(c.f,Math.min(c.n,c.bk||1e9,1+Math.floor((t-c.a)*30*c.laju+.01)));$('#vf').style.transformOrigin=`${c.p[0]}% ${c.p[1]}%`;$('#vf').style.transform=`scale(${lp(c.z[0],c.z[1],(t-c.a)/(c.b-c.a))})`}
 GR.forEach((g,n)=>{const s=$('#gr'+n);op(s,t>=g.m&&t<g.b?1:0);[...s.children].forEach((p,i)=>dash(p,SM(g.m+i*.35,g.m+.75+i*.35,t)));A('.tg'+n).forEach((e,i)=>{const a=g.m+.65+i*.3;op(e,t>=a&&t<g.b?O(a,a+.3,t):0);e.style.transform=`translateX(${(1-O(a,a+.3,t))*-14}px)`})});
 // 2. kertas pelan
 op($('#bp'),t>=PM&&t<SI+1.25?(PM>0?SM(PM,PM+.6,t):1):0);
 if(BR){const q=SM(BR.o-.75,BR.o-.05,t);bgs.forEach((e,i)=>{const z=SB[i],p=SM(BR.a+.9,BR.a+1.7,t),f=k=>lp(lp(z.m[k],z.t[k],p),z.k[k],q);let s=f(2);IT.forEach((b,j)=>{const v=t-(BR.o+j*BR.s);if(b.o==i&&v>0&&v<.45)s*=1+.05*Math.sin(v/.45*3.14)});op(e,t>=BR.a&&t<PL+.5?O(BR.a,BR.a+.6,t)*(1-.55*SM(BR.z,BR.z+.5,t))*(1-SM(PL,PL+.35,t)):0);letak(e,f(0),f(1),s,0,z.w,z.h)})}
 // 3. barang keluar, tersusun, kemudian rapat jadi satu
 its.forEach((e,i)=>{const z=IT[i],a=BR?BR.o+i*BR.s:PL+i*.08,k=O(a,a+.6,t),b=BR?SM(PL+.05+i*.04,PL+1.1+i*.04,t):1,s0=BR&&SB[z.o]?SB[z.o].k:[270,300,.5];let x=lp(s0[0],z.x,k),y=lp(s0[1],z.y,k)-Math.sin(k*3.14)*26,s=lp(z.k*.3,z.k,k);x=lp(x,X0+z.px*W2,b);y=lp(y,Y0+z.py*H2,b);s=lp(s,1,b);op(e,t>a&&t<SI+1.9?Math.min(1,(t-a)*8):0);letak(e,x,y,s,z.r*b,z.w,z.h);const l=lbs[i];op(l,BR&&t>a+.3&&t<PL+.4?O(a+.3,a+.6,t)*(1-SM(PL,PL+.28,t)):0)});
 // 4. garisan melukis satu produk, kemudian ukuran
 op($('#a1'),t>PL+1&&t<SI+1.9?1:0);k1.forEach((p,i)=>dash(p,SM(PL+1.15+i*.1,PL+2.55+i*.1,t)));g1.forEach((p,i)=>{const a=PL+3.6+i/g1.length*1.1;dash(p,SM(a,a+.45,t))});op($('#bi'),1-.35*SM(PL+3.6,PL+4.9,t));
 dm.forEach((p,i)=>{const a=PL+2.65+i*.4;dash(p,t<SI+1.9?SM(a,a+.5,t):0);op(dts[i],t<SI+1.9?O(a+.28,a+.68,t):0)});
 // 5. lukisan jadi produk sebenar
 const y=-30+1020*SM(SI,SI+1.1,t);op($('#fw'),(t>=SI&&t<FA)||t>=PN?1:0);$('#fw').style.clipPath=t<SI+1.2?`inset(0 0 ${Math.max(0,960-y)}px 0)`:'none';op($('#ln'),t>SI&&t<SI+1.1?1:0);$('#ln').style.top=y+'px';
 // 6. nampak bahagian dalam
 const ak=t>=PN,kc=ak?0:SM(IS-.1,IS+.65,t)*(1-SM(FA-.85,FA-.4,t)),xr=XR?SM(IS+.05,IS+.65,t)*(1-SM(FA-.85,FA-.4,t))*(ak?0:1):0,pu=.02*Math.sin(cl((t-SI-1.1)/.35)*3.14)+(XR?.02*Math.sin(cl((t-FA+.4)/.35)*3.14):0);
 op($('#ft'),1-.86*xr);op($('#a2'),.62*xr);op($('#bx'),cl(xr*3));ixs.forEach((e,i)=>{const z=IT[i],a=z.m,k=O(a,a+.55,t),sq=t>a+.32?Math.exp(-(t-a-.32)*9)*Math.sin((t-a-.32)*24)*5:0;op(e,t>a?1:0);letak(e,X0+z.px*W2,Y0+z.py*H2-(1-k)*620+sq,1,z.r*(.75+.25*k),z.w,z.h)});
 if(!ak)$('#gp').style.transform=`translateY(${-6*kc}px) scale(${lp(1,.8,kc)+pu})`;else{const k=O(PN,PN+.8,t);$('#gp').style.transform=`translateY(${430-CY+(1-k)*60+32}px) scale(${Math.min(.74,410/H2)*lp(.94,1,k)+.008*Math.sin((t-PN)*1.1)})`;op($('#ft'),k)}
 cls.forEach((s,i)=>{const [a,b]=CT[i],o=1-SM(b-.35,b,t);op(s,t>a&&t<b?o:0);dash(s.querySelector('path'),SM(a,a+.35,t));op(cps[i],t>a+.2&&t<b?O(a+.2,a+.5,t)*o:0)});
 // 7. penutup
 [['#lg',.7],['#sl',1.75]].forEach(([s,d])=>{const a=PN+d,k=O(a,a+.6,t);op($(s),t>a?k:0);$(s).style.transform=`translateY(${(1-k)*26}px)`});const z=$('#zc'),za=PN+BT,k=O(za,za+.6,t);op(z,t>za?k:0);z.style.transform=`translateY(${(1-k)*60}px) scale(${1+.025*Math.max(0,Math.sin((t-za-.7)*4.2))*(t>za+.7?1:0)})`;
 kps.forEach((e,i)=>{const[a,b]=KP[i],k=O(a,a+.4,t);op(e,t>=a&&t<b?Math.min(1,k*1.4):0);e.style.transform=`translateY(${(1-k)*16}px)`});
};
Promise.all(['700 40px Poppins','800 40px Poppins'].map(f=>document.fonts.load(f))).then(()=>document.fonts.ready).then(()=>Promise.all([...document.images].map(i=>i.decode()))).then(()=>window.ok=1);"""

LAPOR = []          # (babak, tulisan, kontra)
_tamat = lambda t, i: t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
def _cari(t, j): return next(((i, b) for i, b in enumerate(t.BABAK) if b.get("jenis") == j), (None, None))
def periksa(t):
    s = []; j = [b.get("jenis", "klip") for b in t.BABAK]; anim = [x for x in j if x in ("barang", "pelan", "siap", "isi")]
    for x in ("pelan", "siap"):
        if j.count(x) != 1: s.append(f"Mesti ada satu babak '{x}'.")
    if anim != [x for x in ("barang", "pelan", "siap", "isi") if x in anim]: s.append("Turutan babak: barang, pelan, siap, isi.")
    if j[-1] != "penutup": s.append("Babak terakhir mesti penutup.")
    if "barang" in j and not t.BARANG: s.append("Babak barang perlukan BARANG.")
    if "pelan" in j and "siap" in j and t.BABAK[j.index("siap")]["mula"] - t.BABAK[j.index("pelan")]["mula"] < 4: s.append("Babak pelan mesti sekurang-kurangnya 4 saat.")
    for f in [t.PRODUK, t.LOGO, *[x["gambar"] for x in t.BARANG + t.SUMBER]]:
        if f and not (SINI / f).exists(): s.append(f"Gambar tak jumpa: {f}")
    for i, b in enumerate(t.BABAK):
        if b.get("jenis", "klip") == "klip" and not b.get("bahan"): s.append(f"Babak {i+1} tiada bahan.")
    return s
def saat(t):
    o = {t.PANJANG - .3}
    for i, b in enumerate(t.BABAK[:-1]):
        z = _tamat(t, i); o |= {z - .12, b["mula"] + (z - b["mula"])*.5}
        if b.get("jenis") == "isi": o |= {x[0] + 1.1 for x in b.get("tunjuk", [])}
    r = []
    for x in sorted(o):
        if not r or x - r[-1] > .8: r.append(x)
    return [round(x, 2) for x in r]

def _licin(z, n):
    z = np.pad(z, ((n, n), (0, 0)), mode="wrap"); return np.stack([np.convolve(z[:, i], np.ones(2*n+1)/(2*n+1), "valid") for i in (0, 1)], 1)
def _jejak(im):
    """Garisan produk: tepi luar, dan garisan dalam dari foto."""
    h, w = im.shape[:2]; k = 1050/max(h, w); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); h, w = im.shape[:2]; im = cv2.copyMakeBorder(im, 6, 6, 6, 6, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); a = im[..., 3]; P = []
    g = cv2.cvtColor((im[..., :3]*(a[..., None]/255.) + 255*(1 - a[..., None]/255.)).astype("uint8"), cv2.COLOR_BGR2GRAY); g = cv2.createCLAHE(3, (8, 8)).apply(cv2.bilateralFilter(g, 15, 90, 15))
    def tambah(M, mn, tb, kl):
        for c in cv2.findContours(M, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0]:
            if cv2.arcLength(c, False) < mn: continue
            z = c[:, 0].astype(float) - 6; q = cv2.approxPolyDP((_licin(z, 9) if tb < 3 else _licin(z, 3)).astype(np.float32).reshape(-1, 1, 2), .7, False)[:, 0]
            if len(q) > 2: P.append(("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q) + ("Z" if tb > 3 else ""), tb, kl, q[:, 1].mean()))
    tambah((a > 120).astype("uint8")*255, 300, 5, "k"); e = cv2.Canny(g, 30, 85); e[cv2.erode(a, np.ones((9, 9))) < 120] = 0; tambah(cv2.dilate(e, np.ones((2, 2))), 170, 2.1, "d")
    P.sort(key=lambda p: (p[2] != "k", p[3])); return w, h, P[:260]
def _bentuk(p):
    """Titik kasar jadi garisan licin yang tertutup."""
    p = np.array(p, float); N = len(p); o = []
    for i in range(N):
        a, b, c, d = p[i-1], p[i], p[(i+1) % N], p[(i+2) % N]
        for t in np.linspace(0, 1, 10, endpoint=False): o.append(.5*(2*b + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (-a+3*b-3*c+d)*t**3))
    return np.round(o, 1).tolist()
def _garis(uri, n, titik):
    """Garisan luar benda di setiap titik (x, y, saiz) dalam bingkai 540 x 960, ikut scan pada gambar ke-n."""
    p = scan.fail(uri) / f"{n:04d}.jpg"; f = KERJA / "garis" / (hashlib.md5(f"{p}{titik}".encode()).hexdigest()[:10] + ".json")
    if f.exists(): return json.loads(f.read_text())
    im = scan.baca(p); o = []
    with scan.Pengimbas() as s:
        for q in titik:
            x, y = q[:2]; cx, cy = x*2, y*2; r = int((q[2] if len(q) > 2 else 260)*1.25); x0 = int(np.clip(cx - r, 0, max(0, 1080 - 2*r))); y0 = int(np.clip(cy - r, 0, max(0, 1920 - 2*r))); kc = im[y0:y0+2*r, x0:x0+2*r]; hh, ww = kc.shape[:2]
            m = s.topeng(kc, ((cx - x0)/ww, (cy - y0)/hh)); m = scan.utama(scan.bersih(kc, m)[..., 3]/255.)
            c = max(cv2.findContours(cv2.morphologyEx((m > .5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((9, 9))), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea, default=None)
            if c is None or len(c) < 60: raise SystemExit(f"Garisan: tak jumpa benda pada titik ({x}, {y}). Alih titik ke tengah benda tu.")
            z = _licin(c[:, 0].astype(float), 8); z = z[::3]; o.append(((z + [x0, y0])/2).round(1).tolist())
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(o)); return o

def _saiz(f): im = scan.baca((SINI / f).resolve(), cv2.IMREAD_UNCHANGED); return im.shape[1], im.shape[0]
def halaman(t, frame, saat=None):
    LAPOR.clear(); W = warna; PUTIH = np.array([255., 255, 255]); B = t.BABAK
    im = scan.baca((SINI / t.PRODUK).resolve(), cv2.IMREAD_UNCHANGED)
    if im.ndim < 3 or im.shape[2] < 4 or im[..., 3].min() > 200: raise SystemExit("PRODUK mesti png lutsinar. Potong dulu: python enjin/buat.py potong " + t.PRODUK)
    w, h, P = _jejak(im); sc = min(428/w, 585/h); W2, H2 = w*sc, h*sc; X0 = 270 - W2/2; Y0 = 517 - H2/2; pcm = H2/t.TINGGI_CM
    pel = W.rgb(t.WARNA_PELAN)
    while W.kontra(PUTIH, pel) < 5.5: pel = pel*.95
    pg = pel*1.0
    while W.kontra(PUTIH, pg) < 9.5: pg = pg*.95
    kertas = W.rgb(t.WARNA_KERTAS)
    if W.terang(kertas) < .55: raise SystemExit("WARNA_KERTAS mesti warna cerah.")
    lb = W.rgb(t.WARNA_LABEL)
    while W.terang(lb) < .3 and W.kontra(PUTIH, lb) < 4.5: lb = lb*.97
    lt = max((PUTIH, pg*.5), key=lambda c: W.kontra(c, lb)); jn = W.rgb(t.WARNA_JENAMA)
    while W.kontra(jn, kertas*.93) < 4.5: jn = jn*.93
    bt = W.rgb(t.WARNA_JENAMA); btt = max((PUTIH, pg*.4), key=lambda c: W.kontra(c, bt)); uk = W.rgb(t.WARNA_UKURAN); uk = uk if W.kontra(uk, pel) >= 4.5 else np.array([255., 214, 90]) if W.kontra([255, 214, 90], pel) >= 4.5 else PUTIH
    LAPOR.extend([(0, "kertas pelan", round(W.kontra(PUTIH, pel), 1)), (0, "ukuran", round(W.kontra(uk, pel), 1)), (0, "kapsyen", round(W.kontra(PUTIH, pg), 1)), (0, "label", round(W.kontra(lt, lb), 1)), (0, "jenama", round(W.kontra(jn, kertas*.93), 1)), (0, "butang", round(W.kontra(btt, bt), 1))])
    iB, bB = _cari(t, "barang"); iP, bP = _cari(t, "pelan"); iS, bS = _cari(t, "siap"); iI, bI = _cari(t, "isi"); PN = B[-1]["mula"]; PL, SI = bP["mula"], bS["mula"]; IS = bI["mula"] if bI else 1e6
    FA = _tamat(t, iI if bI else iS); xray = bool(bI and t.BARANG and bI.get("xray", True)); jalur = lambda i: bool(iS is not None and i >= iS and B[i].get("jenis") in ("siap", "isi", "penutup"))
    # klip dan garisan
    C = []; GR = []; gr = tg = ""; asal = None
    for i, b in enumerate(B):
        if b.get("jenis", "klip") != "klip": continue
        f, n = frame[i]; a, z = b["mula"], _tamat(t, i) + (.6 if B[i+1].get("jenis") in ("barang", "pelan") else 0); bk = max(1, min(n, int((b["beku"] - (b.get("potong") or (0,))[0])*30))) if b.get("beku") else 0
        C.append(dict(a=a, b=z, f=f, n=n, bk=bk, laju=b.get("laju", 1), z=b.get("zum", (1, 1)), p=b.get("pusat", (50, 45))))
        g = b.get("garis")
        if g:
            if not bk: raise SystemExit(f"Babak {i+1}: garis perlukan beku, supaya garisan duduk tepat atas benda.")
            D = [_bentuk(p) for p in g["bentuk"]] if g.get("bentuk") else _garis(f, bk, g["titik"]); C[-1]["z"] = (1, 1); q = len(GR); GR.append(dict(m=g["mula"], b=z)); gr += f'<svg class="a gr" id="gr{q}" width="540" height="960">' + "".join('<path pathLength="1" d="M' + "L".join(f"{x} {y}" for x, y in d) + 'Z"/>' for d in D) + "</svg>"
            tg += "".join(f'<div class="a tg tg{q}" style="left:{x}px;top:{y}px">{_(s)}</div>' for s, x, y in g.get("label", []))
            if iB and i == iB - 1: asal = [np.array(d) for d in D]
    # tempat barang datang (beg lama, kotak, rak) dan barang
    ns = len(t.SUMBER); SB = []; bg = ""
    for i, x in enumerate(t.SUMBER):
        a, b = _saiz(x["gambar"]); th = 330 if a < b else 216; lw = th*a/b; q = 540/ns; cx = q*(i + .5); s1 = min(1, (q - 24)/lw); m = [cx, 480, .6]
        if asal and len(asal) == ns: d = asal[i]; m = [float((d[:, 0].min()+d[:, 0].max())/2), float((d[:, 1].min()+d[:, 1].max())/2), float(np.ptp(d[:, 1])/th)]
        SB.append(dict(w=lw, h=th, m=m, t=[cx, 480, s1], k=[cx, 252, min(s1*.55, 180/th)])); bg += f'<img class="a bg" src="{URI(x["gambar"])}" style="height:{th}px;width:{lw}px">'
    N = len(t.BARANG); SZ = [_saiz(x["gambar"]) for x in t.BARANG]; cmw = [x["cm"]*a/b for x, (a, b) in zip(t.BARANG, SZ)]; lj = 3 if N > 4 else 2; brs = [list(range(k, min(N, k+lj))) for k in range(0, N, lj)]; IT = []; itm = ixm = lbm = ""
    if N:
        ay = 364 if ns else 200; ruang = 905 - ay - 38*len(brs); th = [max(t.BARANG[k]["cm"] for k in r) for r in brs]; S = min(ruang/sum(th), min((500 - 26*len(r))/sum(cmw[k] for k in r) for r in brs), 9); y = ay; sus = {}
        for r, q in zip(brs, th):
            y += q*S; jr = (540 - sum(cmw[k] for k in r)*S)/(len(r)+1); x = jr
            for k in r: sus[k] = (x + cmw[k]*S/2, y); x += cmw[k]*S + jr
            y += 38
        # susunan dalam produk kalau tak ditulis: berbaris dari bawah
        cx, cy, bt_ = .14, .95, 0; dlm = {}
        for k in sorted(range(N), key=lambda k: -t.BARANG[k]["cm"]*cmw[k]):
            lw, lh, pus = cmw[k]*pcm/W2, t.BARANG[k]["cm"]*pcm/H2, 0
            if lw > .7: lw, lh, pus = t.BARANG[k]["cm"]*pcm/W2, cmw[k]*pcm/H2, 90      # terlalu lebar: tegakkan
            if cx + lw > .9 and cx > .15: cx = .14; cy -= bt_*.82; bt_ = 0
            dlm[k] = (min(.86 - lw/2, cx + lw/2) if lw < .7 else .5, max(.12 + lh/2, cy - lh/2), pus); cx += lw + .02; bt_ = max(bt_, lh)
    ms = (bI or {}).get("masuk") or [IS + .8 + k*max(.25, (FA - IS - 2.6)/max(1, N)) for k in range(N)]
    for k, (x, (a, b)) in enumerate(zip(t.BARANG, SZ)):
        X, Y = x.get("susun") or sus[k]; q = x.get("dalam") or dlm[k]; q = (*q, 0)[:3]; th = x["cm"]*pcm; lw = th*a/b; Sx = x.get("skala", S)
        IT.append(dict(w=lw, h=th, k=Sx/pcm, o=x.get("dari", 0), x=X, y=Y - x["cm"]*Sx/2, px=q[0], py=q[1], r=q[2], m=ms[k])); g = f'style="z-index:{x.get("lapis", k+1)};height:{th:.0f}px;width:{lw:.0f}px" src="{URI(x["gambar"])}"'; itm += f'<img class="a it" {g}>'; ixm += f'<img class="a ix" {g}>'; lbm += f'<div class="a lb" style="left:{X-90:.0f}px;top:{Y+5:.0f}px">{_(x["nama"])}</div>'
    BR = None
    if bB: a, z = bB.get("keluar") or (bB["mula"] + 1.2, PL - 1.4); BR = dict(a=bB["mula"], o=a, s=(z - a)/max(1, N-1), z=PL - .9)
    uks = list(t.UKURAN or []); uks += [None]*(3-len(uks)); dmp = ""; dtp = ""
    for s, d, x, y in ((uks[0], f"M34 {Y0}V{Y0+H2}M22 {Y0}H46M22 {Y0+H2}H46", 8, Y0-46), (uks[1], f"M{X0+10} {Y0+H2+34}H{X0+W2-10}M{X0+10} {Y0+H2+22}V{Y0+H2+46}M{X0+W2-10} {Y0+H2+22}V{Y0+H2+46}", 222, Y0+H2+44), (uks[2], f"M{X0+W2-8} {Y0+H2+20}L{X0+W2+38} {Y0+H2-46}M{X0+W2-18} {Y0+H2+13}L{X0+W2+2} {Y0+H2+27}M{X0+W2+28} {Y0+H2-53}L{X0+W2+48} {Y0+H2-39}", min(445, X0+W2-42), Y0+H2+44)):
        if s: dmp += f'<path pathLength="1" d="{d}"/>'; dtp += f'<div class="a dt" style="left:{x:.0f}px;top:{y:.0f}px">{_(s)}</div>'
    art = "".join(f'<path class="g{k}" pathLength="1" d="{d}" stroke-width="{tb}"/>' for d, tb, k, _y in P); svg = lambda i: f'<svg class="a art" id="{i}" style="left:{X0}px;top:{Y0}px" width="{W2}" height="{H2}" viewBox="0 0 {w} {h}">{art}</svg>'
    CT = []; cp = ""
    for x in (bI or {}).get("tunjuk", []):
        s, teks, (fx, fy), (cx, cy) = x[:4]; CT.append((s, x[4] if len(x) > 4 else FA - .7)); ax = 270 + (X0 + fx*W2 - 270)*.8; ay = Y0 + H2/2 + (Y0 + fy*H2 - Y0 - H2/2)*.8 - 6; lebar = 26 + 13.2*len(teks); cx = min(cx, 528 - lebar); lx = cx + min(48, lebar/2) if ax > cx + lebar/2 or lebar > 200 else cx + lebar/2
        cp += f'<svg class="a cl" width="540" height="960"><circle cx="{ax:.0f}" cy="{ay:.0f}" r="8"/><path pathLength="1" d="M{ax:.0f} {ay:.0f}L{lx:.0f} {cy + (38 if cy < ay else 4)}"/></svg><div class="a cp" style="left:{cx:.0f}px;top:{cy}px">{_(teks)}</div>'
    grid = lambda c, a, b: f"repeating-linear-gradient(0deg,rgba({c},{a}) 0 1.5px,transparent 1.5px 100px),repeating-linear-gradient(90deg,rgba({c},{a}) 0 1.5px,transparent 1.5px 100px),repeating-linear-gradient(0deg,rgba({c},{b}) 0 1px,transparent 1px 20px),repeating-linear-gradient(90deg,rgba({c},{b}) 0 1px,transparent 1px 20px)"
    pgs = ",".join(str(int(x)) for x in pg); kp = ""
    for k in t.KAPSYEN:
        i = max(j for j, b in enumerate(B) if b["mula"] <= k[0] + .3); y = k[3] if len(k) > 3 else 78; kp += f'<div class="a kp {"k1" if jalur(i) else ""}" style="top:{y}px"><span>{_(k[2])}</span></div>'
    nz = min(78, round(700/max(1, len(t.JENAMA)) if t.LOGO else 860/max(1, len(t.JENAMA)))); logo = f'<img src="{URI(t.LOGO)}">' if t.LOGO else ""; hx = W.hexa
    data = "".join(f"const {k}={json.dumps(v)};" for k, v in dict(X0=X0, Y0=Y0, W2=W2, H2=H2, C=C, GR=GR, IT=IT, SB=SB, BR=BR, KP=[k[:2] for k in t.KAPSYEN], CT=CT, PM=bB["mula"] if bB else PL, PL=PL, SI=SI, IS=IS, FA=FA, PN=PN, XR=xray, BT=min(4.2, (t.PANJANG - PN)*.5)).items())
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}:root{{--pg:{hx(pg)};--uk:{hx(uk)};--lb:{hx(lb)};--lt:{hx(lt)};--jn:{hx(jn)};--bt:{hx(bt)};--btt:{hx(btt)};--gl:{hx(np.minimum(255, pel*1.6))}99}}#bp{{background:{grid("255,255,255", .14, .06)},radial-gradient(circle at 50% 45%,{hx(pel)},{hx(pel*.5)})}}#fw{{background:{grid(pgs, .08, .04)},radial-gradient(circle at 50% 42%,{hx(kertas)},{hx(kertas*.89)})}}</style></head><body><div class="a" id="vw"><canvas id="vf" width="1080" height="1920"></canvas></div><div class="a" id="bp"></div>{gr}{tg}{bg}<div class="a" id="bi" style="inset:0">{itm}</div>{lbm}{svg("a1")}<svg class="a dm" style="left:0;top:0" width="540" height="960">{dmp}</svg>{dtp}
<div class="a" id="fw"><div class="a" id="gp"><div class="a" id="bx" style="inset:0">{ixm}</div>{svg("a2")}<img class="a" id="ft" src="{URI(t.PRODUK)}" style="left:{X0}px;top:{Y0}px;width:{W2}px;height:{H2}px"></div>{cp}<div class="a" id="lg">{logo}<b style="font:800 {nz}px/96px Poppins">{_(t.JENAMA)}</b></div><div class="a c" id="sl">{_(t.AYAT_PENUTUP)}</div><div class="a" id="zc">{_(t.BUTANG)}</div></div><div class="a" id="ln"></div>{kp}<script>{data}{JS}</script></body></html>"""
