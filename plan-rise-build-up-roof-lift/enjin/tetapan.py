# TETAPAN VIDEO RUMAH. Salin fail ni jadi tetapan_saya.py, kemudian ubah salinan tu sahaja.
# Semua ukuran dalam METER. x = kiri ke kanan bila berdiri depan rumah. z = belakang ke depan (nombor besar = depan).
# Titik mula (0, 0) bebas, engine letak rumah di tengah tapak sendiri. Rumah setingkat, paling besar 16 x 16 meter.
NAMA = "rumah"
LOGO = None                 # "../produk-saya/logo.png" (lutsinar, warna cerah). None = guna NAMA_BISNES
NAMA_BISNES = "NAMA BISNES ANDA"
BUTANG = "Klik link di bawah"
KAD = ("1,112 kaki persegi", "3 bilik tidur, 2 bilik air")

# ---- RUMAH
TINGGI, CERUN, CUCUR = 3.55, 32.6, .8       # tinggi dinding, cerun bumbung (darjah), cucuran atap keluar dari dinding
WARNA = dict(dinding="#fffaf0", panel="#454d57", batu="#5a5f66", pintu="#8c7a69", genting="#5c5d62")
DEPAN = 4.7                                 # z dinding paling depan. Tanah dipotong di garisan ni untuk tunjuk tapak tiang
# lantai rumah, dipecah jadi kotak: (x0, z0, x1, z1)
BLOK = [(-5.4, -5.13, -1.2, 4.7), (-1.2, -3.98, 7.45, -.48), (-1.2, -.48, 1.8, 3.3), (1.8, -.48, 6.2, 4.7)]
# dinding: (arah, kedudukan, muka luar, mula, tamat, [bukaan])
#   arah "x" = dinding melintang (kedudukan ialah z). arah "z" = dinding ke belakang (kedudukan ialah x)
#   muka luar: 1 = menghadap depan atau kanan, -1 = belakang atau kiri, 0 = dinding dalam (partition)
#   bukaan: (mula, tamat, bawah, atas, jenis)   jenis: "" tingkap | "kecil" tingkap bilik air | "gelongsor" pintu kaca | "pintu" pintu luar
#           pintu dalam: (mula, tamat, 0, 2.4, "d", buka ke arah 1/-1, engsel 1 = mula / -1 = tamat)
A, B = 2.74, .53
DINDING = [
 ("x", 4.7, 1, -5.4, -1.2, [(-4.75, -4.15, B, A, ""), (-3.75, -2.2, 0, A, "gelongsor"), (-1.85, -1.4, B, A, "")]),
 ("z", -5.4, -1, -5.13, 4.7, [(-3.87, -2.72, 1.05, A, ""), (-1.3, .8, 0, A, "gelongsor"), (1.68, 2.05, B, A, ""), (3.08, 3.45, B, A, "")]),
 ("x", -5.13, -1, -5.4, -1.2, []), ("z", -1.2, 1, -5.13, -3.98, []), ("z", -1.2, 1, 3.3, 4.7, []),
 ("x", 3.3, 1, -1.2, 1.8, [(-.73, 1.62, 0, A, "gelongsor")]), ("z", 1.8, -1, 3.3, 4.7, []),
 ("x", 4.7, 1, 1.8, 6.2, [(2.5, 3.02, B, A, ""), (4.95, 5.47, B, A, "")]), ("z", 6.2, 1, -.48, 4.7, [(-.26, .3, 2.27, A, "kecil")]),
 ("x", -.48, 1, 6.2, 7.45, []), ("z", 7.45, 1, -3.98, -.48, [(-2.72, -1.66, 1.02, A, "")]),
 ("x", -3.98, -1, -1.2, 7.45, [(-1.0, -.2, 0, A, "pintu"), (.18, 1.28, 1.05, A, ""), (2.8, 3.4, 2.2, 2.78, "kecil")]),
 # partition
 ("x", -1.7, 0, -5.4, -1.2, [(-3.65, -2.85, 0, 2.4, "d", -1, 1)]), ("z", -1.2, 0, -3.98, -1.7, []), ("z", -1.2, 0, -.27, 3.3, []), ("z", 1.8, 0, -.48, 3.3, []),
 ("z", 2.1, 0, -3.98, -1.7, []), ("x", -1.7, 0, 2.1, 3.9, [(2.25, 3.0, 0, 2.4, "d", -1, -1)]), ("z", 3.9, 0, -3.98, -.48, [(-1.5, -.65, 0, 2.4, "d", 1, -1)]),
 ("x", -.48, 0, 1.8, 6.2, [(2.0, 2.85, 0, 2.4, "d", 1, -1), (5.3, 6.02, 0, 2.4, "d", 1, -1)]), ("z", 3.9, 0, -.48, 1.2, []), ("x", 1.2, 0, 3.9, 6.2, [])]
