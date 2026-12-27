# Potong produk dan barang dari latar. Jangan ubah.
#   python enjin/buat.py potong ../produk-saya/barang.jpg     satu gambar, semua barang tersusun atas latar hijau -> barang-1.png, barang-2.png ...
#   python enjin/buat.py potong ../produk-saya/produk.jpg     satu produk atas latar biasa -> produk.png
import pathlib
import cv2, numpy as np
import scan
SINI = pathlib.Path(__file__).parent
def _hijau(im):
    b, g, r = (im[..., k].astype(np.float32) for k in range(3)); return np.clip((g - np.maximum(r, b))/110, 0, 1)
def potong(f):
    p = (SINI / f).resolve(); im = scan.baca(p); h, w = im.shape[:2]; k = _hijau(im); hasil = []
    if (np.r_[k[:20].ravel(), k[-20:].ravel()] > .5).mean() > .8:                # latar hijau: setiap barang satu fail
        a = 1 - np.clip((k - .12)/.5, 0, 1); a = np.clip((cv2.GaussianBlur(a, (0, 0), max(.6, w/1500)) - .25)/.6, 0, 1); im = im.copy(); im[..., 1] = np.minimum(im[..., 1], np.maximum(im[..., 0], im[..., 2]))   # buang pantulan hijau
        jr = max(3, int(w*.018)) | 1; n, lab, st, ct = cv2.connectedComponentsWithStats(cv2.dilate((a > .6).astype(np.uint8), np.ones((jr, jr), np.uint8))); K = [i for i in range(1, n) if st[i, 4] > w*h*.0015]
        if not K: raise SystemExit("Tak jumpa barang atas latar hijau.")
        th = np.median([st[i, 3] for i in K])*.6; K.sort(key=lambda i: ct[i][1]); baris = [[K[0]]]
        for i in K[1:]:
            if ct[i][1] - np.mean([ct[j][1] for j in baris[-1]]) > th: baris.append([])
            baris[-1].append(i)
        for i in [i for b in baris for i in sorted(b, key=lambda i: ct[i][0])]:
            m = a*(lab == i); ys, xs = np.nonzero(m > .3); s = slice(max(0, ys.min()-2), ys.max()+3), slice(max(0, xs.min()-2), xs.max()+3); hasil.append(np.dstack([im[s], (m[s]*255).astype(np.uint8)]))
        nama = [p.with_name(f"{p.stem}-{i}.png") for i in range(1, len(hasil)+1)]
    else:
        with scan.Pengimbas() as s: m = scan.utama(s.topeng(im, (.5, .5)))
        o = scan.bersih(im, m); ys, xs = np.nonzero(o[..., 3] > 60)
        if len(ys) < w*h*.02 or (o[..., 3] > 128).mean() > .9: raise SystemExit("Produk tak dapat dipotong. Guna foto produk atas latar kosong, produk di tengah.")
        hasil = [o[ys.min():ys.max()+1, xs.min():xs.max()+1]]; nama = [p.with_suffix(".png") if p.suffix.lower() != ".png" else p.with_name(p.stem + "-potong.png")]
    for q, o in zip(nama, hasil): scan.tulis(q, o); print(q.name, f"{o.shape[1]} x {o.shape[0]}")
    return nama
