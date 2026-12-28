# Cari empat bucu skrin phone yang gelap dalam foto. Jangan ubah.
import pathlib, urllib.request, urllib.parse
import cv2, numpy as np
def temu(a, b, d, e):
    """Titik temu garis a-b dengan garis e-d, dan jaraknya di atas setiap garis."""
    M = np.array([b-a, e-d]).T
    if abs(np.linalg.det(M)) < 1e-6: return None
    k = np.linalg.solve(M, e - a); return a + (b-a)*k[0], k
def empat(c):
    """Empat garis yang paling kena dengan bentuk phone. Bucu phone bulat, jadi hanya bahagian tengah setiap sisi dikira."""
    q = list(cv2.approxPolyDP(cv2.convexHull(c.astype(np.float32)), 2, True).reshape(-1, 2).astype(float))
    while len(q) > 4:                                    # buang sisi yang paling tak penting satu demi satu, sampai tinggal empat
        n = len(q); calon = []
        for i in range(n):
            a, b, d, e = q[i-1], q[i], q[(i+1) % n], q[(i+2) % n]; r = temu(a, b, d, e)
            if r is None or r[1][0] < 1 or r[1][1] < 1: continue
            x = r[0]; calon.append((abs((d-b)[0]*(x-b)[1] - (d-b)[1]*(x-b)[0]), i, x))
        if not calon: return None
        _, i, x = min(calon, key=lambda v: v[0]); q[i] = x; q.pop((i+1) % n)
    if len(q) != 4: return None
    garis = []
    for i in range(4):
        a, b = q[i], q[(i+1) % 4]; n = np.linalg.norm(b-a); u = (b-a)/n; d = c - a; s = d @ u; j = abs(d[:, 0]*u[1] - d[:, 1]*u[0]); k = c[(s > n*.22) & (s < n*.78) & (j < n*.05 + 6)]
        vx, vy, x, y = cv2.fitLine((k if len(k) > 10 else np.array([a, b])).astype(np.float32), cv2.DIST_HUBER, 0, .01, .01).ravel(); garis.append((np.array([x, y], float), np.array([vx, vy], float)))
    o = []
    for i in range(4):
        (p1, d1), (p2, d2) = garis[i-1], garis[i]; M = np.array([d1, -d2]).T
        if abs(np.linalg.det(M)) < 1e-3: return None
        o.append(p1 + d1*np.linalg.solve(M, p2 - p1)[0])
    return np.array(o)
def bucu(uri, titik):
    """titik = "auto" (scan sendiri), atau empat bucu [(x, y), ...] dalam bingkai 540 x 960: kiri atas, kanan atas, kanan bawah, kiri bawah."""
    if titik != "auto": return [[float(a), float(b)] for a, b in titik]
    p = pathlib.Path(urllib.request.url2pathname(urllib.parse.urlparse(uri).path)) / "0001.jpg"; g = cv2.GaussianBlur(cv2.imdecode(np.fromfile(str(p), np.uint8), 0), (5, 5), 0); baik = None
    for had in range(20, 92, 6):
        m = (g < had).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.MORPH_OPEN, np.ones((25, 25), np.uint8))
        for c in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
            if cv2.contourArea(c) < 25000: continue
            c = c.reshape(-1, 2); q = empat(c)
            if q is None or not cv2.isContourConvex(q.astype(np.float32)): continue
            a = np.zeros(g.shape, np.uint8); b = a.copy(); cv2.fillPoly(a, [c], 1); cv2.fillPoly(b, [np.int32(q)], 1); sama = (a & b).sum()/max(1, (a | b).sum())          # berapa rapat garis dengan bentuk sebenar
            sisi = [np.linalg.norm(q[i]-q[(i+1) % 4]) for i in range(4)]; nisbah = (sisi[0]+sisi[2])/(sisi[1]+sisi[3]); nisbah = max(nisbah, 1/nisbah)
            nilai = sama + min(.03, a.sum()/2e7)
            if sama > .88 and 1.1 < nisbah < 3 and (baik is None or nilai > baik[0]): baik = (nilai, q)
    if baik is None: raise SystemExit('Skrin phone tak jumpa dalam foto. Tulis empat bucu dia sendiri: skrin=[(x, y), (x, y), (x, y), (x, y)].')
    o = baik[1]/2; o = o.mean(0) + (o - o.mean(0))*.955           # tepi phone tak termasuk skrin
    u, v = o[1]-o[0], o[2]-o[1]
    if u[0]*v[1] - u[1]*v[0] < 0: o = o[::-1]                     # ikut arah jam
    sisi = [np.linalg.norm(o[i]-o[(i+1) % 4]) for i in range(4)]; s = 0 if sisi[0] + sisi[2] < sisi[1] + sisi[3] else 1
    k = min((s, s + 2), key=lambda i: o[i][1] + o[(i+1) % 4][1]); return [[round(float(v), 1) for v in o[(k+i) % 4]] for i in range(4)]        # sisi pendek yang lebih tinggi ialah atas phone
