# Jadikan animation sebagai gambar dan video. Jangan ubah.
import subprocess, pathlib, hashlib, shutil
SINI = pathlib.Path(__file__).parent; HASIL = SINI.parent / "hasil"; KERJA = SINI / "_kerja"; FPS = 30

def klip(p):
    """Pecahkan video jadi gambar 1080 x 1920. Pulangkan (folder, bilangan gambar)."""
    d = KERJA / "klip" / (p.stem + "-" + hashlib.md5(f"{p}{p.stat().st_size}{p.stat().st_mtime}".encode()).hexdigest()[:8])
    if not (d / "siap").exists():
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-q:v", "2", str(d / "%04d.jpg")], check=True); (d / "siap").touch()
    return d.as_uri(), len(list(d.glob("*.jpg")))

def buka(p, h, nama):
    KERJA.mkdir(exist_ok=True); f = KERJA / f"{nama}.html"; f.write_text(h, encoding="utf-8")
    b = p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files", "--ignore-gpu-blocklist", "--enable-gpu"]); g = b.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2); g.set_default_timeout(120000)
    g.add_init_script("addEventListener('error',e=>window.ralat=window.ralat||e.message);addEventListener('unhandledrejection',e=>window.ralat=window.ralat||String(e.reason&&e.reason.stack||e.reason))"); g.goto(f.as_uri()); g.wait_for_function("window.ok===1||window.ralat", timeout=180000); r = g.evaluate("window.ralat")
    if r: raise SystemExit(f"Ralat dalam animation: {r}")
    return b, g

def gambar(h, saat, folder):
    from playwright.sync_api import sync_playwright
    folder.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b, g = buka(p, h, "semak")
        for i, s in enumerate(saat, 1): g.evaluate(f"go({s})"); g.screenshot(path=str(folder / f"{i:02d}-saat-{s:.1f}.jpg"), type="jpeg", quality=90)
        r = g.evaluate("[window.ralat||'',window.LAPOR||[]]"); b.close()
    if r[0]: raise SystemExit(f"Ralat dalam animation: {r[0]}")
    return r[1]

def bahagian(h, panjang, i, n):
    from playwright.sync_api import sync_playwright
    N = round(panjang * FPS); a, z = N * i // n, N * (i + 1) // n; keluar = KERJA / f"bahagian{i}.mp4"
    with sync_playwright() as p:
        b, g = buka(p, h, f"video{i}")
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-threads", "2", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast", str(keluar)], stdin=subprocess.PIPE)
        for k in range(a, z):
            g.evaluate(f"go({k / FPS})"); ff.stdin.write(g.screenshot(type="jpeg", quality=93))
            if (k - a) % 150 == 0: print(f"bahagian {i + 1}: {k - a}/{z - a}", flush=True)
        ff.stdin.close(); ff.wait(); r = g.evaluate("window.ralat"); b.close()
    if ff.returncode or r: raise SystemExit(f"Render tak siap: {r}")
