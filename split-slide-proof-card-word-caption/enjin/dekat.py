# Zoom ke skrin phone dalam rakaman. Kamera ikut skrin tu dan luruskan dia. Jangan ubah.
import cv2, numpy as np
def ikut(ambil, a, z, acuan):
    """Kedudukan, sudut dan saiz skrin pada setiap bingkai [a, z). acuan = (bingkai, x, y, lebar, tinggi, sudut) dalam rakaman."""
    n0, x, y, w, h, s = acuan; o = cv2.SIFT_create(1500); m = np.zeros((960, 540), np.uint8); cv2.fillPoly(m, [cv2.boxPoints(((x/2, y/2), (w/2, h/2), s)).astype(np.int32)], 255)
    kecil = lambda n: cv2.resize(cv2.cvtColor(ambil(n), cv2.COLOR_BGR2GRAY), (540, 960), interpolation=cv2.INTER_AREA)
    ka, da = o.detectAndCompute(kecil(n0), m); H = []; N = list(range(a, z, 3))+[z-1]
    for n in N:
        k, d = o.detectAndCompute(kecil(n), None); g = [p for p, q in cv2.BFMatcher().knnMatch(da, d, 2) if p.distance < .75*q.distance] if d is not None and len(d) > 1 else []; M = None
        if len(g) >= 8: M, i = cv2.estimateAffinePartial2D(np.float32([ka[p.queryIdx].pt for p in g]), np.float32([k[p.trainIdx].pt for p in g]), ransacReprojThreshold=2)
        if M is None or i.sum() < 8: H.append([np.nan]*4); continue
        c = M@np.array([x/2, y/2, 1]); H.append([c[0]*2, c[1]*2, np.log(np.hypot(M[0, 0], M[1, 0])), np.degrees(np.arctan2(M[1, 0], M[0, 0]))+s])
    H = np.array(H); ok = ~np.isnan(H[:, 0])
    if ok.sum() < 3: raise SystemExit("Skrin tak dapat diikut. Pilih saat acuan yang lebih jelas.")
    R = np.arange(a, z); J = np.stack([np.interp(R, np.array(N)[ok], H[ok, j]) for j in range(4)], 1); k = np.hanning(17); k /= k.sum()
    return np.stack([np.convolve(np.pad(J[:, j], 8, mode="edge"), k, "valid") for j in range(4)], 1)
def kamera(f, p, e, w, lebar, tuju):
    """e 0 = rakaman asal, 1 = skrin tegak selebar `lebar` pada titik `tuju`."""
    x, y, s, d = p; g = np.exp(e*np.log(lebar/(w*np.exp(s)))); q = np.radians(-d*e); H, W = f.shape[:2]; cx, cy = x+(tuju[0]-x)*e, y+(tuju[1]-y)*e
    A = np.float64([[np.cos(q)*g, -np.sin(q)*g], [np.sin(q)*g, np.cos(q)*g]]); t = np.array([cx, cy])-A@np.array([x, y])
    return cv2.warpAffine(f, np.hstack([A, t[:, None]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
