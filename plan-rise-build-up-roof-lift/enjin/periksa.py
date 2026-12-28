# Semak rumah sebelum pengguna tengok: dinding sebaris, pintu, bumbung, ruang kosong, tinggi. Jangan ubah.
def periksa(t):
    """Senarai benda yang perlu dibetulkan dalam tetapan. Kosong = rumah lulus."""
    X = []; DL = t.CUCUR; dalam = lambda r, x, z, m=0: r[0]-m <= x <= r[2]+m and r[1]-m <= z <= r[3]+m
    nama = lambda b: b[0].replace("|", " "); titik = lambda ax, p, u: (u, p) if ax == "x" else (p, u)
    bilik = lambda x, z: next((b for b in t.BILIK if any(dalam(k, x, z) for k in b[2])), None)
    grid = lambda r, n=.25: [(r[0]+n/2+i*n, r[1]+n/2+j*n) for i in range(int((r[2]-r[0])/n+.01)) for j in range(int((r[3]-r[1])/n+.01))]
    if t.TINGGI < 3.3: X.append(f"TINGGI {t.TINGGI}: rumah akan nampak rendah. Guna 3.5 ke atas, melainkan gambar sebenar memang serendah tu.")
    luar = [w for w in t.DINDING if w[2]]
    for i, a in enumerate(luar):
        for b in luar[i+1:]:
            if a[0] == b[0] and a[2] == b[2] and .02 < abs(a[1]-b[1]) < .5: X.append(f"Dinding luar '{a[0]}' pada {a[1]} dan {b[1]} hampir sebaris. Kalau dalam gambar dia segaris, guna nombor yang sama.")
    pintu = [(titik(w[0], w[1]-.3, (o[0]+o[1])/2), titik(w[0], w[1]+.3, (o[0]+o[1])/2), o, w) for w in t.DINDING for o in w[5] if o[4] in ("d", "pintu", "gelongsor")]
    for b in t.BILIK:
        if b[1] in ("tidur", "air") and not any(b in (bilik(*p), bilik(*q)) for p, q, *_ in pintu): X.append(f"{nama(b)} tiada pintu.")
    for p, q, o, w in pintu:
        if o[4] == "pintu" and w[2]:
            b = bilik(*p) or bilik(*q)
            if b and b[1] != "lain": X.append(f"Pintu luar masuk terus ke {nama(b)}. Semak plan: pintu belakang selalunya masuk ke dapur.")
        if o[4] == "d":   # ruang pintu dibuka
            s, l = o[5], o[1]-o[0]; v = sorted((w[1], w[1]+s*l*.85)); r = (o[0], v[0], o[1], v[1]) if w[0] == "x" else (v[0], o[0], v[1], o[1])
            for f in t.PERABOT:
                if f[0] != "karpet" and min(r[2], f[3])-max(r[0], f[1]) > .12 and min(r[3], f[4])-max(r[1], f[2]) > .12: X.append(f"Pintu pada {w[0]} {w[1]} ({o[0]} hingga {o[1]}) terbuka ke atas {f[0]}.")
    k = [q for r in t.BLOK for q in grid(r) if not bilik(*q)]
    if len(k)*.0625 > 3: X.append(f"Ada ruang tanpa nama bilik, kira-kira {len(k)*.0625:.1f} meter persegi dekat x {k[len(k)//2][0]:.1f}, z {k[len(k)//2][1]:.1f}. Bandingkan dengan plan. Laluan boleh dibiarkan.")
    bum = [(b["tengah"]-b["separuh"]-DL, b["mula"], b["tengah"]+b["separuh"]+DL, b["tamat"]) if b["rabung"] == "z" else (b["mula"], b["tengah"]-b["separuh"]-DL, b["tamat"], b["tengah"]+b["separuh"]+DL) for b in t.BUMBUNG]
    k = [q for r in [*t.BLOK, *[a[:4] for a in t.ANJUNG]] for q in grid(r) if not any(dalam(b, *q) for b in bum)]
    if len(k)*.0625 > .3: X.append(f"Bahagian rumah tiada bumbung, kira-kira {len(k)*.0625:.1f} meter persegi dekat x {k[len(k)//2][0]:.1f}, z {k[len(k)//2][1]:.1f}.")
    for k, n in (("longkang", "longkang"), ("septik", "tangki septik"), ("tangki", "tangki air")):
        if k not in t.LABEL: X.append(f"Label {n} dibuang. Pastikan pengguna memang kata rumah dia tiada {n}.")
    return X