# bilik: (nama, jenis, [kotak lantai], kedudukan nama atau None)   jenis: "tidur" | "air" | "lain".   "|" dalam nama = baris baru
BILIK = [("Ruang tamu", "lain", [(-5.4, -1.7, -1.2, 4.7)], (-3.45, .2)), ("Ruang|makan", "lain", [(-1.2, -.48, 1.8, 3.3)], (.3, 2.0)), ("Dapur", "lain", [(-1.2, -3.98, 2.1, -.48)], (.45, -2.6)),
 ("Bilik 3", "tidur", [(-5.4, -5.13, -1.2, -1.7)], (-3.3, -3.4)), ("Bilik|utama", "tidur", [(3.9, -3.98, 7.45, -.48)], (5.75, -2.3)), ("Bilik 2", "tidur", [(1.8, 1.2, 6.2, 4.7), (1.8, -.48, 3.9, 1.36)], (4.0, 3.0)),
 ("Bilik|air 1", "air", [(2.1, -3.98, 3.9, -1.7)], (3.0, -2.6)), ("Bilik|air 2", "air", [(3.9, -.48, 6.2, 1.2)], (5.05, .5))]
# bumbung dua cerun. rabung "z" = rabung dari belakang ke depan, "x" = melintang. tengah = kedudukan rabung, separuh = separuh lebar dinding di bawahnya
#   mula, tamat = hujung bumbung. dinding_mula, dinding_tamat = kedudukan dinding layar yang nampak dari luar (buang kalau hujung tu masuk dalam bumbung lain)
#   pilihan: tutup (dinding layar di dua hujung), rabung_penuh, layar (penutup kecil di belakang), cucur (bahagian papan tepi yang tak disorok), potong (nx, nz, c)
BUMBUNG = [dict(rabung="z", tengah=-3.3, separuh=2.1, mula=-5.95, tamat=9.2, dinding_mula=-5.13, dinding_tamat=8.2, rabung_penuh=True),
 dict(rabung="x", tengah=-2.23, separuh=1.75, mula=3.9, tamat=8.3, dinding_tamat=7.45), dict(rabung="x", tengah=-.34, separuh=3.64, mula=-2.3, tamat=3.9, tutup=True, cucur=(-1.3, 1.9)),
 dict(rabung="z", tengah=4.0, separuh=2.2, mula=-1.7, tamat=5.51, dinding_tamat=4.7, layar=True, potong=(-.85, 1, 5.68)), dict(rabung="x", tengah=-.25, separuh=1.5, mula=-7.6, tamat=-3.3, dinding_mula=-6.75)]
# anjung bertiang: (x0, z0, x1, z1, sisi rumah yang dia keluar, lebar tiang)   sisi: "depan" | "kiri" | "kanan"
ANJUNG = [(-5.4, 4.7, -1.2, 8.2, "depan", .52), (-6.75, -1.75, -5.4, 1.25, "kiri", .42)]
# laluan dan tempat kereta: (x0, z0, x1, z1, tinggi). Tinggi boleh dibuang. Lantai antara dinding dan longkang dibuat sendiri
LANTAI_LUAR = [(-6.7, 8.4, 2.3, 20.4), (-1.2, 3.4, 1.8, 12.4), (-10.3, -2.4, -6.7, 2.2), (-1.1, 3.3, 1.7, 4.4, .2), (-6.75, -1.75, -5.25, 1.25, .22)]
# panel hiasan dinding luar: (arah, kedudukan, muka, mula, tamat, bawah, atas, jenis, jarak garisan, bingkai kiri, bingkai kanan)   jenis: "gelap" | "batu" | "pintu"
C = 2.76
PANEL = [("x", 4.7, 1, 3.24, 4.72, .1, 3.42, "batu", .14), ("x", 4.7, 1, 1.8, 2.36, B, C, "gelap", .4, 0), ("x", 4.7, 1, 5.64, 6.3, B, C, "gelap", .4, 1, 0),
 ("z", 6.2, 1, 3.16, 4.8, B, C, "gelap", .4, 1, 0), ("z", 7.45, 1, -1.36, -.48, B, C, "gelap", .4, 1, 0), ("z", 7.45, 1, -4.08, -2.95, B, C, "gelap", .4, 0, 1), ("z", 1.8, -1, 3.16, 4.8, B, C, "gelap", .4, 1, 0),
 ("x", -5.13, -1, -4.2, -2.38, .1, 3.43, "gelap"), ("x", -3.98, -1, 6.6, 7.55, B, C, "gelap", .4, 1, 0), ("x", -.48, 1, 6.25, 7.55, B, C, "gelap", .4, 0, 0)]
