# Muzik dan bunyi kecil dibina sendiri dengan kod, dan suara asal dilembutkan kalau perlu. Jangan ubah.
import pathlib, subprocess, wave
import numpy as np
SR = 48000
def T(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
_r = np.random.default_rng(7)
def lp(x, a):
    from numpy.fft import rfft, irfft, rfftfreq
    X = rfft(x); f = rfftfreq(len(x), 1 / SR); return irfft(X / (1 + (f / a) ** 2), len(x))
def hp(x, a): return x - lp(x, a)
def pluck(m, d=1.4, bright=.5):
    n = int(SR / hz(m)); buf = lp(_r.uniform(-1, 1, n), 2500 + 6000 * bright); N = int(d * SR); out = np.zeros(N); 
    k = int(np.ceil(N / n)); 
    for i in range(k):
        s = out[i * n:(i + 1) * n]; s[:] = buf[:len(s)]; buf = .996 * (.5 * buf + .5 * np.roll(buf, 1))
    return out * np.minimum(1, T(d)[:N] / .002)
def bell(m, d=1.2): t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t) + .4*np.sin(2*np.pi*f*3.9*t)*np.exp(-t*9)) * np.exp(-t*5) * np.minimum(1, t/.003)
def pad(ms, d): t = T(d); e = np.minimum(1, t/.4) * np.clip((d-t)/.4, 0, 1); return sum(np.sin(2*np.pi*hz(m)*t + .3*np.sin(2*np.pi*4*t)) + .35*np.sin(2*np.pi*hz(m)*2.003*t) for m in ms) / len(ms) * e
def kick(d=.35, f=46): t = T(d); return np.sin(2*np.pi*(f*t + 4*(1-np.exp(-t*32)))) * np.exp(-t*11)
def clap(): t = T(.22); return hp(_r.normal(0, 1, len(t)), 1100) * np.exp(-t*24) * .35
def hat(): t = T(.06); return hp(_r.normal(0, 1, len(t)), 7000) * np.exp(-t*70) * .22
def bass(m, d): t = T(d); return np.tanh(1.6*np.sin(2*np.pi*hz(m)*t)) * np.minimum(1, t/.01) * np.clip((d-t)/.05, 0, 1)
def noise_sweep(d, a, b):
    t = T(d); n = _r.normal(0, 1, len(t)); lo, hi = lp(n, a), lp(n, b); k = t / d; return (lo*(1-k) + hi*k) * np.sin(np.pi*k)**2
def sfx(k):
    t = T(.12)
    return {"pop": lambda: np.sin(2*np.pi*(500*t + 3200*t*t)) * np.exp(-t*30) * .6,
     "tick": lambda: hp(_r.normal(0,1,int(.03*SR)),3000)*np.exp(-T(.03)*180)*.5,
     "whoosh": lambda: noise_sweep(.55, 400, 3200) * 1.6, "swish": lambda: hp(noise_sweep(.28, 1500, 7000), 900) * 1.2,
     "boom": lambda: (np.sin(2*np.pi*(38*T(1.4)+5*(1-np.exp(-T(1.4)*18))))*np.exp(-T(1.4)*3.2)),
     "riser": lambda: hp(noise_sweep(1.2, 300, 6000), 300) * np.linspace(0, 1, int(1.2*SR))**2,
     "shine": lambda: sum(np.pad(bell(m, 1.3), (int(i*.05*SR), 0))[:int(1.3*SR)] for i, m in enumerate((84, 88, 91, 96))) * .22,
     "ding": lambda: bell(88, 1.2) * .5, "fizz": lambda: hp(_r.normal(0,1,int(1.1*SR)),3500)*np.exp(-T(1.1)*3)*(.3+.7*_r.random(int(1.1*SR)))*.3,
     "shutter": lambda: np.r_[sfx("tick"), np.zeros(int(.04*SR)), sfx("tick")], "stamp": lambda: np.r_[kick(.3, 60)] + np.pad(clap()*.6, (0, int(.3*SR)-int(.22*SR)))[:int(.3*SR)]}[k]()

