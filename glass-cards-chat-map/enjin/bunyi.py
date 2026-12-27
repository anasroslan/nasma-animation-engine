# Campur suara dengan bunyi kecil setiap kad: angka turun, chat, pilih, notifikasi, kerja siap. Semua dibina sendiri, tiada muzik.
import wave, sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from suara import baca, fade, ax, ayat, SR, SINI
def campur(t, keluar):
    N = int(t.PANJANG*SR); q = np.zeros(N); s = np.zeros(N); r = np.random.default_rng(4)
    def put(m, x, g): i = max(0, int(m*SR)); x = x[:max(0, N-i)]; s[i:i+len(x)] += x*g
    nada = lambda f, d, k: np.sin(2*np.pi*f*ax(d))*np.exp(-ax(d)*k)
    bis = lambda d, w: np.convolve(r.normal(0, 1, int(d*SR)), np.ones(w)/w, "same")*np.sqrt(w)
    pip = lambda f: fade(nada(f, .09, 26) + .25*nada(2*f, .09, 40), .003, .03)
    def pop(f): x = ax(.12); return fade(np.sin(2*np.pi*(f*x + f*2.2*x*x))*np.exp(-x*34), .003, .03)
    ketik = lambda: fade(np.diff(bis(.03, 3), append=0)*np.exp(-ax(.03)*160) + .6*nada(340, .03, 120), .001, .008)
    if t.SUARA: v = baca(SINI / t.SUARA)[:N]; v *= .15/np.sqrt((v[np.abs(v) > .02]**2).mean()); q[:len(v)] = v
    import animation
    for i, b, k, z in animation.kad_semua(t):
        j = k["jenis"]
        if j == "nilai" and k["ke"] != k["dari"]:
            n = min(12, int(abs(k["ke"]-k["dari"])/k.get("langkah", 1))); a, c = k["tukar"]; na = -28 if k["ke"] < k["dari"] else 28
            for x in range(n): put(a + (c-a)*x/n + .05, pip(1000 - na*4 + na*x), .030 - .0018*min(x, 9))
        elif j == "chat":
            for x in k["mesej"]:
                if x[1] != "hari": put(x[0], pop(430 if x[1] == "aku" else 620), .09)
        elif j == "undur": put(k["tukar"], nada(196, .35, 11), .06)
        elif j == "tempah":
            for x in [p[0] for p in k["pilih"]] + [k["tekan"]]: put(x, ketik(), .12)
            put(k["tekan"] + .4, nada(660, .6, 7), .035); put(k["tekan"] + .51, nada(880, .7, 6), .035)
        elif j == "notis":
            for q0, x in enumerate(k["teks"]): m = k["mula"] if not q0 else x[0]; put(m, nada(784 if not q0 else 587, .5, 8), .035); put(m + .13, nada(784, .8, 6), .035 if q0 else 0)
        elif j == "senarai":
            for q0, x in enumerate(k["isi"]): put(x[0], pip([740, 830, 988][q0 % 3]), .04)
    p = t.BABAK[-1]["mula"]; put(p, nada(523, .9, 5), .03); put(p + .14, nada(784, 1.1, 4), .03); s += bis(t.PANJANG, 60)[:N]*.0022
    x = np.tanh((q + s)*1.2); x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
