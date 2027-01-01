# Enam tema, satu cerita. Baca tetapan dan bina halaman animation. Jangan ubah.
import json, pathlib
from tema import ASAS, GAYA, KOYAK
SINI = pathlib.Path(__file__).parent; W, H, SKALA = 1080, 1920, 1
JENIS = ("tajuk", "nombor", "senarai", "kotak", "kerja", "banding")
MOOD = dict(keynote="tek", berita="tek", poster="lofi", cetak="ceria", cat="lofi", game="ceria")
AKSEN = dict(berita=("#ffd400",), poster=("#d9281e",), cetak=("#e0216f",), cat=("#b3282d", "#c93a35"), game=("#ffe45c",), keynote=("#4fa3ff", "#a45cf5", "#f0509a", "#ff9a5c"))
def mood(t): return MOOD[t.TEMA]
def _babak(t):
    asal = dict(tajuk=dict(klip=None, dari=0, zum=(1, 1.03), gelap=False), nombor=dict(label="", unit="%"), senarai=dict(klip=None, dari=0, turun=590, kotak=None, ikon=False), kotak=dict(tetingkap="", letak="", semak=""),
        kerja=dict(tetingkap="", ejen="", siap=None, dari=0, label=("", ""), garis_masa=False, gambar=[]), banding=dict(dari=0, label=("", ""), kapsyen=""))
    return [asal[b["jenis"]] | b for b in t.BABAK]
def _tamat(t, i): return t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
def media(t):
    """{kunci: (fail, dari, panjang, lebar)}"""
    o = {}
    if t.VIDEO: o["muka"] = (t.VIDEO, 0, t.PANJANG, 1080)
    for i, b in enumerate(_babak(t)):
        p = _tamat(t, i)-b["mula"]
        if b.get("klip"): o[f"k{i}"] = (b["klip"], b["dari"], p, 1080); o[f"s{i}"] = (b.get("siap") or b["klip"], b["dari"], p, 1080)
        for g in b.get("gambar", []): o["g:"+g] = (g, 0, 0, 1080)
    for g in list(t.GARIS_MASA)+list(t.BROLL): o["g:"+g] = (g, 0, 0, 1080)
    return o
def periksa(t):
    s = [] if t.TEMA in GAYA else [f"TEMA '{t.TEMA}' tak ada. Pilih: {', '.join(GAYA)}."]
    for i, b in enumerate(t.BABAK, 1):
        n = f"Babak {i}"
        if b["jenis"] not in JENIS: s.append(f"{n}: jenis '{b['jenis']}' tak ada."); continue
        if i < len(t.BABAK) and t.BABAK[i]["mula"]-b["mula"] < .8: s.append(f"{n}: kurang 0.8 saat, orang tak sempat baca.")
        z = _tamat(t, i-1); w = [x[1] for x in b["ayat"] if x != "/"]
        if any(x < b["mula"]-.05 or x > z-.15 for x in w): s.append(f"{n}: ada perkataan yang masanya di luar babak ({b['mula']} hingga {z}).")
        if w != sorted(w): s.append(f"{n}: masa perkataan tak ikut turutan.")
        if b["jenis"] in ("kerja", "banding") and not b.get("klip"): s.append(f"{n}: perlukan klip.")
        if b["jenis"] == "senarai" and not 1 <= len(b["senarai"]) <= 3: s.append(f"{n}: senarai 1 hingga 3 sahaja.")
        if b["jenis"] == "kotak" and not 1 <= len(b["gambar"]) <= 6: s.append(f"{n}: gambar 1 hingga 6 sahaja.")
        if b["jenis"] == "kerja" and not 3 <= len(b["langkah"]) <= 8: s.append(f"{n}: langkah 3 hingga 8 sahaja.")
        if b["jenis"] == "kerja" and b.get("garis_masa") and not t.GARIS_MASA: s.append(f"{n}: garis_masa perlukan gambar dalam GARIS_MASA.")
    return s
def _aksen(t, x):
    """Tukar warna penekanan tema kepada warna jenama, dan pastikan tulisan masih boleh dibaca."""
    if not t.WARNA: return x
    c = [int(t.WARNA[i:i+2], 16)/255 for i in (1, 3, 5)]; l = lambda c: sum(k*(v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4) for k, v in zip((.2126, .7152, .0722), c)); gelap = t.TEMA in ("keynote", "berita", "game"); asal = list(c)
    while gelap and l(c) < .3: c = [v+(1-v)*.06 for v in c]
    while not gelap and l(c) > .15: c = [v*.95 for v in c]
    if c != asal: print("WARNA dilaraskan supaya boleh dibaca dalam tema ni.")
    h = lambda c: "#"+"".join(f"{round(min(1, v)*255):02x}" for v in c); n = len(AKSEN[t.TEMA])
    for i, a in enumerate(AKSEN[t.TEMA]): x = x.replace(a, h([v+(1-v)*.4*i/n for v in c]))
    return x
def halaman(t, M, fps):
    css, js = GAYA[t.TEMA]; bahan = (SINI/"bahan").as_uri(); C = dict(babak=_babak(t), panjang=t.PANJANG, jenama=t.JENAMA, label=t.LABEL, nama=t.NAMA_ORANG, timeline=["g:"+g for g in t.GARIS_MASA], broll=["g:"+g for g in t.BROLL])
    for b in C["babak"]: b["gambar"] = ["g:"+g for g in b.get("gambar", [])]
    u = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    return (SINI/"halaman.html").read_text(encoding="utf-8").replace("__GAYA__", t.TEMA).replace("/*__CSS__*/", _aksen(t, ASAS+css).replace("$B", bahan)).replace("/*__JS__*/", _aksen(t, KOYAK+js)).replace("__C__", u(C)).replace("__M__", u(M))
def semak(t):
    o = []
    for i, b in enumerate(t.BABAK): a, z = b["mula"], _tamat(t, i); o += [a+(z-a)*k for k in ((.35, .7) if z-a > 3 else (.6,))]+[z-.08]
    return sorted({round(x, 2) for x in o})
def kesan(t):
    """Bunyi kecil ikut kejadian dalam setiap babak: (saat, nama, kuat)."""
    o = []
    for i, b in enumerate(t.BABAK):
        j = b["jenis"]; T = [x[1] for x in b["ayat"] if x != "/" and len(x) > 2 and x[2]]
        if j == "tajuk": o += [(x, "pop", .45) for x in T[:1]]
        if j == "nombor": o += [(b["mula"], "boom", .35), (b["kira"][1], "ding", .5)]
        if j == "senarai": o += [(x[2], "pop", .5) for x in b["senarai"]]+([(b["kotak"]["mula"], "stamp", .4)] if b.get("kotak") else [])
        if j == "kotak": o += [(x, "boom", .35) for x in T[:1]]+[(b["jatuh"]+.3+k*.12, "tick", .7) for k in range(len(b["gambar"]))]
        if j == "kerja": o += [(x[1], "tick", .8) for x in b["langkah"][1:]]+[(b["habis"], "ding", .45)]
        if j == "banding": o += [(b["tukar"]+.07, "shine", .4), (b["hasil"]+.5, "ding", .5)]
    return o
