# Semua tulisan, kad, nombor dan logo jadi PNG lutsinar (Chrome). Jangan ubah.
import hashlib, html, json, pathlib
SINI = pathlib.Path(__file__).parent; KERJA = SINI / "_kerja"
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def cerah(c): return sum(w*((v/255/12.92) if v/255 <= .03928 else ((v/255+.055)/1.055)**2.4) for w, v in zip((.2126, .7152, .0722), c))
def kontra(a, b): a, b = sorted((cerah(a), cerah(b)), reverse=True); return (a+.05)/(b+.05)
LAPOR = []
def pilih(nama, tulisan, latar, lain, had=4.5):
    """Pulangkan warna tulisan yang kontra dengan latar. latar dalam (r, g, b)."""
    if kontra(rgb(tulisan), latar) >= had: return tulisan
    c = max((lain, "#ffffff", "#15100e"), key=lambda x: kontra(rgb(x), latar)); LAPOR.append(f"{nama}: {tulisan} jadi {c}"); return c
e = lambda s: html.escape(str(s)).replace("\n", "<br>")
def besar(baris, saiz, w, font):
    s = saiz if isinstance(saiz, (list, tuple)) else [saiz]*len(baris)
    return f'<div style="font-family:\'{font}\';font-weight:800;color:{w};text-align:center;line-height:1.06">' + "".join(f'<div style="font-size:{z}px">{e(b)}</div>' for b, z in zip(baris, s)) + '</div>'
def senarai(t, latar):
    """{nama: html} untuk semua tulisan dalam tetapan"""
    K, W, F = t.WARNA_KAD, pilih("Tulisan kad", t.WARNA_TULISAN, rgb(t.WARNA_KAD), t.WARNA_CERAH), t.FONT_BESAR; by = "box-shadow:0 8px 26px #0003"
    tag = lambda a, b="": f'<div style="display:inline-block;background:{K};border-radius:26px;padding:16px 34px 18px;text-align:center;color:{W};{by}"><div style="font:800 44px/1.15 Poppins">{e(a)}</div><div style="font:500 32px/1.25 Poppins">{e(b)}</div></div>'
    o = {"kiri": tag(*t.KIRI), "kanan": tag(*t.KANAN)}
    for i, (_, _, x) in enumerate(t.KAPSYEN): o[f"k{i}"] = f'<div style="display:inline-block;max-width:900px;background:{K};border-radius:24px;padding:16px 34px;font:600 46px/1.28 Poppins;color:{W};text-align:center;{by}">{e(x)}</div>'
    for i, b in enumerate(t.BABAK):
        if b.get("tulisan"): o[f"t{i}"] = besar(b["tulisan"], b.get("saiz", 170), "#ffffff", F)      # putih dulu, warna dipilih masa dicetak
        if b.get("kira"):
            o[f"g{i}"] = f'<div style="background:{K};border-radius:30px;padding:20px 40px 0;width:210px;height:262px;text-align:center;color:{W};{by}"><div style="font:600 36px/1.2 Poppins">{e(b["kira"]["nama"])}</div></div>'
            a, z = b["kira"]["dari"], b["kira"]["ke"]
            for n in range(min(a, z), max(a, z)+1): o[f"n{n}"] = f'<div style="font-family:\'{F}\';font-weight:800;font-size:{180 if n < 10 else 130}px;line-height:1;color:{W}">{n}</div>'
        if b.get("jenis") == "jam":
            for c in "0123456789:": o["j" + c] = f'<div style="font:700 210px/1 Poppins;color:#fff">{c}</div>'
            for c in ("pagi", "tengah hari", "petang", "malam"): o["w" + c] = f'<div style="font:600 84px/1.1 Poppins;color:#fff">{c}</div>'
        for j, x in enumerate(b.get("jalur", [])): o[f"l{i}-{j}"] = tag(x[0])
        for j, x in enumerate(b.get("label", [])): o[f"b{i}-{j}"] = tag(x["nama"], x.get("nota", ""))
    lg = f'<img src="{(SINI / t.LOGO).resolve().as_uri()}" style="height:230px;display:block;margin:0 auto 10px">' if t.LOGO else ""
    o["logo"] = f'<div style="text-align:center;color:@LOGO@">{lg}<div style="font-family:\'{F}\';font-weight:800;font-size:{t.SAIZ_JENAMA}px;line-height:1.05;white-space:nowrap">{e(t.JENAMA)}</div><div style="font:500 50px/1.5 Poppins">{e(t.JENIS_PRODUK)}</div></div>'
    o["slogan"] = f'<div style="font-family:\'{F}\';font-weight:700;font-size:78px;max-width:960px;text-align:center;color:@LOGO@">{e(t.SLOGAN)}</div>'
    B = t.WARNA_TULISAN if kontra(rgb(t.WARNA_TULISAN), latar) >= 2 else t.WARNA_CERAH      # butang mesti nampak atas background
    o["butang"] = f'<div style="background:{B};color:{pilih("Tulisan butang", t.WARNA_CERAH, rgb(B), t.WARNA_TULISAN)};border-radius:70px;padding:30px 66px;font:700 52px/1.2 Poppins;white-space:nowrap">{e(t.BUTANG)}</div>'
    return o
def buat(t, latar_penutup):
    """Pulangkan folder PNG. Dibuat sekali, dan dibuat semula bila tetapan berubah."""
    S = senarai(t, latar_penutup); w = pilih("Penutup", t.WARNA_TULISAN, latar_penutup, t.WARNA_CERAH); S = {k: v.replace("@LOGO@", w) for k, v in S.items()}
    cop = (SINI / t.LOGO).stat().st_mtime if t.LOGO else 0; d = KERJA / "tulisan" / hashlib.md5((json.dumps(S) + str(cop)).encode()).hexdigest()[:10]
    nama = {k: f"{i:03d}.png" for i, k in enumerate(S)}
    if (d / "siap").exists(): return d, nama
    from playwright.sync_api import sync_playwright
    d.mkdir(parents=True, exist_ok=True); f = d / "tulisan.html"; F = t.FONT_BESAR.replace(" ", "+")
    f.write_text(f'<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family={F}:wght@700;800&family=Poppins:wght@500;600;700;800&display=block" rel="stylesheet"><style>body{{margin:0;font-variant-numeric:lining-nums;background:transparent}}.e{{display:table;padding:34px}}</style>' + "".join(f'<div class="e" id="e{i}">{h}</div>' for i, h in enumerate(S.values())), encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files"]); g = b.new_page(viewport={"width": 1080, "height": 1920}); g.goto(f.as_uri())
        g.evaluate("Promise.all([...document.fonts].map(f=>f.load())).then(()=>document.fonts.ready)")
        if not g.evaluate(f"document.fonts.check(\"800 40px '{t.FONT_BESAR}'\")&&document.fonts.check('600 40px Poppins')"): raise SystemExit(f"Font {t.FONT_BESAR} tak dapat dimuat. Semak internet dan nama font.")
        for i, k in enumerate(S): g.locator(f"#e{i}").screenshot(path=str(d / nama[k]), omit_background=True)
        b.close()
    (d / "siap").touch(); return d, nama