MOOD = {  # bpm, akord, gaya
 "oud":  (84, [[50,57,62,65],[46,53,58,62],[48,55,60,63],[45,52,57,61]], "oud"),
 "ceria":(112,[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]], "ceria"),
 "lofi": (86, [[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]], "lofi"),
 "tek":  (120,[[45,52,57,60],[41,48,53,57],[48,55,60,64],[43,50,55,59]], "tek"),
 "raya": (124,[[57,62,65,69],[55,60,64,67],[53,58,62,65],[57,61,64,69]], "raya"),
}
def muzik(mood, tot):
    bpm, ch, g = MOOD[mood]; b = 60 / bpm; N = int((tot + 6) * SR); m = np.zeros(N)
    def put(t, x, v):
        i = int(t * SR)
        if 0 <= i < N: x = x[:N - i]; m[i:i+len(x)] += x * v
    bars = int(tot / (4 * b)) + 1; sh = b * .06 if g == "lofi" else 0
    for q in range(bars):
        c = ch[q % 4]; t0 = q * 4 * b; put(t0, pad(c, 4.3 * b), .22 if g != "ceria" else .12)
        if g == "oud":
            for k, (n, v) in enumerate([(0,1),(2,.6),(3,.8),(2,.5),(1,.7),(3,.6),(2,.8),(1,.5)]): put(t0+k*b/2, pluck(c[n]+(12 if k%3 else 0), 1.5, .5), .34*v)
            for k, v in ((0,1),(1.5,.55),(2.5,.8)): put(t0+k*b, kick(.45, 62), .55*v)
            for k in (1, 3, 3.5): put(t0+k*b, clap(), .22)
        else:
            four = g in ("tek",); 
            for k in ((0,1,2,3) if four else (0, 1.5, 2) if g != "raya" else (0, .75, 1.5, 2.5)): put(t0+k*b, kick(), .62)
            for k in (1, 3): put(t0+k*b+sh, clap(), .5 if g != "lofi" else .32)
            for k in range(8): put(t0+k*b/2+(sh if k%2 else 0), hat(), .5 if k%2 else .28)
            for k in ((0,1.5,2.5) if g != "tek" else (.5,1.5,2.5,3.5)): put(t0+k*b, bass(c[0]-12 if c[0]>47 else c[0], b*.45), .2)
            pat = [0,2,1,3,2,3,1,2]; 
            for k in range(8):
                n = c[pat[k]] + 12
                if g in ("ceria",): put(t0+k*b/2, bell(n, .8), .16)
                elif g == "raya": put(t0+k*b/2, pluck(n, .8, .8), .26)
                elif g == "tek": put(t0+k*b/2, bell(n, .35), .1)
                elif k % 2 == 0: put(t0+k*b/2, bell(n-12, 1.4), .13)
    m = m[:int(tot * SR)]; return m / np.abs(m).max()
def duck(m, v, dB=20):
    e = lp(np.abs(v), 6); g = 1 - np.clip(e / (e.max() * .12), 0, 1) * (1 - 10 ** (-dB / 20)); return m * lp(np.pad(g, SR, mode="edge"), 4)[SR:-SR][:len(m)]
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

def _simpan(x, f):
    with wave.open(str(f), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype("<i2").tobytes())
def campur(t, sumber, saat, kesan, mood, keluar):
    """sumber: fail suara orang atau None. kesan: [(saat, nama bunyi, kuat)]. mood: muzik kalau MUZIK = "auto"."""
    N = int(saat*SR); v = np.zeros(N); x = np.zeros(N+4*SR); m = np.zeros(N)
    if sumber:
        q = baca(sumber)[:N]; q = lembut(q, t.LEMBUT) if getattr(t, "LEMBUT", 0) else q; v[:len(q)] = q; r = v[np.abs(v) > .01]; v *= .16/np.sqrt((r**2).mean()) if len(r) else 1
    z = getattr(t, "MUZIK", None)
    if z:
        if z == "auto": m = muzik(mood, saat)[:N]
        else: q = baca(pathlib.Path(__file__).parent/z); m = np.tile(q, N//len(q)+1)[:N]; m = m/np.abs(m).max()
        m = np.pad(m, (0, N-len(m))); m = (duck(m, v) if sumber else m*.5)*.2*np.clip((saat-T(saat)[:N])/.8, 0, 1)
    for a, n, k in kesan:
        q = sfx(n)*k; i = int(max(0, a)*SR); q = q[:max(0, len(x)-i)]; x[i:i+len(q)] += q
    _simpan(v+m+x[:N]*.26*getattr(t, "BUNYI", 1), keluar)