# perabot: (jenis, x0, z0, x1, z1, sisi yang kena dinding)   sisi: "atas" belakang | "bawah" depan | "kiri" | "kanan"
#   jenis: katil almari meja meja_kopi meja_sisi karpet sofa tv meja_makan kabinet peti_ais tandas sinki pokok
PERABOT = [("karpet", 4.35, -3.4, 6.75, -1.5), ("katil", 4.75, -3.82, 6.35, -1.85, "atas"), ("meja_sisi", 4.28, -3.8, 4.66, -3.42), ("meja_sisi", 6.44, -3.8, 6.82, -3.42), ("meja", 6.5, -1.15, 7.3, -.62),
 ("karpet", 2.4, 2.0, 4.35, 4.2), ("katil", 1.98, 2.3, 4.05, 3.95, "kiri"), ("almari", 5.5, 2.3, 6.08, 4.5, "kanan"), ("katil", -5.24, -4.98, -3.25, -4.0, "kiri"), ("almari", -1.87, -4.3, -1.33, -2.3, "kanan"), ("meja", -5.2, -2.55, -4.2, -1.95),
 ("karpet", -4.6, .75, -2.35, 3.75), ("sofa", -5.25, 1.0, -4.42, 3.5, "kiri"), ("meja_kopi", -3.95, 1.7, -3.3, 2.8), ("tv", -1.75, 1.0, -1.33, 3.3, "kanan"), ("pokok", -1.95, 3.72, -1.55, 4.1),
 ("meja_makan", -.55, .65, 1.15, 1.55), ("kabinet", -.02, -3.88, 1.97, -3.3, "atas"), ("peti_ais", -1.07, -2.72, -.44, -1.87, "kiri"),
 ("tandas", 2.3, -3.9, 2.7, -3.15, "atas"), ("sinki", 3.33, -3.86, 3.79, -3.46), ("tandas", 4.1, .43, 4.5, 1.12, "bawah"), ("sinki", 5.55, .7, 6.05, 1.08)]
POKOK = [(2.4, 6.6, .42), (3.2, 6.75, .4), (4.0, 6.6, .44), (4.8, 6.75, .4), (5.6, 6.6, .44), (6.4, 6.7, .4), (-7.15, 3.1, .42), (-7.2, 4.0, .44), (-7.15, 4.9, .4), (-7.2, 5.8, .42), (-7.15, 6.7, .4), (-7.15, -3.6, .44), (9.25, -2.4, .4)]   # pokok renek: (x, z, besar)

# ---- PAIP DAN WAYAR
TITIK_AIR = [(.72, -3.6), (2.5, -3.55), (3.55, -3.7), (4.3, .8), (5.8, .88)]   # sinki, tandas, pancuran. Paip buangan dan paip air dikira dari sini
FIUS = (-1.2, 2.55)                         # kotak fius, atas satu dinding
SUIS = None                                 # None = satu suis atau soket setiap dinding. Atau senarai (x, z, muka x, muka z, tinggi)
PAIP_DINDING = None                         # paip dalam dinding: senarai laluan [(x, tinggi, z), ...]. None = tiada

# ---- PLAN ATAS KERTAS
SKALA_PLAN = .909                           # darab ukuran yang ditulis atas plan. Rumah sendiri: 1
TAJUK_PLAN = "Plan lantai"

# ---- TULISAN. Buang satu baris kalau tak nak tunjuk. Nombor mesti ikut lukisan jurutera atau spesifikasi sebenar
LABEL = {
 "pancang": ("Pancang dan tali", "Tanda tempat setiap dinding"), "lubang": ("Lubang tapak tiang", "1.4 meter ke dalam"), "besi_tapak": ("Besi tetulang", "Tahan tarikan dalam konkrit"),
 "konkrit_tapak": ("Konkrit tapak tiang", "1.1 x 1.1 meter, agih berat ke tanah"), "rasuk_bawah": ("Rasuk bawah", "Ikat semua tapak tiang"), "paip_buangan": ("Paip buangan", "110 mm, masuk sebelum konkrit"),
 "septik": ("Tangki septik", "Sisa tandas mendap dan terurai di sini"), "paip_air": ("Paip air", "Ke dapur dan bilik air"), "plastik": ("Plastik kalis lembap", "Halang air tanah naik ke lantai"), "brc": ("Besi BRC", "Kawal retak lantai"),
 "lantai": ("Konkrit lantai", "Tebal 100 mm"), "tiang": ("Tiang", "Bawa berat bumbung ke tapak"), "rasuk_atas": ("Rasuk atas", "Ikat semua tiang"), "wayar": ("Wayar elektrik", "Turun ke suis dan soket"),
 "plaster": ("Plaster", "Tutup alur, ratakan dinding"), "kekuda": ("Kekuda besi", "Rangka yang pikul genting"), "tangki": ("Tangki air", "Simpan air untuk semua paip rumah"), "penebat": ("Penebat haba", "Pantul panas sebelum masuk rumah"),
 "genting": ("Genting", "Cerun 33 darjah, air hujan terus turun"), "longkang": ("Longkang", "Tadah air bumbung, alir keluar tapak")}
