# Suara asal, lembutkan kalau perlu, dan ketukan kecil masa bukti keluar. Nada, masa dan perkataan tak disentuh. Jangan ubah.
import subprocess, wave
import numpy as np
SR = 48000
def baca(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def lembut(x, tahap):
    """Turunkan bunyi tajam 2 hingga 6 kHz, tambah sikit badan suara, ratakan bahagian yang menekan."""
    n, h = 2048, 512; w = np.sqrt(np.hanning(n+1)[:n]); f = np.fft.rfftfreq(n, 1/SR); k = [.6, 1.][tahap-1]; L = len(x); x = np.pad(x, (n, 2*n)); M = (len(x)-n)//h
    X = np.array([np.fft.rfft(x[i*h:i*h+n]*w) for i in range(M)]); P = np.abs(X)**2; lf = np.log2(np.maximum(f, 20)); bel = lambda c, l: np.exp(-.5*((lf-np.log2(c))/l)**2)
    G = np.tile(k*(-4.5*bel(3300, .55)-3*bel(7500, .6)+2.5*bel(230, .5)), (M, 1))
    def licin(v, a, r):
        o = np.zeros_like(v); s = 0
        for i, q in enumerate(v): s += (q-s)*(a if q > s else r); o[i] = s
        return o
    b = lambda a, z: 10*np.log10(P[:, (f >= a) & (f < z)].sum(1)+1e-9); E = b(80, 12000); ada = E > E.max()-32
    for a, z, c, l, had in ((1900, 3400, 2600, .36, -13.5), (3400, 5600, 4300, .32, -16), (5600, 9500, 7200, .35, -19)):
        G -= licin(np.where(ada, np.clip((b(a, z)-b(200, 1200)-had)*.7*k, 0, 9), 0), .5, .12)[:, None]*bel(c, l)
    e = E-np.median(E[ada]); G -= licin(np.where(ada, np.clip((e-1)*.45*k, 0, 5), 0), .25, .04)[:, None]
    Y = X*10**(G/20); y = np.zeros(len(x)); q = np.zeros(len(x))
    for i in range(M): y[i*h:i*h+n] += np.fft.irfft(Y[i], n)*w; q[i*h:i*h+n] += w*w
    return (y/np.maximum(q, 1e-6))[n:n+L]
def campur(t, video, saat, keluar):
    n = int(saat*SR); x = np.zeros(n)
    if video:
        v = baca(video)[:n]; v = lembut(v, t.LEMBUT) if t.LEMBUT else v; x[:len(v)] = v
        r = np.sqrt((x[np.abs(x) > .01]**2).mean()) if (np.abs(x) > .01).any() else 1; x *= .16/r
    k = np.arange(int(.16*SR))/SR
    for i, b in enumerate(b for b in t.BUKTI if b["jenis"] != "dekat"):
        a = int(b["mula"]*SR); p = .85+.05*(i % 4); q = (np.sin(2*np.pi*330*p*k)+.4*np.sin(2*np.pi*742*p*k))*np.exp(-k*38)*np.minimum(1, k/.002)*.012*t.KETUK; z = min(n, a+len(q)); x[a:z] += q[:z-a]
    w = wave.open(str(keluar), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype("<i2").tobytes()); w.close()
