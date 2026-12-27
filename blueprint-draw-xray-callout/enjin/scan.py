# Scan orang atau benda dalam gambar, dan potong bentuk dia. Jangan ubah.
# Model: MediaPipe (Google, Apache 2.0). Dimuat turun sekali ke _kerja/model. Scan jalan dalam komputer sendiri, gambar tak dihantar keluar.
import base64, pathlib, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
HTML = """<!doctype html><script type="module">
import {FilesetResolver,ImageSegmenter,InteractiveSegmenter} from '/vision_bundle.mjs';
const v=await FilesetResolver.forVisionTasks('');
const buat=(K,f)=>d=>K.createFromOptions(v,{baseOptions:{modelAssetPath:f,delegate:d},runningMode:'IMAGE',outputConfidenceMasks:true,outputCategoryMask:false});
const cuba=async b=>{try{return await b('GPU')}catch(e){return await b('CPU')}};const s=await cuba(buat(ImageSegmenter,'/orang.tflite')),q=await cuba(buat(InteractiveSegmenter,'/benda.tflite'));
window.scan=async(b,titik)=>{const i=new Image();i.src='data:image/jpeg;base64,'+b;await i.decode();const r=titik?q.segment(i,{keypoint:{x:titik[0],y:titik[1]}}):s.segment(i),m=r.confidenceMasks[titik?r.confidenceMasks.length-1:0],a=m.getAsFloat32Array(),u=new Uint8Array(a.length);for(let k=0;k<a.length;k++)u[k]=255*(titik?a[k]:1-a[k]);const o=[m.width,m.height,btoa(Array.from({length:Math.ceil(u.length/8192)},(_,k)=>String.fromCharCode(...u.subarray(k*8192,(k+1)*8192))).join(''))];r.close();return o};
window.siap=1</script>"""
_G = "https://storage.googleapis.com/mediapipe-models/"; _J = "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/"
FAIL = {"orang.tflite": _G + "image_segmenter/selfie_multiclass_256x256/float32/latest/selfie_multiclass_256x256.tflite", "benda.tflite": _G + "interactive_segmenter/magic_touch/float32/1/magic_touch.tflite",
        "vision_bundle.mjs": _J + "vision_bundle.mjs", "vision_wasm_internal.js": _J + "wasm/vision_wasm_internal.js", "vision_wasm_internal.wasm": _J + "wasm/vision_wasm_internal.wasm"}
def _model():
    d = pathlib.Path(__file__).parent / "_kerja" / "model"; d.mkdir(parents=True, exist_ok=True)
    def ambil(n):
        f = d / n
        if not f.exists(): s = d / (n + ".separuh"); urllib.request.urlretrieve(FAIL[n], s); s.replace(f)
    if any(not (d / n).exists() for n in FAIL): print("Muat turun model scan, kali pertama sahaja...", flush=True)
    with ThreadPoolExecutor(5) as e: list(e.map(ambil, FAIL))
    return d
def baca(f, bendera=cv2.IMREAD_COLOR): return cv2.imdecode(np.fromfile(str(f), np.uint8), bendera)
def tulis(f, im, *q): cv2.imencode(pathlib.Path(f).suffix, im, *q)[1].tofile(str(f))
def fail(uri): return pathlib.Path(urllib.request.url2pathname(urllib.parse.urlparse(uri).path))

def _box(x, r): return cv2.blur(x, (2*r+1, 2*r+1))
def _guided(I, p, r, e):
    mI = _box(I, r); mp = _box(p, r); a = (_box(I*p, r) - mI*mp)/(_box(I*I, r) - mI*mI + e); return _box(a, r)*I + _box(mp - a*mI, r)
def bersih(im, m, r=6):
    """Kemaskan tepi topeng ikut gambar dan buang warna latar. Pulangkan gambar BGRA saiz asal."""
    h, w = im.shape[:2]; k = min(1, 700/w); s = (round(w*k), round(h*k)); I = cv2.resize(im, s, interpolation=cv2.INTER_AREA).astype(np.float32)/255; m = cv2.resize(m.astype(np.float32), s)
    g = np.clip((sum(_guided(I[..., c], m, r, 1.5e-4) for c in range(3))/3 - .22)/.56, 0, 1); bg = 1 - cv2.dilate((g > .03).astype(np.float32), np.ones((9, 9))); wb = _box(bg, 40) + 1e-4
    L = cv2.resize(np.dstack([_box(I[..., c]*bg, 40)/wb for c in range(3)]), (w, h)); A = cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]; C = im.astype(np.float32)/255
    F = np.where((A > .02) & (A < .98), np.clip((C - (1 - A)*L)/np.maximum(A, .15), 0, 1), C); return (np.dstack([F, A])*255 + .5).astype(np.uint8)
def utama(m):
    """Simpan bentuk paling besar sahaja."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8))
    if n <= 2: return m
    return m*cv2.dilate((lab == 1 + st[1:, 4].argmax()).astype(np.uint8), np.ones((15, 15), np.uint8))

class Pengimbas:
    """with Pengimbas() as s: s.topeng(gambar) untuk orang, s.topeng(gambar, (x, y)) untuk benda di titik tu (0 hingga 1)."""
    def __enter__(self): self.pg = None; return self
    def __exit__(self, *_):
        if self.pg: self.b.close(); self.p.stop()
    def _buka(self):
        from playwright.sync_api import sync_playwright
        d = _model(); self.p = sync_playwright().start(); self.b = self.p.chromium.launch(channel="chrome", args=["--use-angle=d3d11", "--ignore-gpu-blocklist"]); self.pg = self.b.new_page()
        jenis = {".mjs": "text/javascript", ".js": "text/javascript", ".wasm": "application/wasm", ".tflite": "application/octet-stream"}
        def beri(r):
            n = urllib.parse.urlparse(r.request.url).path.strip("/"); r.fulfill(path=str(d / n), content_type=jenis[(d / n).suffix]) if n in FAIL else r.fulfill(body=HTML, content_type="text/html")
        self.pg.route("https://scan.test/**", beri); self.pg.goto("https://scan.test/"); self.pg.wait_for_function("window.siap===1", timeout=90000)
    def topeng(self, im, titik=None):
        if not self.pg: self._buka()
        w, h, u = self.pg.evaluate("([b,t])=>scan(b,t)", [base64.b64encode(cv2.imencode(".jpg", cv2.resize(im, (512, 512), interpolation=cv2.INTER_AREA), [1, 95])[1]).decode(), list(titik) if titik else None])
        return cv2.resize(np.frombuffer(base64.b64decode(u), np.uint8).reshape(h, w).astype(np.float32)/255, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 1)
