# Jalankan animation. Jangan ubah.
#   python enjin/buat.py semak [tetapan_saya]          gambar setiap babak, dan semakan warna
#   python enjin/buat.py semak tetapan_saya 8,12.5     saat tertentu sahaja
#   python enjin/buat.py video [tetapan_saya]          video penuh dengan bunyi dan suara
#   python enjin/buat.py ayat  produk-saya/suara.mp3   masa setiap ayat dalam suara
import sys, pathlib, importlib, subprocess
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); sys.stdout.reconfigure(encoding="utf-8", errors="replace")
arah = sys.argv[1] if len(sys.argv) > 1 else ""; nm = sys.argv[2] if len(sys.argv) > 2 else "tetapan"
if arah == "ayat":
    from suara import ayat
    print("ayat  mula   tamat"); [print(f"{i:3d}  {a:6.2f} {b:6.2f}") for i, (a, b) in enumerate(ayat(nm), 1)]; raise SystemExit
import asas, render
t = importlib.import_module(pathlib.Path(nm).stem); f, m = asas.halaman(t); K, H = asas.KERJA, asas.HASIL; H.mkdir(exist_ok=True)
if arah == "semak":
    S = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else asas.saat(t); d = K / f"semak-{t.NAMA}"; [x.unlink() for x in d.glob("*.jpg")] if d.exists() else None
    render.gambar(f, m, S, d); lajur = min(6, len(S)); k = H / f"semak-{t.NAMA}.jpg"; (d / "senarai.txt").write_text("".join(f"file '{x.name}'\nduration 1\n" for x in sorted(d.glob("*.jpg"))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(d / "senarai.txt"), "-vf", f"scale=320:-1,tile={lajur}x{-(-len(S)//lajur)}", "-frames:v", "1", "-q:v", "3", str(k)], check=True); print("Semak gambar:", k, "| saiz penuh dalam", d)
    for x in asas.LAPOR: print("Warna ditukar supaya kontra:", x)
elif arah == "bahagian": render.bahagian(f, m, int(sys.argv[3]), int(sys.argv[4]))
elif arah == "video":
    import bunyi
    p = [subprocess.Popen([sys.executable, str(SINI / "buat.py"), "bahagian", nm, str(i), "2"]) for i in range(2)]
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    bunyi.campur(t, m, K / "bunyi.wav"); (K / "senarai.txt").write_text("file 'bahagian0.mp4'\nfile 'bahagian1.mp4'\n"); k = H / f"{t.NAMA}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(K / "senarai.txt"), "-i", str(K / "bunyi.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(k)], check=True); print("Video siap:", k)
elif arah == "bunyi": import bunyi; bunyi.campur(t, m, K / "bunyi.wav"); print("Bunyi siap:", K / "bunyi.wav")
else: raise SystemExit("Pilih semak, video, ayat atau bunyi.")
