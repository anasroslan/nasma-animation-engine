# Scan orang dalam rakaman, supaya perkataan besar duduk di belakang kepala dia. Jangan ubah.
# Model: MediaPipe (Google, Apache 2.0). Dimuat turun sekali ke _kerja/model. Scan jalan dalam Chrome komputer sendiri, rakaman tak dihantar keluar.
import base64, hashlib, pathlib, urllib.request, urllib.parse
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

def scan(frame, dari, hingga, saat=None):
    """frame: folder gambar rakaman. dari, hingga: nombor gambar yang perlukan topeng. saat: nombor tertentu sahaja. Pulang (folder topeng, paras atas kepala 0..1920)."""
    from playwright.sync_api import sync_playwright
    d0 = pathlib.Path(frame); d = d0.parent.parent/"orang"/hashlib.md5(f"{d0.name}5".encode()).hexdigest()[:10]; d.mkdir(parents=True, exist_ok=True)
    semua = list(range(dari, hingga+1)); ukur = [semua[int(i)] for i in np.linspace(0, len(semua)-1, 5)]; perlu = sorted({k for k in (saat if saat is not None else semua) if dari <= k <= hingga} | set(ukur))
    baki = [k for k in perlu if not (d/f"{k:05d}.webp").exists()]
    if baki:
        print(f"Scan orang dalam {len(baki)} gambar...", flush=True); m0 = _model(); jenis = {".mjs": "text/javascript", ".js": "text/javascript", ".wasm": "application/wasm", ".tflite": "application/octet-stream"}
        with sync_playwright() as p:
            b = p.chromium.launch(channel="chrome", args=["--use-angle=d3d11", "--ignore-gpu-blocklist"]); pg = b.new_page()
            def beri(r):
                n = urllib.parse.urlparse(r.request.url).path.strip("/"); f = m0/n
                r.fulfill(path=str(f), content_type=jenis[f.suffix]) if n in FAIL else r.fulfill(body=HTML, content_type="text/html")
            pg.route("https://scan.test/**", beri); pg.goto("https://scan.test/"); pg.wait_for_function("window.siap===1", timeout=90000); M = {}
            def ambil(k):
                k = min(max(k, 1), hingga)
                if k not in M:
                    im = cv2.imread(str(d0/f"{k:05d}.jpg")); im = cv2.resize(im, (1080, round(1080*im.shape[0]/im.shape[1]))); h = min(1080, im.shape[0]); s = cv2.resize(im[:h], (512, 512), interpolation=cv2.INTER_AREA)
                    w, hh, u = pg.evaluate("([b,t])=>scan(b,t)", [base64.b64encode(cv2.imencode(".jpg", s, [1, 95])[1]).decode(), None]); m = np.frombuffer(base64.b64decode(u), np.uint8).reshape(hh, w).astype(np.float32)/255
                    M[k] = (im[:h], _utama(cv2.resize(m, (540, h//2), interpolation=cv2.INTER_CUBIC)))
                return M[k]
            def simpan(k, im, m):
                h = im.shape[0]; I = cv2.resize(im, (540, h//2), interpolation=cv2.INTER_AREA).astype(np.float32)/255; g = np.clip((sum(_guided(I[..., c], m, 6, 1.5e-4) for c in range(3))/3 - .22)/.56, 0, 1)
                bg = 1 - cv2.dilate((g > .03).astype(np.float32), np.ones((9, 9))); wb = _box(bg, 40) + 1e-4; L = cv2.resize(np.dstack([_box(I[..., c]*bg, 40)/wb for c in range(3)]), (1080, h)); A = cv2.resize(g, (1080, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]; C = im.astype(np.float32)/255
                F = np.where((A > .02) & (A < .98), np.clip((C - (1 - A)*L)/np.maximum(A, .15), 0, 1), C)      # buang warna latar dari tepi rambut
                cv2.imencode(".webp", (np.dstack([F, A])*255 + .5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 90])[1].tofile(str(d/f"{k:05d}.webp"))
            with ThreadPoolExecutor(4) as e:
                kerja = []
                for k in baki:
                    x = .25*ambil(k-1)[1] + .5*ambil(k)[1] + .25*ambil(k+1)[1]; kerja.append(e.submit(simpan, k, M[k][0], x))
                    for y in [y for y in M if y < k]: del M[y]
                    while len(kerja) > 12: kerja.pop(0).result()
                [w.result() for w in kerja]
            b.close()
    ats = []
    for k in ukur:
        a = cv2.imdecode(np.fromfile(str(d/f"{k:05d}.webp"), np.uint8), cv2.IMREAD_UNCHANGED)[..., 3]; r = np.flatnonzero((a > 150).sum(1) > 28); ats.append(r[0] if len(r) else 500)
    return d, int(np.median(ats))
