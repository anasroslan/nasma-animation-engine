# ADEGAN "klip": orang sebenar guna benda tu, masa berhenti, benda 3D ganti benda sebenar tepat di tempat dia. Jangan ubah.
# Sediakan gambar klip (30 gambar sesaat, makin perlahan sampai beku), padam tulisan yang ditanda, dan cari kedudukan benda dari empat titik.
import cv2, json, hashlib, pathlib, numpy as np
SINI = pathlib.Path(__file__).parent; FPS = 30
def baca(f, a, b):
    v = cv2.VideoCapture(str(f)); r = v.get(cv2.CAP_PROP_FPS)
    if not v.isOpened(): raise SystemExit(f"Klip tak boleh dibuka: {f}")
    o, i = [], 0
    while True:
        ok, m = v.read()
        if not ok or i > round(b*r): break
        if i >= round(a*r): o.append(m)
        i += 1
    if len(o) < 5: raise SystemExit("Klip terlalu pendek. Semak mula dan beku dalam KLIP.")
    return o, r
def aliran(a, b, k=.25):
    g = lambda m: cv2.cvtColor(cv2.resize(m, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f = d.calc(g(a), g(b), None); h, w = a.shape[:2]
    return cv2.resize(cv2.GaussianBlur(f, (0, 0), 3), (w, h))/k
def antara(a, b, u, fa, fb):   # gambar di tengah dua gambar
    h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); W = lambda m, f, s: cv2.remap(m, x-f[..., 0]*s, y-f[..., 1]*s, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(W(a, fa, u), 1-u, W(b, fb, 1-u), u, 0)
def padam(F, kotak, muka=None):   # kotak = (kiri, atas, kanan, bawah), atau senarai titik [(x, y), ...] untuk tulisan senget; ikut benda tu ke belakang
    T = F[-1]; q = np.float32(kotak if hasattr(kotak[0], '__len__') else [[kotak[0], kotak[1]], [kotak[2], kotak[1]], [kotak[2], kotak[3]], [kotak[0], kotak[3]]]).reshape(-1, 1, 2); x0, y0 = q.min(0)[0]; x1, y1 = q.max(0)[0]
    cx, cy, r = (x0+x1)/2, (y0+y1)/2, max(x1-x0, y1-y0)*2; M = np.eye(3)
    kel = np.zeros(T.shape[:2], np.uint8); cv2.circle(kel, (int(cx), int(cy)), int(r), 255, -1) if muka is None else cv2.fillConvexPoly(kel, np.int32(muka), 255); g1 = cv2.cvtColor(T, cv2.COLOR_BGR2GRAY)
    for i in range(len(F)-1, -1, -1):
        g = cv2.cvtColor(F[i], cv2.COLOR_BGR2GRAY)
        if i < len(F)-1:
            p = cv2.goodFeaturesToTrack(g1, 200, .01, 8, mask=kel)
            if p is None: break
            n, s, _ = cv2.calcOpticalFlowPyrLK(g1, g, p, None, winSize=(61, 61), maxLevel=5); s = s.ravel() == 1
            if s.sum() < 8: break
            if muka is None: A, _ = cv2.estimateAffinePartial2D(p[s], n[s], ransacReprojThreshold=4); A = None if A is None else np.vstack([A, [0, 0, 1]])
            else: A, _ = cv2.findHomography(p[s], n[s], cv2.RANSAC, 2)
            if A is None: break
            M = A@M; kel = cv2.warpPerspective(kel, A, (g.shape[1], g.shape[0]))
        z = cv2.perspectiveTransform(q, M).astype(np.int32); k = np.zeros(g.shape, np.uint8); cv2.fillPoly(k, [z], 255); a, b, w, h = cv2.boundingRect(z); a, b = max(0, a-40), max(0, b-40); pot = F[i][b:b+h+80, a:a+w+80]; kk = k[b:b+h+80, a:a+w+80]
        abu = cv2.cvtColor(pot, cv2.COLOR_BGR2GRAY).astype(int)
        if (kk > 0).any() and np.median(abu[kk > 0]) > 110:   # tulisan gelap atas muka cerah: tampal guna warna sekeliling
            tp = cv2.morphologyEx(pot, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))); gl = ((cv2.cvtColor(tp, cv2.COLOR_BGR2GRAY).astype(int)-abu > 3) & (kk > 0)).astype(np.float32)   # garisan nipis gelap sahaja, bayang lembut kekal
            cr = ((cv2.dilate(gl, np.ones((5, 5))) == 0) & (abu > np.percentile(abu[kk > 0], 60)-14)).astype(np.float32); asas = (cv2.GaussianBlur(pot.astype(np.float32)*cr[..., None], (0, 0), 5)+tp*1e-3)/(cv2.GaussianBlur(cr, (0, 0), 5)[..., None]+1e-3); gl = cv2.GaussianBlur(cv2.dilate(gl, np.ones((5, 5)))*(cv2.dilate(kk, np.ones((3, 3), np.uint8)) > 0), (0, 0), 1.2)[..., None]
            F[i][b:b+h+80, a:a+w+80] = (pot*(1-gl)+asas*gl).clip(0, 255).round().astype(np.uint8); g1 = g; continue
        terang = (abu > np.median(abu[kk > 0])+7) & (pot[..., 2].astype(int)-pot[..., 0] < 22) & (kk > 0) if (kk > 0).any() else kk > 0
        kk = cv2.GaussianBlur(cv2.dilate(terang.astype(np.float32), np.ones((7, 7))), (0, 0), 1.5)[..., None]; asas = cv2.GaussianBlur(pot, (0, 0), 25) if not terang.any() else np.median(pot[~terang & (k[b:b+h+80, a:a+w+80] > 0)], 0); F[i][b:b+h+80, a:a+w+80] = (pot*(1-kk)+asas*kk).round().astype(np.uint8); g1 = g
    return i
