# Tukar tetapan jadi data untuk animation: tapak tiang, rasuk, paip, longkang, tulisan dan kamera dikira dari plan. Jangan ubah.
import json, math, pathlib
import numpy as np
SINI = pathlib.Path(__file__).resolve().parent; KERJA = SINI / "_kerja"; HASIL = SINI.parent / "hasil"
H1, H2, DH, TAMAT, FL = 23.9, 50.3, 3.4, 82.8, .3
S = lambda t: t + DH*(t > H1) + DH*(t > H2)
def warna(c): return int(c.lstrip("#"), 16) if isinstance(c, str) else c
def kontur(R, m):
    """Garisan luar gabungan semua kotak yang dibesarkan m meter."""
    X = sorted({round(v, 3) for r in R for v in (r[0]-m, r[2]+m)}); Z = sorted({round(v, 3) for r in R for v in (r[1]-m, r[3]+m)})
    ada = lambda i, j: 0 <= i < len(X)-1 and 0 <= j < len(Z)-1 and any(r[0]-m <= (X[i]+X[i+1])/2 <= r[2]+m and r[1]-m <= (Z[j]+Z[j+1])/2 <= r[3]+m for r in R)
    T = {}
    for i in range(len(X)-1):
        for j in range(len(Z)-1):
            if not ada(i, j): continue
            for a, b, l in (((i, j), (i+1, j), (i, j-1)), ((i+1, j), (i+1, j+1), (i+1, j)), ((i+1, j+1), (i, j+1), (i, j+1)), ((i, j+1), (i, j), (i-1, j))):
                if not ada(*l): T.setdefault(a, []).append(b)
    luar = []
    while T:
        a = min(T); p = [a]; q = T[a].pop(); T[a] or T.pop(a)
        while q != a: p.append(q); n = T[q].pop(); T[q] or T.pop(q); q = n
        p = [(X[i], Z[j]) for i, j in p]; p = [c for k, c in enumerate(p) if not ((p[k-1][0] == c[0] == p[(k+1) % len(p)][0]) or (p[k-1][1] == c[1] == p[(k+1) % len(p)][1]))]; luar.append(p)
    return max(luar, key=lambda p: abs(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p)))))
def unik(P, d):
    o = []
    for p in P:
        if all(abs(p[0]-q[0])+abs(p[1]-q[1]) > d for q in o): o.append(p)
    return o
