# Jadikan animation sebagai gambar dan video. Jangan ubah.
import subprocess, pathlib, hashlib, shutil
from concurrent.futures import ThreadPoolExecutor
import animation, perlahan
SINI = pathlib.Path(__file__).parent; HASIL = SINI.parent / "hasil"; KERJA = SINI / "_kerja"; FPS = 30
GAMBAR = {".jpg", ".jpeg", ".png", ".webp"}

def pecah(t):
    """Jadikan bahan setiap babak gambar 1080 x 1920. Foto jadi satu gambar. Klip pendek diperlahankan ikut panjang babak."""
    o = {}; kerja = {}
    for i, b in enumerate(t.BABAK):
        if not b.get("bahan"): continue
        p = (SINI / b["bahan"]).resolve()
        if not p.exists(): raise SystemExit(f"Bahan tak jumpa: {p}")
        foto = p.suffix.lower() in GAMBAR; a = z = perlu = 0; lambat = False
        if not foto:
            ada = perlahan.panjang(p)[0]; a, z = b.get("potong") or (0, ada); z = min(z, ada); perlu = (t.BABAK[i+1]["mula"] + .6 if i+1 < len(t.BABAK) else t.PANJANG) - b["mula"]
            if a >= z: raise SystemExit(f"Babak {i+1}: potong {a} hingga {z} tak betul. Klip ni {ada:.1f} saat.")
            lambat = perlu - (z - a) > .5 and not b.get("beku")
        d = KERJA / "klip" / (p.stem + "-" + hashlib.md5(f"{p}{p.stat().st_size}{p.stat().st_mtime}{a}{z}{perlu if lambat else 0:.2f}".encode()).hexdigest()[:8]); o[i] = d
        if not (d / "siap").exists() and d not in kerja: kerja[d] = (i, p, a, z, perlu, lambat, foto)
    def buat(d, i, p, a, z, perlu, lambat, foto):
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
        if foto: subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", perlahan.SKALA, "-frames:v", "1", "-q:v", "2", str(d / "0001.jpg")], check=True)
        elif lambat:
            perlahan.regang(p, d, a, z, perlu, FPS); x = perlu/(z - a); print(f"babak {i+1}: klip {z - a:.1f} saat diperlahankan jadi {perlu:.1f} saat" + (". Perlahan sangat, semak gerakan dia" if x > 2.5 else ""), flush=True)
        else: subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ss", f"{a:.3f}", "-t", f"{z - a:.3f}", "-vf", f"fps={FPS},{perlahan.SKALA}", "-q:v", "2", str(d / "%04d.jpg")], check=True)
        (d / "siap").touch()
    with ThreadPoolExecutor(3) as e: list(e.map(lambda x: buat(x[0], *x[1]), kerja.items()))
    return {i: (d.as_uri(), len(list(d.glob("*.jpg")))) for i, d in o.items()}

def buka(p, h, nama):
    KERJA.mkdir(exist_ok=True); f = KERJA / f"{nama}.html"; f.write_text(h, encoding="utf-8")
    b = p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files"]); g = b.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
    g.add_init_script("addEventListener('error',e=>window.ralat=e.message)"); g.goto(f.as_uri()); g.wait_for_function("window.ok===1||window.ralat", timeout=60000); r = g.evaluate("window.ralat")
    if r: raise SystemExit(f"Ralat dalam animation: {r}")
    return b, g

def gambar(t, saat, folder):
    from playwright.sync_api import sync_playwright
    folder.mkdir(parents=True, exist_ok=True); h = animation.halaman(t, pecah(t), saat)
    with sync_playwright() as p:
        b, g = buka(p, h, "semak")
        for i, s in enumerate(saat, 1): g.evaluate(f"go({s})"); g.screenshot(path=str(folder / f"{i:02d}-saat-{s:.1f}.jpg"), type="jpeg", quality=90)
        b.close()

def bahagian(t, i, n):
    from playwright.sync_api import sync_playwright
    N = round(t.PANJANG * FPS); a, z = N * i // n, N * (i + 1) // n; keluar = KERJA / f"bahagian{i}.mp4"; h = animation.halaman(t, pecah(t))
    with sync_playwright() as p:
        b, g = buka(p, h, f"video{i}")
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-threads", "2", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "veryfast", str(keluar)], stdin=subprocess.PIPE)
        for k in range(a, z):
            g.evaluate(f"go({k / FPS})"); ff.stdin.write(g.screenshot(type="jpeg", quality=93))
            if (k - a) % 150 == 0: print(f"bahagian {i + 1}: {k - a}/{z - a}", flush=True)
        ff.stdin.close(); ff.wait(); b.close()
    if ff.returncode: raise SystemExit("ffmpeg gagal")
