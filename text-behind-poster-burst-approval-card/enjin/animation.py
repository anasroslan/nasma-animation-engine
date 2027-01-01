# Baca tetapan dan bina halaman animation. Jangan ubah.
import json, pathlib, sys
SINI = pathlib.Path(__file__).parent; W, H, SKALA = 1080, 1920, 1
JENIS = ("muka", "taip", "lambak", "soalan", "telefon", "hasil", "jadual")
def mood(t): return "tek"
def _tamat(t, i): return t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
def _babak(t):
    asal = dict(muka=dict(klip=None, dari=0, besar=None, kad=None, gelap=False), taip=dict(hantar=None, kotak=[], kotak_mula=None), lambak=dict(orang=None, skrin=None, tajuk_skrin="", masalah=None, rapat=None, kurang=None, banding=None), soalan=dict(klik=None, taip=True), telefon=dict(komen=[], tahan=None, tahan_teks=""), hasil=dict(telefon=None, kapsyen="", butang="", serpihan=None, angin=None), jadual=dict(klik=None, butang=("", "")))
    return [dict(cta=None) | asal[b["jenis"]] | b for b in t.BABAK]
def media(t):
    o = {}
    if t.VIDEO: o["muka"] = (t.VIDEO, 0, t.PANJANG, 1080)
    for i, b in enumerate(_babak(t)):
        if b.get("klip"): o[f"k{i}"] = (b["klip"], b["dari"], _tamat(t, i)-b["mula"]+.6, 1080)
        if b.get("orang"): o["orang"] = (b["orang"], 0, 0, 1080)
    for i, p in enumerate(t.POSTER):
        q = p if isinstance(p, dict) else dict(gambar=p); o[f"p{i}"] = (q["gambar"], 0, 0, 1080)
        if q.get("logo"): o[f"l{i}"] = (q["logo"], 0, 0, 1080)
    return o
def periksa(t):
    s = []; n = len(t.POSTER)
    if not 3 <= n <= 5: s.append("POSTER: 3 hingga 5 sahaja.")
    for i, b in enumerate(_babak(t), 1):
        k = f"Babak {i}"; a, z = b["mula"], _tamat(t, i-1)
        if b["jenis"] not in JENIS: s.append(f"{k}: jenis '{b['jenis']}' tak ada."); continue
        if z-a < 1.5: s.append(f"{k}: kurang 1.5 saat, orang tak sempat baca.")
        for x in b.get("ayat", []):
            if not a-.05 <= x[2] <= x[4] <= z+.3 or x[3] > x[4]-.6: s.append(f"{k}: masa ayat '{x[0]} {x[1]}' di luar babak, atau baris kedua tak sempat dibaca.")
        if b["jenis"] == "taip" and (len(b["tulis"]) > 4 or len(b["kotak"]) > 6): s.append(f"{k}: paling banyak 4 baris dan 6 kotak.")
        if b["jenis"] == "lambak" and len(b["semak"]) != n: s.append(f"{k}: semak perlukan {n} saat, satu untuk setiap poster.")
        for p in [b.get("poster")] + [x[0] for x in b.get("feed", [])] + [x[2] for x in b.get("baris", [])]:
            if p is not None and not 1 <= p <= n: s.append(f"{k}: poster {p} tak ada.")
        if b["jenis"] == "jadual" and len(b["baris"]) > 5: s.append(f"{k}: paling banyak 5 baris.")
    return s
def halaman(t, M, fps):
    import orang
    B = _babak(t); kepala = []
    for i, b in enumerate(B):
        b["topeng"] = None; b["kepala"] = 600
        m = M.get(f"k{i}") or M.get("muka")
        if b["jenis"] == "muka" and b["besar"] and m and m["n"]:
            import urllib.request, urllib.parse
            d = pathlib.Path(urllib.request.url2pathname(urllib.parse.urlparse(m["u"]).path)); geser = b["mula"]-(b["dari"] if b["klip"] else 0) if b["klip"] else 0; no = lambda x: max(1, min(m["n"], int((x-geser)*fps+.5)+1)); saat = [no(float(x)) for x in sys.argv[3:]] if sys.argv[1] == "semak" and len(sys.argv) > 3 else [no(x) for x in semak(t)] if sys.argv[1] == "semak" else None
            f, y = orang.scan(d, no(b["besar"][1]), no(_tamat(t, i)+.6), saat); b["topeng"] = f.as_uri(); b["kepala"] = y
    C = dict(babak=B, poster=[p if isinstance(p, dict) else dict(gambar=p, siap=1) for p in t.POSTER], panjang=t.PANJANG, warna=t.WARNA, latar=t.LATAR, ai=t.NAMA_AI, jenama=t.JENAMA, soalan=t.SOALAN, pilihan=t.PILIHAN, nombor=t.NOMBOR)
    u = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    return (SINI/"halaman.html").read_text(encoding="utf-8").replace("__C__", u(C)).replace("__M__", u(M))
def semak(t):
    o = []
    for i, b in enumerate(t.BABAK): a, z = b["mula"], _tamat(t, i); n = max(1, round((z-a)/3)); o += [a+(z-a)*(k+.6)/n for k in range(n)]+[z-.35]
    return sorted({round(x, 2) for x in o})
def kesan(t):
    """Bunyi kecil ikut kejadian: (saat, nama, kuat)."""
    o = []
    for b in _babak(t):
        j = b["jenis"]
        if j == "muka": o += ([(b["besar"][1]+.06, "boom", .6)] if b["besar"] else [])+([(b["kad"]+.05, "stamp", .4)] if b["kad"] else [])
        if j == "taip":
            for _, a, z in b["tulis"]: o += [(a+k*.17, "tick", .3) for k in range(int((z-a)/.17))]
            o += [(b["hantar"], "tick", 1.8)] if b["hantar"] else []
        if j == "lambak": o += [(b["keluar"]+i*.62, "pop", .45) for i in range(len(t.POSTER))]+[(x, "stamp" if i+1 == b["masalah"] else "tick", .45 if i+1 == b["masalah"] else 1.1) for i, x in enumerate(b["semak"])]+([(b["rapat"]+1, "pop", .5)] if b["rapat"] else [])
        if j == "soalan": o += [(b["mula"]+.5, "pop", .5)]+([(b["klik"], "tick", 2)] if b["klik"] else [])
        if j == "telefon": o += [(x[1], "pop", .5) for x in b["komen"]]+([(b["tahan"]+.1, "stamp", .4)] if b["tahan"] else [])
        if j == "hasil": o += [(b["mula"]+.9, "stamp", .45), (b["mula"]+1.28, "stamp", .7)]+([(b["telefon"]+.2, "pop", .5)] if b["telefon"] else [])
        if j == "jadual": o += ([(b["klik"], "tick", 2)] if b["klik"] else [])+[((b["klik"] or b["mula"])+.75+i*.55, "pop", .5) for i in range(len(b["baris"]))]
        if b["cta"]: o += [(b["cta"][1]+.05, "pop", .6)]
    return o
