# JENTERA JAM AUTOMATIK, ikut dokumen teknikal rasmi ETA 2824-2 (CT 2824-2, 06.10.2022): senarai bahagian, turutan pemasangan, bilangan skru setiap jambatan.
# Kedudukan setiap roda diukur dari lukisan dalam dokumen tu. Bilangan gigi tiada dalam dokumen, jadi dipilih supaya nisbahnya betul: roda saat 1 pusingan seminit, 28,800 ayunan sejam.
# Turutan kuasa: laras spring > roda perantara > roda ketiga > roda saat (tengah) > roda pelepas > sauh > roda imbang.
# Pandangan dari muka jam, tombol di kanan. (X, Y) = kanan, atas. Ukuran: jejari jentera 1.62.
import math, numpy as np, cv2
from math import cos, sin, pi, radians, degrees, atan2, hypot
EMAS, KELULI, RODIUM, BIRU, DELIMA, KUPRUM = "#d8b066", "#c3c8cf", "#b9bcc0", "#3658a6", "#d3173f", "#c98a5a"
LARAS, ANTARA, KETIGA, SAAT, PELEPAS, SAUH, IMBANG = (.369, -.731), (-.520, -.761), (-.347, -.316), (0., 0.), (-.377, .264), (-.166, .5425), (.053, .829)

def di(p, y=0): return [p[0], y, -p[1]]
def _j(a, b): return hypot(b[0]-a[0], b[1]-a[1])
def _s(a, b): return atan2(b[1]-a[1], b[0]-a[0])
def kait(f1, r1, z1, r2, z2, b):   # sudut gear kedua supaya gigi dia masuk celah gigi gear pertama. b = arah dari gear 1 ke gear 2
    return b+pi-((f1-b)*r1+pi*r1/z1)/r2

# ---- jejari setiap pasangan gear datang dari jarak antara dua paksi
def bahagi(a, b, z1, z2): d = _j(a, b); return d*z1/(z1+z2), d*z2/(z1+z2)
Z = dict(laras=74, p_antara=12, antara=64, p_ketiga=8, ketiga=75, p_saat=10, saat=84, p_lepas=7, lepas=20)
rL, rA = bahagi(LARAS, ANTARA, Z["laras"], Z["p_antara"]); rB, rC = bahagi(ANTARA, KETIGA, Z["antara"], Z["p_ketiga"])
rD, rE = bahagi(KETIGA, SAAT, Z["ketiga"], Z["p_saat"]); rF, rG = bahagi(SAAT, PELEPAS, Z["saat"], Z["p_lepas"])
# nisbah pusingan ikut roda pelepas (+ = lawan jam dari muka jam). Roda saat ikut arah jam
nS = -Z["p_lepas"]/Z["saat"]; nK = -nS*Z["p_saat"]/Z["ketiga"]; nA = -nK*Z["p_ketiga"]/Z["antara"]; nL = -nA*Z["p_antara"]/Z["laras"]
fL = 0.; fA = kait(fL, rL, Z["laras"], rA, Z["p_antara"], _s(LARAS, ANTARA)); fB = 0.; fC = kait(fB, rB, Z["antara"], rC, Z["p_ketiga"], _s(ANTARA, KETIGA))
fD = 0.; fE = kait(fD, rD, Z["ketiga"], rE, Z["p_saat"], _s(KETIGA, SAAT)); fF = 0.; fG = kait(fF, rF, Z["saat"], rG, Z["p_lepas"], _s(SAAT, PELEPAS))
# ---- pelepas: 20 gigi, sauh pegang 3.5 gigi (31.5 darjah setiap sebelah)
HZ, SEP, KUNCI = 4, radians(31.5), radians(7)
_bp = _s(PELEPAS, SAUH); rP = _j(PELEPAS, SAUH)*cos(SEP); fP = _bp-SEP-radians(2)
def _batu(sisi):   # tempat batu delima, dari paksi sauh, dan arah jejari roda pelepas di situ
    a = _bp+sisi*SEP; return (PELEPAS[0]+rP*cos(a)-SAUH[0], PELEPAS[1]+rP*sin(a)-SAUH[1]), a
_m, _am = _batu(-1); _k, _ak = _batu(1)
SG = 1 if -_m[1]*-cos(_am)+_m[0]*-sin(_am) > 0 else -1   # arah pusingan sauh yang masukkan batu pertama ke celah gigi
_u = _s(SAUH, IMBANG); GARPU = _j(SAUH, IMBANG)-.085

