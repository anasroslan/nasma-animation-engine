# Scan benda utama di tengah gambar, potong bentuk dia, supaya perkataan besar duduk betul-betul di belakang dia. Jangan ubah.
# Kalau benda utama tu orang, guna model orang. Kalau produk, guna model benda.
# Model: MediaPipe (Google, Apache 2.0). Dimuat turun sekali ke _kerja/model. Scan jalan dalam Chrome komputer sendiri, gambar tak dihantar keluar.
import base64, json, hashlib, pathlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
HTML = """<!doctype html><script type="module">
import {FilesetResolver,ImageSegmenter,InteractiveSegmenter} from '/vision_bundle.mjs';
const v=await FilesetResolver.forVisionTasks('');
const buat=(K,f)=>d=>K.createFromOptions(v,{baseOptions:{modelAssetPath:f,delegate:d},runningMode:'IMAGE',outputConfidenceMasks:true,outputCategoryMask:false});
const cuba=async b=>{try{return await b('GPU')}catch(e){return await b('CPU')}};const s=await cuba(buat(ImageSegmenter,'/orang.tflite')),q=await cuba(buat(InteractiveSegmenter,'/benda.tflite'));
window.scan=async(b,titik)=>{const i=new Image();i.src='data:image/jpeg;base64,'+b;await i.decode();const r=titik&&titik!=='tangan'?q.segment(i,{keypoint:{x:titik[0],y:titik[1]}}):s.segment(i),m=r.confidenceMasks[titik==='tangan'?2:titik?r.confidenceMasks.length-1:0],a=m.getAsFloat32Array(),u=new Uint8Array(a.length);for(let k=0;k<a.length;k++)u[k]=255*(titik?a[k]:1-a[k]);const o=[m.width,m.height,btoa(Array.from({length:Math.ceil(u.length/8192)},(_,k)=>String.fromCharCode(...u.subarray(k*8192,(k+1)*8192))).join(''))];r.close();return o};
window.kelas=async b=>{const i=new Image();i.src='data:image/jpeg;base64,'+b;await i.decode();const r=s.segment(i),o=r.confidenceMasks.map(m=>{const a=m.getAsFloat32Array();let n=0;for(let k=0;k<a.length;k++)n+=a[k]>.5;return n/a.length});r.close();return o};
window.ukur=async(t,z)=>{const g=document.createElement('canvas').getContext('2d');g.font=`500 ${z}px "Playfair Display"`;return g.measureText(t).width};
window.siap=1</script><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&display=block" rel="stylesheet"><p style="font:500 20px 'Playfair Display'">a</p>"""

def _box(x, r): return cv2.blur(x, (2*r+1, 2*r+1))
def _guided(I, p, r, e):
    mI = _box(I, r); mp = _box(p, r); a = (_box(I*p, r) - mI*mp)/(_box(I*I, r) - mI*mI + e); return _box(a, r)*I + _box(mp - a*mI, r)
def _utama(m):
    """Simpan orang utama sahaja (yang paling besar dan paling hampir ke tengah)."""
    n, lab, st, ct = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8))
    if n <= 2: return m
    w = m.shape[1]; k = 1 + int(np.argmax([st[i, 4]*(1 - .6*abs(ct[i][0]/w - .5)*2) for i in range(1, n)])); d = cv2.dilate((lab == k).astype(np.uint8), np.ones((25, 25), np.uint8)); return m*d

_G = "https://storage.googleapis.com/mediapipe-models/"; _J = "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/"
FAIL = {"orang.tflite": _G + "image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite", "benda.tflite": _G + "interactive_segmenter/magic_touch/float32/1/magic_touch.tflite",
        "vision_bundle.mjs": _J + "vision_bundle.mjs", "vision_wasm_internal.js": _J + "wasm/vision_wasm_internal.js", "vision_wasm_internal.wasm": _J + "wasm/vision_wasm_internal.wasm"}
def _model():
    """Muat turun fail scan sekali sahaja (kira-kira 30 MB)."""
    d = pathlib.Path(__file__).parent / "_kerja" / "model"; d.mkdir(parents=True, exist_ok=True)
    def ambil(n):
        f = d / n
        if not f.exists(): s = d / (n + ".separuh"); urllib.request.urlretrieve(FAIL[n], s); s.replace(f)
    if any(not (d / n).exists() for n in FAIL): print("Muat turun model scan, kali pertama sahaja...", flush=True)
    with ThreadPoolExecutor(5) as e: list(e.map(ambil, FAIL))
    return d

