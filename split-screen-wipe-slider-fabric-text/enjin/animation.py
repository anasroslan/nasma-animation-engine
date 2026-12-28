# Split Screen + Wipe Slider + Fabric Text. go(t) lukis satu gambar untuk satu saat. Jangan ubah.
import functools, pathlib, cv2, numpy as np
import kain, tulis, scan
from tulis import rgb
W, HT, FPS = 1080, 1920, 30; SINI = pathlib.Path(__file__).parent
cl = lambda x, a=0., b=1.: min(b, max(a, x))
def SM(a, b, t): t = cl((t-a)/(b-a)); return t*t*(3-2*t)
def OUT(a, b, t): return 1-(1-cl((t-a)/(b-a)))**4
def SP(a, t, f=10, d=7): return 0. if t < a else 1-np.exp(-d*(t-a))*np.cos(f*(t-a))
bgr = lambda h: tuple(rgb(h)[::-1])
class Filem:
    def __init__(s, t, frame):
        s.t, s.frame = t, frame; s.B = t.BABAK; s.mula = [b["mula"] for b in s.B] + [t.PANJANG]; s.julat = {}; s.scan = {}
        p = s.B[-1]; s.TD, s.nama = tulis.buat(t, tuple(int(v) for v in s.muka(len(s.B)-1, "gambar", 0)[300:1200].reshape(-1, 3).mean(0)[::-1]))
        for i, b in enumerate(s.B):
            if b.get("benda") or b.get("kain"): d, n = frame[(i, "gambar")]; s.scan[i] = scan.babak(i, b, d, n)
        s.tk = functools.lru_cache(None)(s._tk); s.lapis = functools.lru_cache(8)(s._lapis); s.pegun = functools.lru_cache(6)(s._pegun)
    # ---------- gambar
    def muka(s, i, k, q, cermin=False, warna=None):
        """Gambar kain, foto atau klip untuk babak i pada saat q (dalam babak)."""
        b = s.B[i]; w = warna or b.get("warna" if k == "gambar" else "warna_" + k); x = b[k] if k in b else b["gambar"]
        if str(x).startswith("#"): im = kain.kain_licin(warna or x, 5 if k == "kanan" else 3).copy(); w = None
        else:
            d, n = s.frame[(i, k if k in b else "gambar")]; im = s._baca(str(d / f"{min(n, max(1, int(round(q*FPS))+1)):04d}.jpg")).copy()
        if w and w.startswith("#"):
            if (i, k) not in s.julat: s.julat[(i, k)] = kain.julat(im)
            im = kain.warnakan(im, w, s.julat[(i, k)])
        return im[:, ::-1].copy() if cermin else im
    @staticmethod
    @functools.lru_cache(12)
    def _baca(f): return cv2.imread(f)
    @staticmethod
    def zum(im, z, cx=.5, cy=.45): return cv2.warpAffine(im, np.float32([[z, 0, W*cx*(1-z)], [0, z, HT*cy*(1-z)]]), (W, HT), borderMode=cv2.BORDER_REFLECT)
    # ---------- tulisan
    def _tk(s, n): return cv2.imread(str(s.TD / s.nama[n]), -1)
    def letak(s, im, n, cx, cy, o=1., z=1., muat=True):
        if o <= .003: return im
        p = s.tk(n); z = min(z, (W-24)/(p.shape[1]-68)) if muat else z
        if abs(z-1) > .002: p = cv2.resize(p, None, fx=z, fy=z, interpolation=cv2.INTER_AREA if z < 1 else cv2.INTER_LINEAR)
        h, w = p.shape[:2]; x, y = int(round(cx-w/2)), int(round(cy-h/2)); x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x+w), min(HT, y+h)
        if x1 <= x0 or y1 <= y0: return im
        q = p[y0-y:y1-y, x0-x:x1-x]; a = q[..., 3:].astype(np.float32)/255*o; r = im[y0:y1, x0:x1]; r[:] = (r*(1-a) + q[..., :3]*a).astype(np.uint8); return im
    def _lapis(s, i):
        b = s.B[i]; p = s.tk(f"t{i}")[..., 3]; z = min(1, (W-90)/(p.shape[1]-68)); p = cv2.resize(p, None, fx=z, fy=z, interpolation=cv2.INTER_AREA) if z < 1 else p; h, w = p.shape; cx, cy = b.get("letak", (540, 860)); x, y = int(cx-w/2), int(cy-h/2); m = np.zeros((HT, W), np.uint8)
        x0, x1, y0, y1 = max(0, x), min(W, x+w), max(0, y), min(HT, y+h); m[y0:y1, x0:x1] = p[y0-y:y1-y, x0-x:x1-x]; return m
    def dakwat(s, i, im, k=""):
        """Warna tulisan atas kain: warna jenama, atau warna cerah bila kain gelap."""
        n = ("dakwat", i, k)
        if n not in s.julat:
            im = s.muka(i, k or "gambar", 0); m = s.lapis(i) > 80
            if i in s.scan: m = m & (cv2.resize(cv2.imread(str(s.scan[i][0] / "0001.png"), 0), (W, HT)) > 200)
            L = tuple(int(v) for v in im[m].mean(0)[::-1]) if m.any() else (200, 200, 200); s.julat[n] = bgr(tulis.pilih(f"Babak {i+1} {k}".strip(), s.B[i].get("warna_tulisan", s.t.WARNA_TULISAN), L, s.t.WARNA_CERAH, 3))
        return s.julat[n]
    def cetak(s, i, im, o=1., k="", **a): return kain.cetak(im, s.lapis(i) if s.B[i].get("tulisan") and o > 0 else None, s.dakwat(i, im, k) if s.B[i].get("tulisan") else (0, 0, 0), o, **a)
    def _pegun(s, i, k, tulisan): return s.cetak(i, s.muka(i, k, 0), 1. if tulisan else 0., k, kedut=s.B[i].get("kedut_" + k, 0), seed=29 if k == "kiri" else 31)
    def sisi(s, i, k, q, o):
        """Satu belah skrin. Kain yang berkedut duduk diam, kamera sahaja bergerak."""
        b = s.B[i]
        if b.get("kedut_" + k, 0) > 0 and o in (0., 1.): return s.pegun(i, k, o == 1.)
        return s.cetak(i, s.muka(i, k, q), o, k, kedut=b.get("kedut_" + k, 0), seed=29 if k == "kiri" else 31)
    def garis(s, im, x, o=1., y=1180, atas=1.):
        if not -8 < x < W+8: return im
        x = int(round(x)); b = int(HT*atas); p0 = max(0, x-34); p1 = min(W, x+34); r = im[:b, p0:p1]; K = bgr(s.t.WARNA_KAD)
        if r.size: r[:] = (r*(1-.26*np.clip(1-np.abs(np.arange(p0, p1)-x)/34, 0, 1)**1.6)[None, :, None]).astype(np.uint8)
        cv2.rectangle(im, (x-4, 0), (x+4, b), K, -1)
        if o > 0:
            cv2.circle(im, (x, y), int(58*o), K, -1, cv2.LINE_AA)
            if o > .6:
                for d in (-1, 1): cv2.polylines(im, [np.int32([[x+d*14, y-20], [x+d*32, y], [x+d*14, y+20]])], False, bgr(s.t.WARNA_TULISAN), 7, cv2.LINE_AA)
        return im
    # ---------- jenis babak. q = saat dalam babak, L = panjang babak
    def b_cetak(s, i, q, L):
        b = s.B[i]; im = s.muka(i, "gambar", q); kd = b.get("kedut", 0); rata = A = tp = None
        if i in s.scan:
            d, AA, C = s.scan[i]; k = min(len(AA), int(round(q*FPS))+1); A = AA[k-1]; tp = cv2.resize(cv2.imread(str(d / f"{k:04d}.png"), 0), (W, HT)).astype(np.float32)/255
            rata = cv2.resize(np.clip((q-C)/.1, 0, 1).astype(np.float32), (W, HT))
        if b.get("laluan"):
            r = np.zeros((HT//4, W//4), np.float32); P = b["laluan"]; ts = [p[0] for p in P]; n = 0
            for u in np.arange(ts[0], min(q, ts[-1])+.001, 1/60): cv2.circle(r, tuple(int(np.interp(u, ts, [p[j] for p in P])/4) for j in (1, 2)), b.get("lebar", 220)//8, 1, -1)
            r = cv2.resize(cv2.GaussianBlur(r, (0, 0), 3), (W, HT)); rata = r if rata is None else np.maximum(rata, r)
        o = 1. if b.get("muncul") is None else OUT(b["muncul"], b["muncul"]+.5, q)
        im = s.cetak(i, im, o, "", kedut=kd, seed=b.get("corak", 11), rata=rata, A=A, topeng=tp); return im if i in s.scan else s.zum(im, 1+.05*q/L)
    def sempadan(s, i, q, L):
        b = s.B[i]; G = b.get("garisan", [(0, 50)]); x = G[0][1]
        for (a, _), (c, y) in zip(G, G[1:]): x = x + (y-x)*OUT(a, c, q) if q > a else x
        g = b.get("goyang", 0); return W*x/100 + g*np.sin(q*1.7)*SM(G[-1][0], G[-1][0]+.6, q)
    def b_belah(s, i, q, L):
        b = s.B[i]; x = s.sempadan(i, q, L); m = b.get("muncul"); o = 1. if m is None else float(OUT(m, m+.5, q)); z = 1+.055*q/L; xi = int(cl(round(x), 0, W))
        a = s.zum(s.sisi(i, "kiri", q, o), z) if xi > 0 else None; c = s.zum(s.sisi(i, "kanan", q, o), z) if xi < W else None; im = np.hstack([v[:, u] for v, u in ((a, slice(0, xi)), (c, slice(xi, W))) if v is not None]).copy()
        tr = OUT(.05, .75, q) if b.get("turun") else 1; im = s.garis(im, x, SP(.6 if b.get("turun") else 0, q) if b.get("turun") else 1, 1180, tr)
        for k, cx in (("kiri", max(110, x/2)), ("kanan", (x+W)/2)):
            a = b.get("label_" + k); lebar = x if k == "kiri" else W-x
            if a is not None: s.letak(im, k, cx, b.get("label_y", 560 if b.get("kira") and b["kira"].get("sebelah", "kiri") == k else 430)+(1-OUT(a, a+.5, q))*40, OUT(a, a+.4, q), min(1, max(.5, (lebar-30)/(s.tk(k).shape[1]-68))))
        if b.get("kira"):
            K = b["kira"]; z = K["ke"]-K["dari"]; n = abs(z); u = (q-K["mula"])/(K["tamat"]-K["mula"])*n; j = int(cl(np.floor(u)+1 if u >= 0 else 0, 0, n)); f = (u % 1)*(K["tamat"]-K["mula"])/max(1, n) if 0 <= u < n else 9; no = K["dari"]+(j if z > 0 else -j)
            kiri = K.get("sebelah", "kiri") == "kiri"; ruang = x if kiri else W-x; z = cl((ruang-24)/278, .62, 1); cx = max(ruang/2, 139*z+10) if kiri else W-max(ruang/2, 139*z+10); o = OUT(.4, .9, q) if not b.get("sambung") else 1
            s.letak(im, f"g{i}", cx, 310, o, z); s.letak(im, f"n{no}", cx, 310+32*z-(1-OUT(0, .3, f))*40*z, o*OUT(0, .22, f), z)
        return im
    def b_jam(s, i, q, L):
        b = s.B[i]; im = s.zum(s.muka(i, "gambar", q), 1.05+.05*q/L); im = np.clip(im*b.get("cahaya", .6), 0, 255).astype(np.uint8); a, z = [int(h)*60+int(m) for h, m in (x.split(":") for x in b["jam"])]; z += 1440 if z < a else 0
        mn = int(a+(z-a)*SM(.6, L-1, q)); j = (mn//60) % 24; w = "pagi" if j < 12 else "tengah hari" if j < 14 else "petang" if j < 19 else "malam"; x = f"{(j-1) % 12+1}:{mn % 60:02d}"; o = OUT(.2, .7, q)
        ws = [s.tk("j:").shape[1]-68 if c == ":" else 126 for c in x]; X = 540-sum(ws)/2
        for c, u in zip(x, ws): s.letak(im, "j"+c, X+u/2, 950 if c == ":" else 960, o); X += u
        return s.letak(im, "w"+w, 540, 1105, o)
    def b_klip(s, i, q, L):
        im = s.muka(i, "gambar", q); im = im if s.B[i].get("label") else s.zum(im, 1+.05*q/L)
        for j, x in enumerate(s.B[i].get("label", [])):
            o = OUT(x["mula"], x["mula"]+.4, q)*(1-SM(L-.6, L-.3, q)); (lx, ly), (tx, ty) = x["letak"], x["tunjuk"]
            if o > 0: v = im.copy(); K = bgr(s.t.WARNA_KAD); cv2.line(v, (lx, ly), (tx, ty), K, 5, cv2.LINE_AA); cv2.circle(v, (tx, ty), 13, K, -1, cv2.LINE_AA); im = cv2.addWeighted(v, o, im, 1-o, 0); s.letak(im, f"b{i}-{j}", lx, ly, o)
        return im
    def b_jalur(s, i, q, L):
        b = s.B[i]; J = b["jalur"]; n = len(J); im = s.go(b["mula"]-.01, False) if i else np.full((HT, W, 3), 240, np.uint8)
        for j, (_, isi) in enumerate(J):
            x0, x1 = W*j//n, W*(j+1)//n; h = OUT(j*.16, .75+j*.16, q); k = int(HT*h); c = (x0+x1)//2
            B = s.muka(i, f"jalur{j}", q) if (i, f"jalur{j}") in s.frame else s.muka(i, "gambar", q, j % 2 == 1, isi); st = B[:, max(0, min(W-(x1-x0), 540-(x1-x0)//2+(j-n//2)*90)):][:, :x1-x0]
            if k: im[(slice(HT-k, HT) if j % 2 == 0 else slice(0, k)), x0:x1] = st[:k] if j % 2 == 0 else st[HT-k:]
            if h > .98 and j: cv2.line(im, (x0, 0), (x0, HT), bgr(s.t.WARNA_KAD), 4)
            s.letak(im, f"l{i}-{j}", c, 1330, OUT(1.1+j*.18, 1.5+j*.18, q), min(.8, (x1-x0-24)/(s.tk(f"l{i}-{j}").shape[1]-68)))
        if b.get("tulisan"): m = b.get("muncul", 1.4); im = s.cetak(i, im, OUT(m, m+.5, q)) if q > m else im
        return im
    def b_penutup(s, i, q, L):
        b = s.B[i]; k = OUT(0, .8, q); B = s.muka(i, "gambar", q)
        if k < 1 and i: im = s.go(b["mula"]-.01, False); x = int(540*k); im[:, 540-x:540+x] = B[:, 540-x:540+x]; [s.garis(im, 540+d*x, 0) for d in (-1, 1) if x]
        else: im = B
        s.letak(im, "logo", 540, 690, OUT(.5, 1.1, q), .94+.06*OUT(.5, 1.4, q)); s.letak(im, "slogan", 540, 1080, OUT(1.4, 1.9, q)); c = SP(b.get("butang", 2.6), q); return s.letak(im, "butang", 540, 1290+(1-c)*60, cl(c))
    def go(s, t, kapsyen=True):
        i = max(j for j, m in enumerate(s.mula[:-1]) if t >= m-1e-6); b = s.B[i]; q = t-b["mula"]; L = s.mula[i+1]-b["mula"]; im = getattr(s, "b_"+b["jenis"])(i, q, L); m = b.get("masuk", "pudar")
        if i and q < .4 and b["jenis"] not in ("jalur", "penutup") and m != "terus":
            a = s.go(b["mula"]-.01, False)
            if m == "sapu": x = int(W*OUT(0, .4, q)); im = np.hstack([im[:, :x], a[:, x:]]).copy()
            else: k = SM(0, .4, q); im = cv2.addWeighted(a, 1-k, im, k, 0)
        if kapsyen:
            for j, (a, z, _) in enumerate(s.t.KAPSYEN):
                if a <= t < z: s.letak(im, f"k{j}", 540, 1600+(1-OUT(a, a+.35, t))*26, OUT(a, a+.25, t)*(1-SM(z-.18, z, t) if z < s.t.PANJANG else 1))
        return im
