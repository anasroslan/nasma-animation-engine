# Baca fail suara dan cari masa setiap ayat. Jangan ubah.
import subprocess, pathlib
import numpy as np
SINI = pathlib.Path(__file__).parent; SR = 44100
def baca(f): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").copy()
def fade(x, a=.15, b=.2):
    x = x.copy(); i = min(len(x)//2, int(a*SR)); j = min(len(x)//2, int(b*SR)); x[:i] *= np.linspace(0, 1, i); x[len(x)-j:] *= np.linspace(1, 0, j); return x
def ax(d): return np.arange(int(d*SR)) / SR
def ayat(f, senyap=.28):
    """Senarai (mula, tamat) setiap ayat dalam fail suara."""
    x = baca(f); n = int(.02*SR); e = np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0, len(x)-n, n)]); o = []
    for i in np.flatnonzero(e > max(.006, e.max()*.05)):
        s = i*.02
        if o and s - o[-1][1] < senyap: o[-1][1] = s + .02
        else: o.append([s, s + .02])
    return [(round(a, 2), round(b, 2)) for a, b in o if b - a > .08]