def scan(t, frame, saat=None):
    """saat: senarai saat untuk semak sahaja. None: semua gambar. Pulangkan {nombor babak: dict(f, n, y, kepala, saiz, garis)}."""
    from playwright.sync_api import sync_playwright
    o = {}; b_ = pg = p = None
    def buka():
        nonlocal b_, pg, p
        if pg: return
        p = sync_playwright().start(); b_ = p.chromium.launch(channel="chrome", args=["--use-angle=d3d11", "--ignore-gpu-blocklist"]); pg = b_.new_page()
        d = _model(); jenis_fail = {".mjs": "text/javascript", ".js": "text/javascript", ".wasm": "application/wasm", ".tflite": "application/octet-stream"}
        def beri(r):
            n = urllib.parse.urlparse(r.request.url).path.strip("/"); f = d / n
            r.fulfill(path=str(f), content_type=jenis_fail[f.suffix]) if n in FAIL else r.fulfill(body=HTML, content_type="text/html")
        pg.route("https://scan.test/**", beri); pg.goto("https://scan.test/"); pg.wait_for_function("window.siap===1", timeout=90000); pg.evaluate("document.fonts.load('500 40px \"Playfair Display\"')")
    def topeng(im, y0, titik=None):
        """Topeng 0..1 untuk segi empat 1080 x 1080 bermula y0. titik: (x, y) dalam segi empat tu untuk scan produk."""
        s = cv2.resize(im[y0:y0+1080], (512, 512), interpolation=cv2.INTER_AREA); w, h, u = pg.evaluate("([b,t])=>scan(b,t)", [base64.b64encode(cv2.imencode(".jpg", s, [1, 95])[1]).decode(), titik])
        m = np.frombuffer(base64.b64decode(u), np.uint8).reshape(h, w).astype(np.float32)/255; return cv2.resize(m, (540, 540), interpolation=cv2.INTER_CUBIC)
    try:
        for i, b in enumerate(t.BABAK):
            if not b.get("perkataan"): continue
            uri, n = frame[b["klip"]]; d0 = pathlib.Path(urllib.request.url2pathname(urllib.parse.urlparse(uri).path)); dy = b.get("anjak", 0); adj = dy == "auto"; dy = 0 if adj else dy; teks, sz, garis = b["perkataan"][:3]
            akhir = t.BABAK[i+1]["mula"] + 1.2 if i+1 < len(t.BABAK) else t.PANJANG; N = min(n, int((akhir - b["mula"])*30) + 2)
            kunci = hashlib.md5(json.dumps([uri, N, dy, adj, teks, sz, garis, b.get("depan"), 10]).encode()).hexdigest()[:10]; d = d0.parent.parent / "orang" / f"{i+1}-{kunci}"
            baca = lambda k: cv2.imread(str(d0 / f"{k:04d}.jpg"))
            def potong(im, y0, T, tangan):
                if T is None: return _utama(topeng(im, y0))
                m = _utama(topeng(im, y0, [T[0]/1080, min(.97, max(.03, (T[1] - y0)/1080))])); return np.maximum(m, topeng(im, y0, "tangan")) if tangan else m
            if not (d / "siap.json").exists():
                buka(); d.mkdir(parents=True, exist_ok=True)
                # 1. benda utama di tengah: orang atau produk?
                tengah = baca(max(1, N//2)); K = pg.evaluate("b=>kelas(b)", base64.b64encode(cv2.imencode(".jpg", cv2.resize(tengah[420:1500], (512, 512)))[1]).decode()); K0 = pg.evaluate("b=>kelas(b)", base64.b64encode(cv2.imencode(".jpg", cv2.resize(tengah[:1080], (512, 512)))[1]).decode())
                muka = max(K[3], K0[3]); jenis = b.get("depan") or ("orang" if (muka > .004 and max(k[1] + k[2] + k[4] for k in (K, K0)) > .03) or (max(K[1], K0[1]) > .01 and max(K[4], K0[4]) > .05) else "produk"); tangan = jenis == "produk" and K[2] > .01
                titik = None
                if jenis == "produk":
                    calon = []
                    for px, py in ((.5, .5), (.5, .35), (.5, .65), (.38, .5), (.62, .5)):
                        m = topeng(tengah, 420, [px, py]) > .5; l = m.mean(); tepi = np.r_[m[:, 0], m[:, -1]].mean()
                        if .02 < l < .75 and tepi < .35: ys, xs = np.nonzero(m); calon.append((l*(1 - abs(xs.mean()/540 - .5)*1.5), float(np.median(xs)*2), float(np.median(ys)*2 + 420)))
                    if not calon: print(f"babak {i+1}: tak jumpa benda utama di tengah, perkataan diletak di depan", flush=True); (d / "siap.json").write_text(json.dumps(dict(n=0, y=0, dy=dy, kepala=0, jenis="tiada", saiz=160 if sz == "auto" else sz, garis=320 if garis == "auto" else garis))); o[i] = json.loads((d / "siap.json").read_text()) | dict(f=d.as_uri()); continue
                    titik = max(calon)[1:]
                # cari atas kepala, atau atas produk
                ats = []
                for k in np.linspace(1, N, 7).astype(int):
                    m = potong(baca(int(k)), 0, titik, False); r = np.flatnonzero((m > .6).sum(1) > 14); ats.append(r[0] + dy if len(r) else 540)
                kepala = int(np.median(ats))
                if adj:      # turunkan gambar kalau bahagian atas sempit dan dinding di situ kosong
                    mahu = int(min(kepala - 6, 300 - kepala)); jalur = cv2.cvtColor(tengah[:max(2, 2*mahu)], cv2.COLOR_BGR2GRAY) if mahu > 0 else None
                    if mahu > 0 and jalur.std() < 22: dy = mahu; kepala += dy
                # 2. saiz dan tempat perkataan, kalau ditulis "auto"
                if sz == "auto": sz = int(min(212, 480/pg.evaluate("t=>ukur(t,100)", teks)*100))
                if garis == "auto":
                    masuk = -.13 if set(teks) & set("gjpqyQ") else -.02 if set(teks) & set(".,") else .04 if jenis == "produk" else .10      # ekor huruf, titik dan koma jangan sampai tertutup
                    garis = round(kepala + sz*masuk)              # bahagian bawah huruf masuk sikit di belakang kepala
                    if garis - sz*.74 < 146: sz = int(min(sz, max(60, (kepala - 146)/.64))); garis = round(kepala + sz*masuk)
                (d / "siap.json").write_text(json.dumps(dict(n=N, dy=dy, jenis=jenis, tangan=bool(tangan), titik=titik, kepala=kepala, saiz=sz, garis=garis, y=max(0, int((garis - sz - dy)*2))))); print(f"babak {i+1}: {jenis}, bahagian atas pada {kepala}, perkataan saiz {sz}", flush=True)
            # 3. potong benda tu, hanya di kawasan perkataan dan gambar yang diperlukan
            q = json.loads((d / "siap.json").read_text()); o[i] = q | dict(f=d.as_uri())
            if not q["n"]: continue
            a = q["y"]; z = min(1920, int((q["garis"] + 150 + q["saiz"]*.4 - q["dy"])*2)); y0 = max(0, min(a, 840)); tamat = t.BABAK[i+1]["mula"] + 1.2 if i+1 < len(t.BABAK) else 1e9
            perlu = range(1, N+1) if saat is None else sorted({min(N, 1 + int((s - b["mula"])*30 + .01)) for s in saat if b["mula"] <= s < tamat}); perlu = [k for k in perlu if not (d / f"{k:04d}.webp").exists()]
            if not perlu: continue
            buka(); M = {}
            def ambil(k):
                k = min(max(k, 1), N)
                if k not in M:
                    im = baca(k); lama = M.get(k-1)
                    M[k] = (im, lama[1]) if lama is not None and np.abs(cv2.resize(im, (108, 192)).astype(int) - cv2.resize(lama[0], (108, 192))).mean() < .25 else (im, potong(im, y0, q["titik"], q["tangan"]))      # gambar pegun: guna topeng yang sama
                return M[k]
            def simpan(k, im, m):
                I = cv2.resize(im[y0:y0+1080], (540, 540), interpolation=cv2.INTER_AREA).astype(np.float32)/255
                g = np.clip((sum(_guided(I[..., c], m, 6, 1.5e-4) for c in range(3))/3 - .22)/.56, 0, 1)
                bg = 1 - cv2.dilate((g > .03).astype(np.float32), np.ones((9, 9))); wb = _box(bg, 40) + 1e-4; L = np.dstack([_box(I[..., c]*bg, 40)/wb for c in range(3)])      # warna latar di belakang rambut
                k0, k1 = a - y0, min(z - y0, 1080); A = cv2.resize(g, (1080, 1080), interpolation=cv2.INTER_CUBIC)[k0:k1].clip(0, 1)[..., None]; L = cv2.resize(L, (1080, 1080))[k0:k1]; C = im[y0+k0:y0+k1].astype(np.float32)/255
                F = np.where((A > .02) & (A < .98), np.clip((C - (1 - A)*L)/np.maximum(A, .15), 0, 1), C)      # buang warna latar dari tepi rambut
                cv2.imwrite(str(d / f"{k:04d}.webp"), (np.dstack([F, A])*255 + .5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 90])
            with ThreadPoolExecutor(4) as e:
                kerja = []
                for k in perlu:
                    lama = ambil(k-1)[1]; im, kini = ambil(k); kerja.append(e.submit(simpan, k, im, .25*lama + .5*kini + .25*ambil(k+1)[1]))
                    for x in [x for x in M if x < k]: del M[x]
                    while len(kerja) > 12: kerja.pop(0).result()
                [w.result() for w in kerja]
            print(f"babak {i+1}: siap potong {len(perlu)} gambar", flush=True)
    finally:
        if b_: b_.close()
        if p: p.stop()
    return o
