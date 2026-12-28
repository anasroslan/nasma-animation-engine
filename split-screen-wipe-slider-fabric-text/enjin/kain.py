# Permukaan kain: lipatan, warna, dan tulisan yang dicetak atas kain. Jangan ubah.
import pathlib, functools, cv2, numpy as np
from tulis import rgb
W, HT = 1080, 1920; PX = 120; WK = W + 2*PX; KERJA = pathlib.Path(__file__).parent / "_kerja"
Y, X = np.mgrid[0:HT, 0:WK].astype(np.float32); X0 = X - PX
def _bising(r, h, w, s, k): return cv2.resize(r.standard_normal((h//s+3, w//s+3)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)*k
@functools.lru_cache(4)
def lipatan(seed):
    """Tinggi kain dan tarikan kain ke dalam setiap lipatan. Dikira sekali, kemudian disimpan."""
    f = KERJA / f"lipatan-{seed}.npz"
    if not f.exists():
        print("Kira lipatan kain, kali pertama sahaja...", flush=True); r = np.random.default_rng(seed); w2, h2 = WK//2, HT//2
        y, x = np.mgrid[0:h2, 0:w2].astype(np.float32)*2; x -= PX; h = np.zeros((h2, w2), np.float32); ux = h.copy(); uy = h.copy()
        b = lambda s, k: _bising(r, h2, w2, s//2, k); xx, yy = x + b(170, 15) + b(60, 4), y + b(170, 15) + b(60, 4)
        for besar, bil in ((1., 36), (.55, 78), (.28, 180)):
            for _ in range(bil):
                cx, cy = r.uniform(-60, 1140), r.uniform(40, 1880); a = r.choice([-.55, .95, .2], p=[.42, .38, .2]) + r.normal(0, .22); c, s = np.cos(a), np.sin(a)
                L = r.uniform(120, 330)*(.45+.55*besar); w = r.uniform(9, 17)*(.35+.65*besar); A = r.uniform(.6, 1.)*besar*r.choice([1, 1, -1])
                R = L*1.7 + w*9; j0, j1, i0, i1 = [int(np.clip(v, 0, m)) for v, m in (((cy-R)/2, h2), ((cy+R)/2, h2), ((cx+PX-R)/2, w2), ((cx+PX+R)/2, w2))]
                if j1 <= j0 or i1 <= i0: continue
                q_ = np.s_[j0:j1, i0:i1]; d = -(xx[q_]-cx)*s + (yy[q_]-cy)*c; q = (xx[q_]-cx)*c + (yy[q_]-cy)*s; e = np.exp(-np.abs(q/L)**3)
                p = np.exp(-(np.sqrt(d*d + 12.25) - 3.5)/w)*e; h[q_] += A*17*p*(1 + .5*np.tanh(d/w)); g = np.tanh(d/(w*.8))*np.exp(-(d/(w*4.5))**2)*e*besar*9; ux[q_] += -s*g; uy[q_] += c*g
        h += b(95, 2.4) + b(40, .8); KERJA.mkdir(exist_ok=True); np.savez(f, h=h, ux=ux, uy=uy)
    z = np.load(f); return tuple(cv2.resize(z[k], (WK, HT), interpolation=cv2.INTER_CUBIC) for k in ("h", "ux", "uy"))
def cahaya(h):
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3)/8; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)/8; nz = 1/np.sqrt(1 + gx*gx + gy*gy)
    return np.clip((gx*.45 - gy*.62)*nz, -.75, .75), np.clip((.30*gx - .50*gy)*nz + .78*nz, 0, 1)**22, np.clip((cv2.GaussianBlur(h, (0, 0), 16) - h)/16, 0, .5)
def jadual(warna):
    """Terang gelap kain kekal, warna sahaja bertukar."""
    c = np.float32(rgb(warna)[::-1]); st = [c*.22, c*.62, c, c + (255-c)*.75]; return np.stack([np.interp(np.arange(256), (0, 90, 175, 255), [s[i] for s in st]) for i in range(3)], 1).astype(np.uint8)
def warnakan(im, warna, had):
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32); return jadual(warna)[np.clip((g-had[0])*235/max(20, had[1]-had[0]) + 10, 0, 255).astype(np.uint8)]
def julat(im): return tuple(np.percentile(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (2, 98)))
@functools.lru_cache(8)
def kain_licin(warna, seed=3):
    """Kain contoh, dibina guna code. Untuk iklan sebenar, guna foto atau klip kain sebenar."""
    r = np.random.default_rng(seed); y, x = np.mgrid[0:HT, 0:W].astype(np.float32); a = r.uniform(.55, .95); q = -x*np.sin(a) + y*np.cos(a) + _bising(r, HT, W, 620, 150) + _bising(r, HT, W, 300, 36)
    h = sum(A*np.abs(np.sin(q*np.pi/p + f))**1.5 for A, p, f in ((92, 640, r.uniform(0, 3)), (30, 290, r.uniform(0, 3)))) + _bising(r, HT, W, 240, 9); h = cv2.GaussianBlur(h.astype(np.float32), (0, 0), 9)
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3)/8; gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)/8; nz = 1/np.sqrt(1 + gx*gx + gy*gy); g = 160 + 92*np.clip((gx*.45 - gy*.62)*nz, -.7, .6) + 40*np.clip((.3*gx - .5*gy)*nz + .82*nz, 0, 1)**14 - 18
    g += r.normal(0, 1.6, g.shape) + 1.1*np.sin(x*2.1)*np.sin(y*2.1); return jadual(warna)[np.clip(g, 0, 255).astype(np.uint8)]
def cetak(im, tulisan=None, warna=(39, 17, 75), o=1., kedut=0., seed=11, rata=None, A=None, topeng=None):
    """im: gambar kain. tulisan: topeng huruf. kedut: 0 licin, 1 berkedut. rata: peta 0..1 tempat kain dah licin. A: gerakan kain. topeng: kawasan kain yang nampak."""
    f = im.astype(np.float32)
    ke = (lambda z: z[:, PX:PX+W]) if A is None else (lambda z, M=(A @ np.float64([[1, 0, -PX], [0, 1, 0], [0, 0, 1]]))[:2]: cv2.warpAffine(z, M, (W, HT), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    m = None if tulisan is None else cv2.copyMakeBorder(tulisan, 0, 0, PX, PX, cv2.BORDER_CONSTANT)
    if kedut > 0:
        h, ux, uy = lipatan(seed); k = kedut if rata is None else kedut*(1 - .955*cv2.copyMakeBorder(cv2.GaussianBlur(rata, (0, 0), 9), 0, 0, PX, PX, cv2.BORDER_REPLICATE)); hh = h*k*1.1
        if m is not None: m = cv2.remap(m, X + ux*k - hh*.18, Y + uy*k + hh*.62, cv2.INTER_LINEAR)      # huruf patah ikut lipatan, tak terputus
        df, sp, ao = [ke(z)[..., None] for z in cahaya(hh)]; f = f*(1 + .95*df)*(1 - .75*ao) + sp*34 - 8*min(1, kedut)
    if m is not None:
        a = ke(m).astype(np.float32)[..., None]/255*o*.93; g = cv2.cvtColor(np.clip(f, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32); f = f*(1-a) + np.float32(warna)*np.clip(g/max(60, float(g.mean())), .45, 1.45)[..., None]*a
    if topeng is not None: t = topeng[..., None]; f = im*(1-t) + f*t
    return np.clip(f, 0, 255).astype(np.uint8)
