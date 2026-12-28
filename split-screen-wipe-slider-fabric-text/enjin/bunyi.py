# Campur suara dengan bunyi kecil. Semua bunyi dibina sendiri, tiada muzik. Jangan ubah.
import wave, numpy as np
from suara import baca, fade, ax, SR, SINI
def campur(t, keluar):
    N = int(t.PANJANG*SR); q = np.zeros(N); s = np.zeros(N); r = np.random.default_rng(5); B = t.BABAK
    def put(m, x, g): i = int(max(0, m)*SR); x = x[:max(0, N-i)]; s[i:i+len(x)] += x*g*getattr(t, "BUNYI", 1)
    def bis(d, w): return np.convolve(r.normal(0, 1, int(d*SR)), np.ones(w)/w, "same")*np.sqrt(w)
    if t.SUARA: v = baca(SINI / t.SUARA)[:N]; v = v*.15/np.sqrt((v[np.abs(v) > .015]**2).mean()); q[:len(v)] = v
    k = ax(.07); tik = fade(np.sin(2*np.pi*1150*k)*np.exp(-k*70), .001, .02)
    for i, b in enumerate(B):
        m = b["mula"]; L = (B[i+1]["mula"] if i+1 < len(B) else t.PANJANG)-m
        if b["jenis"] == "cetak" and (b.get("benda") or b.get("laluan")): x = ax(L); put(m, fade((bis(L, 9)-.6*bis(L, 60))*(.55+.45*np.sin(2*np.pi*.55*x)), .1, .2), .010)      # benda bergesel atas kain
        if b["jenis"] == "jam": put(m-.05, fade(bis(L+.1, 170), .5, .5), .018)
        if b.get("kira"): K = b["kira"]; n = abs(K["ke"]-K["dari"]); [put(m+K["mula"]+j*(K["tamat"]-K["mula"])/n, tik, .042) for j in range(n)]
        if b.get("kibas") is not None: x = ax(.32); put(m+b["kibas"], fade(bis(.32, 22)*np.exp(-((x-.1)/.07)**2), .01, .08), .045)
        if b["jenis"] == "penutup": x = ax(1.3); put(m+.6, (np.sin(2*np.pi*659*x)+.4*np.sin(2*np.pi*988*x))*np.exp(-x*4.2)*np.minimum(1, x/.01), .022)
    x = np.tanh((q+s)*1.2); x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
