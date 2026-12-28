# Jadikan animation sebagai gambar dan video. Jangan ubah.
import subprocess, pathlib, hashlib, shutil, cv2
import perlahan
from animation import Filem, FPS, W, HT
SINI = pathlib.Path(__file__).parent; HASIL = SINI.parent / "hasil"; KERJA = SINI / "_kerja"
def pecah(t):
    """Foto dan klip setiap babak jadi gambar 1080 x 1920. Klip yang pendek diperlahankan ikut panjang babak."""
    o = {}; B = t.BABAK; siap = {}
    for i, b in enumerate(B):
        pt = b.get("potong"); perlu = (B[i+1]["mula"] if i+1 < len(B) else t.PANJANG)-b["mula"]+.1
        for k, x in [(k, b.get(k)) for k in ("gambar", "kiri", "kanan")]+[(f"jalur{j}", x[1]) for j, x in enumerate(b.get("jalur", []))]:
            if not x or str(x).startswith("#"): continue
            p = (SINI / x).resolve()
            if not p.exists(): raise SystemExit(f"Babak {i+1}: fail tak jumpa: {p}")
            d = KERJA / "klip" / f"{p.stem}-{hashlib.md5(f'{p}{p.stat().st_size}{p.stat().st_mtime}{pt}{perlu:.2f}'.encode()).hexdigest()[:8]}"; o[(i, k)] = d
            if (d / "siap").exists() or d in siap: continue
            shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); siap[d] = 1
            if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"): subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", perlahan.SKALA, "-q:v", "2", str(d / "0001.jpg")], check=True)
            else:
                ada = perlahan.panjang(p)[0]; a, z = b.get("potong") or (0, ada); z = min(z, ada)
                if perlu-(z-a) > .5: perlahan.regang(p, d, a, z, perlu, FPS); print(f"babak {i+1}: klip {z-a:.1f} saat diperlahankan jadi {perlu:.1f} saat", flush=True)
                else: subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ss", f"{a:.3f}", "-t", f"{min(z-a, perlu):.3f}", "-vf", f"fps={FPS},{perlahan.SKALA}", "-q:v", "2", str(d / "%04d.jpg")], check=True)
            (d / "siap").touch()
    return {k: (d, len(list(d.glob("*.jpg")))) for k, d in o.items()}
def filem(t): return Filem(t, pecah(t))
def gambar(t, saat, folder):
    folder.mkdir(parents=True, exist_ok=True); f = filem(t)
    for i, s in enumerate(saat, 1): cv2.imwrite(str(folder / f"{i:02d}-saat-{s:.1f}.jpg"), f.go(s), [cv2.IMWRITE_JPEG_QUALITY, 92])
def bahagian(t, i, n):
    cv2.setNumThreads(2); f = filem(t); N = round(t.PANJANG*FPS); a, z = N*i//n, N*(i+1)//n
    ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HT}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-threads", "2", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast", str(KERJA / f"bahagian{i}.mp4")], stdin=subprocess.PIPE)
    for k in range(a, z):
        ff.stdin.write(f.go(k/FPS).tobytes())
        if (k-a) % 150 == 0: print(f"bahagian {i+1}: {k-a}/{z-a}", flush=True)
    ff.stdin.close(); ff.wait()
    if ff.returncode: raise SystemExit("ffmpeg gagal")
