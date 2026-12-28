# Campur suara dengan bunyi kecil: chat masuk, phone bergegar, menaip, soalan jadi bahagian page, order. Semua dibina sendiri, tiada muzik.
import wave
import numpy as np
from suara import baca, fade, ax, ayat, SR, SINI
def suara(t, N):
    """SUARA boleh satu fail dari saat 0, atau senarai (mula, fail, dari, hingga) untuk dua watak atau lebih."""
    q = np.zeros(N); fail = {}
    for m, f, a, b in ([(0, t.SUARA, 0, None)] if isinstance(t.SUARA, str) else t.SUARA or []):
        if f not in fail: fail[f] = baca(SINI / f)
        x = fail[f][int(a*SR):None if b is None else int(b*SR)]; kuat = x[np.abs(x) > .02]
        if len(kuat): x = fade(x, .012, .05)*min(3.5, .15/np.sqrt((kuat**2).mean()))         # semua watak sama kuat
        i = int(m*SR); x = x[:max(0, N-i)]; q[i:i+len(x)] += x
    return q
def campur(t, keluar):
    N = int(t.PANJANG*SR); q = suara(t, N); s = np.zeros(N); r = np.random.default_rng(15)
    def put(m, x, g): i = max(0, int(m*SR)); x = x[:max(0, N-i)]; s[i:i+len(x)] += x*g
    nada = lambda f, d, k: np.sin(2*np.pi*f*ax(d))*np.exp(-ax(d)*k)
    bis = lambda d, w: np.convolve(r.normal(0, 1, int(d*SR)), np.ones(w)/w, "same")*np.sqrt(w)
    def pop(f): x = ax(.12); return fade(np.sin(2*np.pi*(f*x + f*2.2*x*x))*np.exp(-x*34), .003, .03)
    ketik = lambda: fade(np.diff(bis(.03, 3), append=0)*np.exp(-ax(.03)*160) + .5*nada(340, .03, 120), .001, .008)
    for i, b in enumerate(t.BABAK):
        j = b.get("jenis"); z = t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG
        if j == "notis":
            g = b.get("getar", b["saat"] - .3)
            for k in range(3):
                a = g + 1.05*k; d = min(.5, z - a, g + 2.4 - a)
                if d > .08: x = ax(d); put(a, fade(np.sign(np.sin(2*np.pi*158*x))*.35 + np.sin(2*np.pi*158*x) + bis(d, 12)[:len(x)]*.25, .02, .05), .032)
            if b.get("gembira"): [put(b["saat"] + .1 + .1*k, fade(nada(f, 1.1, 4.5), .006, .3), .03) for k, f in enumerate((784, 988, 1319))]
        elif j == "senarai":
            if b.get("kira"):
                a, c, m, n = b["kira"]; L = max(1, abs(n - m)); [put(a + (c - a)*(k + .5)/L, pop(600 + 12*k), .05) for k in range(L)]
            else: [put(x[0], pop(620), .075) for x in b["chat"] if x[0] >= b["mula"]]
        elif j == "chat": [put(x[0], pop(430 if x[1] == "aku" else 620), .09) for x in b["mesej"] if x[0] > b["mula"]]
        elif j == "bina":
            x, y = b["prompt"][:2]
            while x < y: put(x, ketik(), .06*r.uniform(.7, 1.1)); x += r.uniform(.06, .11)
            put(y + .15, ketik(), .12)
            for k in b["soalan"]: put(k["saat"], pop(520), .07); put(k["saat"] + 1.4, nada(392, .25, 16), .045)
            [put(b["butang"][0] + .6 + .09*k, fade(nada(f, .9, 5), .006, .2), .022) for k, f in enumerate((523, 659, 784))]
        elif j == "penutup": put(b["mula"] + 2.1, pop(480), .06)
    s += bis(t.PANJANG, 60)[:N]*.0014; x = np.tanh((q + s)*1.2); x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
