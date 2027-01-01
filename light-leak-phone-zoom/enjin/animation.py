# Light Leak + Phone Zoom. go(n) lukis satu bingkai. Jangan ubah.
import hashlib, pathlib, subprocess
import cv2, numpy as np
import cahaya, dekat, dengar, tulis
W, H, FPS = 1080, 1920, 30      # FPS ditukar jadi 60 bila rakaman muka 60 fps
SINI = pathlib.Path(__file__).parent; KERJA = SINI/"_kerja"; ATAS = 140
FOTO = (".jpg", ".jpeg", ".png", ".webp")
io = lambda x: (lambda q: q*q*(3-2*q))(min(1, max(0, x)))
keluar = lambda x: 1-(1-min(1, max(0, x)))**3
def ikut(H, a, b): return round(b+(a-b)*(H-1350)/570)      # a untuk tinggi 1920, b untuk 1350, dan antara dua tu untuk saiz lain macam 1620 (2:3)
def bgr(h): return tulis.rgb(h)[::-1]
def salin(f, tapis, nama):
    """Salinan yang setiap bingkainya boleh dibuka terus."""
    o = KERJA/f"{nama}-{hashlib.md5(f'{f}{f.stat().st_size}{f.stat().st_mtime}{tapis}'.encode()).hexdigest()[:8]}.mp4"
    if not o.exists():
        s = o.with_suffix(".tmp.mp4"); subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", str(f), "-an", "-vf", tapis, "-c:v", "libx264", "-g", "1", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", str(s)], check=True); s.replace(o)
    return o
class Klip:
    def __init__(s, f): s.c = cv2.VideoCapture(str(f)); s.n = int(s.c.get(cv2.CAP_PROP_FRAME_COUNT)); s.i = 0; s.g = None; s.k = -1
    def ambil(s, i):
        i = min(max(0, i), s.n-1)
        if i == s.k: return s.g.copy()
        if i != s.i: s.c.set(cv2.CAP_PROP_POS_FRAMES, i)
        ok, g = s.c.read(); s.i = i+1
        if ok: s.g, s.k = g, i
        return s.g.copy()
