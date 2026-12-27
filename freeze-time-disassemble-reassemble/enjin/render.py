# Jadikan animation sebagai gambar dan video. Jangan ubah.
import subprocess, pathlib, time
from asas import KERJA, HASIL
FPS = 30; A = ["--ignore-gpu-blocklist", "--enable-gpu", "--allow-file-access-from-files"]
def buka(p, f, nama, sampel):
    b = p.chromium.launch_persistent_context(str(KERJA / f"pelayar-{nama}"), channel="chrome", headless=True, args=A, viewport={"width": 540, "height": 960}, device_scale_factor=2)   # three.js disimpan, tak dimuat berulang kali
    g = b.pages[0] if b.pages else b.new_page(); g.set_default_timeout(180000); g.add_init_script(f"window.SAMPEL={sampel};addEventListener('error',e=>window.ralat=window.ralat||e.message)"); g.goto(f.as_uri())
    if g.evaluate("typeof THREE") == "undefined": raise SystemExit("three.js gagal dimuat. Semak internet, kemudian cuba lagi.")
    g.wait_for_function("window.ok||window.ralat"); r = g.evaluate("window.ralat")
    if r: raise SystemExit(f"Ralat dalam animation: {r}")
    return b, g
def gambar(f, m, saat, d, sampel=12):
    from playwright.sync_api import sync_playwright
    d.mkdir(parents=True, exist_ok=True)
    lebar = []
    with sync_playwright() as p:
        b, g = buka(p, f, "0", sampel)
        for i, s in enumerate(saat, 1): g.evaluate(f"go({m.cerita(s)})"); g.screenshot(path=str(d / f"{i:02d}-saat-{s:.1f}.jpg"), type="jpeg", quality=92); g.evaluate("document.querySelector('#st').offsetWidth>453") and lebar.append(s)
        b.close()
    if lebar: print('Nombor terlalu panjang, terkeluar skrin. Pendekkan keterangan. Saat:', lebar)
def bahagian(f, m, i, n, sampel=24):
    from playwright.sync_api import sync_playwright
    N = round(m.DUR*FPS); a, z = N*i//n, N*(i+1)//n; keluar = KERJA / f"bahagian{i}.mp4"
    with sync_playwright() as p:
        b, g = buka(p, f, str(i), sampel)
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium", str(keluar)], stdin=subprocess.PIPE)
        for k in range(a, z):
            s = k/FPS; c = m.cerita(s); L = (m.cerita(s+.01)-c)/.01
            for cuba in range(4):   # kad grafik tersangkut: buka semula pelayar, sambung dari gambar yang sama
                try: g.evaluate(f"go({c},{L})"); gb = g.screenshot(type="jpeg", quality=96, timeout=60000); break
                except Exception as e:
                    if cuba == 3: raise
                    print(f"bahagian {i+1}: buka semula pelayar pada gambar {k-a}", flush=True); time.sleep(5)
                    try: b.close()
                    except Exception: pass
                    b, g = buka(p, f, str(i), sampel)
            ff.stdin.write(gb)
            if (k-a) % 90 == 0: print(f"bahagian {i+1}: {k-a}/{z-a}", flush=True)
        ff.stdin.close(); ff.wait(); r = g.evaluate("window.ralat"); b.close()
    if ff.returncode or r: raise SystemExit(f"Render tak siap: {r}")
