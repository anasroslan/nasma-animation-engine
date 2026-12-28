# Scan klip babak "cetak": benda yang lalu atas kain (contoh: seterika), tangan, kawasan kain, dan gerakan kain. Jangan ubah.
# Model: MediaPipe (Google, Apache 2.0). Dimuat turun sekali ke _kerja/model. Scan jalan dalam Chrome komputer sendiri, gambar tak dihantar keluar.
import base64, hashlib, json, pathlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
KERJA = pathlib.Path(__file__).parent / "_kerja"; W, HT = 1080, 1920
HTML = """<!doctype html><script type="module">
import {FilesetResolver,ImageSegmenter,InteractiveSegmenter} from '/vision_bundle.mjs';
const v=await FilesetResolver.forVisionTasks('');
const buat=(K,f)=>d=>K.createFromOptions(v,{baseOptions:{modelAssetPath:f,delegate:d},runningMode:'IMAGE',outputConfidenceMasks:true,outputCategoryMask:false});
const cuba=async b=>{try{return await b('GPU')}catch(e){return await b('CPU')}};const s=await cuba(buat(ImageSegmenter,'/orang.tflite')),q=await cuba(buat(InteractiveSegmenter,'/benda.tflite'));
const pek=(m,f)=>{const a=m.getAsFloat32Array(),u=new Uint8Array(a.length);for(let k=0;k<a.length;k++)u[k]=255*f(a[k]);return [m.width,m.height,btoa(Array.from({length:Math.ceil(u.length/8192)},(_,k)=>String.fromCharCode(...u.subarray(k*8192,(k+1)*8192))).join(''))]};
window.scan=async(b,titik)=>{const i=new Image();i.src='data:image/jpeg;base64,'+b;await i.decode();const o=[];let r=s.segment(i);for(const k of [2,3,4])o.push(pek(r.confidenceMasks[k],x=>x));r.close();for(const t of titik){r=q.segment(i,{keypoint:{x:t[0],y:t[1]}});o.push(pek(r.confidenceMasks[r.confidenceMasks.length-1],x=>x));r.close()}return o};
window.siap=1</script>"""
_G = "https://storage.googleapis.com/mediapipe-models/"; _J = "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/"
FAIL = {"orang.tflite": _G + "image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite", "benda.tflite": _G + "interactive_segmenter/magic_touch/float32/1/magic_touch.tflite",
        "vision_bundle.mjs": _J + "vision_bundle.mjs", "vision_wasm_internal.js": _J + "wasm/vision_wasm_internal.js", "vision_wasm_internal.wasm": _J + "wasm/vision_wasm_internal.wasm"}
def _model():
    d = KERJA / "model"; d.mkdir(parents=True, exist_ok=True)
    def ambil(n):
        f = d / n
        if not f.exists(): s = d / (n + ".separuh"); urllib.request.urlretrieve(FAIL[n], s); s.replace(f)
    if any(not (d / n).exists() for n in FAIL): print("Muat turun model scan, kali pertama sahaja...", flush=True)
    with ThreadPoolExecutor(5) as e: list(e.map(ambil, FAIL))
    return d
def _box(x, r): return cv2.blur(x, (2*r+1, 2*r+1))
def _guided(I, p, r, e): mI = _box(I, r); mp = _box(p, r); a = (_box(I*p, r) - mI*mp)/(_box(I*I, r) - mI*mI + e); return _box(a, r)*I + _box(mp - a*mI, r)
def _satu(m, pt):
    """Simpan bahagian yang bersambung dengan titik sahaja."""
    n, l, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8)); k = l[int(np.clip(pt[1], 0, m.shape[0]-1)), int(np.clip(pt[0], 0, m.shape[1]-1))]
    if k == 0: k = 1 + int(np.argmax(st[1:, 4])) if n > 1 else 0
    return m*cv2.dilate((l == k).astype(np.uint8), np.ones((7, 7), np.uint8)) if k else m*0
