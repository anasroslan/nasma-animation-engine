# Jalankan animation. Jangan ubah.
#   python enjin/buat.py semak  [tetapan_saya]        gambar setiap babak, dan semakan warna
#   python enjin/buat.py video  [tetapan_saya]        video penuh dengan suara
#   python enjin/buat.py ayat   produk-saya/suara.wav masa setiap ayat dalam suara
#   python enjin/buat.py potong produk-saya/gambar.jpg [berapa]  buang latar polos, setiap benda jadi satu PNG
import sys, pathlib, importlib, subprocess
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); sys.stdout.reconfigure(encoding="utf-8", errors="replace")
arah = sys.argv[1] if len(sys.argv) > 1 else ""; nm = sys.argv[2] if len(sys.argv) > 2 else "tetapan"
if arah == "ayat":
    from suara import ayat
    print("ayat  mula   tamat"); [print(f"{i:3d}  {a:6.2f} {b:6.2f}") for i, (a, b) in enumerate(ayat(nm), 1)]; raise SystemExit
if arah == "potong":
    import potong; potong.semua(nm, int(sys.argv[3]) if len(sys.argv) > 3 else 1); raise SystemExit
import asas, animation, render
t = importlib.import_module(pathlib.Path(nm).stem); asas.periksa(t, animation)
if arah == "semak":
    saat = asas.saat(t); d = render.KERJA / f"semak-{t.NAMA}"; [x.unlink() for x in d.glob("*.jpg")] if d.exists() else None
    lapor = render.gambar(asas.halaman(t, animation), saat, d); lajur = 6 if len(saat) > 15 else 5; baris = -(-len(saat)//lajur); render.HASIL.mkdir(exist_ok=True); k = render.HASIL / f"semak-{t.NAMA}.jpg"
    (d / "senarai.txt").write_text("".join(f"file '{x.name}'\nduration 1\n" for x in sorted(d.glob("*.jpg"))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(d / "senarai.txt"), "-vf", f"scale=320:-1,tile={lajur}x{baris}", "-frames:v", "1", "-q:v", "3", str(k)], check=True)
    print("Semak gambar:", k, "| saiz penuh dalam", d)
    for x in lapor: print("Warna tulisan ditukar supaya kontra:", x)
elif arah == "bahagian": render.bahagian(asas.halaman(t, animation), t.PANJANG, int(sys.argv[3]), int(sys.argv[4]))
elif arah == "video":
    import bunyi
    asas.halaman(t, animation); p = [subprocess.Popen([sys.executable, str(SINI / "buat.py"), "bahagian", nm, str(i), "2"]) for i in range(2)]
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    K = render.KERJA; render.HASIL.mkdir(exist_ok=True); bunyi.campur(t, animation.bunyi(t), K / "bunyi.wav"); (K / "senarai.txt").write_text("file 'bahagian0.mp4'\nfile 'bahagian1.mp4'\n"); k = render.HASIL / f"{t.NAMA}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(K / "senarai.txt"), "-i", str(K / "bunyi.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih semak, video, ayat atau potong.")
