# Jalankan animation. Jangan ubah.
#   python enjin/buat.py plan  [tetapan_saya]          plan atas kertas sahaja (beberapa saat)
#   python enjin/buat.py rumah [tetapan_saya]          rumah siap dari depan, kiri, kanan, belakang dan atas
#   python enjin/buat.py semak [tetapan_saya]          gambar setiap babak
#   python enjin/buat.py semak tetapan_saya 8,12.5     saat tertentu sahaja
#   python enjin/buat.py video [tetapan_saya]          video penuh dengan bunyi dan suara
#   python enjin/buat.py ayat  produk-saya/suara.mp3   masa setiap ayat dalam suara
import sys, pathlib, importlib, subprocess, shutil
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); sys.stdout.reconfigure(encoding="utf-8", errors="replace")
arah = sys.argv[1] if len(sys.argv) > 1 else ""; nm = sys.argv[2] if len(sys.argv) > 2 else "tetapan"
if arah == "ayat":
    from suara import ayat
    print("ayat  mula   tamat"); [print(f"{i:3d}  {a:6.2f} {b:6.2f}") for i, (a, b) in enumerate(ayat(nm), 1)]; raise SystemExit
import asas, render
t = importlib.import_module(pathlib.Path(nm).stem); f, m = asas.halaman(t); K, H = asas.KERJA, asas.HASIL; H.mkdir(exist_ok=True)
def helaian(d, keluar, lajur):
    n = len(list(d.glob("*.jpg"))); lajur = min(lajur, n); (d / "senarai.txt").write_text("".join(f"file '{x.name}'\nduration 1\n" for x in sorted(d.glob("*.jpg"))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(d / "senarai.txt"), "-vf", f"scale=320:-1,tile={lajur}x{-(-n//lajur)}", "-frames:v", "1", "-q:v", "3", str(keluar)], check=True); print("Semak gambar:", keluar, "| saiz penuh dalam", d)
def kosong(n): d = K / f"{n}-{t.NAMA}"; [x.unlink() for x in d.glob("*.jpg")] if d.exists() else None; return d
if arah in ("plan", "rumah", "semak"):
    from periksa import periksa; X = periksa(t); print("BETULKAN DULU sebelum tunjuk pengguna:\n - "+"\n - ".join(X) if X else "Semakan rumah: lulus.")
if arah == "plan": shutil.copy(K / f"plan-{t.NAMA}.jpg", H / f"plan-{t.NAMA}.jpg"); print("Plan:", H / f"plan-{t.NAMA}.jpg")
elif arah == "rumah": d = kosong("rumah"); render.sudut(f, m, d); helaian(d, H / f"rumah-{t.NAMA}.jpg", 5)
elif arah == "semak":
    S = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else asas.saat(t); d = kosong("semak"); render.gambar(f, m, S, d); helaian(d, H / f"semak-{t.NAMA}.jpg", 6); print(f"Panjang video {m.DUR:.1f} saat. Saat gambar:", ", ".join(f"{s:.1f}" for s in S))
    print("Titik kamera (nombor: saat animation):", ", ".join(f"{i}: {k[0]}" for i, k in enumerate(asas.KAMERA)))
elif arah == "video":
    import bunyi
    render.video(f, m, K / "gambar.mp4"); bunyi.campur(t, m, K / "bunyi.wav"); k = H / f"{t.NAMA}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(K / "gambar.mp4"), "-i", str(K / "bunyi.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih plan, rumah, semak, video atau ayat.")
