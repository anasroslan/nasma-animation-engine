# Pecahkan klip jadi gambar, supaya animation dan video sentiasa selari. Jangan ubah.
import hashlib, pathlib, subprocess
SINI = pathlib.Path(__file__).parent; KERJA = SINI/"_kerja"
GAMBAR = (".jpg", ".jpeg", ".png", ".webp")
def media(senarai, fps):
    """senarai: {kunci: (fail, dari, panjang, lebar)}. Pulang {kunci: {u, n}}: n = 0 kalau gambar."""
    o = {}
    for k, (f, dari, panjang, lebar) in senarai.items():
        p = (SINI/f).resolve()
        if p.suffix.lower() in GAMBAR: o[k] = dict(u=p.as_uri(), n=0); continue
        d = KERJA/"gambar"/hashlib.md5(f"{p}{p.stat().st_mtime}{dari}{panjang}{lebar}{fps}".encode()).hexdigest()[:12]
        if not (d/"siap").exists():
            d.mkdir(parents=True, exist_ok=True); subprocess.run(["ffmpeg", "-y", "-nostdin", "-v", "error", "-ss", str(dari), "-t", f"{panjang+.2:.3f}", "-i", str(p), "-an", "-vf", f"fps={fps},scale='min({lebar},iw)':-2", "-q:v", "3", str(d/"%05d.jpg")], check=True); (d/"siap").write_text("")
        o[k] = dict(u=d.as_uri(), n=len(list(d.glob("*.jpg"))), fps=fps)
    return o