# ---- bentuk jambatan dilukis sebagai topeng, kemudian jadi garisan licin
_K, _P = 1800, 500.
def _px(p): return int(round(_K/2+p[0]*_P)), int(round(_K/2-p[1]*_P))
def topeng(bulat=(), jalur=(), tolak=()):
    m = np.zeros((_K, _K), np.uint8)
    for p, r in bulat: cv2.circle(m, _px(p), int(r*_P), 255, -1, cv2.LINE_AA)
    for a, b, w in jalur: cv2.line(m, _px(a), _px(b), 255, int(w*_P), cv2.LINE_AA)
    for p, r in tolak: cv2.circle(m, _px(p), int(r*_P), 0, -1, cv2.LINE_AA)
    return m
def bingkai(m, r0=0, r1=1.56):
    g = np.zeros_like(m); cv2.circle(g, (_K//2, _K//2), int(r1*_P), 255, -1, cv2.LINE_AA); return cv2.min(m, g)
def garis(m, licin=9):
    m = cv2.GaussianBlur(m, (0, 0), licin); C, H = cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); luar, lub = [], []
    for c, h in zip(C, H[0]):
        if len(c) < 60: continue
        q = c[:, 0].astype(float); k = np.hanning(15); k /= k.sum(); q = np.stack([np.convolve(np.r_[q[-7:, i], q[:, i], q[:7, i]], k, "valid") for i in (0, 1)], 1); n = max(24, len(q)//14); q = q[np.linspace(0, len(q)-1, n, endpoint=False).astype(int)]
        q = [[round((x-_K/2)/_P, 4), round((_K/2-y)/_P, 4)] for x, y in q]; (luar if h[3] < 0 else lub).append(q)
    return max(luar, key=len), lub
def plat(m, tebal, y, warna=RODIUM, kemas="perlage", licin=9): l, b = garis(m, licin); return dict(bentuk="kontur", titik=l, lubang_lain=b, tebal=tebal, bucu=.008, warna=warna, kemas=kemas, di=[0, y, 0])
def delima(p, y, r=.055): return [dict(bentuk="cincin", jejari=r, dalam=r*.28, tebal=.03, warna=DELIMA, kemas="batu", di=di(p, y)), dict(bentuk="cincin", jejari=r*1.32, dalam=r, tebal=.024, warna=EMAS, kemas="logam", di=di(p, y))]
def skru(p, y, r=.075, kepala=.05, panjang=.17, atas=False, warna=BIRU, putar=0): return dict(bentuk="skru", jejari=r, kepala=kepala, panjang=panjang, warna=warna, kemas="logam", di=di(p, y), pusing=[0 if atas else 180, putar, 0])

rad = lambda a: round(degrees(a), 3)
def roda(p, y, r, z, n, f, tebal=.028, ruji=5, warna=EMAS, **k): return dict(bentuk="roda", jejari=r, gigi=z, tebal=tebal, ruji=ruji, warna=warna, kemas="logam", di=di(p, y), fasa=rad(f), gerak="detak", nisbah=n, **k)
def pinion(p, y, r, z, n, f, tebal): return roda(p, y, r, z, n, f, tebal, 0, KELULI)
def paksi(p, a, b, r=.022): return dict(bentuk="silinder", jejari=r, tebal=b-a, warna=KELULI, kemas="logam", di=di(p, (a+b)/2))

# ================= laras spring (barrel): pusat di paksi laras
def laras():
    d = rL-.075; g = dict(gerak="detak", nisbah=nL, di=[0, 0, 0])
    return [dict(bentuk="roda", jejari=rL, gigi=Z["laras"], tebal=.04, ruji=0, lubang=d-.03, warna=EMAS, kemas="logam", fasa=rad(fL), alih=[0, .07, 0], **g),
      dict(bentuk="cincin", jejari=d, dalam=d-.03, tebal=.19, warna=EMAS, kemas="berus", alih=[0, 0, 0], **g), dict(bentuk="cincin", jejari=d, dalam=.1, tebal=.025, warna=EMAS, kemas="cat", alih=[0, -.085, 0], **g),
      dict(bentuk="pita", dalam=.115, jejari=d-.036, lilitan=9, tebal=.008, tinggi=.13, pegas="kunci", arah=-1, warna="#aeb9c9", kemas="logam", di=[0, 0, 0]),
      dict(bentuk="kontur", titik=[[.105*cos(a), .105*sin(a)] if a < 5.9 else [.122*cos(a), .122*sin(a)] for a in np.linspace(0, 2*pi, 40, endpoint=False)], tebal=.2, bucu=.01, warna=KELULI, kemas="logam", di=[0, 0, 0], gerak="kunci"),
      dict(bentuk="kotak", saiz=[.085, .30, .085], bulat=.01, warna=KELULI, kemas="logam", di=[0, 0, 0], gerak="kunci")]

# ================= gear, pelepas, sauh, roda imbang, bersama jambatan yang pegang mereka
def jentera():
    o = []
    # roda perantara, ketiga, saat
    o += [roda(ANTARA, .135, rB, Z["antara"], nA, fB), pinion(ANTARA, .06, rA, Z["p_antara"], nA, fA, .11), paksi(ANTARA, -.2, .19)]
    o += [roda(KETIGA, -.115, rD, Z["ketiga"], nK, fD), pinion(KETIGA, .10, rC, Z["p_ketiga"], nK, fC, .11), paksi(KETIGA, -.2, .19)]
    o += [roda(SAAT, -.165, rF, Z["saat"], nS, fF, ruji=6), pinion(SAAT, -.10, rE, Z["p_saat"], nS, fE, .10), paksi(SAAT, -.2, .42, .018)]
    # roda pelepas
    o += [dict(bentuk="lepas", jejari=rP, gigi=Z["lepas"], tebal=.028, warna=KELULI, kemas="logam", di=di(PELEPAS, .05), fasa=rad(fP), gerak="detak", nisbah=1), pinion(PELEPAS, -.12, rG, Z["p_lepas"], 1, fG, .13), paksi(PELEPAS, -.2, .16)]
    # sauh dan dua batu delima
    g = dict(gerak="sauh", kuat=SG*KUNCI, di=di(SAUH, .05)); n = _u+pi/2
    lengan = topeng(jalur=[((0, 0), (GARPU*cos(_u), GARPU*sin(_u)), .034), ((0, 0), _m, .042), ((0, 0), _k, .042)], bulat=[((0, 0), .055), (_m, .036), (_k, .036)]); h = (GARPU*cos(_u), GARPU*sin(_u))
    for s in (-1, 1): a = (h[0]+s*.030*cos(n), h[1]+s*.030*sin(n)); cv2.line(lengan, _px(a), _px((a[0]+.04*cos(_u), a[1]+.04*sin(_u))), 255, int(.018*_P), cv2.LINE_AA)
    cv2.line(lengan, _px((h[0]-.036*cos(n), h[1]-.036*sin(n))), _px((h[0]+.036*cos(n), h[1]+.036*sin(n))), 255, int(.02*_P), cv2.LINE_AA)
    l, b = garis(lengan, 2); o.append(dict(bentuk="kontur", titik=l, lubang_lain=b, tebal=.026, bucu=.004, warna=KELULI, kemas="logam", **g))
    for (x, y), a in ((_m, _am), (_k, _ak)): o.append(dict(bentuk="kotak", saiz=[.085, .034, .03], bulat=.004, warna=DELIMA, kemas="batu", alih=[x+.012*cos(a), 0, -(y+.012*sin(a))], pusing=[0, rad(a), 0], **g))
    o.append(paksi(SAUH, -.02, .15, .016))
    # roda imbang, batu penolak, spring rambut
    A = dict(gerak="ayun", kuat=-SG*radians(270), di=di(IMBANG, -.045)); c = _u+pi
    o += [dict(bentuk="roda", jejari=.67, gigi=0, tebal=.055, ruji=3, tebal_rim=.055, tebal_ruji=.05, pusat=.09, warna=EMAS, kemas="logam", fasa=rad(c), **A), dict(bentuk="silinder", jejari=.095, tebal=.02, warna=KELULI, kemas="logam", alih=[0, .05, 0], **A),
          dict(bentuk="silinder", jejari=.014, tebal=.055, warna=DELIMA, kemas="batu", alih=[.07*cos(c), .085, -.07*sin(c)], **A), paksi(IMBANG, -.2, .16, .02),
          dict(bentuk="pita", dalam=.055, jejari=.27, lilitan=11, tebal=.0035, tinggi=.018, pegas="ayun", kuat=-SG*radians(270), warna="#4a6fc0", kemas="logam", di=di(IMBANG, -.115))]
    # jambatan: laras (3 skru), gear (2 skru), sauh (2 skru), roda imbang (1 skru)
    B = topeng(bulat=[(LARAS, .52), ((1.04, .02), .40), (SK["laras"][0], .17), (SK["laras"][1], .17), (SK["laras"][2], .17)], jalur=[(LARAS, SK["laras"][0], .5), (LARAS, SK["laras"][1], .6), ((1.04, .02), SK["laras"][1], .5)])
    T = topeng(bulat=[(SAAT, .17), (KETIGA, .2), (ANTARA, .22), (PELEPAS, .16)], jalur=[(SAAT, KETIGA, .26), (KETIGA, ANTARA, .30), (KETIGA, PELEPAS, .2), (KETIGA, (-1.1, -.45), .3)])
    T = cv2.max(T, topeng(jalur=[((1.38*cos(a), 1.38*sin(a)), (1.38*cos(a+.05), 1.38*sin(a+.05)), .36) for a in np.arange(radians(168), radians(248), .05)])); B, T = bingkai(B), bingkai(T); T = cv2.subtract(T, cv2.dilate(B, np.ones((25, 25), np.uint8)))
    I = bingkai(cv2.subtract(topeng(bulat=[(IMBANG, .2), (SK["imbang"][0], .24)], jalur=[(IMBANG, (.62, 1.05), .26), ((.62, 1.05), SK["imbang"][0], .40)]), cv2.dilate(B, np.ones((25, 25), np.uint8))))
    o += [plat(B, .07, -.245), plat(T, .07, -.245), plat(I, .06, -.235)]
    S = topeng(bulat=[(SAUH, .1), (SK["sauh"][0], .105), (SK["sauh"][1], .105)], jalur=[(SAUH, SK["sauh"][0], .13), (SAUH, SK["sauh"][1], .13)]); o.append(plat(S, .03, -.012, licin=5))
    for p in (SAAT, KETIGA, ANTARA, PELEPAS): o += delima(p, -.203)
    o += delima(IMBANG, -.198, .085)+delima(SAUH, .008, .035)
    # penggiling spring: roda racet dan roda tombol di belakang jambatan
    o += [dict(bentuk="roda", jejari=.46, gigi=60, tebal=.03, ruji=0, warna=KELULI, kemas="berus", di=di(LARAS, -.30)), dict(bentuk="roda", jejari=.24, gigi=28, tebal=.03, ruji=0, warna=KELULI, kemas="berus", di=di((1.02, -.02), -.30))]
    return o
SK = dict(laras=[(.02, -1.40), (1.33, -.52), (1.02, .33)], gear=[(-1.37, .18), (-.66, -1.22)], sauh=[(-.42, .70), (-.13, .80)], imbang=[(1.03, .98)])
def skru_jambatan(): return [skru(p, -.0 if n != "sauh" else .10, .07 if n != "sauh" else .05, putar=37*i+20) for n in SK for i, p in enumerate(SK[n])]

# ================= plat utama, dilihat dari muka jam: gear jarum jam, roda tarikh, tombol
def plat_utama(gambar_tarikh):
    m = topeng(bulat=[((0, 0), 1.62)], tolak=[((1.62*cos(a), 1.62*sin(a)), .06) for a in (radians(180), radians(62), radians(-62))]+[(IMBANG, .13), ((.62, .52), .1), ((-.95, .75), .09), ((.72, -.2), .12)])
    o = [plat(m, .08, 0, licin=4)]
    for p in (KETIGA, ANTARA, PELEPAS, SAUH): o += delima(p, .035, .05)
    o += delima(LARAS, .035, .075)+delima(IMBANG, .02, .09)
    # gear jarum: pinion minit di tengah > roda minit > roda jam (12 banding 1)
    MN = (-.30, -.255); r1, r2 = bahagi(SAAT, MN, 12, 36); r3, r4 = bahagi(SAAT, MN, 40, 10); b = _s(SAAT, MN)
    o += [roda(SAAT, .075, r1, 12, 0, 0, .07, 0, KELULI), roda(MN, .058, r2, 36, 0, kait(0, r1, 12, r2, 36, b), .025, 0), roda(SAAT, .125, r3, 40, 0, 0, .025, 4), roda(MN, .11, r4, 10, 0, kait(0, r3, 40, r4, 10, b), .07, 0, KELULI), dict(bentuk="cincin", jejari=.09, dalam=.05, tebal=.14, warna=EMAS, kemas="logam", di=[0, .17, 0]), dict(bentuk="cincin", jejari=.05, dalam=.02, tebal=.22, warna=KELULI, kemas="logam", di=[0, .18, 0])]
    # roda tarikh 31 hari dengan roda pemandu dia
    o += [dict(bentuk="cakera_lubang", jejari=1.56, dalam=1.13, gambar=gambar_tarikh, kemas="getah", di=[0, .101, 0]), dict(bentuk="roda", jejari=1.13, gigi=31, dalaman=1.56, tebal=.02, warna="#eceae2", kemas="cat", di=[0, .088, 0]), roda((-.02, .76), .075, .30, 48, 0, 0, .025, 5)]
    # pemegang: jambatan minit (1 skru), pemegang tarikh (1 skru), penahan tombol (1 skru)
    o += [plat(topeng(bulat=[(MN, .13), ((-.72, -.06), .13), ((-.42, .18), .11)], jalur=[(MN, (-.72, -.06), .16), ((-.72, -.06), (-.42, .18), .14)]), .025, .15, KELULI, "berus", 5), skru((-.72, -.06), .172, .062, .03, .08, True)]
    o += [plat(topeng(bulat=[((.52, .80), .14), ((.86, .62), .09)], jalur=[((.52, .80), (.86, .62), .13), ((.52, .8), (.30, 1.02), .07)]), .025, .125, KELULI, "berus", 5), skru((.52, .80), .147, .062, .03, .08, True)]
    o += [plat(topeng(bulat=[((.78, -.42), .17), ((.98, -.12), .08)], jalur=[((.78, -.42), (.98, -.12), .13), ((.78, -.42), (.5, -.62), .09), ((.5, -.62), (.62, -.86), .06)]), .025, .055, KELULI, "berus", 5), skru((.78, -.42), .077, .062, .03, .06, True)]
    return o

# ================= penggulung automatik: rotor, gegelang bola, dua roda pembalik, roda pengurang
def automatik():
    O_, R1 = (0., 0.), None; rh, rr = .22, .17; a = radians(-100); R1 = ((rh+rr)*cos(a), (rh+rr)*sin(a)); a2 = radians(188); R2 = (R1[0]+2*rr*cos(a2), R1[1]+2*rr*sin(a2))
    zh, zr, zb, zd = 44, 34, 18, 52; rk = .09; rd = rk*zd/zb; mx, my = (R1[0]+R2[0])/2, (R1[1]+R2[1])/2; t = math.sqrt((rk+rd)**2-rr**2); D = (mx+t*cos(a2+pi/2), my+t*sin(a2+pi/2))
    f1 = kait(0, rh, zh, rr, zr, a); f2 = kait(f1, rr, zr, rr, zr, a2); H = dict(gerak="rotor"); W = lambda p, y, r, z, n, f, gr, **k: dict(bentuk="roda", jejari=r, gigi=z, tebal=.026, warna=k.pop("warna", EMAS), kemas="logam", di=di(p, y), fasa=rad(f), gerak=gr, nisbah=n, **k)
    # rotor: pemberat berat di tepi, web nipis, hab dengan bola
    sek = lambda r0, r1, u0=0, u1=pi, n=40: [[r1*cos(u0+(u1-u0)*i/n), r1*sin(u0+(u1-u0)*i/n)] for i in range(n+1)]+[[r0*cos(u1+(u0-u1)*i/n), r0*sin(u1+(u0-u1)*i/n)] for i in range(n+1)]
    web = topeng(jalur=[((r*cos(t), r*sin(t)), (r*cos(t+.05), r*sin(t+.05)), .06) for r in np.arange(.38, 1.24, .04) for t in np.arange(0, pi-.02, .05)], bulat=[((0, 0), .42)])
    for u0, u1 in ((.35, 1.35), (1.8, 2.8)):
        for r in np.arange(.66, .98, .02): cv2.ellipse(web, (_K//2, _K//2), (int(r*_P), int(r*_P)), 0, -degrees(u1), -degrees(u0), 0, 14, cv2.LINE_AA)
    web = cv2.subtract(web, topeng(bulat=[((0, 0), .31)])); l, b = garis(web, 5)
    o = [dict(bentuk="kontur", titik=sek(1.16, 1.53), tebal=.10, bucu=.014, warna="#8c9097", kemas="berus", di=[0, -.05, 0], **H), dict(bentuk="kontur", titik=l, lubang_lain=b, tebal=.03, bucu=.006, warna=EMAS, kemas="berus", di=[0, -.045, 0], **H),
         dict(bentuk="cincin", jejari=.325, dalam=.255, tebal=.06, warna=KELULI, kemas="logam", di=[0, -.045, 0], **H), W(O_, .02, rh, zh, 1, 0, "rotor", ruji=0, lubang=.185, warna=KELULI)]
    o += [dict(bentuk="bola", jejari=.026, warna="#eef1f5", kemas="logam", di=[0, -.045, 0], alih=[.222*cos(i*2*pi/7), 0, .222*sin(i*2*pi/7)], gerak="rotor", nisbah=.45) for i in range(7)]
    o += [dict(bentuk="cincin", jejari=.19, dalam=.05, tebal=.06, warna=KELULI, kemas="berus", di=[0, -.045, 0]), skru((0, 0), -.075, .11, .03, .1, False, KELULI, 25)]
    # roda pembalik: rotor pusing ke mana pun, roda pengurang tetap satu arah
    o += [W(R1, .02, rr, zr, -zh/zr, f1, "rotor", ruji=5), W(R2, .02, rr, zr, zh/zr, f2, "rotor", ruji=5)]
    fb = 0.; fd = kait(fb, rk, zb, rd, zd, _s(R1, D)); fb2 = kait(fd, rd, zd, rk, zb, _s(D, R2))
    o += [W(R1, .055, rk, zb, zh/zr, fb, "searah", ruji=0, warna=KELULI), W(R2, .055, rk, zb, zh/zr, fb2, "searah", ruji=0, warna=KELULI), W(D, .055, rd, zd, -zh/zr*zb/zd, fd, "searah", ruji=5)]
    p = topeng(bulat=[(R1, .1), (R2, .1), (D, .1), ((-.95, -.62), .13)], jalur=[(R1, R2, .11), (R2, (-.95, -.62), .13), (D, (-.95, -.62), .11)]); o += [plat(p, .025, .098, KELULI, "berus", 5), skru((-.95, -.62), .12, .062, .03, .06, True)]
    for q in (R1, R2, D): o += delima(q, .108, .04)+[paksi(q, -.0, .1, .016)]
    # rangka yang pegang semua, dua skru
    k = topeng(bulat=[((0, 0), .27), ((-.95, -.62), .16), ((.98, .62), .17), ((-1.02, .52), .17), (D, .12)], jalur=[((0, 0), (.98, .62), .17), ((0, 0), (-1.02, .52), .17), ((0, 0), (-.95, -.62), .17), (D, (-.95, -.62), .13)]); k = cv2.subtract(k, topeng(bulat=[((0, 0), .245)]))
    o += [plat(k, .025, -.004, licin=5), skru((.98, .62), -.03, .07, .035, .1), skru((-1.02, .52), -.03, .07, .035, .1)]
    return o

def cakera_tarikh(keluar, hari=28, S=1400):   # nombor 1 hingga 31, hari yang dipilih duduk di tingkap pukul 3
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S/2; k = c/1.56; d.ellipse((0, 0, S-1, S-1), fill=(240, 238, 230, 255)); d.ellipse((c-1.13*k, c-1.13*k, c+1.13*k, c+1.13*k), fill=(0, 0, 0, 0))
    try: f = ImageFont.truetype("arialbd.ttf", int(.17*k))
    except OSError: f = ImageFont.load_default(int(.17*k))
    for h in range(1, 32):
        a = (hari-h)*2*pi/31; t = Image.new("RGBA", (200, 200), (0, 0, 0, 0)); ImageDraw.Draw(t).text((100, 100), str(h), font=f, fill=(20, 20, 20, 255), anchor="mm"); t = t.rotate(-degrees(a), Image.BICUBIC); r = 1.36*k; im.alpha_composite(t, (int(c+r*cos(a)-100), int(c+r*sin(a)-100)))
    im.save(keluar)
if __name__ == "__main__":
    import pathlib; cakera_tarikh(pathlib.Path(__file__).parent/"bahan"/"tarikh.png")
    print("jarak gear", [round(x, 3) for x in (rL, rA, rB, rC, rD, rE, rF, rG, rP)]); print("pusingan seminit", {n: round(12*v, 5) for n, v in dict(pelepas=1, saat=nS, ketiga=nK, antara=nA, laras=nL).items()}); print("arah sauh", SG)
