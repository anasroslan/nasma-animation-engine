# Baca tetapan dan bina halaman animation. Jangan ubah.
import hashlib, json, math, pathlib, subprocess, sys
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); W, SKALA = 1080, 1; H = 1350
JENIS = ("muka", "potong", "gred", "trek", "lapisan", "ejen", "masa", "telefon", "produk")
ASAL = dict(muka=dict(bingkai=False, gaya=None), potong={}, gred=dict(mentah=None, label=("Asal", "Siap")), trek={}, lapisan={}, ejen={}, masa=dict(paras=335), telefon={}, produk=dict(tebal=40))
def mood(t): return "tek"
def _tamat(t, i): return t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
def _babak(t): return [dict(klip=None, dari=0, fokus=.5, ayat=[]) | ASAL[b["jenis"]] | b for b in t.BABAK]
def media(t):
    global H
    H = t.TINGGI; o = {}
    if t.VIDEO: o["muka"] = (t.VIDEO, 0, t.PANJANG, 1080)
    for i, b in enumerate(_babak(t)):
        p = _tamat(t, i)-b["mula"]+.2
        if b["klip"]: o[f"k{i}"] = (b["klip"], b["dari"], p, 1080)
        if b.get("mentah"): o[f"m{i}"] = (b["mentah"], b["dari"], p, 1080)
        for k, x in enumerate(b.get("skrin", [])): o[f"t{k}"] = (x[0], 0, p, 600)
        if b["jenis"] == "produk": o["produk"] = (b["gambar"], 0, 0, 1080)
    for k, x in enumerate(t.GRAFIK): o[f"g{k}"] = (x, 0, 4, 300)
    return o
def periksa(t):
    s = [] if t.TINGGI in (1350, 1620, 1920) else ["TINGGI: 1350, 1620 atau 1920 sahaja."]; J = [b["jenis"] for b in t.BABAK]
    for i, b in enumerate(t.BABAK, 1):
        k = f"Babak {i}"; a, z = b["mula"], _tamat(t, i-1)
        if b["jenis"] not in JENIS: s.append(f"{k}: jenis '{b['jenis']}' tak ada."); continue
        if b["jenis"] not in ("muka", "gred", "lapisan") and J.count(b["jenis"]) > 1: s.append(f"{k}: '{b['jenis']}' boleh sekali sahaja dalam satu video.")
        if z-a < (8 if b["jenis"] == "potong" else 2): s.append(f"{k}: terlalu pendek.")
        for h, w in b.get("ayat", []):
            T = [x[1] for x in w if x != "/"]
            if T != sorted(T) or T[0] < a-.05 or T[-1] > min(h, z)-.3: s.append(f"{k}: masa ayat '{' '.join(x[0] for x in w if x != '/')}' tak ikut turutan, atau di luar babak.")
        if b["jenis"] == "potong" and not a < b["buang"] < b["rapat"] < b["susun"] < z-1.9: s.append(f"{k}: susunan saat mesti mula, buang, rapat, susun, dan sekurang-kurangnya 2 saat lepas susun.")
        if b["jenis"] == "ejen" and not 1 <= len(b["kerja"]) <= 5: s.append(f"{k}: kerja 1 hingga 5 sahaja.")
        if b["jenis"] == "telefon" and not 2 <= len(b["skrin"]) <= 5: s.append(f"{k}: skrin 2 hingga 5 sahaja.")
    return s
def _petak(t):
    """Gambar kecil untuk jalur filem, dari PETAK atau diambil dari VIDEO."""
    import cv2, numpy as np
    d = SINI/"_kerja"/"petak"/hashlib.md5(json.dumps([t.VIDEO, list(t.PETAK), t.PANJANG, 2]).encode()).hexdigest()[:10]
    if not (d/"siap").exists():
        d.mkdir(parents=True, exist_ok=True); n = 0
        def simpan(x):
            nonlocal n
            h, w = x.shape[:2]; c = min(w, h*9/16); e = min(h, c*16/9); x = x[int((h-e)/2):int((h+e)/2), int((w-c)/2):int((w+c)/2)]; cv2.imencode(".jpg", cv2.resize(x, (420, 747), interpolation=cv2.INTER_AREA), [1, 88])[1].tofile(str(d/f"{n:03d}.jpg")); n += 1
        for f in t.PETAK:
            if pathlib.Path(f).suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"): simpan(cv2.imdecode(np.fromfile(str(SINI/f), np.uint8), 1)); continue
            subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", str(SINI/f), "-vf", "fps=1,scale=420:-2", "-frames:v", "20", str(d/"x%03d.jpg")], check=True); [(simpan(cv2.imdecode(np.fromfile(str(x), np.uint8), 1)), x.unlink()) for x in sorted(d.glob("x*.jpg"))]
        if not t.PETAK and t.VIDEO: subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-i", str(SINI/t.VIDEO), "-vf", f"fps={min(4, 60/t.PANJANG):.3f},scale=420:-2", str(d/"v%03d.jpg")], check=True)
        (d/"siap").write_text("")
    return [x.as_uri() for x in sorted(d.glob("*.jpg"))]
