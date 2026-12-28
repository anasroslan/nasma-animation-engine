# Jadikan animation sebagai gambar dan video. Jangan ubah.
import subprocess, time
from asas import KERJA
FPS = 30; A = ["--ignore-gpu-blocklist", "--enable-gpu", "--allow-file-access-from-files"]
def buka(p, f, sampel, dp=2):
    b = p.chromium.launch_persistent_context(str(KERJA / "pelayar"), channel="chrome", headless=True, args=A, viewport={"width": 540, "height": 960}, device_scale_factor=dp)
    g = b.pages[0] if b.pages else b.new_page(); g.set_default_timeout(180000); g.add_init_script(f"window.SAMPEL={sampel}"); g.goto(f.as_uri())
    if g.evaluate("typeof THREE") == "undefined": raise SystemExit("three.js gagal dimuat. Semak internet, kemudian cuba lagi.")
    g.wait_for_function("window.siap3||window.ralat"); r = g.evaluate("window.ralat")
    if r: raise SystemExit(f"Ralat dalam animation: {r[:1200]}")
    g.evaluate("document.fonts.ready"); return b, g
def gambar(f, m, saat, d, sampel=12):
    from playwright.sync_api import sync_playwright
    d.mkdir(parents=True, exist_ok=True); lebar = set(); luar = set()
    with sync_playwright() as p:
        b, g = buka(p, f, sampel)
        for i, s in enumerate(saat, 1):
            g.evaluate(f"draw({m.cerita(s)})"); g.screenshot(path=str(d / f"{i:02d}-saat-{s:.1f}.jpg"), type="jpeg", quality=92)
            if g.evaluate("(()=>{const e=document.querySelector('#kad'),r=e.getBoundingClientRect();return +e.style.opacity>.5&&r.right>524})()"): lebar.add(g.evaluate("document.querySelector('#kn').textContent"))
            n = g.evaluate("(()=>{const o=+document.querySelector('#gr').getAttribute('opacity'),c=document.querySelector('#gt'),x=+c.getAttribute('cx'),y=+c.getAttribute('cy');return o>.5&&(x<14||x>526||y<14||y>946)?document.querySelector('#kn').textContent:''})()")
            if n: luar.add(n)
        b.close()
    if luar: print("Benda ni terkeluar skrin masa disebut. Laraskan TITIK atau KAMERA:", ", ".join(sorted(luar)))
    if lebar: print("Keterangan terlalu panjang, terkeluar skrin. Pendekkan:", ", ".join(sorted(lebar)))
def video(f, m, keluar, sampel=20):
    """Render sekeping demi sekeping (8 saat). Terhenti separuh jalan? Jalankan semula, ia sambung dari kepingan terakhir."""
    from playwright.sync_api import sync_playwright
    N = round(m.DUR*FPS); K = 240; D = KERJA / f"klip-{f.stem}"; D.mkdir(exist_ok=True); tanda = D / "tetapan.txt"; isi = f.read_text(encoding="utf-8")+(KERJA.parent / "rumah3d.js").read_text(encoding="utf-8")+repr(m._f.tolist()); import hashlib; h = hashlib.md5(isi.encode()).hexdigest()
    if not tanda.exists() or tanda.read_text() != h: [x.unlink() for x in D.glob("*.mp4")]; tanda.write_text(h)
    S = [(a, min(N, a+K), D / f"k{a:05d}.mp4") for a in range(0, N, K)]; t0 = time.time()
    with sync_playwright() as p:
        b = None
        for a, z, k in S:
            if k.exists(): continue
            for cuba in range(3):
                try:
                    if b is None: b, g = buka(p, f, sampel)
                    s = k.with_suffix(".tmp.mp4"); ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-maxrate", "18M", "-bufsize", "36M", "-preset", "medium", "-threads", "3", str(s)], stdin=subprocess.PIPE)
                    for i in range(a, z): g.evaluate(f"draw({m.cerita(i/FPS)})"); ff.stdin.write(g.screenshot(type="jpeg", quality=96, timeout=60000))
                    ff.stdin.close(); ff.wait(); s.replace(k); print(f"{z}/{N} gambar, {round((time.time()-t0)/60, 1)} minit", flush=True); break
                except Exception as e:   # kad grafik tersangkut: buka semula pelayar
                    if cuba == 2: raise
                    try: ff.kill(); b.close()
                    except Exception: pass
                    b = None; time.sleep(5)
        b and b.close()
    (D / "senarai.txt").write_text("".join(f"file '{k.name}'\n" for *_, k in S)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(D / "senarai.txt"), "-c", "copy", str(keluar)], check=True)
def sudut(f, m, d, sampel=16):
    """Rumah siap dari lima sudut, untuk dibandingkan dengan gambar rumah sebenar."""
    from playwright.sync_api import sync_playwright
    d.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b, g = buka(p, f, sampel)
        for i, (n, x, y, z) in enumerate((("depan", .4, 2.2, 28.5), ("kiri-depan", -17, 3.2, 19), ("kanan-depan", 18, 3.2, 18), ("belakang", 9, 6.5, -12.4), ("atas", 9, 24, 19)), 1):
            g.evaluate(f"window.SUDUT=[{x},{y},{z},.35,{2.4 if y < 20 else 1},1.5,{66 if z < 0 else 46}];draw(73.95)"); g.evaluate("document.querySelectorAll('.a').forEach(e=>e.style.visibility='hidden')"); g.screenshot(path=str(d / f"{i}-{n}.jpg"), type="jpeg", quality=92)
        b.close()
