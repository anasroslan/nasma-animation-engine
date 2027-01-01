# Kapsyen, label dan butang jadi PNG lutsinar (Chrome). Jangan ubah.
import hashlib, html, json, pathlib
SINI = pathlib.Path(__file__).parent; KERJA = SINI/"_kerja"
def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def cerah(h): return sum(w*((v/255/12.92) if v/255 <= .03928 else ((v/255+.055)/1.055)**2.4) for w, v in zip((.2126, .7152, .0722), rgb(h)))
def atas(h): return "#10131c" if (cerah(h)+.05)/.055 > 1.05/(cerah(h)+.05) else "#ffffff"      # tulisan mesti kontra dengan warna label
def buat(t, K):
    e = lambda s: html.escape(str(s)); w = t.WARNA; c = atas(w); S = {}
    for i, (_, s) in enumerate(K): S[f"k{i}"] = f'<div style="padding:16px 24px;font-size:{t.SAIZ_KAPSYEN}px;font-weight:800;color:#fff;letter-spacing:.5px;line-height:1;-webkit-text-stroke:14px #0b0d12;paint-order:stroke fill;filter:drop-shadow(0 5px 8px #0007)">{e(s)}</div>'
    for i, b in enumerate(t.BUKTI):
        if b.get("label"): S[f"p{i}"] = f'<div style="padding:12px 26px 13px;border-radius:40px;background:{w};color:{c};font-size:31px;font-weight:800;letter-spacing:1.6px;line-height:1">{e(b["label"])}</div>'
    S["butang"] = f'<div style="padding:26px 54px 29px;border-radius:60px;background:{w};color:{c};font-size:54px;font-weight:800;line-height:1">{e(t.BUTANG)}</div>'
    d = KERJA/"tulisan"/hashlib.md5((json.dumps(S)+t.FONT).encode()).hexdigest()[:10]
    if (d/"siap").exists(): return d
    from playwright.sync_api import sync_playwright
    d.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); g = b.new_page(viewport={"width": 1600, "height": 500}); g.set_content(f'<link href="https://fonts.googleapis.com/css2?family={t.FONT.replace(" ", "+")}:wght@800&display=block" rel="stylesheet"><style>body{{margin:0;background:transparent;font-family:"{t.FONT}"}}#x{{display:inline-block;white-space:nowrap}}</style><div id="x">A</div>', wait_until="networkidle")
        if not g.evaluate(f"document.fonts.load(\"800 40px '{t.FONT}'\").then(f=>f.length)"): raise SystemExit(f"Font {t.FONT} tak dapat dimuat. Semak internet dan nama font.")
        for n, h in S.items(): g.evaluate("h=>{document.getElementById('x').innerHTML=h}", h); g.locator("#x").screenshot(path=str(d/f"{n}.png"), omit_background=True)
        b.close()
    (d/"siap").touch(); return d
def komen(f, kawasan, lebar):
    """Kotak komen dari screenshot sebenar. PNG lut sinar diguna terus. Screenshot biasa: potong ikut kawasan, bulatkan bucu dan tambah ekor di kiri bawah."""
    import cv2, numpy as np
    o = cv2.imdecode(np.fromfile(str(f), np.uint8), cv2.IMREAD_UNCHANGED)
    if kawasan: x0, y0, x1, y1 = kawasan; o = o[y0:y1, x0:x1]
    if o.ndim == 2: o = cv2.cvtColor(o, cv2.COLOR_GRAY2BGR)
    g = lebar/o.shape[1]; o = cv2.resize(o, (lebar, round(o.shape[0]*g)), interpolation=cv2.INTER_AREA if g < 1 else cv2.INTER_CUBIC)
    if o.shape[2] == 4 and not kawasan: return o
    h, w = o.shape[:2]; t = round(w*.04); r = round(w*.03); q = 4; a = np.zeros(((h+t)*q, w*q), np.uint8); R = r*q; B, L = h*q-1, w*q-1
    cv2.rectangle(a, (R, 0), (L-R, B), 255, -1); cv2.rectangle(a, (0, R), (L, B-R), 255, -1); [cv2.circle(a, c, R, 255, -1) for c in ((R, R), (L-R, R), (L-R, B-R))]
    cv2.fillPoly(a, [np.int32([(0, B-R), (0, B+t*q), (round(w*.06)*q, B), (round(w*.1)*q, B), (round(w*.1)*q, B-R)])], 255); a = cv2.resize(a, (w, h+t), interpolation=cv2.INTER_AREA)
    o = o[..., :3].copy(); c = o[h-2*r, r].copy(); o[h-r:, :r] = c; return np.dstack([np.vstack([o, np.full((t, w, 3), c, np.uint8)]), a])