def siap(t):
    K = t.KLIP; f = (SINI/K["fail"]).resolve(); cap = hashlib.md5(json.dumps([str(f), f.stat().st_mtime if f.exists() else 0, pathlib.Path(__file__).stat().st_mtime, K], default=str).encode()).hexdigest()[:8]; d = SINI/"_kerja"/f"klip-{cap}"; ket = d/"ket.json"
    if ket.exists(): return json.loads(ket.read_text())
    if not f.exists(): raise SystemExit(f"Klip tiada: {f}. Lihat KLIP dalam tetapan.")
    d.mkdir(parents=True, exist_ok=True); F, r = baca(f, K["mula"], K["beku"]); H, W_ = F[0].shape[:2]
    c = np.float32([K["atas"], K["kanan"], K["bawah"], K["kiri"]]); m = c.mean(0); u, v = c[1]-m, c[0]-m; muka = [m+u*np.cos(a)*.98+v*np.sin(a)*.98 for a in np.linspace(0, 6.2, 40)]   # muka benda: titik jejak diambil dari sini sahaja
    for q in K.get("padam", []): padam(F, q, muka)
    # masa: kelajuan biasa, kemudian makin perlahan selama 'perlahan' saat sampai beku
    n = len(F)-1; p = K.get("perlahan", .8); awal = max(0, n/r-p/2.); T = awal+p; N = round(T*FPS); idx = []
    for i in range(N+1):
        s = i/FPS; idx.append(min(n, r*(s if s < awal else awal+(s-awal)-(s-awal)**2/(2*p))))
    idx[-1] = n; ca = {}
    for i, x in enumerate(idx):
        a = min(n-1, int(x)); u = x-a
        if u < .04 or u > .96: m = F[a+(u > .5)]
        else:
            if a not in ca: ca = {a: (aliran(F[a], F[a+1]), aliran(F[a+1], F[a]))}
            m = antara(F[a], F[a+1], u, *ca[a])
        cv2.imwrite(str(d/f"{i:03d}.jpg"), m, [1, 95])
    cv2.imwrite(str(d/"kabur.jpg"), cv2.GaussianBlur(F[-1], (0, 0), W_/65), [1, 95])
    # kedudukan benda: titik = {nama: (x, y)} pada gambar beku untuk arah atas, kanan, bawah, kiri benda, pada jejari tertentu
    f_ = 40/25.6*W_*16/9; R = K["jejari"]; obj = np.float64([[0, 0, -R], [R, 0, 0], [0, 0, R], [-R, 0, 0]]); y = K.get("tinggi", 0); obj[:, 1] = y
    img = np.float64([K["atas"], K["kanan"], K["bawah"], K["kiri"]]); A = np.float64([[f_, 0, W_/2], [0, f_, H/2], [0, 0, 1]]); best = None
    ok, rv, tv, er = cv2.solvePnPGeneric(obj, img, A, None, flags=cv2.SOLVEPNP_IPPE)
    for a, b, e in zip(rv, tv, er): print("kedudukan:", np.round(np.degrees(a.ravel()), 1), np.round(b.ravel(), 2), "ralat", np.round(e, 1))
    D = np.diag([1., -1., -1.]); C_ = []
    for a, b in zip(rv, tv): C_.append((D@cv2.Rodrigues(a)[0], (D@b).ravel()))
    C_.sort(key=lambda q: -np.dot(q[0][:, 1], K.get("condong", [0, 1, 1]))); Rm, tv = C_[0]; sk = 40/-tv[2]; S = 14.4/ (W_/100)*W_/1440
    o = dict(n=N, dir=d.as_uri(), lebar=14.4, tinggi=14.4*H/W_, R=Rm.tolist(), t=(tv*sk).tolist(), skala=sk, saat=N/FPS); o["t"][2] += 40
    ket.write_text(json.dumps(o)); return o
