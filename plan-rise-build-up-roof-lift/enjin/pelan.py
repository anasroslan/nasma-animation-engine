# Lukis plan lantai atas kertas dari data yang sama dengan rumah. Jangan ubah.
import pathlib
SKL = 104; X = lambda x: x*SKL+887; Y = lambda z: z*SKL+790   # 1 meter = 104 piksel. Mesti sama dengan kedudukan kertas dalam rumah3d.js
LB, TB = 520, 250
def tajuk(blok, anj):
    """Kedudukan kotak tajuk: penjuru kertas yang paling lapang. Pulangkan titik tengah dalam meter."""
    kena = lambda x, y: sum(max(0, min(x+LB, X(r[2])+60)-max(x, X(r[0])-60))*max(0, min(y+TB, Y(r[3])+60)-max(y, Y(r[1])-60)) for r in blok+[a[:4] for a in anj])
    x, y = min(((1160, 1540), (80, 1540), (1160, 70), (80, 70)), key=lambda p: kena(*p)); tajuk.xy = (x, y); return [(x+LB/2-887)/SKL, (y+TB/2-790)/SKL]
def lukis(t, T, keluar):
    import base64
    o = []; D = "#1d2733"; A = "#8b97a5"; K = t.SKALA_PLAN
    ln = lambda a, b, c, d, w=2, s=D, e="": o.append(f'<line x1="{X(a):.1f}" y1="{Y(b):.1f}" x2="{X(c):.1f}" y2="{Y(d):.1f}" stroke="{s}" stroke-width="{w}" {e}/>')
    rc = lambda a, b, c, d, f="none", s=A, w=2, r=0: o.append(f'<rect x="{X(a):.1f}" y="{Y(b):.1f}" width="{(c-a)*SKL:.1f}" height="{(d-b)*SKL:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>')
    def tx(x, z, s, z_=26, c=D, rot=0): o.append(f'<text x="{X(x):.1f}" y="{Y(z):.1f}" font-size="{z_}" font-weight="700" fill="{c}" text-anchor="middle" dominant-baseline="central" transform="rotate({rot} {X(x):.1f} {Y(z):.1f})">{s}</text>')
    anj = T["SILING"][len(T["BLOK"]):]
    for r in anj: rc(*r[:4], "#ececec", "none", 0)
    for r in anj: rc(*r[:4], "none", D, 2.5); o[-1] = o[-1].replace("/>", ' stroke-dasharray="14 9"/>')
    for r in T["BLOK"]: rc(*r, "#f6f1e6", "none", 0)
    for b in T["BILIK"]:
        if b["jenis"] == "air": [rc(*k, "#dfeaf1", "none", 0) for k in b["kotak"]]
    W = 17; h = W/2/SKL
    for ax, p, s, a, b, O in T["DINDING"]:
        q = (lambda u, v: (u, v)) if ax == "x" else (lambda u, v: (v, u)); P = sorted([a-h]+[v for z in O for v in z[:2]]+[b+h])
        for u, v in zip(P[::2], P[1::2]): ln(*q(u, p), *q(v, p), W)
        for z in O:
            u0, u1, j = z[0], z[1], z[4]
            if j in ("", "kecil", "gelongsor"):
                m, n = q(u0, p-h), q(u1, p+h); e = 1.5/SKL; rc(m[0]+e, m[1]+e, n[0]-e, n[1]-e, "#fff", "#2f78a8", 3)
                if j != "gelongsor": ln(*q(u0, p), *q(u1, p), 2.4, "#2f78a8")
                else: c = (u0+u1)/2; k = h*.36; ln(*q(u0, p-k), *q(c+.06, p-k), 3.4, "#2f78a8"); ln(*q(c-.06, p+k), *q(u1, p+k), 3.4, "#2f78a8")
            else:
                sw, eg = (z[5], z[6]) if j == "d" else (-s or 1, 1); hg, fr = (u0, u1) if eg > 0 else (u1, u0); L = u1-u0; a1, b1, c1 = q(hg, p), q(hg, p+sw*L), q(fr, p); ln(*a1, *b1, 4, "#9a5b2c")
                cr = (b1[0]-a1[0])*(c1[1]-a1[1])-(b1[1]-a1[1])*(c1[0]-a1[0]); o.append(f'<path d="M{X(b1[0]):.1f} {Y(b1[1]):.1f}A{L*SKL:.1f} {L*SKL:.1f} 0 0 {int(cr > 0)} {X(c1[0]):.1f} {Y(c1[1]):.1f}" fill="none" stroke="#9a5b2c" stroke-width="2" stroke-dasharray="6 5"/>')
    for x, z, w in T["TIANG_ANJUNG"]: rc(x-w/2-.05, z-w/2-.05, x+w/2+.05, z+w/2+.05, D, D)
    for j, a, b, c, d, s in T["PERABOT"]:
        if j in ("karpet", "pokok", "meja_sisi"): continue
        rc(a, b, c, d, "#fff", r=10 if j in ("sofa", "tandas", "sinki") else 5)
        if j in ("katil", "sofa"):
            g = .68 if j == "katil" else .27; v = s in ("kiri", "kanan"); e = {"kiri": a+g, "kanan": c-g, "atas": b+g, "bawah": d-g}[s]; ln(*((e, b, e, d) if v else (a, e, c, e)), 2, A)
            if j == "katil":
                n = 2 if (d-b if v else c-a) > 1.2 else 1
                for i in range(n):
                    if v: y0 = b+(d-b)*i/n+.08; x0 = a+.1 if s == "kiri" else c-.5; rc(x0, y0, x0+.4, y0+(d-b)/n-.16, "#fff", r=8)
                    else: x0 = a+(c-a)*i/n+.08; y0 = b+.1 if s == "atas" else d-.5; rc(x0, y0, x0+(c-a)/n-.16, y0+.4, "#fff", r=8)
        if j == "meja_makan":
            for x in (a+(c-a)*.27, a+(c-a)*.73): rc(x-.2, b-.38, x+.2, b-.1, "#fff", r=6); rc(x-.2, d+.1, x+.2, d+.38, "#fff", r=6)
    # nama bilik: cari tempat yang paling lapang dalam bilik, supaya tak duduk atas perabot atau pintu
    kena = [[p[1], p[2], p[3], p[4]] for p in T["PERABOT"] if p[0] not in ("karpet", "pokok", "meja_sisi")]+[[p[1]+.1, p[2]-.4, p[3]-.1, p[4]+.4] for p in T["PERABOT"] if p[0] == "meja_makan"]
    for ax, p, s, a, b, O in T["DINDING"]:
        for q in O:
            if q[4] in ("d", "pintu"): L = q[1]-q[0]; w = q[5] if q[4] == "d" else (-s or 1); v = sorted((p, p+w*L)); kena.append([q[0], v[0], q[1], v[1]] if ax == "x" else [v[0], q[0], v[1], q[1]])
    for b in T["BILIK"]:
        n = b["nama"].replace("|", " "); best = None
        for k in b["kotak"]:
            z = min(36, (k[2]-k[0])*SKL*.84/(len(n)*.58)); lw, lh = len(n)*.58*z/SKL/2, z/SKL*.62
            for i in range(9):
                for j in range(25):
                    x = k[0]+.12+lw+(k[2]-k[0]-.24-2*lw)*i/8; y = k[1]+.12+lh+(k[3]-k[1]-.24-2*lh)*j/24
                    c = sum(max(0, min(x+lw, r[2])-max(x-lw, r[0]))*max(0, min(y+lh, r[3])-max(y-lh, r[1])) for r in kena)*50+abs(x-(k[0]+k[2])/2)*.6+abs(y-(k[1]+k[3])/2)*.5+(36-z)*.05
                    if best is None or c < best[0]: best = (c, x, y, z)
        tx(best[1], best[2], n, best[3])
    B, R = T["TEPI"], "#a03c2a"
    def uk(a, b, c, d, s):
        ln(a, b, c, d, 1.8, R); [ln(x-.08, y+.08, x+.08, y-.08, 3, R) for x, y in ((a, b), (c, d))]; v = a == c; tx((a+c)/2-(.24 if v else 0), (b+d)/2-(0 if v else .2), s, 22, R, -90 if v else 0)
    bw = max(r[3] for r in T["SILING"]); kr = min(r[0] for r in T["SILING"]); uk(B[0], B[1]-.62, B[2], B[1]-.62, f"{(B[2]-B[0])*K:.2f} m"); uk(kr-.45, B[1], kr-.45, bw, f"{(bw-B[1])*K:.2f} m")
    x, y = tajuk.xy; n = t.NAMA_BISNES
    if t.LOGO: im = f'<image href="data:image/png;base64,{base64.b64encode((pathlib.Path(__file__).parent/t.LOGO).read_bytes()).decode()}" x="34" y="12" width="452" height="98" preserveAspectRatio="xMinYMid meet" style="filter:brightness(.25)"/>'
    else: im = f'<text x="34" y="72" font-size="{min(46, 452/(len(n)*.68)):.0f}" font-weight="800" fill="{D}">{n}</text>'
    kt = f'<g transform="translate({x} {y})"><rect width="{LB}" height="{TB}" fill="#fffdf7" stroke="{D}" stroke-width="4"/>{im}<path d="M0 122H{LB}M0 186H{LB}" stroke="{D}" stroke-width="2.5"/><text x="34" y="165" font-size="30" font-weight="700" fill="{D}">{t.TAJUK_PLAN}</text><text x="34" y="229" font-size="30" font-weight="700" fill="{D}">{t.KAD[0]}</text></g>'
    H = f'<!doctype html><meta charset=utf8><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&display=block" rel=stylesheet><style>body{{margin:0;background:#fbf9f2}}svg{{position:absolute;left:0;top:0;font-family:Poppins}}</style><svg width=1760 height=1860><rect x="26" y="26" width="1708" height="1808" fill="none" stroke="{D}" stroke-width="4"/>{"".join(o)}{kt}</svg>'
    f = keluar.with_suffix(".html"); f.write_text(H, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p: b = p.chromium.launch(channel="chrome"); g = b.new_page(viewport={"width": 1760, "height": 1860}, device_scale_factor=2); g.goto(f.as_uri()); g.evaluate("document.fonts.ready"); g.wait_for_timeout(300); g.screenshot(path=str(keluar), type="jpeg", quality=93); b.close()
    return keluar
