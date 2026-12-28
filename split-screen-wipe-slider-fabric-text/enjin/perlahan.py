# Potong dan perlahankan klip supaya cukup panjang untuk babaknya. Gambar di antara dikira ikut pergerakan sebenar. Jangan ubah.
import subprocess, shutil, tempfile, pathlib
import cv2, numpy as np
SKALA = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"

def panjang(p):
    v = cv2.VideoCapture(str(p)); f = v.get(cv2.CAP_PROP_FPS) or 30; n = v.get(cv2.CAP_PROP_FRAME_COUNT); v.release(); return n/f, f

def regang(p, d, mula, tamat, saat, fps=30):
    """Ambil saat mula hingga tamat dari klip p, jadikan sepanjang `saat`, simpan dalam folder d."""
    k = pathlib.Path(tempfile.mkdtemp(dir=d.parent)); N = round(saat*fps); f = panjang(p)[1]
    try:
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ss", f"{mula:.3f}", "-t", f"{tamat - mula:.3f}", "-vf", SKALA, "-q:v", "2", str(k / "%04d.jpg")], check=True)
        F = sorted(k.glob("*.jpg")); n = len(F)
        if n < 2: raise SystemExit(f"Bahagian yang dipilih dari {p.name} terlalu pendek.")
        dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32); ada = -1; I = J = f1 = f2 = None
        kel = lambda im: cv2.cvtColor(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        W = lambda im, fl, c: cv2.remap(im, xx - fl[..., 0]*c, yy - fl[..., 1]*c, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        for j in range(N):
            x = (n - 1)*j/(N - 1); i = min(int(x), n - 2); c = x - i
            if i != ada:
                I = J if i == ada + 1 and J is not None else cv2.imread(str(F[i])); J = cv2.imread(str(F[i+1])); a, b = kel(I), kel(J); ada = i
                f1, f2 = (cv2.resize(dis.calc(u, v, None), (1080, 1920))*2 for u, v in ((a, b), (b, a)))
            o = I if c < .03 else J if c > .97 else cv2.addWeighted(W(I, f1, c), 1 - c, W(J, f2, 1 - c), c, 0)
            cv2.imwrite(str(d / f"{j+1:04d}.jpg"), o, [cv2.IMWRITE_JPEG_QUALITY, 94])
    finally: shutil.rmtree(k, ignore_errors=True)