def data(t):
    """Semua data rumah, dah dialih supaya rumah duduk di tengah tapak."""
    R = [*t.BLOK, *[a[:4] for a in t.ANJUNG]]; tp = [min(r[0] for r in R), min(r[1] for r in R), max(r[2] for r in R), max(r[3] for r in R)]
    if tp[2]-tp[0] > 16.2 or tp[3]-tp[1] > 16.2: raise SystemExit(f"Rumah {tp[2]-tp[0]:.1f} x {tp[3]-tp[1]:.1f} meter, lebih besar dari tapak 16 x 16. Semak unit: mesti meter.")
    dx, dz = round(.35-(tp[0]+tp[2])/2, 3), round(1.535-(tp[1]+tp[3])/2, 3); k4 = lambda r: [r[0]+dx, r[1]+dz, r[2]+dx, r[3]+dz, *r[4:]]
    blok, anj, luar = [[*map(k4, x)] for x in (t.BLOK, t.ANJUNG, t.LANTAI_LUAR)]; tepi = [tp[0]+dx, tp[1]+dz, tp[2]+dx, tp[3]+dz]; bt = [min(r[0] for r in blok), min(r[1] for r in blok), max(r[2] for r in blok), max(r[3] for r in blok)]
    gu, gp = (lambda ax: dx if ax == "x" else dz), (lambda ax: dz if ax == "x" else dx)
    din = [[ax, p+gp(ax), s, a+gu(ax), b+gu(ax), [[o[0]+gu(ax), o[1]+gu(ax), *o[2:]] for o in O]] for ax, p, s, a, b, O in t.DINDING]
    for ax, p, s, a, b, O in din:
        for o in O:
            if o[0] < a-.01 or o[1] > b+.01: raise SystemExit(f"Bukaan {o[:2]} terkeluar dari dinding {ax} pada {p:.2f}.")
    ZF = t.DEPAN+dz; WT = FL+t.TINGGI; PT = math.tan(math.radians(t.CERUN)); EY = WT-t.CUCUR*PT
    if not any(w[0] == "x" and abs(w[1]-ZF) < .02 for w in din): raise SystemExit("DEPAN mesti sama dengan z satu dinding melintang di depan rumah.")
    hj = lambda W: [q for ax, p, s, a, b, O in W for q in ([(a, p), (b, p)] if ax == "x" else [(p, a), (p, b)])]
    # tapak tiang: hujung setiap dinding luar, baris depan dulu
    luarn = [w for w in din if w[2]]; dpn = unik([q for w in luarn if w[0] == "x" and abs(w[1]-ZF) < .02 for q in ([(w[3], ZF), (w[4], ZF)] + ([((w[3]+w[4])/2, ZF)] if w[4]-w[3] > 6 else []))], 1.7)
    lain = [q for q in unik([*dpn, *hj(luarn), *[(w[1] if w[0] == "z" else (w[3]+w[4])/2, (w[3]+w[4])/2 if w[0] == "z" else w[1]) for w in luarn if w[4]-w[3] > 5.5], *hj([w for w in din if not w[2]])], 1.9) if q not in dpn and q[1] < ZF-1.6]
    # bumbung
    B = []
    for b in t.BUMBUNG:
        z = b["rabung"] == "z"; g1, g2 = (dz, dx) if z else (dx, dz); r = dict(ax=b["rabung"], c=b["tengah"]+g2, h=b["separuh"], a=b["mula"]+g1, b=b["tamat"]+g1)
        if "dinding_mula" in b: r["ea"] = b["dinding_mula"]+g1
        if "dinding_tamat" in b: r["eb"] = b["dinding_tamat"]+g1
        r.update(tutup=int(b.get("tutup", 0)), rabung=int(b.get("rabung_penuh", 0)), layar=int(b.get("layar", 0)))
        if b.get("cucur"): r["cucur"] = [b["cucur"][0]+g1, b["cucur"][1]+g1]
        if b.get("potong"): n = b["potong"]; r["potong"] = [n[0], n[1], n[2]-n[0]*dx-n[1]*dz]
        B.append(r)
    atas = max(B, key=lambda r: r["h"]); m = (max(atas["a"], bt[0 if atas["ax"] == "x" else 1])+min(atas["b"], bt[2 if atas["ax"] == "x" else 3]))/2; tangki = [m, atas["c"]] if atas["ax"] == "x" else [atas["c"], m]
    if (atas["h"]+t.CUCUR)*PT+EY < WT+1.75: raise SystemExit("Bumbung terlalu rendah untuk tangki air. Semak CERUN dan 'separuh'.")
    # paip: setiap titik air turun ke paip utama di belakang rumah, terus ke tangki septik
    air = [[x+dx, z+dz] for x, z in t.TITIK_AIR]; zc = min([b[1] for b in blok for x, z in air if b[0] <= x <= b[2] and b[1] <= z <= b[3]] or [bt[1]])-.52; xr = bt[2]+.35; sep = [xr+3.1, zc]; y = .14
    kiri = min(air)[0]; kn = max(air, key=lambda q: q[0]); belah = [[[x, .75 if i % 2 else .42, z], [x, y, z], [x, y, zc]] for i, (x, z) in enumerate(air)]
    buang = [[[kiri, y, zc], [xr, y, zc], [xr, -.5, zc], [sep[0]-.7, -.5, zc]], *belah]; bekal = [[[xr-.35, y, zc+.7], [xr-.35, y+.02, zc+.25], [x+.3, y+.02, zc+.25], [x+.3, y+.02, z], [x+.3, .8, z]] for x, z in air]
    # longkang keliling, bawah cucuran atap
    lk = [list(p) for p in kontur([*blok, *anj], 1.05 if t.CUCUR > .5 else .9)]; xk = max(p[0] for p in lk); kel = [xk, min(p[1] for p in lk if p[0] == xk)]; jr = []
    for i, p in enumerate(lk):
        q = lk[(i+1) % len(lk)]; ax = "x" if p[1] == q[1] else "z"; c, a, b = (p[1], *sorted((p[0], q[0]))) if ax == "x" else (p[0], *sorted((p[1], q[1])))
        for r in luar:
            u0, u1, v0, v1 = (r[0], r[2], r[1], r[3]) if ax == "x" else (r[1], r[3], r[0], r[2])
            if v0 < c < v1 and min(b-.17, u1)-max(a+.17, u0) > .3: jr.append([ax, c, max(a+.17, u0), min(b-.17, u1)])
    # anjung
    A, tiangA, rasuk = [], [], []
    for x0, z0, x1, z1, sisi, *w in anj:
        w = w[0] if w else .45; z = sisi in ("kiri", "kanan"); u0, u1 = (z0, z1) if z else (x0, x1); v0, v1 = {"depan": (z0, z1), "belakang": (z1, z0), "kanan": (x0, x1), "kiri": (x1, x0)}[sisi]; s = 1 if v1 > v0 else -1
        A.append(dict(ax="z" if z else "x", lokal=[u0, u1, v0, v1], tiang=w)); P = lambda u, v: [v, u] if z else [u, v]; vl = v1-s*w/2
        for u in (u0+w/2, u1-w/2): tiangA.append([*P(u, vl), w-.1]); rasuk.append(["x" if z else "z", u, *sorted((v0, vl)), .2])
        rasuk.append(["z" if z else "x", vl, u0+w/2, u1-w/2, .2])
    # suis: tengah setiap dinding, di muka sebelah dalam, elak bukaan
    if t.SUIS is None:
        su = []
        for i, (ax, p, s, a, b, O) in enumerate(din):
            if b-a < 1.2: continue
            for f in (.5, .3, .7, .2, .8):
                u = a+(b-a)*f
                if all(u < o[0]-.2 or u > o[1]+.2 for o in O): n = -s if s else (1 if i % 2 else -1); su.append([u, p, 0, n, 1.25 if i % 3 == 0 else .35] if ax == "x" else [p, u, n, 0, 1.25 if i % 3 == 0 else .35]); break
    else: su = [[q[0]+dx, q[1]+dz, *q[2:]] for q in t.SUIS]
    bil = []
    for n, j, K, *c in t.BILIK: K = [k4(k) for k in K]; c = c[0] if c and c[0] else None; bil.append(dict(nama=n, jenis=j, kotak=K, label=[c[0]+dx, c[1]+dz] if c else [(K[0][0]+K[0][2])/2, (K[0][1]+K[0][3])/2]))
    paip = [[[p[0]+dx, p[1]+FL, p[2]+dz] for p in L] for L in (t.PAIP_DINDING or [])]
    per = [[p[0], *k4(p[1:5]), *(p[5:] or ["atas"])] for p in t.PERABOT]
    # titik garisan tulisan
    dk = lambda L, x, z: min(L, key=lambda q: abs(q[0]-x)+abs(q[1]-z)); ft = dk(dpn, 1.5, ZF); px = sorted({w[1] for w in luarn if w[0] == "z"}); tk = max(dpn); muka = max((w for w in luarn if w[0] == "x" and abs(w[1]-ZF) < .02), key=lambda w: w[4])
    pd = max((b for b in blok), key=lambda b: (b[2]-b[0])*(b[3]-b[1])); dl = [w for w in din if not w[2]] or din; pl = min(dl, key=lambda w: abs((w[3]+w[4])/2-1)); plp = [(pl[3]+pl[4])/2, pl[1]] if pl[0] == "x" else [pl[1], (pl[3]+pl[4])/2]
    def bum(r, k, u):   # titik atas bumbung r: k = dari rabung ke tepi, u = sepanjang rabung
        W = r["h"]+t.CUCUR; a, b = r["a"]+(r["b"]-r["a"])*u, r["c"]+k*W; return [b if r["ax"] == "z" else a, EY+(1-abs(k))*W*PT+.14, a if r["ax"] == "z" else b]
    r1 = max(B, key=lambda r: (r["b"] if r["ax"] == "z" else r["c"]+r["h"])); g1 = bum(r1, .35, 1-1.4/(r1["b"]-r1["a"])) if r1["ax"] == "z" else bum(r1, .5, .5)
    k1 = min((bum(atas, k, .1*i) for i in range(1, 10) for k in (.05, .45)), key=lambda q: abs(q[0]-.3)+(0 if q[2] > atas["c"] or atas["ax"] == "z" else 1)); k2 = bum(atas, .45, min(.9, max(.1, (.9-atas["a"])/(atas["b"]-atas["a"])))) if atas["ax"] == "x" else bum(atas, .45, .6)
    lt = max(((p, lk[(i+1) % len(lk)]) for i, p in enumerate(lk) if p[0] == lk[(i+1) % len(lk)][0] and abs(p[1]-lk[(i+1) % len(lk)][1]) > 1.5), key=lambda e: e[0][0]*.6+(e[0][1]+e[1][1])/2); lt = [lt[0][0], (lt[0][1]+lt[1][1])/2]
    sw = min(su, key=lambda q: abs(q[0]-3)+abs(q[1]-.5)) if su else [0, 0, 0, 0, 1]
    pq = dk([(x, 0) for x in px], -1.2, 0)[0]
    TT = dict(pancang=[pq, .67, 1.5] if abs(pq) < 3.6 else [-1.0, .67, ZF], lubang=[ft[0], -1.35, ZF-.1], besi_tapak=[ft[0], -1.38, ZF], konkrit_tapak=[ft[0], -1.3, ZF], rasuk_bawah=[tk[0], .18, ZF-2.2], paip_buangan=[kn[0], .2, (kn[1]+zc)/2], septik=[sep[0], -.55, sep[1]], paip_air=[(kiri+xr)/2, .2, zc+.25],
        plastik=[(pd[0]+pd[2])/2, .2, (pd[1]+pd[3])/2], tiang=[tk[0], 2.4, ZF], rasuk_atas=[(muka[3]+muka[4])/2, WT-.15, ZF], wayar=[sw[0]+sw[2]*.06, 2.7, sw[1]+sw[3]*.06], plaster=[plp[0], 2.6, plp[1]], tangki=[tangki[0], 4.9, tangki[1]+.44], kekuda=k1, penebat=k2, genting=g1, longkang=[lt[0], -.1, lt[1]])
    TT["brc"] = [TT["plastik"][0], .24, TT["plastik"][2]]; TT["lantai"] = [TT["plastik"][0], .3, TT["plastik"][2]]; TT.update({k: [v[0]+dx, v[1], v[2]+dz] for k, v in t.TITIK.items()})
    J = dict(pancang=(9.2, 11, 650), lubang=(13, 14.6, 700), besi_tapak=(14.7, 16, 700), konkrit_tapak=(16.1, 18.6, 700), rasuk_bawah=(20.9, 22.2, 690), paip_buangan=(22.6, 23.8, 650), paip_air=(23.95, 25, 650), plastik=(25.1, 25.95, 690), brc=(26.05, 27, 690), lantai=(27.1, 28.4, 690), tiang=(29.6, 31.2, 690), rasuk_atas=(31.7, 33.2, 690), wayar=(42, 43.6, 690), plaster=(45.9, 47.5, 690), kekuda=(48.7, 50.29, 690), penebat=(50.7, 51.9, 690), genting=(52.2, 53.9, 690), longkang=(55.1, 56.7, 690))
    if paip and "paip_dinding" in t.LABEL: J["paip_dinding"] = (43.7, 45.4, 690); TT["paip_dinding"] = paip[0][len(paip[0])//2]
    L = [[S(J[k][0]), S(J[k][1]), TT[k], 150 if J[k][2] == 700 else 44, J[k][2], *t.LABEL[k]] for k in J if k in t.LABEL] + [[24.9, 26.9, TT["septik"], 44, 690, *t.LABEL["septik"]]]*("septik" in t.LABEL) + [[54.9, 56.9, TT["tangki"], 44, 690, *t.LABEL["tangki"]]]*("tangki" in t.LABEL)
    import pelan; tb = pelan.tajuk(blok, anj)
    # kamera: titik asal untuk rumah 14 x 13 meter, dikecilkan ikut rumah. Babak dekat ikut benda yang ditunjuk
    k = min(1.12, max(.72, max((tepi[2]-tepi[0])/14.2, (tepi[3]-tepi[1])/13.33))); KM = []
    for q in KAMERA:
        s, x, yy, z, a, b, c, fov, buka, ikut = q; f = lambda p, o: o+(p-o)*k
        if ikut == "tajuk": g = [tb[0]-5.0, 0, tb[1]-7.9]
        elif ikut == "potong": g = [ft[0]-1.8 if any(.5 < ft[0]-q[0] < 3.6 for q in dpn) else ft[0]-.35, 0, ZF-4.7]
        elif ikut == "septik": g = [sep[0]-10.9, 0, sep[1]+4.5]
        elif ikut == "tangki": g = [tangki[0]-.8, 0, tangki[1]+.34]
        elif ikut == "longkang": g = [lt[0]-7.25, 0, lt[1]-2.6]
        else: g = None
        KM.append([s, x+g[0], yy, z+g[2], a+g[0], b, c+g[2], fov, buka] if g else [s, f(x, .35), yy*k, f(z, 1.5), f(a, .35), f(b, 1.0) if b > 1 else b, f(c, 1.5), fov, buka])
    for i, v in t.KAMERA: KM[i] = list(v)
    lam = [[(b["kotak"][0][0]+b["kotak"][0][2])/2, 2.7, (b["kotak"][0][1]+b["kotak"][0][3])/2, 15, 7.5] for b in bil if b["jenis"] != "air"][:5]+[[(a[0]+a[2])/2, 3.1, (a[1]+a[3])/2, 14, 8] for a in anj][:2]
    sel = lambda r, m: [r[0]-m, r[2]+m, r[1]-m, r[3]+m]
    return dict(TINGGI=t.TINGGI, CERUN=t.CERUN, CUCUR=t.CUCUR, WARNA={k: warna(v) for k, v in t.WARNA.items()}, DEPAN=ZF, BLOK=blok, DINDING=din, BUMBUNG=B, BILIK=bil, ANJUNG=A, LANTAI_LUAR=luar, PANEL=[[q[0], q[1]+gp(q[0]), q[2], q[3]+gu(q[0]), q[4]+gu(q[0]), *q[5:]] for q in t.PANEL],
        PERABOT=per, POKOK=[[x+dx, z+dz, r] for x, z, r in t.POKOK] or [[60, 60, .1]], KT=[*[sel(b, .85) for b in blok+[a[:4] for a in anj]], *[sel(r, .05) for r in luar]], TAPAK_TIANG=[*map(list, dpn), *map(list, lain)][:18], TAPAK_DEPAN=len(dpn), LONGKANG=lk, KELUAR=kel, SEPTIK=sep, PARIT=xr-.2, JERIJI=jr, TANGKI=tangki,
        PANCANG=dict(x=[q[0] for q in unik([(x, 0) for x in px], .7)], z=[q[0] for q in unik([(z, 0) for z in sorted({w[1] for w in luarn if w[0] == "x"})], .7)], tepi=[bt[0]-1.4, bt[1]-1.3, bt[2]+1.25, bt[3]+1.3]), PAIP_BUANGAN=buang, PAIP_AIR=bekal, PAIP_DINDING=paip, TIANG=unik([[*q] for q in hj(din)], .3), TIANG_ANJUNG=tiangA, RASUK_ANJUNG=rasuk,
        FIUS=[t.FIUS[0]+dx, t.FIUS[1]+dz], SUIS=su, LAMPU=lam, LAMPU_ANJUNG=[[a[0]+(a[2]-a[0])*u, a[1]+(a[3]-a[1])*.5] for a in anj for u in (.28, .72)], SILING=[*blok, *[a[:4] for a in anj]], TEPI=bt, LABEL=L, KAMERA=KM, KEMASAN=t.KEMASAN)
KAMERA = [[0,5.1,9.5,11.6,5.0,.4,7.9,42,.10,"tajuk"],[1.7,4.2,11.5,11.5,4.0,.4,6.2,42,.10,""],[3.4,.6,20,8.5,.4,.4,1.6,42,.10,""],[5.0,0,39,9.6,0,.4,1.3,42,.06,""],[6.6,.1,36,10.5,.1,.4,1.3,42,.05,""],[9.0,2.2,23,19.5,.6,0,1.0,42,.04,""],[11.2,3.4,12,21,1.4,-.2,3.2,42,.035,"potong"],[13.2,1.7,3.0,15.4,.35,-.02,4.7,42,.035,"potong"],[18.2,.5,2.1,14.4,.30,-.02,4.7,42,.035,"potong"],
 [20.4,6,17,22,.8,0,.8,42,.035,""],[22.6,7.6,15,11.5,3.7,0,-1.5,42,.035,""],[23.6,7.4,15,11.4,3.8,0,-1.6,42,.035,""],[25.0,14.6,8.6,4.0,9.9,-.6,-3.9,42,.035,"septik"],[26.9,14.0,8.1,3.3,9.9,-.6,-3.9,42,.035,"septik"],[28.2,6.8,15,11,3.7,0,-1.4,42,.035,""],[30.6,5,24,20,.7,0,.9,42,.035,""],[32.8,11.5,10.5,26,.4,1.3,1.0,42,.035,""],[35.8,16,10,22.5,.6,1.5,.8,42,.035,""],
 [38.4,11,19,23,.6,1,.9,42,.035,""],[41.6,2.2,32,15,.6,.5,1.0,42,.035,""],[44.4,1.6,32,14,.7,.5,1.0,42,.035,""],[46.8,6.4,17,11.5,3.4,1.2,-.7,42,.035,""],[49.0,5.6,17,12,3.2,1.2,-.6,42,.035,""],[51.0,9,16,21,1,1.6,.6,42,.035,""],[53.6,16,15,28,.5,2.7,1.0,42,.035,""],[55.0,8.6,11.6,11.0,.7,4.0,.1,42,.035,"tangki"],[56.8,7.8,11.2,10.6,.7,4.0,.1,42,.035,"tangki"],[58.3,13.5,14.5,27,.4,2.8,1.0,42,.035,""],
 [60.0,3,16,36,.2,2.7,1.2,42,.035,""],[61.9,13.6,11.4,11.2,6.1,.4,2.3,42,.035,"longkang"],[63.3,13.0,11.8,12.4,5.9,.4,2.4,42,.035,"longkang"],[64.8,5,17,30,1.2,1.4,1.6,42,.035,""],[66.3,1.5,29,20,.7,1,1.3,42,.035,""],[68.4,.5,38.5,13.6,.75,.5,1.4,42,.035,""],[71.6,.9,37.5,14,.75,.5,1.4,42,.035,""],[74.4,12,12,35,.3,2.4,1.4,42,.035,""],[77.4,20,3.0,46,-.3,3.5,1.6,42,.035,""],[82.8,18.6,2.2,43.8,-.25,3.7,1.6,42,.035,""]]
RENTAK = [(13,18.7,1.3),(20.9,28.4,1.65),(28.4,33.2,1.3),(33.2,41.5,.92),(41.5,48,1.2),(48,50.3,1.35),(50.3001,54.2,1.35),(54.9,56.8,1.7)]
class masa:
    """video(s): saat animation ke saat video. cerita(s): sebaliknya."""
    def __init__(m, t, fps=30):
        if t.SUARA:
            for (a, b), (c, d) in zip(t.MASA, t.MASA[1:]):
                if c <= a or d <= b: raise SystemExit(f"MASA mesti naik: {(a, b)} kemudian {(c, d)}.")
            m.DUR = float(t.MASA[-1][0]); m._v = np.arange(0, m.DUR+.005, .01); g = np.exp(-.5*(np.arange(-90, 91)/28)**2); g /= g.sum()
            f = np.interp(np.arange(-90, len(m._v)+90)*.01, *zip(*t.MASA)); a = np.arange(-90, 0)*.01; f[:90] = a*t.MASA[1][1]/t.MASA[1][0]; f[-90:] = t.MASA[-1][1]+np.arange(1, 91)*.01; m._f = np.clip(np.convolve(f, g, "valid")[:len(m._v)], 0, TAMAT)
        else:
            s = np.arange(0, TAMAT+.0001, .01); r = np.ones_like(s)
            for a, b, k in RENTAK: r[(s >= S(a)) & (s < S(b))] = k
            for a in (23.9, 53.7): r[(s >= a) & (s < a+3.4)] = 1.15
            g = np.exp(-.5*(np.arange(-90, 91)/30)**2); r = np.convolve(np.pad(r, 90, mode="edge"), g/g.sum(), "valid"); m._v = np.concatenate([[0], np.cumsum(r[:-1]*.01)]); m._f = s; m.DUR = int(m._v[-1]*fps)/fps
    def cerita(m, s): return float(np.interp(s, m._v, m._f))
    def video(m, s): return float(np.interp(s, m._f, m._v))
def halaman(t):
    import pelan
    KERJA.mkdir(exist_ok=True); T = data(t); T["KERTAS"] = pelan.lukis(t, T, KERJA / f"plan-{t.NAMA}.jpg").as_uri(); lg = ""
    if t.LOGO:
        f = (SINI / t.LOGO).resolve()
        if not f.exists(): raise SystemExit(f"Logo tiada: {t.LOGO}")
        lg = f'<img src="{f.as_uri()}">'
    else: lg = f'<b>{t.NAMA_BISNES}</b>'
    h = (SINI / "halaman.html").read_text(encoding="utf-8")
    for a, b in (("/*TETAPAN*/", json.dumps(T, ensure_ascii=False).replace("</", "<\\/")), ("<!--KAD1-->", t.KAD[0]), ("<!--KAD2-->", t.KAD[1]), ("<!--LOGO-->", lg), ("<!--BUTANG-->", t.BUTANG)): h = h.replace(a, b)
    f = KERJA / f"{t.NAMA}.html"; f.write_text(h, encoding="utf-8"); return f, masa(t)
def saat(t):
    m = masa(t); return sorted(m.video(x) for x in (1, 5.5, 7.5, 10, 14, 15.5, 17.5, 21.5, 23.4, 26, 28, 29.8, 31, 34.2, 36, 40, 43.5, 46.5, 50.3, 53.4, 56, 58, 60, 63, 65, 68.5, 70, 76, 80.5))
