# Campur suara dengan bunyi kecil. Semua bunyi dibina sendiri. Jangan ubah.
import wave, pathlib
import numpy as np
from suara import baca, SR, SINI
R = np.random.default_rng(7); T = lambda d: np.arange(int(d*SR))/SR
def lp(x, a): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(f/a)**2), len(x))
def hp(x, a): return x - lp(x, a)
def loceng(m, d=1.2): t = T(d); f = 440*2**((m-69)/12); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*9))*np.exp(-t*5)*np.minimum(1, t/.003)
def hentam(d=.3, f=60): t = T(d); return np.sin(2*np.pi*(f*t+4*(1-np.exp(-t*32))))*np.exp(-t*11)
def tick(): return hp(R.normal(0, 1, int(.03*SR)), 3000)*np.exp(-T(.03)*180)*.5
def cop(): x = hentam(); y = hp(R.normal(0, 1, int(.22*SR)), 1100)*np.exp(-T(.22)*24)*.21; x[:len(y)] += y; return x
SFX = {"pop": lambda: np.sin(2*np.pi*(500*T(.12)+3200*T(.12)**2))*np.exp(-T(.12)*30)*.6, "tick": tick, "ding": lambda: loceng(88)*.5, "cop": cop,
 "bilas": lambda: sum(np.pad(loceng(m, 1.3), (int(i*.05*SR), 0))[:int(1.3*SR)] for i, m in enumerate((84, 88, 91, 96)))*.22,
 "desir": lambda: hp(R.normal(0, 1, int(1.1*SR)), 3500)*np.exp(-T(1.1)*3)*(.3+.7*R.random(int(1.1*SR)))*.3,
 "kertas": lambda: hp(lp(R.normal(0, 1, int(.22*SR)), 5200), 900)*np.exp(-T(.22)*16)*(.4+.6*R.random(int(.22*SR)))*.9,
 "kamera": lambda: np.r_[tick(), np.zeros(int(.04*SR)), tick()], "berat": lambda: np.sin(2*np.pi*(38*T(1.4)+5*(1-np.exp(-T(1.4)*18))))*np.exp(-T(1.4)*3.2)}
def campur(t, senarai, keluar):
    N = int(t.PANJANG*SR); q = np.zeros(N); s = np.zeros(N+3*SR); mz = np.zeros(N)
    if t.SUARA: v = baca(SINI/t.SUARA)[:N]; v = v*.15/np.sqrt((v[np.abs(v) > .02]**2).mean()); q[:len(v)] = v
    if getattr(t, "MUZIK", None):
        m = baca(SINI/t.MUZIK); m = np.tile(m, N//len(m)+1)[:N]; m = m/np.abs(m).max(); e = lp(np.abs(q), 5); mz = m*(.16-.10*np.clip(e/.05, 0, 1))*np.clip((t.PANJANG-T(t.PANJANG)[:N])/1.2, 0, 1)
    for a, n, k in senarai:
        i = int(max(0, a)*SR); x = SFX[n]()*k; x = x[:max(0, len(s)-i)]; s[i:i+len(x)] += x
    x = np.tanh(q*1.5)+np.tanh(s[:N])*.13*getattr(t, "BUNYI", 1)+mz; x *= .89/max(1e-6, np.abs(x).max())
    with wave.open(str(keluar), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype("<i2").tobytes())