TITIK = {}                                  # alihkan hujung garisan kalau tersasar: {"longkang": (x, tinggi, z)}

# ---- SUARA. None = tanpa narrator, engine guna rentak sendiri
SUARA = "bahan/narrator.mp3"
# setiap ayat: (mula dalam video, mula dalam rakaman, tamat dalam rakaman). Dapatkan masa ayat: python enjin/buat.py ayat produk-saya/suara.mp3
AYAT = [(1.4, 0, 3.12), (4.75, 3.34, 5.42), (7.6, 5.62, 8.52), (10.9, 8.66, 10.8), (14.5, 11.0, 14.88), (20.6, 15.04, 16.86), (28.0, 17.12, 18.86), (31.0, 52.0, 54.58), (33.8, 54.92, 56.68), (37.6, 19.08, 22.1), (42.3, 22.26, 24.1), (44.4, 24.32, 27.22), (48.1, 27.36, 32.92), (57.5, 33.06, 36.5),
 (66.3, 57.0, 59.18), (68.65, 59.49, 61.7), (71.1, 36.78, 39.4), (74.0, 39.56, 41.16), (76.9, 62.1, 65.3), (80.25, 65.6, 67.05), (84.2, 41.38, 42.86), (86.0, 42.98, 44.62), (91.4, 44.82, 47.04), (97.1, 48.58, 51.05)]
# padankan video dengan animation: (saat video, saat animation). Baris mesti naik. Jarak lebih besar di kiri = bahagian tu lebih perlahan
MASA = [(0, 0), (4.6, 4.1),                 # 0 plan atas meja, 4.1 bilik menyala
 (7.0, 6.3), (10.2, 9.0),                   # 6.3 kertas jadi tanah, 9.0 pancang dan tali
 (13.0, 10.9), (14.8, 12.3), (17.6, 14.0), (19.6, 15.3), (23.0, 17.9),   # 12.3 korek, 14 besi, 15.3 konkrit tapak, 17.9 timbus
 (24.7, 19.5), (26.8, 21.4), (28.4, 22.5),  # 20.2 rasuk bawah, 22.4 paip buangan
 (30.5, 23.9), (34.8, 27.3),                # 24 tangki septik ditanam, 27.3 paip air
 (37.3, 29.3), (38.8, 30.2), (41.0, 31.8),  # 28.4 plastik, 29.4 besi BRC, 30.2 konkrit lantai
 (42.4, 32.7), (47.2, 36.5), (53.0, 41.8),  # 33 tiang, 34.7 rasuk atas, 36.5 bata naik
 (55.2, 44.2), (56.9, 44.8), (61.0, 48.9), (63.4, 51.2),   # 40 nama bilik, 44.6 wayar, 49 plaster
 (66.4, 53.7), (70.2, 57.1),                # 51.4 kekuda, 53.9 tangki air
 (72.8, 58.6), (75.2, 60.5), (76.8, 61.8),  # 57.3 penebat, 58.6 genting, 60 cat dan tingkap
 (80.6, 63.5), (82.2, 64.6),                # 61.9 longkang, 63 laman
 (84.6, 67.0), (88.8, 71.4), (91.4, 74.0),  # 64.5 bumbung terangkat, 67 nampak dalam rumah, 71.5 bumbung turun
 (95.0, 77.4), (97.4, 78.6), (101.6, 82.8)] # 74 senja, 77.6 logo, 78.6 butang
KEMASAN = dict(gred=1, aberration=1, butir=1)   # color grade, warna pecah nipis di tepi, butiran filem. 0 = tiada
KAMERA = []                                 # ganti satu titik kamera: (nombor titik, [saat, x, y, z, pandang x, y, z, sudut kanta, bukaan]). Senarai titik ditulis oleh "semak"
