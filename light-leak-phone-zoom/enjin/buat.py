# python enjin/buat.py dengar [tetapan]  masa setiap perkataan, cadangan kapsyen dan saat potongan
# python enjin/buat.py semak  [tetapan]  gambar setiap bukti dan sambungan, dalam hasil/semak-NAMA.jpg
# python enjin/buat.py video  [tetapan]  video penuh dalam folder hasil
import importlib, pathlib, subprocess, sys
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); sys.stdout.reconfigure(encoding="utf-8", errors="replace")
arah = sys.argv[1] if len(sys.argv) > 1 else "semak"; nm = (sys.argv[2] if len(sys.argv) > 2 else "tetapan").removesuffix(".py"); t = importlib.import_module(nm)
import dengar
BHS = getattr(t, "BAHASA", "ms")
HASIL = SINI.parent/"hasil"; KERJA = SINI/"_kerja"; HASIL.mkdir(exist_ok=True); KERJA.mkdir(exist_ok=True); V = (SINI/t.VIDEO).resolve() if t.VIDEO else None
s = [f"Fail tak jumpa: {x}" for x in [t.VIDEO, (getattr(t, "KOMEN", None) or {}).get("gambar"), *(b.get("gambar") for b in t.BUKTI)] if x and not (SINI/x).exists()]
if s: raise SystemExit("\n".join(s))
if arah == "dengar":
    if not V: raise SystemExit("Isi VIDEO dulu.")
    k = dengar.kata(V, KERJA/f"kata-{t.NAMA}-{BHS or 'auto'}.json", BHS); print("PERKATAAN"); print(" ".join(f"{a}:{w}" for a, _, w in k)); print("\nPOTONGAN (saat):", dengar.potongan(V)); print("\nKAPSYEN = ["); [print(f" ({a}, {w!r}),") for a, w in dengar.kapsyen(k)]; print("]"); sys.exit()
B = t.BUKTI; saat = dengar.panjang(V) if V else t.PANJANG
for i, b in enumerate(B, 1):
    if b["jenis"] not in ("split", "penuh", "mesej", "dekat"): s.append(f"Bukti {i}: jenis '{b['jenis']}' tak ada.")
    if b["tamat"]-b["mula"] < .5: s.append(f"Bukti {i}: kurang setengah saat, orang tak sempat nampak.")
    if b["tamat"] > saat+.1: s.append(f"Bukti {i}: tamat selepas video habis.")
    if i < len(B) and b["tamat"] > B[i]["mula"]+.001: s.append(f"Bukti {i} bertindih dengan bukti {i+1}.")
    if i < len(B) and 0 < B[i]["mula"]-b["tamat"] < .5: s.append(f"Antara bukti {i} dan {i+1}, muka keluar kurang setengah saat dan nampak macam berkelip. Sambungkan.")
for m, z, a, k in getattr(t, "ZUM", []):
    if k != 1 and any(b["jenis"] == "split" and abs(b["mula"]-z) < .05 for b in B): print(f"ZUM tamat pada saiz {k} tepat masa panel turun ({z}). Habiskan pada 1, kalau tak latar dan muka melompat.")
if s: raise SystemExit("\n".join(s))
K = t.KAPSYEN or (dengar.kapsyen(dengar.kata(V, KERJA/f"kata-{t.NAMA}-{BHS or 'auto'}.json", BHS)) if V else [])
if V and arah == "semak":
    P = dengar.potongan(V)
    for i, b in enumerate(B, 1):
        d = min(P, key=lambda p: abs(p-b["mula"]), default=None)
        if d is not None and .04 < abs(d-b["mula"]) < .5: print(f"Bukti {i} mula {b['mula']}, potongan video pada {d}. Samakan supaya licin.")
import cv2, numpy as np
import animation
from animation import Filem, W, H
if arah == "semak":
    f = Filem(t, K); n = sorted({min(f.N-1, max(0, x)) for b in f.B for x in (b["a"]-1, b["a"]+animation.FPS//4, (b["a"]+b["z"])//2, b["z"]-5, b["z"])}|{0, f.N-5}); d = KERJA/f"semak-{t.NAMA}"; d.mkdir(exist_ok=True); [x.unlink() for x in d.glob("*.jpg")]; o = []
    for x in n: g = f.go(x); cv2.imwrite(str(d/f"saat-{x/animation.FPS:06.2f}.jpg"), g); g = cv2.resize(g, (270, f.H//4), interpolation=cv2.INTER_AREA); cv2.putText(g, f"{x/animation.FPS:.2f}", (8, 24), 0, .7, (0, 0, 255), 2); o.append(g)
    while len(o) % 8: o.append(o[0]*0)
    k = HASIL/f"semak-{t.NAMA}.jpg"; cv2.imwrite(str(k), np.vstack([np.hstack(o[i:i+8]) for i in range(0, len(o), 8)])); print(f"Muka turun {f.turun:.0f} px. Semak gambar:", k, "| saiz penuh dalam", d)
elif arah == "bahagian":
    cv2.setNumThreads(2); i, m = int(sys.argv[3]), int(sys.argv[4]); f = Filem(t, K); a, z = f.N*i//m, f.N*(i+1)//m
    e = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{f.H}", "-r", str(animation.FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:v", "libx264", "-threads", "2", "-crf", "17", "-preset", "medium", str(KERJA/f"bahagian{i}.mp4")], stdin=subprocess.PIPE)
    for n in range(a, z): e.stdin.write(f.go(n).tobytes())
    e.stdin.close(); raise SystemExit(e.wait())
elif arah == "video":
    import suara
    f = Filem(t, K); p = [subprocess.Popen([sys.executable, str(SINI/"buat.py"), "bahagian", nm, str(i), "3"]) for i in range(3)]; suara.campur(t, V, f.saat, KERJA/"suara.wav")
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    (KERJA/"senarai.txt").write_text("".join(f"file 'bahagian{i}.mp4'\n" for i in range(3))); k = HASIL/f"{t.NAMA}.mp4"
    q = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(KERJA/"suara.wav"), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(q.rsplit("I:", 1)[1].split()[0]); g = -14-I if I > -60 else 0
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(KERJA/"senarai.txt"), "-i", str(KERJA/"suara.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:level=false:latency=1", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih dengar, semak atau video.")
