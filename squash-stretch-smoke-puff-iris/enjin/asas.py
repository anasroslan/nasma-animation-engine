# Satukan tetapan dengan animation: muat gambar, pilih babak ikut masa, kapsyen, warna kontra. Jangan ubah.
import json, pathlib, base64, mimetypes
SINI = pathlib.Path(__file__).parent; G = (".jpg", ".jpeg", ".png", ".webp", ".svg"); V = (".mp4", ".mov", ".webm", ".m4v")
def _jalan(x, f):
    if isinstance(x, dict): return {k: _jalan(v, f) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [_jalan(v, f) for v in x]
    return f(x) if isinstance(x, str) else x
def nilai(t): return {k: getattr(t, k) for k in dir(t) if k.isupper()}
def laluan(x): return x.lower().endswith(G+V) and "\n" not in x
def periksa(t, a):
    k = []
    def f(x):
        if laluan(x) and not (SINI/x).exists(): k.append(f"Fail tak jumpa: {x}")
        return x
    _jalan(nilai(t), f); b = t.BABAK
    if t.SUARA and not (SINI/t.SUARA).exists(): k.append(f"Fail tak jumpa: {t.SUARA}")
    if b[0]["mula"]: k.append("Babak pertama mesti mula = 0")
    for i, x in enumerate(b):
        z = b[i+1]["mula"] if i+1 < len(b) else t.PANJANG
        if z <= x["mula"]: k.append(f"Babak {i+1}: mula {x['mula']} mesti sebelum {z}")
        elif x.get("tumpu") is not None and not x["mula"] < x["tumpu"] < z: k.append(f"Babak {i+1}: tumpu {x['tumpu']} mesti antara {x['mula']} dan {z}")
        if "jenis" in x and x["jenis"] not in a.JENIS: k.append(f"Babak {i+1}: jenis '{x['jenis']}' tiada. Pilih: {', '.join(a.JENIS)}")
    if hasattr(a, "periksa"): k += a.periksa(t)
    if k: raise SystemExit("Betulkan tetapan dulu:\n- " + "\n- ".join(k))
def saat(t):
    o = []; b = t.BABAK
    for i, x in enumerate(b):
        z = b[i+1]["mula"] if i+1 < len(b) else t.PANJANG; d = z-x["mula"]; m = x.get("tumpu"); o += [m-.12, min(m+.55, z-.2), z-.2] if m else [x["mula"]+d*.4, z-.25]
    return sorted({round(max(.05, s), 2) for s in o})
def uri(p):
    p = (SINI/p).resolve(); return f"data:{mimetypes.guess_type(p.name)[0]};base64,"+base64.b64encode(p.read_bytes()).decode()
JS = r"""
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)},$=s=>document.querySelector(s),Q=s=>document.querySelectorAll(s);
// warna: hitung kontra, dan gelapkan atau cerahkan tulisan sampai senang dibaca
const LAPOR=window.LAPOR=[],_hx=h=>{h=h.replace('#','');if(h.length==3)h=[...h].map(x=>x+x).join('');return[0,2,4].map(i=>parseInt(h.substr(i,2),16))},_tr=c=>{const f=c.map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]},kontra=(a,b)=>{a=_tr(_hx(a));b=_tr(_hx(b));return(Math.max(a,b)+.05)/(Math.min(a,b)+.05)},_kn={};
const campur=(a,b,k)=>{a=_hx(a);b=_hx(b);return'#'+a.map((v,i)=>Math.round(v+(b[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const kon=(fg,bg,had=3)=>{const id=fg+bg+had;if(_kn[id])return _kn[id];let c=fg;if(kontra(fg,bg)<had){const ke=kontra('#ffffff',bg)>kontra('#111111',bg)?'#ffffff':'#111111';for(let k=.15;k<=1.01;k+=.05){c=campur(fg,ke,Math.min(1,k));if(kontra(c,bg)>=had)break}LAPOR.push(`${fg} atas ${bg} jadi ${c}`)}return _kn[id]=c};
const atas=bg=>kontra('#ffffff',bg)>=kontra('#1a1210',bg)?'#ffffff':'#1a1210';
const SC={},B=T.BABAK;let u=0,DR=0,TT=0,TB=0;
// u = masa dalam babak. SC.nama={X: masa tumpu asal, D: panjang asal, f}. tumpu dalam tetapan ikut suara
function masa(i,t){const b=B[i],s=SC[b.jenis]||{},z=i+1<B.length?B[i+1].mula:T.PANJANG,d=z-b.mula,X=typeof s.X=='function'?s.X(b):s.X,N=s.D||d,v=t-b.mula;
 if(b.tumpu!=null&&X){const h=b.tumpu-b.mula,k=Math.max(1,(N-X)/(d-h));return[v<h?v/h*X:X+(v-h)*k,X+(d-h)*k]}const k=Math.max(1,N/d);return[v*k,d*k]}
const _kp=T.KAPSYEN||[];
function kapsyen(t){_kp.forEach(([a,b],i)=>{const e=$('#kap'+i),k=1-Math.pow(1-Math.min(1,Math.max(0,(t-a)/.3)),3),o=Math.min(1,Math.max(0,(b-t)/.14));e.style.opacity=t<a?0:k*o;e.style.transform=`translateY(${(1-k)*26}px)`})}
async function klip(k,s){const[d,n]=KLIP[k],i=Math.max(1,Math.min(n,Math.round(s*30)+1)),im=new Image();im.src=d+'/'+String(i).padStart(4,'0')+'.jpg';await im.decode();return im}
const IM=p=>IMG[p];
"""
HUJUNG = r"""
window.go=async t=>{let i=B.length-1;while(i&&t<B[i].mula-1e-6)i--;[u,DR]=masa(i,t);TT=t;TB=i;await lukis(t,i,B[i]);kapsyen(t)};
(async()=>{await Promise.all(Object.entries(IMGS).map(async([k,s])=>{const im=new Image();im.src=s;try{await im.decode()}catch(e){throw new Error('Gambar tak boleh dibuka: '+k)}IMG[k]=im}));await Promise.all(FON.map(f=>document.fonts.load(f,'ABCabc123')));await document.fonts.ready;if(window.sedia)await window.sedia();window.ok=1})();
"""
def halaman(t, a):
    import render
    imgs = {}; kl = {}
    def f(x):
        if laluan(x):
            if x.lower().endswith(V): kl.setdefault(x, render.klip((SINI/x).resolve()))
            else: imgs.setdefault(x, uri(x) if getattr(a, "DATA", False) else (SINI/x).resolve().as_uri())
        return x
    n = nilai(t); n.pop("SUARA", 0); _jalan(n, f); js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    if hasattr(a, "sedia"): imgs.update({k: v.resolve().as_uri() for k, v in a.sedia(t).items()})     # gambar tambahan yang engine sediakan sendiri
    kap = "".join(f'<div class="kap" id="kap{i}">{x[2]}</div>' for i, x in enumerate(getattr(t, "KAPSYEN", [])))
    kepala = '<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?'+"&".join("family="+x for x in a.FAMILI)+'&display=block" rel="stylesheet">'
    css = "*{box-sizing:border-box;margin:0;padding:0}html,body{width:540px;height:960px;overflow:hidden;background:#000}body{position:relative}.a{position:absolute}.kap{position:absolute;left:24px;right:24px;text-align:center;opacity:0;text-wrap:balance;z-index:60}#cv{position:absolute;left:0;top:0;width:540px;height:960px}"+a.CSS
    ex = a.tambah(t) if hasattr(a, "tambah") else ""
    return f'<!doctype html><html><head>{kepala}<style>{css}</style>{getattr(a, "SKRIP", "")}</head><body>{a.HTML}{kap}<script>const T={js(n)},IMGS={js(imgs)},IMG={{}},KLIP={js(kl)},FON={js(a.FON)};{ex}{JS}{a.JS}{HUJUNG}</script></body></html>'