def babak(i, b, F, n):
    """F: folder gambar babak. Pulangkan (folder topeng, A gerakan kain, C saat setiap titik mula dilalu)."""
    kunci = hashlib.md5(json.dumps([str(F), n, b.get("benda"), b.get("kain"), 5]).encode()).hexdigest()[:10]; d = KERJA / "scan" / f"{i+1}-{kunci}"
    if (d / "siap.npz").exists(): z = np.load(d / "siap.npz"); return d, z["A"], z["C"]
    from playwright.sync_api import sync_playwright
    d.mkdir(parents=True, exist_ok=True); M = _model(); jenis = {".mjs": "text/javascript", ".js": "text/javascript", ".wasm": "application/wasm", ".tflite": "application/octet-stream"}
    baca = lambda k: cv2.imread(str(F / f"{k:04d}.jpg")); w, h = 270, 480; benda, kain = b.get("benda"), b.get("kain"); pb = np.float32(benda or (0, 0)); pk = np.float32(kain or (0, 0)); C = np.full((h, w), 99., np.float32); A = [np.eye(3)]
    lk = dict(winSize=(31, 31), maxLevel=4); g0 = p0 = None; jj, ii = np.mgrid[0:h, 0:w]
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome", args=["--use-angle=d3d11", "--ignore-gpu-blocklist"]); pg = br.new_page()
        def beri(r): x = urllib.parse.urlparse(r.request.url).path.strip("/"); r.fulfill(path=str(M / x), content_type=jenis[(M / x).suffix]) if x in FAIL else r.fulfill(body=HTML, content_type="text/html")
        pg.route("https://scan.test/**", beri); pg.goto("https://scan.test/"); pg.wait_for_function("window.siap===1", timeout=90000); lama = None
        for k in range(1, n+1):
            im = baca(k); T = [[float(q[0]/W), float(q[1]/HT)] for q, ada in ((pb, benda), (pk, kain)) if ada]
            o = pg.evaluate("([b,t])=>scan(b,t)", [base64.b64encode(cv2.imencode(".jpg", cv2.resize(im, (576, 1024), interpolation=cv2.INTER_AREA), [1, 93])[1]).decode(), T])
            o = [cv2.resize(np.frombuffer(base64.b64decode(u), np.uint8).reshape(b_, a_).astype(np.float32)/255, (w, h)) for a_, b_, u in o]
            kulit = np.maximum(o[0], o[1]); m_benda = _satu(o[3], pb/4) if benda else np.zeros((h, w), np.float32); m_kain = o[-1] if kain else np.ones((h, w), np.float32)
            depan = np.maximum(kulit, m_benda); nampak = np.clip(m_kain*(1 - depan), 0, 1); nampak = nampak if lama is None else .35*lama + .65*nampak; lama = nampak
            I = cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA).astype(np.float32)/255; x = cv2.resize(nampak, (540, 960)); x = np.clip((sum(_guided(I[..., c], x, 7, 2e-4) for c in range(3))/3 - .25)/.5, 0, 1); cv2.imwrite(str(d / f"{k:04d}.png"), (x*255).astype(np.uint8))
            # gerakan kain, dikira terus dari gambar pertama supaya tak hanyut
            g = cv2.cvtColor(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
            if g0 is None: g0 = g; p0 = cv2.goodFeaturesToTrack(g, 500, .004, 9, mask=(cv2.erode(x, np.ones((15, 15))) > .8).astype(np.uint8)*255); t0 = A[0]
            elif p0 is not None and len(p0) > 12:
                r_ = A[-1].copy(); r_[:2, 2] /= 2; duga = cv2.transform(p0, r_[:2]).astype(np.float32); q, s, _ = cv2.calcOpticalFlowPyrLK(g0, g, p0, duga.copy(), flags=cv2.OPTFLOW_USE_INITIAL_FLOW, **lk); u = q.reshape(-1, 2); v = np.clip(u.round().astype(int), 0, (539, 959)); ok = (s.ravel() > 0) & (x[v[:, 1], v[:, 0]] > .8)
                R, dalam = cv2.estimateAffinePartial2D(p0.reshape(-1, 2)[ok], u[ok], ransacReprojThreshold=2.5) if ok.sum() > 10 else (None, None)
                if R is not None and dalam.sum() > 8: R[:, 2] *= 2; A.append(np.vstack([R, [0, 0, 1]]))
                else: A.append(A[-1].copy())
            else: A.append(np.eye(3))
            if benda and (m_benda > .5).sum() > 40:
                D = np.linalg.inv(A[-1])[:2].copy(); D[:, 2] /= 4; C[(cv2.warpAffine(m_benda, D, (w, h)) > .5) & (C > 90)] = (k-1)/30
                pb = np.float32([ii[m_benda > .5].mean()*4, jj[m_benda > .5].mean()*4])
            if k % 60 == 0: print(f"babak {i+1}: scan {k}/{n}", flush=True)
        br.close()
    A = np.stack(A); q = np.ones(9)/9
    for r in range(2):
        for c in range(3): A[:, r, c] = np.convolve(np.pad(A[:, r, c], 4, mode="edge"), q, "valid")
    np.savez(d / "siap.npz", A=A, C=C); return d, A, C