def tampal(f, o, cx, cy, s=1., al=1.):
    if s != 1: o = cv2.resize(o, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    h, w = o.shape[:2]; F = f.shape[0]; x, y = cx-w/2, cy-h/2; xi, yi = int(np.floor(x)), int(np.floor(y)); o = cv2.warpAffine(o, np.float32([[1, 0, x-xi], [0, 1, y-yi]]), (w+1, h+1)); h += 1; w += 1
    x0, y0, x1, y1 = max(0, xi), max(0, yi), min(W, xi+w), min(F, yi+h)
    if x1 <= x0 or y1 <= y0: return
    o = o[y0-yi:y1-yi, x0-xi:x1-xi].astype(np.float32); a = o[..., 3:]/255*al; f[y0:y1, x0:x1] = (f[y0:y1, x0:x1]*(1-a)+o[..., :3]*a+.5).astype(np.uint8)
class Filem:
    def __init__(s, t, K):
        global FPS
        s.H = getattr(t, "TINGGI", H); s.J = getattr(t, "MUKA_Y", [(0, 0)])
        if t.VIDEO: FPS = dengar.rentak((SINI/t.VIDEO).resolve())
        s.t = t; s.K = K; KERJA.mkdir(exist_ok=True); s.muka_ = None; s.saat = t.PANJANG
        if t.VIDEO:
            v = (SINI/t.VIDEO).resolve(); s.muka_ = Klip(salin(v, f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "muka")); s.saat = s.muka_.n/FPS
        s.N = round(s.saat*FPS); d = tulis.buat(t, K); s.O = {x.stem: cv2.imread(str(x), -1) for x in d.glob("*.png")}; s.B = []
        if getattr(t, "KOMEN", None): s.O["komen"] = tulis.komen(SINI/t.KOMEN["gambar"], t.KOMEN.get("kawasan"), t.KOMEN.get("lebar", 500))
        D = dengar.beza(v, FPS) if t.VIDEO else None
        def tepat(q):      # bukti masuk tepat pada bingkai potongan rakaman, tak terkeluar satu dua bingkai
            n = round(q*FPS)
            if D is None or not 4 < n < len(D)-4: return n
            j = n-3+int(D[n-3:n+4].argmax()); return j if D[j] > 2.5 and D[j] > 3*np.median(D[max(1, j-9):j+10]) else n
        for i, b in enumerate(t.BUKTI):
            if b["jenis"] == "dekat":
                b = dict(b, a=tepat(b["mula"]), z=min(s.N, tepat(b["tamat"]))); q = b["acuan"]; b["jejak"] = dekat.ikut(s.muka, b["a"], b["z"], (round(q[0]*FPS), *q[1:])); s.B.append(b); continue
            f = (SINI/b["gambar"]).resolve(); b = dict(b, a=tepat(b["mula"]), z=min(s.N, tepat(b["tamat"])), foto=None, klip=None)
            if f.suffix.lower() in FOTO:
                g = cv2.imdecode(np.fromfile(str(f), np.uint8), cv2.IMREAD_UNCHANGED); b["foto"] = g if g.ndim == 3 and g.shape[2] == 3 else cv2.cvtColor(g, cv2.COLOR_BGRA2BGR if g.ndim == 3 else cv2.COLOR_GRAY2BGR); b["ig"] = b["foto"].shape[:2]
            else:
                b["klip"] = Klip(salin(f, f"fps={FPS},scale=trunc(iw/2)*2:trunc(ih/2)*2", f"bukti{i}")); b["ig"] = b["klip"].ambil(0).shape[:2]
            s.B.append(b)
        s.S = []      # kumpulan split yang bersambung
        for b in s.B:
            if b["jenis"] != "split": continue
            if s.S and s.S[-1][1] == b["a"]: s.S[-1][1] = b["z"]
            else: s.S.append([b["a"], b["z"]])
        s.turun_ = lambda m: t.PANEL+40-m if s.H < H else max(0, t.PANEL+40-m); s.turun = s.turun_(t.MUKA_ATAS)
    def muka(s, n):
        if s.muka_: return s.muka_.ambil(n)
        f = np.empty((H, W, 3), np.uint8); f[:] = np.linspace((214, 205, 190), (150, 140, 120), H)[:, None]; cv2.ellipse(f, (540, 1920), (470, 840), 0, 180, 360, (96, 84, 70), -1, cv2.LINE_AA); cv2.circle(f, (540, 850), 230, (120, 106, 90), -1, cv2.LINE_AA)
        for b in s.t.BUKTI:      # contoh sahaja: phone yang dipegang, bergerak sikit macam tangan
            if b["jenis"] == "dekat" and round(b["mula"]*FPS) <= n < round(b["tamat"]*FPS):
                p = cv2.imread(str(SINI/"bahan/phone.png"), -1); h, w = p.shape[:2]; k = n/FPS; M = cv2.getRotationMatrix2D((w/2, h/2), -14+1.5*np.sin(k*1.7), .5); M[:, 2] += (560+10*np.sin(k*1.3)-w/2, 1130+8*np.sin(k*2.1)-h/2)
                p = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_AREA); q = p[..., 3:]/255; f = (f*(1-q)+p[..., :3]*q).astype(np.uint8)
        return f
    def zum(s, f, n):
        """Kamera zoom muka ikut ZUM: (mula, tamat, saiz mula, saiz akhir)."""
        k = next((a+(b-a)*io((n/FPS-m)/(z-m)) for m, z, a, b in getattr(s.t, "ZUM", []) if m <= n/FPS+1e-6 < z), 1)
        return f if k == 1 else cv2.warpAffine(f, np.float32([[k, 0, 540*(1-k)], [0, k, 760*(1-k)]]), (W, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    def e_(s, n):
        """Berapa jauh panel dah turun, 0 hingga 1."""
        v = next((v for v in s.S if v[0] <= n < v[1]), None); return min(io((n-v[0]+1)/(FPS/2)), io((v[1]-n)/(FPS*.4))) if v else 0
    def kaca(s, m, Y, U, h):
        """Jalur label lut sinar: latar asal sebelum split, di tempat yang sama, cuma berkaca sikit. Kepala tak masuk dalam jalur."""
        a = int(max(0, min(Y, U-h-20))); return (cv2.GaussianBlur(m[a:a+h+20], (0, 0), 2.5)[:h]*.88+30.6).astype(np.uint8)
    def komen_(s, n):
        k = getattr(s.t, "KOMEN", None); return bool(k) and round(k.get("mula", 0)*FPS) <= n < round(k["tamat"]*FPS)
    def komen(s, f, n, b):
        """Kotak komen: ikut turun dengan muka masa split, naik balik sekali."""
        k = s.t.KOMEN; o = s.O["komen"]; h, w = o.shape[:2]; q = n/FPS; y = k.get("y", 180); e = s.e_(n)
        if b: y += (b.get("panel", s.t.PANEL)+22-y)*e
        al = min(1, (q-k.get("mula", 0))/.2 if k.get("mula", 0) else 1, (k["tamat"]-q)/.2); tampal(f, o, k.get("x", 50)+w/2, y+h/2, 1, max(0, al))
    def y(s, n): return float(np.interp(n/FPS, [a for a, _ in s.J], [b for _, b in s.J])) if s.H < H else 0
    def tetingkap(s, f, y):
        """Bahagian rakaman yang nampak bila video lebih pendek daripada 9:16."""
        return f if s.H == H else cv2.warpAffine(f, np.float32([[1, 0, 0], [0, 1, -y]]), (W, s.H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    def kabur(s, n, Y):
        """Rakaman muka yang dikaburkan, latar untuk mesej, gambar dan video bukti."""
        return (cv2.resize(cv2.GaussianBlur(cv2.resize(s.tetingkap(s.muka(n), Y), (135, s.H//8), interpolation=cv2.INTER_AREA), (0, 0), 7), (W, s.H), interpolation=cv2.INTER_CUBIC)*.55).astype(np.uint8)
    def isi(s, b, n, w, h):
        """Kawasan gambar atau klip yang ditunjuk, kamera bergerak perlahan dari `dari` ke `ke`."""
        u = (n-b["a"])/max(1, b["z"]-b["a"]-1); m = b["foto"]
        if m is None: d, k = b.get("potong") or (0, b["klip"].n/FPS); m = b["klip"].ambil(round((d+(k-d)*u)*FPS))
        ih, iw = b["ig"]; muat = max(iw, ih*w/h) if b["jenis"] == "split" and not b.get("dari") else iw; A = b.get("dari") or ((iw-muat)/2, (ih-muat*h/w)/2, muat); Z = b.get("ke") or (A[0]+A[2]*.02, A[1]+A[2]*.02*h/w, A[2]*.96); e = io((u-.1)/.8); x, y, v = (p+(q-p)*e for p, q in zip(A, Z)); g = w/v; s.ada = max(0, round(-y*g)), min(h, round((ih-y)*g))
        return cv2.warpAffine(m, np.float32([[g, 0, -x*g], [0, g, -y*g]]), (w, h), flags=cv2.INTER_AREA if g < .6 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=bgr(s.t.WARNA_PANEL))
    def go(s, n):
        t = s.t; T = n/FPS; H, Y = s.H, s.y(n); ATAS = ikut(H, 140, 92); i, b = next(((i, b) for i, b in enumerate(s.B) if b["a"] <= n < b["z"]), (0, None)); lab = s.O.get(f"p{i}") if b else None
        if not b:
            f = s.muka(n); a = max([x["z"] for x in s.B if x["z"] <= n], default=None); z = min([x["a"] for x in s.B if x["a"] > n], default=s.N)
            if getattr(t, "ZUM", []): f = s.zum(f, n)
            elif a is not None and z < s.N and z-a >= 3*FPS: u = (n-a)/(z-a); k = 1+.06*(min(io(2*u), io(2-2*u)) if any(v[0] == z for v in s.S) else io(u)); f = cv2.warpAffine(f, np.float32([[k, 0, 540*(1-k)], [0, k, 760*(1-k)]]), (W, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            f = s.tetingkap(f, Y)
        else:
            q = (n-b["a"])/FPS; al = keluar((q-.08)/.15)
            if b["jenis"] == "dekat":      # kamera zoom ke skrin phone dalam rakaman, label tak perlu
                e = io((q-b.get("lepas", .3))/b.get("lama", 1)); f = dekat.kamera(s.muka(n), b["jejak"][n-b["a"]], e, b["acuan"][3], b.get("lebar", 1000), b.get("tuju", (540, 800)))
                f = s.tetingkap(f, Y*(1-e))
                if b.get("malap"): y = b["malap"]; f = (f*(1-.93*e*np.clip((np.arange(H)-y)/70, 0, 1))[:, None, None]).astype(np.uint8)
            elif b["jenis"] == "split":      # panel dan muka turun sekali, naik balik sebelum potongan
                e = s.e_(n); P = b.get("panel", t.PANEL)
                m = s.zum(s.muka(n), n); K = s.O.get("komen") if s.komen_(n) else None; U = b.get("muka_atas", t.MUKA_ATAS)
                D = P+44+K.shape[0]-U if K is not None else P+40-U if H < 1920 else max(0, P+40-U)      # ada kotak komen: muka turun lagi, supaya kotak muat di atas kepala
                f = cv2.warpAffine(m, np.float32([[1, 0, 0], [0, 1, D*e-Y*(1-e)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                p = np.empty((P, W, 3), np.uint8); p[:] = bgr(t.WARNA_PANEL if getattr(t, "JALUR", "latar") == "latar" else t.JALUR); y = ATAS if lab is not None else 0; p[y:] = s.isi(b, n, W, P-y)
                h = int(round(P*e)); f[:h] = p[P-h:]
                if lab is not None and getattr(t, "JALUR", "latar") == "latar" and h-P+ATAS > 0: f[:h-P+ATAS] = s.kaca(m, Y, U, ATAS)[:h-P+ATAS]
                if lab is not None and h-P+ikut(H, 78, 47) > -30: tampal(f, lab, 540, h-P+ikut(H, 78, 47), 1, al)
                f[max(0, h-3):h+3] = bgr(t.WARNA)
            elif b["jenis"] == "penuh":
                f = s.kabur(n, Y); o = s.isi(b, n, 1000, ikut(H, 1170, 960)); o = o[s.ada[0]:s.ada[1]]; h, w = o.shape[:2]; cy = ikut(H, 860, 620); m = np.zeros((h, w), np.uint8); R = 28; cv2.rectangle(m, (R, 0), (w-R-1, h), 255, -1); cv2.rectangle(m, (0, R), (w, h-R-1), 255, -1); [cv2.circle(m, c, R, 255, -1, cv2.LINE_AA) for c in ((R, R), (w-R-1, R), (R, h-R-1), (w-R-1, h-R-1))]
                tampal(f, np.dstack([o, m]), 540, cy, 1, min(1, q/.1+.3))
                if lab is not None: tampal(f, lab, 540, cy-h/2-52, 1.15, al)
            else:
                f = s.kabur(n, Y)
                o = b["foto"]; g = min(980/o.shape[1], ikut(H, 1000, 800)/o.shape[0]); cy = ikut(H, 860, 620); o = cv2.resize(o, None, fx=g, fy=g, interpolation=cv2.INTER_CUBIC if g > 1 else cv2.INTER_AREA); h, w = o.shape[:2]; m = np.zeros((h, w), np.uint8); R = 28; cv2.rectangle(m, (R, 0), (w-R-1, h), 255, -1); cv2.rectangle(m, (0, R), (w, h-R-1), 255, -1); [cv2.circle(m, c, R, 255, -1, cv2.LINE_AA) for c in ((R, R), (w-R-1, R), (R, h-R-1), (w-R-1, h-R-1))]
                for x0, y, x1, m0 in b.get("garis", []):
                    if q > m0: cv2.rectangle(o, (int(x0*g), int(y*g)), (int((x0+(x1-x0)*keluar((q-m0)/.3))*g), int(y*g)+7), bgr(t.WARNA), -1)
                k = (.94+.06*keluar(q/.2))*(1+.03*(n-b["a"])/(b["z"]-b["a"])); tampal(f, np.dstack([o, m]), 540, cy, k, min(1, q/.1+.3))
                if lab is not None: tampal(f, lab, 540, cy-h/2*k-52, 1.15, al)
        for q, lama in getattr(t, "CAHAYA", []):
            u = .5+(n+.5-round(q*FPS))/(lama*FPS)
            if 0 < u < 1: f = cahaya.bakar(f, u)
        if s.komen_(n) and (not b or b["jenis"] == "split"): s.komen(f, n, b)
        c = T-t.BUTANG_MULA
        if c >= 0: e = keluar(c/.25); tampal(f, s.O["butang"], 540, t.KAPSYEN_Y, (.9+.1*e)*(1+.018*np.sin((c-.2)*7)*(c > .2)), e)
        else:
            k = [i for i, x in enumerate(s.K) if x[0]-.03 <= T]
            if k: k = k[-1]; e = keluar((T-s.K[k][0]+.03)/.1); o = s.O[f"k{k}"]; tampal(f, o, 540, t.KAPSYEN_Y, min(1, 1040/o.shape[1])*(.92+.08*e))
        return f
