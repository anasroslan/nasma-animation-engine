# Satukan tetapan, masa dan halaman. Jangan ubah.
import json, pathlib, numpy as np
SINI = pathlib.Path(__file__).parent; KERJA = SINI / "_kerja"; HASIL = SINI.parent / "hasil"
class Masa:   # masa cerita <-> masa video, licin
    def __init__(s, J):
        a = np.array(J, float); s.X, s.Y = a[:, 1], a[:, 0]; s.h = np.diff(s.X); d = np.diff(s.Y) / s.h
        if (s.h <= 0).any() or (d <= 0).any(): raise SystemExit("JADUAL mesti sentiasa naik.")
        s.m = np.r_[d[0], 2*d[1:]*d[:-1]/(d[1:]+d[:-1]), d[-1]]; s.DUR = J[-1][1]
    def cerita(s, T):
        i = int(np.clip(np.searchsorted(s.X, T, "right")-1, 0, len(s.h)-1)); h = s.h[i]; u = (T-s.X[i])/h
        return float((2*u**3-3*u*u+1)*s.Y[i]+(u**3-2*u*u+u)*h*s.m[i]+(-2*u**3+3*u*u)*s.Y[i+1]+(u**3-u*u)*h*s.m[i+1])
    def video(s, c):
        lo, hi = 0, s.DUR
        for _ in range(40): q = (lo+hi)/2; lo, hi = (q, hi) if s.cerita(q) < c else (lo, q)
        return (lo+hi)/2
class Terus:  # benda: masa video terus
    def __init__(s, d): s.DUR = d
    cerita = video = lambda s, T: float(T)
def masa(t): return Masa(t.JADUAL) if t.ADEGAN == "kapal" else Terus(t.PANJANG)
# ---- warna: tulisan mesti kontra dengan latar
def rgb(h): return [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
def terang(c): c = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def kontra(a, b): a, b = terang(rgb(a)), terang(rgb(b)); return (max(a, b)+.05)/(min(a, b)+.05)
def betulkan(w, latar, cukup):
    if kontra(w, latar) >= cukup: return w
    c = rgb(w); ke = 1. if kontra("#ffffff", latar) >= kontra("#000000", latar) else 0.
    for k in range(1, 21):
        x = "#" + "".join(f"{round((v+(ke-v)*k/20)*255):02x}" for v in c)
        if kontra(x, latar) >= cukup: return x
    return x
LAPOR = []
def warna(t):
    W = dict(t.WARNA)
    if terang(rgb(W["gelap"])) > .06: LAPOR.append(f"WARNA gelap {W['gelap']} terlalu cerah untuk masa beku, jadi #262d35"); W["gelap"] = "#262d35"
    for n, l, c in [("tulisan", "gelap", 7), ("nombor", "gelap", 5.5), ("tajuk", "lantai", 4), ("tajuk2", "lantai", 4)] + ([("nama_benda", "badan", 4)] if "badan" in W else []):
        b = betulkan(W[n], W[l], c)
        if b != W[n]: LAPOR.append(f"{n} {W[n]} jadi {b}"); W[n] = b
    return W
def halaman(t):
    m = masa(t); L = [[n, a, b, p, [list(x) for x in d], *o] for n, a, b, p, d, *o in t.LABEL]
    for n, a, b, p, d, *_ in L:
        if len(d) > 2: raise SystemExit(f"{n}: paling banyak dua nombor.")
        for x in d:
            if not a <= x[3] < b: raise SystemExit(f"{n}: nombor {x[0]} naik pada {x[3]}, di luar {a} hingga {b}.")
    T = dict(TAJUK=t.TAJUK, NAMA_BENDA=getattr(t, "NAMA_BENDA", ""), METER=t.METER, WARNA=warna(t), LABEL=L, PANJANG=m.DUR, JAM=[round(m.video(i*.05), 4) for i in range(841)] if t.ADEGAN == "kapal" else [])
    if t.ADEGAN == "kapal": js = '<script src="../jet.js"></script>'
    else:
        def alamat(d):
            d = dict(d)
            if d.get("gambar"):
                f = (SINI / d["gambar"]).resolve()
                if not f.exists(): raise SystemExit(f"Gambar tiada: {d['gambar']}")
                d["gambar"] = f.as_uri()
            if "isi" in d: d["isi"] = [alamat(x) for x in d["isi"]]
            return d
        T.update(BAHAGIAN=[alamat(b) for b in t.BAHAGIAN], MASA=t.MASA, SAIZ=getattr(t, "SAIZ", 2.0), MESIN=getattr(t, "MESIN", {}), CAT=400)
        js = '<script src="../umum.js"></script>' + ('<script src="../bentuk_saya.js"></script>' if (SINI / "bentuk_saya.js").exists() else "")
        if t.ADEGAN == "klip": import klip; q = klip.siap(t); T["KLIP_"] = {**{k: v for k, v in t.KLIP.items() if k in ("dekat", "luas", "kabur", "gelap", "dedah", "rona", "tiang", "regang", "tajuk", "tajuk2")}, **q}; js += '<script src="../klip.js"></script>'
    h = (SINI / "halaman.html").read_text(encoding="utf-8").replace("/*TETAPAN*/", json.dumps(T, ensure_ascii=False).replace("</", "<\\/")).replace("/*ADEGAN*/", js).replace("/*UNIT*/", t.METER["unit"])
    KERJA.mkdir(exist_ok=True); f = KERJA / f"{t.NAMA}.html"; f.write_text(h, encoding="utf-8"); return f, m
def saat(t):   # saat yang disemak: mula, setiap label (dua kali), terbuka, tamat
    m = masa(t); S = [.3, *[x for _, a, b, *_ in t.LABEL for x in (a+.9, b-.6)], m.DUR-.3]
    if t.ADEGAN == "kapal": S += [m.video(x) for x in (3, 5, 9.5, 11.4, 33.4, 36, 38)]
    else: M = t.MASA; S += [M["masuk"], (M["beku"]+M["buka"][0])/2, M["buka"][0]+.2, sum(M["buka"])/2, M["buka"][1]+.2, sum(M["cantum"])/2, M["cantum"][1]+.2, M["hidup"]+1.5]
    return sorted(set(round(min(max(x, 0), m.DUR-.05), 2) for x in S))