def _suara(t):
    """Tinggi rendah suara untuk waveform, dari suara sebenar kalau ada."""
    f = t.SUARA or t.VIDEO
    if f and "audio" in subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(SINI/f)], capture_output=True, text=True).stdout:
        import numpy as np, bunyi
        x = np.abs(bunyi.baca(SINI/f)); n = int(bunyi.SR*.05); e = x[:len(x)//n*n].reshape(-1, n).mean(1); e = np.log10(e+1e-4); a, b = np.percentile(e, 5), np.percentile(e, 98)
        if b-a > .3 and len(e) > 160: return [round(float(v), 2) for v in np.clip((e-a)/(b-a), 0, 1)]
    return [round(abs(math.sin(i*.9)*math.sin(i*.37+1))*.75+.2*abs(math.sin(i*2.7)), 2) for i in range(900)]
def _warna(t, s):
    K = [["#55aaff", "#5a8dff", "#6d8dff", "#4f7dff"], ["#9a63f7", "#9a5cf8", "#a45cf5", "#b45cf5", "#a467f8", "#a85cf5", "#b45cf0", "#c05cf0", "#c06cf5", "#b06cff", "#8a63f7"], ["#f0569c", "#f0509a", "#ff7f8c", "#ff7fc0"], ["#ff9f63", "#ff8a6a"]]
    R = [["84,110,255"], ["66,52,190", "110,80,255", "130,80,255", "120,90,255", "200,90,255", "170,140,255", "190,170,255", "170,130,255"], [], ["255,120,90"]]
    if not t.WARNA: return s
    rgb = lambda h: [int(h[i:i+2], 16) for i in (1, 3, 5)]; cam = lambda a, b, k: [x+(y-x)*k for x, y in zip(a, b)]; lum = lambda c: sum(k*((v/255+.055)/1.055)**2.4 for k, v in zip((.2126, .7152, .0722), c)); w = [rgb(x) for x in ([t.WARNA] if isinstance(t.WARNA, str) else t.WARNA)]
    while len(w) < 4: w.append(cam(w[0], (255, 255, 255), [0, .2, .4, .55][len(w)]))
    for i, c in enumerate(w[:4]):
        while lum(c) < .2: c = cam(c, (255, 255, 255), .06)
        c = [round(v) for v in c]
        for a in K[i]: s = s.replace(a, "#%02x%02x%02x" % tuple(c))
        for a in R[i]: s = s.replace(f"rgba({a},", "rgba(%d,%d,%d," % tuple(c))
    return s
def halaman(t, M, fps):
    s = _warna(t, (SINI/"halaman.html").read_text(encoding="utf-8")); u = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    P = _petak(t) or [""]; C = dict(babak=_babak(t), panjang=t.PANJANG, petak=P, trek=t.TREK, grafik=[f"g{i}" for i in range(len(t.GRAFIK))], suara=_suara(t))
    for a, b in (("__H__", str(t.TINGGI)), ("__O__", str((t.TINGGI-1350)//2)), ("__CTA__", t.WARNA_BUTANG), ("__C__", u(C)), ("__M__", u(M))): s = s.replace(a, b)
    return s
def semak(t):
    o = []
    for i, b in enumerate(t.BABAK): a, z = b["mula"], _tamat(t, i); n = max(1, round((z-a)/2)); o += [a+(z-a)*(k+.55)/n for k in range(n)]+[z-.3]
    return sorted({round(x, 2) for x in o})
def kesan(t):
    o = []
    for i, b in enumerate(t.BABAK):
        j, a, z = b["jenis"], b["mula"], _tamat(t, i)
        if j == "potong": k = (b["rapat"]-b["buang"])/4.15; o += [(b["buang"]+x*k, "tick", 1.2) for x in (.3, .8, 2.9)]+[(b["buang"]+x*k, "pop", .4) for x in (1.6, 2.3, 3.4)]+[(b["rapat"]+x*.3*(b["susun"]-b["rapat"])/2.6, "tick", .8) for x in range(3, 9)]
        if j == "gred": o += [(b["sapu"]+.9, "shine", .4)]
        if j == "lapisan": o += [(a+.5, "pop", .4), (b["masuk"]+.9, "boom", .4)]
        if j == "ejen": o += [(a+.3+k*.1, "tick", .3) for k in range(int((b["hantar"]-a-.7)/.1))]+[(b["hantar"], "tick", 1.8)]+[(x[2]+.05, "ding", .3) for x in b["kerja"]]
        if j == "masa": o += [(b["potong"], "stamp", .4), (b["baru_mula"]+.1, "ding", .5)]
        if j == "telefon": o += [(x[2], "tick", .8) for x in b["skrin"][1:]]
        if j == "produk": o += [(a+.8, "boom", .35), (b["tekan"]+.1, "pop", .5)]
    return o
