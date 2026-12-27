# Pilih warna tulisan yang kontra dengan background setiap babak. Jangan ubah.
# Turutan pilihan: warna dalam tetapan, versi lebih gelap, versi cerah. Yang pertama cukup kontra digunakan.
import subprocess, pathlib, urllib.request, urllib.parse
import numpy as np
CUKUP = 4.5
def rgb(h): h = h.lstrip("#"); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float)
def hexa(c): return "#%02x%02x%02x" % tuple(int(round(x)) for x in np.clip(c, 0, 255))
def terang(c): c = np.asarray(c, float)/255; c = np.where(c <= .03928, c/12.92, ((c+.055)/1.055)**2.4); return float(c @ [.2126, .7152, .0722])
def kontra(a, b): a, b = sorted((terang(a), terang(b)), reverse=True); return (a+.05)/(b+.05)

def latar(uri, n, anjak):
    """Tiga gambar dari klip, kecil (108 x 192), dengan anjakan yang sama macam dalam video."""
    d = pathlib.Path(urllib.request.url2pathname(urllib.parse.urlparse(uri).path)); o = []
    for i in (max(1, n//4), max(1, n//2), max(1, n*3//4)):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(d / f"{i:04d}.jpg"), "-vf", "scale=108:192:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(r, np.uint8).reshape(192, 108, 3).astype(float); k = round(anjak/5)
        o.append(np.concatenate([x[:k][::-1], x[:192-k]]) if k else x)
    return np.stack(o)

def pilih(gambar, atas, bawah, warna, tepi=30, tetap=None, darab=False, putih="#fff8ee"):
    """Pulangkan (warna, cerah?, nilai kontra, latar sibuk?) untuk tulisan di antara atas dan bawah (px)."""
    k = gambar[:, max(0, int(atas/5)):max(1, int(bawah/5))+1, tepi//5:108-tepi//5].reshape(-1, 3); b = np.median(k, 0); L = k @ [.299, .587, .114]; sibuk = bool(np.percentile(L, 85) - np.percentile(L, 15) > 60)
    jadi = lambda c, cerah: c if cerah or not darab else c*b/255      # tulisan gelap menyerap warna dinding
    asal = rgb(tetap or warna); cerah0 = terang(asal) > .45
    calon = [(asal, cerah0)] if tetap else [(asal, cerah0), (asal*.45, False), (rgb(putih), True)]
    nilai = [(c, l, kontra(jadi(c, l), b)) for c, l in calon]; c, l, v = next((x for x in nilai if x[2] >= CUKUP), max(nilai, key=lambda x: x[2]))
    return hexa(c), l, round(v, 1), sibuk

def bayang(cerah, sibuk):
    if not sibuk: return "none"
    return "0 0 14px #000a,0 2px 5px #0009" if cerah else "0 0 12px #fffc,0 0 26px #fff9"
