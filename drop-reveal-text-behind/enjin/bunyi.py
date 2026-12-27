# Campur suara dengan bunyi kecil: benda jatuh, air, produk diletak dan logo. Semua bunyi dibina sendiri, tiada muzik.
import subprocess, wave, pathlib
import numpy as np
SINI = pathlib.Path(__file__).parent; SR = 44100

def baca(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
def fade(x, a, b):
    x = x.copy(); i = min(len(x)//2, int(a*SR)); j = min(len(x)//2, int(b*SR)); x[:i] *= np.linspace(0, 1, i); x[len(x)-j:] *= np.linspace(1, 0, j); return x
def ax(d): return np.arange(int(d*SR)) / SR

def ayat(f, senyap=.28):
    """Senarai (mula, tamat) setiap ayat dalam fail suara."""
    x = baca(f); n = int(.02*SR); e = np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0, len(x)-n, n)]); on = e > max(.006, e.max()*.05); o = []
    for i in np.flatnonzero(on):
        s = i*.02
        if o and s - o[-1][1] < senyap: o[-1][1] = s + .02
        else: o.append([s, s + .02])
    return [(round(a, 2), round(b, 2)) for a, b in o if b - a > .08]

def campur(t, keluar):
    N = int(t.PANJANG*SR); s = np.zeros(N); q = np.zeros(N); r = np.random.default_rng(7)
    def put(m, x, g):
        i = int(m*SR); x = x[:max(0, N-i)]; s[i:i+len(x)] += x*g
    def bising(d, w): return np.convolve(r.normal(0, 1, int(d*SR)), np.ones(w)/w, "same")*np.sqrt(w)
    def titik(f, d=.16): x = ax(d); return fade(np.sin(2*np.pi*(f*x + f*3.2*x*x))*np.exp(-x*26), .004, .04)
    def rapuh():
        z = np.zeros(int(.35*SR))
        for _ in range(26):
            i = int(r.random()**1.6*.28*SR); k = bising(.018, 3)*np.exp(-ax(.018)*260); z[i:i+len(k)] += k*r.random()
        return z
    if t.SUARA:
        v = baca(SINI / t.SUARA)[:N]; v *= .15/np.sqrt((v[np.abs(v) > .015]**2).mean()); q[:len(v)] = v
    nada = [330, 392, 440, 494, 523]; n = 0
    for i, b in enumerate(t.BABAK):
        if not b.get("buka"): continue
        cara = b["buka"][2]; m = b["mula"]
        if cara == "jatuh":
            put(m, titik(nada[n % 5]) if t.BENDA_JATUH == "titisan" else rapuh() if t.BENDA_JATUH == "serpihan" else fade(bising(.4, 4)*np.exp(-ax(.4)*9), .01, .1), .075 if t.BENDA_JATUH == "titisan" else .05); n += 1
        if cara == "air":
            d = (t.BABAK[i+1]["mula"] if i+1 < len(t.BABAK) else t.PANJANG) - m; x = ax(d); air = bising(d, 5) - .5*bising(d, 40); g = np.arange(0, d+.1, .09); air *= .6 + .4*np.interp(x, g, r.random(len(g)))
            put(m, fade(air, .25, .5)*np.interp(x, [0, .2, d*.55, d*.63], [1, .4, .4, 1]), .016)
            for _ in range(9): put(m + .3 + r.random()*max(.1, d-.8), titik(620 + 500*r.random(), .07), .010)
        if b.get("jenis") == "penutup": k = ax(1.2); put(m + .72, (np.sin(2*np.pi*784*k) + .4*np.sin(2*np.pi*1175*k))*np.exp(-k*4.5)*np.minimum(1, k/.01), .022)
    if t.BUNYI_LETAK: k = ax(.12); put(t.BUNYI_LETAK, fade((np.sin(2*np.pi*1450*k)*.4 + np.sin(2*np.pi*210*k))*np.exp(-k*48), .001, .03), .09)
    x = np.tanh((q + s)*1.2); x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
