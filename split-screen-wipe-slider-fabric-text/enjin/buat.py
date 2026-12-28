# python enjin/buat.py semak [tetapan]   dua gambar setiap babak, dan semua dalam hasil/semak-NAMA.jpg
# python enjin/buat.py video [tetapan]   video penuh dengan suara dalam folder hasil
# python enjin/buat.py ayat  fail.wav    masa mula dan tamat setiap ayat dalam suara
# [tetapan] ialah nama fail tanpa .py, contohnya tetapan_saya. Kalau tak tulis, contoh Tudung Melur digunakan.
import sys, subprocess, importlib, pathlib
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); sys.stdout.reconfigure(encoding="utf-8", errors="replace")
arah = sys.argv[1] if len(sys.argv) > 1 else "semak"; nm = sys.argv[2] if len(sys.argv) > 2 else "tetapan"
if arah == "ayat":
    from suara import ayat
    for i, (a, b) in enumerate(ayat(nm), 1): print(i, a, "hingga", b)
    sys.exit()
t = importlib.import_module(nm.removesuffix(".py")); B = t.BABAK; m = [b["mula"] for b in B]; s = []
if m[0] != 0: s.append("Babak pertama mesti mula pada 0.")
if m != sorted(set(m)) or m[-1] >= t.PANJANG: s.append("Masa mula babak mesti ikut turutan dan habis sebelum PANJANG.")
if B[-1]["jenis"] != "penutup": s.append("Babak terakhir mesti jenis penutup.")
for i, b in enumerate(B, 1):
    if b["jenis"] not in ("cetak", "belah", "jam", "klip", "jalur", "penutup"): s.append(f"Babak {i}: jenis '{b['jenis']}' tak ada.")
    elif not all(b.get(k) for k in (("kiri", "kanan") if b["jenis"] == "belah" else ("jalur",) if b["jenis"] == "jalur" else ("gambar",))): s.append(f"Babak {i}: gambar belum diisi.")
    if (b.get("benda") or b.get("kain")) and str(b.get("gambar")).startswith("#"): s.append(f"Babak {i}: benda dan kain perlukan klip sebenar.")
for x in (t.SUARA, t.LOGO):
    if x and not (SINI / x).exists(): s.append(f"Fail tak jumpa: {x}")
if s: raise SystemExit("\n".join(s))
import render, tulis
if arah == "bahagian": render.bahagian(t, int(sys.argv[3]), int(sys.argv[4])); sys.exit()
render.HASIL.mkdir(exist_ok=True); K = render.KERJA; K.mkdir(exist_ok=True)
if arah == "semak":
    saat = [round(a+(z-a)*k, 2) for a, z in zip(m, m[1:]+[t.PANJANG]) for k in (.35, .88)]; d = K / f"semak-{t.NAMA}"; [x.unlink() for x in d.glob("*.jpg")] if d.exists() else None
    render.gambar(t, saat, d); lajur = min(6, len(saat)); baris = -(-len(saat)//lajur); k = render.HASIL / f"semak-{t.NAMA}.jpg"; (d / "senarai.txt").write_text("".join(f"file '{x.name}'\nduration 1\n" for x in sorted(d.glob("*.jpg"))))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(d / "senarai.txt"), "-vf", f"scale=320:-1,tile={lajur}x{baris}", "-frames:v", "1", "-q:v", "3", str(k)], check=True); print("Semak gambar:", k, "| saiz penuh dalam", d)
    for x in dict.fromkeys(tulis.LAPOR): print("Warna tulisan ditukar supaya kontra:", x)
elif arah == "video":
    import bunyi
    render.filem(t); p = [subprocess.Popen([sys.executable, str(SINI / "buat.py"), "bahagian", nm, str(i), "3"]) for i in range(3)]
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    bunyi.campur(t, K / "bunyi.wav"); (K / "senarai.txt").write_text("".join(f"file 'bahagian{i}.mp4'\n" for i in range(3))); k = render.HASIL / f"{t.NAMA}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(K / "senarai.txt"), "-i", str(K / "bunyi.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih semak, video atau ayat.")
