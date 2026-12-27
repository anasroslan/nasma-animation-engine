# Campur suara dengan bunyi kecil: pensel melukis, barang diletak, lukisan jadi produk. Semua dibina sendiri, tiada muzik.
# Bunyi dalam klip (LRT, ofis) tak digunakan.
import wave, sys, pathlib
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from suara import baca, fade, ax, ayat, SR, SINI
def campur(t, keluar):
    import animation
    N = int(t.PANJANG*SR); q = np.zeros(N); s = np.zeros(N); r = np.random.default_rng(3)
    def put(m, x, g): i = max(0, int(m*SR)); x = x[:max(0, N-i)]; s[i:i+len(x)] += x*g
    def pensel(d):
        n = int(d*SR); x = np.diff(r.normal(0, 1, n+1)); z = np.arange(0, n+2000, 2000); return fade(np.convolve(x*np.interp(np.arange(n), z, r.uniform(.25, 1, len(z))), np.ones(5)/5, "same"), .08, .2)
    def letak(i): f = [150, 128, 166, 140, 157, 120][i % 6]; x = ax(.16); return fade(np.sin(2*np.pi*f*x)*np.exp(-x*38) + .25*np.convolve(r.normal(0, 1, len(x)), np.ones(6)/6, "same")*np.exp(-x*70), .002, .04)
    if t.SUARA: v = baca(SINI / t.SUARA)[:N]; v *= .15/np.sqrt((v[np.abs(v) > .02]**2).mean()); q[:len(v)] = v
    B = t.BABAK; cari = lambda j: next((i for i, b in enumerate(B) if b.get("jenis") == j), None); n = len(t.BARANG)
    for b in B:
        if b.get("garis"): put(b["garis"]["mula"], pensel(1.0), .03)
    p = B[cari("pelan")]["mula"]; put(p + 1.15, pensel(1.5), .045); put(p + 3.6, pensel(1.3), .035)
    i = cari("barang")
    if i is not None:
        a, z = B[i].get("keluar") or (B[i]["mula"] + 1.2, p - 1.4)
        for k in range(n): put(a + k*(z-a)/max(1, n-1) + .1, letak(k), .09)
    i = cari("isi")
    if i is not None:
        for k, a in enumerate(B[i].get("masuk") or []): put(a + .16, letak(k+3), .1)
        for x in B[i].get("tunjuk", []): x0 = ax(.09); put(x[0], fade(np.sin(2*np.pi*760*x0)*np.exp(-x0*34), .003, .03), .03)
    m = int(1.1*SR); put(B[cari("siap")]["mula"], np.convolve(r.normal(0, 1, m), np.ones(40)/40, "same")*np.sin(np.linspace(0, np.pi, m))**2, .12)
    e = B[-1]["mula"] + .7; put(e, np.sin(2*np.pi*587*ax(.9))*np.exp(-ax(.9)*5), .025); put(e + .14, np.sin(2*np.pi*880*ax(1.1))*np.exp(-ax(1.1)*4), .025)
    s += np.convolve(r.normal(0, 1, N), np.ones(60)/60, "same")*.012
    x = np.tanh((q + s)*1.2); x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
