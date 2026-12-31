# Transition cahaya api (light leak / film burn) atas satu potongan. Jangan ubah.
import cv2, numpy as np
r = np.random.default_rng(7); w, h = 108, 192
def _hingar(sx, sy):
    g = cv2.GaussianBlur(r.random((h*2, w*3), np.float32), (0, 0), sigmaX=sx, sigmaY=sy); return (g-g.min())/(g.max()-g.min())
A, B, C = _hingar(13, 26), _hingar(6, 14), _hingar(2.5, 7); X, Y = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
P = np.float32([0, .25, .55, .9, 1.2, 1.7]); WARNA = [np.float32(v) for v in ([0, 4, 14, 60, 165, 235], [0, 22, 92, 175, 228, 250], [0, 120, 235, 255, 255, 255])]      # biru, hijau, merah
def bakar(f, u):
    """u 0 hingga 1. Cahaya menyapu dari kanan ke kiri, paling terang pada potongan (u = .5)."""
    e = np.sin(np.pi*min(1, max(0, u))); a, b = int(u*70), int(u*36)
    n = .5*A[b:b+h, a:a+w]+.3*B[b*2:b*2+h, a:a+w]+.2*C[b*3:b*3+h, a:a+w]
    d = (X+(n-.5)*.9-(1.3-1.6*u))/(.24+.62*e**3); q = np.exp(-d*d)*(.3+.95*n+.3*e**4)*e**.55
    q = cv2.resize(cv2.GaussianBlur(q.astype(np.float32), (0, 0), 1.6), (f.shape[1], f.shape[0]), interpolation=cv2.INTER_CUBIC)
    c = np.dstack([np.interp(q, P, v) for v in WARNA]).astype(np.float32)
    return (255-(255-np.clip(f*(1+.15*e**2), 0, 255))*(255-c)/255+.5).clip(0, 255).astype(np.uint8)
