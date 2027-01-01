# python enjin/buat.py dengar [tetapan]  masa setiap perkataan dan saat potongan dalam video
# python enjin/buat.py semak  [tetapan]  gambar setiap babak, dalam hasil/semak-NAMA.jpg
# python enjin/buat.py video  [tetapan]  video penuh dalam folder hasil
import importlib, pathlib, subprocess, sys
SINI = pathlib.Path(__file__).parent; sys.path.insert(0, str(SINI)); sys.stdout.reconfigure(encoding="utf-8", errors="replace")
arah = sys.argv[1] if len(sys.argv) > 1 else "semak"; nm = (sys.argv[2] if len(sys.argv) > 2 else "tetapan").removesuffix(".py"); t = importlib.import_module(nm)
import dengar, animation as A, sedia; A.media(t)
HASIL = SINI.parent/"hasil"; KERJA = SINI/"_kerja"/t.NAMA; HASIL.mkdir(exist_ok=True); KERJA.mkdir(parents=True, exist_ok=True)
V = (SINI/t.VIDEO).resolve() if t.VIDEO else None; S = (SINI/t.SUARA).resolve() if getattr(t, "SUARA", None) else V
if arah == "dengar":
    if not S: raise SystemExit("Isi VIDEO atau SUARA dulu.")
    k = dengar.kata(S, KERJA/"kata.json", t.BAHASA); print("PERKATAAN"); print(" ".join(f"{a}:{w}" for a, _, w in k)); print("\nPanjang:", round(dengar.panjang(S), 2), "saat"); print("POTONGAN (saat):", dengar.potongan(V) if V else "tiada video"); sys.exit()
SM = A.media(t); s = [f"Fail tak jumpa: {f}" for f, *_ in SM.values() if not (SINI/f).exists()] + ([f"Fail tak jumpa: {t.SUARA}"] if S and not S.exists() else []) or A.periksa(t)
if s: raise SystemExit("\n".join(s))
FPS = getattr(t, "FPS", None) or (dengar.rentak(V) if V else 30); N = int(t.PANJANG*FPS)
def rakam(saat, terima):
    from playwright.sync_api import sync_playwright
    f = KERJA/f"halaman-{arah}-{sys.argv[3] if len(sys.argv) > 3 else 0}.html"; f.write_text(A.halaman(t, sedia.media(SM, FPS), FPS), encoding="utf-8"); ralat = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files"]); pg = b.new_page(viewport=dict(width=A.W, height=A.H), device_scale_factor=A.SKALA)
        pg.on("pageerror", lambda e: ralat.append(str(e))); pg.goto(f.as_uri()); pg.wait_for_function("window.ok===1", timeout=90000)
        for x in saat:
            pg.evaluate(f"go({x:.5f})")
            if ralat: raise SystemExit("Ralat animation: "+ralat[0])
            terima(x, pg.screenshot(type="jpeg", quality=95))
        b.close()
if arah == "semak":
    d = KERJA/"semak"; d.mkdir(exist_ok=True); [x.unlink() for x in d.glob("*.jpg")]; G = []
    saat = [float(x) for x in sys.argv[3:]] or A.semak(t)
    def simpan(x, j): f = d/f"saat-{x:06.2f}.jpg"; f.write_bytes(j); G.append((x, f))
    rakam(saat, simpan)
    import cv2, numpy as np
    o = []
    for x, f in G: g = cv2.imdecode(np.fromfile(str(f), np.uint8), 1); g = cv2.resize(g, (270, round(270*g.shape[0]/g.shape[1])), interpolation=cv2.INTER_AREA); cv2.putText(g, f"{x:.2f}", (8, 24), 0, .7, (0, 0, 255), 2); o.append(g)
    while len(o) % 8: o.append(o[0]*0)
    k = HASIL/f"semak-{t.NAMA}.jpg"; cv2.imencode(".jpg", np.vstack([np.hstack(o[i:i+8]) for i in range(0, len(o), 8)]))[1].tofile(str(k)); print("Semak gambar:", k, "| saiz penuh dalam", d)
elif arah == "bahagian":
    i, m = int(sys.argv[3]), int(sys.argv[4]); a, z = N*i//m, N*(i+1)//m
    e = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:v", "libx264", "-threads", "2", "-crf", "17", "-preset", "fast", str(KERJA/f"bahagian{i}.mp4")], stdin=subprocess.PIPE)
    rakam([(n+.02)/FPS for n in range(a, z)], lambda x, j: e.stdin.write(j)); e.stdin.close(); raise SystemExit(e.wait())
elif arah == "video":
    import bunyi
    sedia.media(SM, FPS); print(f"Render {N} gambar, {FPS} gambar sesaat...", flush=True); p = [subprocess.Popen([sys.executable, str(SINI/"buat.py"), "bahagian", nm, str(i), "3"]) for i in range(3)]; bunyi.campur(t, S, N/FPS, A.kesan(t), A.mood(t), KERJA/"suara.wav")
    if any([x.wait() for x in p]): raise SystemExit("Render tak siap.")
    (KERJA/"senarai.txt").write_text("".join(f"file 'bahagian{i}.mp4'\n" for i in range(3))); k = HASIL/f"{t.NAMA}.mp4"
    q = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(KERJA/"suara.wav"), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(q.rsplit("I:", 1)[1].split()[0]); g = -14-I if I > -60 else 0
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(KERJA/"senarai.txt"), "-i", str(KERJA/"suara.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:level=false:latency=1", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-movflags", "+faststart", str(k)], check=True); print("Video siap:", k)
else: raise SystemExit("Pilih dengar, semak atau video.")
