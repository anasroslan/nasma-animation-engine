# Buang latar polos (putih, hijau, apa-apa satu warna) dan simpan setiap benda jadi satu PNG. Jangan ubah.
import cv2, numpy as np, pathlib
def semua(fail, n=1):
    p = pathlib.Path(fail); im = cv2.imdecode(np.fromfile(str(p), np.uint8), cv2.IMREAD_COLOR); s = min(1, 2400/max(im.shape[:2])); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else im
    H, W = im.shape[:2]; lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32); e = max(4, W//120); tepi = np.concatenate([lab[:e].reshape(-1, 3), lab[-e:].reshape(-1, 3), lab[:, :e].reshape(-1, 3), lab[:, -e:].reshape(-1, 3)]); lt = np.median(tepi, 0)
    if np.abs(tepi-lt).mean() > 14: print("Latar gambar ni tak polos. Minta Gemini buat semula dengan latar putih polos.")
    d = (lab-lt)*np.float32([.55, 1.4, 1.4]); d = np.sqrt((d**2).sum(2)); m = np.full((H, W), cv2.GC_PR_BGD, np.uint8); m[d > 14] = cv2.GC_PR_FGD; m[d > 34] = cv2.GC_FGD; m[d < 5] = cv2.GC_BGD; m[:e] = m[-e:] = 0; m[:, :e] = m[:, -e:] = 0
    k = min(1, 900/max(H, W)); sm = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); mm = cv2.resize(m, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST); cv2.grabCut(sm, mm, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    g = cv2.resize(((mm == 1) | (mm == 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); g = ((cv2.GaussianBlur(g, (0, 0), 1.2) > .5) & (d > 7)).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); g = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    c, h = cv2.findContours(g, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)       # lubang kecil dalam benda ditutup
    for i, x in enumerate(c):
        if h[0][i][3] >= 0 and cv2.contourArea(x) < .0004*H*W: cv2.drawContours(g, [x], -1, 1, -1)
    q, L, st, ct = cv2.connectedComponentsWithStats(g); ids = sorted(range(1, q), key=lambda i: -st[i, 4])[:n]; ids.sort(key=lambda i: (round(ct[i][1]/(H/3)), ct[i][0])); o = []
    for j, i in enumerate(ids, 1):
        x, y, w, hh = st[i, :4]; b = 6; sl = slice(max(0, y-b), y+hh+b), slice(max(0, x-b), x+w+b); a = cv2.erode((L[sl] == i).astype(np.uint8), np.ones((3, 3), np.uint8)); al = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.0); c0 = im[sl].copy()
        dalam = cv2.erode(a, np.ones((5, 5), np.uint8)); _, lb = cv2.distanceTransformWithLabels(1-dalam, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); ys, xs = np.where(dalam > 0)       # warna tepi diambil dari dalam
        if len(ys): pt = np.zeros(lb.max()+1, int); pt[lb[ys, xs]] = np.arange(len(ys)); z = dalam == 0; c0[z] = c0[ys[pt[lb[z]]], xs[pt[lb[z]]]]
        f = p.with_name(p.stem+(f"-{j}" if n > 1 else "")+".png"); cv2.imencode(".png", np.dstack([c0, (al*255).astype(np.uint8)]))[1].tofile(str(f)); o.append(f); print("Siap:", f.name, f"{c0.shape[1]}x{c0.shape[0]}")
    if len(ids) < n: print(f"Jumpa {len(ids)} benda sahaja daripada {n}.")
    return o
