# python enjin/buat.py semak [tetapan]   gambar setiap babak, dan semua dalam hasil/semak-NAMA.jpg
# python enjin/buat.py video [tetapan]   video penuh dengan suara dalam folder hasil
# python enjin/buat.py ayat  fail.wav    masa mula dan tamat setiap ayat dalam suara
# python enjin/buat.py tangkap ALAMAT ../produk-saya/page-1.jpg    tangkap page penuh pada lebar phone. ALAMAT: link page, atau fail .html
# [tetapan] ialah nama fail tanpa .py, contohnya tetapan_saya. Kalau tak tulis, contoh digunakan.
import sys, subprocess, importlib, pathlib
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI))
arah = sys.argv[1] if len(sys.argv) > 1 else "semak"
import bunyi
if arah == "ayat":
    for i, (a, b) in enumerate(bunyi.ayat(sys.argv[2]), 1): print(i, a, "hingga", b)
    sys.exit()
if arah == "tangkap": import tangkap; tangkap.tangkap(sys.argv[2], sys.argv[3]); sys.exit()
import render, animation
nm = (sys.argv[2] if len(sys.argv) > 2 else "tetapan").removesuffix(".py"); t = importlib.import_module(nm); B = t.BABAK
if arah == "bahagian": render.bahagian(t, int(sys.argv[3]), int(sys.argv[4])); sys.exit()

m = [b["mula"] for b in B]; s = animation.periksa(t)
if m[0] != 0: s.append("Babak pertama mesti mula pada 0.")
if m != sorted(m) or m[-1] >= t.PANJANG: s.append("Masa mula babak mesti ikut turutan dan habis sebelum PANJANG.")
s += [f"Suara tak jumpa: {f}" for f in sorted({t.SUARA} if isinstance(t.SUARA, str) else {x[1] for x in t.SUARA or []}) if not (SINI / f).exists()]
if s: raise SystemExit("\n".join(s))
render.HASIL.mkdir(exist_ok=True)
if arah == "semak":
    saat = animation.saat(t); d = render.KERJA / f"semak-{t.NAMA}"; [x.unlink() for x in d.glob("*.jpg")] if d.exists() else None
    render.gambar(t, saat, d); lajur = 6 if len(saat) > 15 else 5; baris = -(-len(saat)//lajur); k = render.HASIL / f"semak-{t.NAMA}.jpg"
    f = sorted(d.glob("*.jpg")); (d / "senarai.txt").write_text("".join(f"file '{x.name}'\nduration 1\n" for x in f))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(d / "senarai.txt"), "-vf", f"scale=320:-1,tile={lajur}x{baris}", "-frames:v", "1", "-q:v", "3", str(k)], check=True)
    print("Semak gambar:", k, "| saiz penuh dalam", d); print("Kontra tulisan (4.5 ke atas senang dibaca):")
    for i, a, v in animation.LAPOR: print(f"  {a:20s} {v}", "" if v >= 4.5 else "  KURANG: tukar warna atau alih tulisan")
elif arah == "video":
    animation.halaman(t, render.pecah(t)); p = [subprocess.Popen([sys.executable, str(SINI / "buat.py"), "bahagian", nm, str(i), "2"]) for i in range(2)]
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    K = render.KERJA; bunyi.campur(t, K / "bunyi.wav"); (K / "senarai.txt").write_text("file 'bahagian0.mp4'\nfile 'bahagian1.mp4'\n"); k = render.HASIL / f"{t.NAMA}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(K / "senarai.txt"), "-i", str(K / "bunyi.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih semak, video, ayat atau tangkap.")
