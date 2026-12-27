# Peta jalan sebenar (OpenStreetMap). Cari laluan dari titik mula ke titik sampai, garisan ikut jalan betul.
# python enjin/buat.py peta "2.9531,101.7718" "2.9749,101.7807" ../produk-saya/peta.json
# Lesen data: ODbL. Tulisan "© OpenStreetMap" dalam babak peta mesti kekal.
import json, math, heapq, pathlib, urllib.request, urllib.parse
SINI = pathlib.Path(__file__).parent
W = {"motorway": 95, "trunk": 80, "primary": 65, "secondary": 55, "tertiary": 45, "unclassified": 35, "residential": 28}
def buat(mula, sampai, keluar, data=None):
    a, b = ([float(x) for x in s.split(",")] for s in (mula, sampai)); jarak = math.hypot((a[0]-b[0])*110574, (a[1]-b[1])*111320*math.cos(math.radians(a[0])))
    if not 600 < jarak < 9000: raise SystemExit(f"Jarak dua titik {jarak/1000:.1f} km. Pilih jarak 1 hingga 8 km supaya nama jalan boleh dibaca.")
    tp = .013; k = f"{min(a[0],b[0])-tp:.4f},{min(a[1],b[1])-tp:.4f},{max(a[0],b[0])+tp:.4f},{max(a[1],b[1])+tp:.4f}"; jl = "|".join(W) + "|motorway_link|trunk_link|primary_link|secondary_link|tertiary_link"
    q = f'[out:json][timeout:60];(way["highway"~"^({jl})$"]({k});way["leisure"~"^(park|pitch|garden|playground)$"]({k});way["natural"="water"]({k});way["building"]({k});node["name"]["amenity"]({k}););out geom tags;'
    if data is None:
        print("Ambil data jalan dari OpenStreetMap...", flush=True); r = urllib.request.Request("https://overpass-api.de/api/interpreter", urllib.parse.urlencode({"data": q}).encode(), {"User-Agent": "glass-cards-chat-map/1.0"}); data = json.loads(urllib.request.urlopen(r, timeout=90).read())
    LA, LO = (a[0]+b[0])/2, (a[1]+b[1])/2; kx = 111320*math.cos(math.radians(LA)); P = lambda g: (round((g["lon"]-LO)*kx, 1), round((LA-g["lat"])*110574, 1)); R, A, BG, N, G = [], [], [], [], {}
    for e in data["elements"]:
        t = e.get("tags", {})
        if e["type"] == "node": N.append([t["name"], t["amenity"], *P(e)]); continue
        if "geometry" not in e: continue
        p = [P(g) for g in e["geometry"]]
        if "highway" in t:
            h = t["highway"].replace("_link", ""); l = "_link" in t["highway"]
            if h not in W: continue
            R.append((h[0] + ("l" if l else ""), t.get("name", ""), p)); satu = t.get("oneway") in ("yes", "1") or t.get("junction") == "roundabout" or h == "motorway"
            for u, v in zip(p, p[1:]):
                d = math.dist(u, v)/W[h]; G.setdefault(u, []).append((v, d)); G.setdefault(v, [])
                if not satu: G[v].append((u, d))
        elif "building" in t: BG.append(p)
        else: A.append(("air" if t.get("natural") == "water" else "taman", t.get("name", ""), p))
    if not G: raise SystemExit("Tiada jalan dijumpai di kawasan tu.")
    pt = lambda x: P(dict(lat=x[0], lon=x[1])); dekat = lambda c: sorted(G, key=lambda n: math.dist(n, c))[:40]; rt = None; akhir = set(dekat(pt(b)))
    for s in dekat(pt(a)):
        D, prev, hq, siap = {s: 0}, {}, [(0, s)], set()
        while hq:
            d, u = heapq.heappop(hq)
            if u in siap: continue
            siap.add(u)
            for v, w in G[u]:
                if d + w < D.get(v, 1e18): D[v] = d + w; prev[v] = u; heapq.heappush(hq, (d + w, v))
        c = [n for n in dekat(pt(b)) if n in siap]
        if c:
            rt = [c[0]]
            while rt[-1] != s: rt.append(prev[rt[-1]])
            rt.reverse(); break
    if not rt or len(rt) < 3: raise SystemExit("Laluan tak jumpa. Alih titik sikit ke atas jalan besar.")
    X, Y = [p[0] for p in rt], [p[1] for p in rt]; bx = (min(X)-1500, min(Y)-1700, max(X)+1500, max(Y)+1700); dl = lambda p: any(bx[0] < x < bx[2] and bx[1] < y < bx[3] for x, y in p); f = lambda p: [round(v) for c in p for v in c]
    o = dict(R=[dict(k=h, n=n, p=f(p)) for h, n, p in R if dl(p)], A=[[k, n, f(p)] for k, n, p in A if dl(p)], B=[f(p) for p in BG if dl(p)], N=[n for n in N if dl([n[2:]])], L=[v for c in rt for v in c])
    (SINI / keluar if not pathlib.Path(keluar).is_absolute() else pathlib.Path(keluar)).write_text(json.dumps(o, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"); print(f"Siap: {keluar}. Laluan {sum(math.dist(u, v) for u, v in zip(rt, rt[1:]))/1000:.1f} km, {len(R)} jalan.")
