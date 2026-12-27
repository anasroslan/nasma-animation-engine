# python enjin/buat.py semak [tetapan]   satu gambar setiap babak, dan semua dalam hasil/semak-NAMA.jpg
# python enjin/buat.py video [tetapan]   video penuh dengan suara dalam folder hasil
# python enjin/buat.py ayat  fail.wav    masa mula dan tamat setiap ayat dalam suara
# [tetapan] ialah nama fail tanpa .py, contohnya tetapan_saya. Kalau tak tulis, contoh Serum Seri digunakan.
import sys, subprocess, importlib, pathlib, os
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI))
arah = sys.argv[1] if len(sys.argv) > 1 else "semak"
import bunyi
if arah == "ayat":
    for i, (a, b) in enumerate(bunyi.ayat(sys.argv[2]), 1): print(i, a, "hingga", b)
    sys.exit()
import render
nm = sys.argv[2] if len(sys.argv) > 2 else "tetapan"; t = importlib.import_module(nm.removesuffix(".py")); B = t.BABAK

def periksa():
    m = [b["mula"] for b in B]; s = []
    if m[0] != 0: s.append("Babak pertama mesti mula pada 0.")
    if m != sorted(m) or m[-1] >= t.PANJANG: s.append("Masa mula babak mesti ikut turutan dan habis sebelum PANJANG.")
    if any(not b.get("buka") for b in B[1:]): s.append("Setiap babak selepas yang pertama mesti ada buka.")
    if t.BENDA_JATUH not in ("titisan", "serbuk", "serpihan"): s.append(f"BENDA_JATUH '{t.BENDA_JATUH}' belum ada dalam animation.py.")
    if t.SUARA and not (SINI / t.SUARA).exists(): s.append(f"Suara tak jumpa: {t.SUARA}")
    if s: raise SystemExit("\n".join(s))

if arah == "bahagian": render.bahagian(t, int(sys.argv[3]), int(sys.argv[4])); sys.exit()
periksa(); render.HASIL.mkdir(exist_ok=True)
if arah == "semak":
    saat = [round(b["mula"] + (B[i+1]["mula"] - b["mula"])*.82, 2) if i+1 < len(B) else t.PANJANG - .4 for i, b in enumerate(B)]
    d = render.KERJA / f"semak-{t.NAMA}"; [x.unlink() for x in d.glob("*.jpg")] if d.exists() else None
    render.gambar(t, saat, d); lajur = min(5, len(B)); baris = -(-len(B)//lajur); k = render.HASIL / f"semak-{t.NAMA}.jpg"
    f = sorted(d.glob("*.jpg")); (d / "senarai.txt").write_text("".join(f"file '{x.name}'\nduration 1\n" for x in f))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(d / "senarai.txt"), "-vf", f"scale=360:-1,tile={lajur}x{baris}", "-frames:v", "1", "-q:v", "3", str(k)], check=True); print("Semak gambar:", k)
    import animation
    print("Kontra tulisan (4.5 ke atas senang dibaca):")
    for i, a, w, v in animation.LAPOR: print(f"  babak {i:2d}  {a:12s} {w}  {v}", "" if v >= 4.5 else "  KURANG: tukar klip, atau alih perkataan")
elif arah == "video":
    render.sedia(t); p = [subprocess.Popen([sys.executable, str(SINI / "buat.py"), "bahagian", nm, str(i), "2"]) for i in range(2)]
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    K = render.KERJA; bunyi.campur(t, K / "bunyi.wav"); (K / "senarai.txt").write_text("file 'bahagian0.mp4'\nfile 'bahagian1.mp4'\n"); k = render.HASIL / f"{t.NAMA}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(K / "senarai.txt"), "-i", str(K / "bunyi.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih semak, video atau ayat.")
