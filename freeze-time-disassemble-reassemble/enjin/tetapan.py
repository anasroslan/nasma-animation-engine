# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: enjin kapal terbang Airbus A320neo, dengan narrator.
# Kapal lain: salin fail ni jadi tetapan_saya.py. Benda LAIN (kereta, jam, mesin, telefon): salin tetapan_jam.py jadi tetapan_saya.py.
# Masa dalam saat. Laluan fail dikira dari folder enjin.

ADEGAN = "kapal"                # "kapal" = kapal terbang dan enjin dia. "benda" = apa-apa yang anda bina daripada BAHAGIAN
NAMA = "enjin-kapal"            # nama video dalam folder hasil

# Tajuk dicat atas lantai. [ayat, warna 1 atau 2]
TAJUK = [["DALAM ENJIN", 1], ["AIRBUS A320neo", 1], ["ADA APA?", 2]]
NAMA_BENDA = "AIRBUS A320neo"   # dicat atas badan kapal
METER = dict(kuasa=260, unit="km/j")   # meter masa benda bergerak pergi

# WARNA. Engine semak kontra tulisan dengan latar, dan laraskan kalau tak jelas
WARNA = dict(tajuk="#f3f3ee", tajuk2="#ffc83d", tulisan="#ffffff", nombor="#ffc83d", siap="#5dff9a",
             gelap="#262d35", sorot="#3aa0ff", badan="#f2f4f6", aksen="#0f8f86", nama_benda="#0f5f74", lantai="#3d4046")

# JADUAL masa: (saat cerita, saat video). Saat cerita kekal; panjangkan saat video supaya babak menunggu narrator habis cakap.
#   0-4 kapal masuk | 4-6 masa beku | 7-11.4 enjin terbuka | 12.6-16.7 kipas | 18-21.9 pemampat | 22.7-26.8 ruang bakar
#   27.4-29.2 turbin depan | 29.6-31.9 turbin belakang | 31.9-35.3 bercantum | 36.6-39.4 berlepas | 42 tamat
JADUAL = [(0, 0), (2.2, 1.7), (4, 4.6), (6, 7.6), (6.95, 13.4), (11.4, 17.4), (12.6, 18.35), (16.7, 30.9), (18, 32.2), (21.9, 44.1), (22.6, 46.0), (22.72, 48.1),
          (23.4, 49.1), (26.8, 52.5), (27.4, 53.3), (29.2, 57.9), (29.6, 58.7), (31.9, 66.5), (35.3, 69.9), (36.6, 71), (39.0, 74.2), (40.2, 75.1), (42, 76.6)]

# LABEL: [nama bahagian, mula, tamat, titik penunjuk [x, y, z] atau None, [[nombor, akhiran, keterangan, saat nombor naik]]]. Masa ikut video siap.
#   Nombor naik tepat masa narrator sebut. Paling banyak dua nombor. Nombor mesti dari sumber rasmi.
LABEL = [
 ["", 3.0, 7.35, None, [[79, " tan", "berat maksimum berlepas", 5.35]]],
 ["ENJIN LEAP-1A", 7.7, 13.35, [-.2, 1.12, .4], [[12, " tan", "tolakan setiap enjin", 11.8]]],
 ["KIPAS", 18.1, 30.9, [-.25, .93, -.97], [[3894, "", "pusingan seminit", 21.66], [1450, " km/j", "laju hujung bilah", 26.26]]],
 ["PEMAMPAT", 32.0, 44.1, [-.05, .40, 3.05], [[19391, "", "pusingan seminit", 36.06], [40, " kali", "tekanan udara naik", 42.46]]],
 ["RUANG BAKAR", 45.1, 52.5, [-.05, .45, 4.72], [[19, "", "muncung minyak", 45.74], [1300, "°C+", "suhu ruang bakar", 50.04]]],
 ["TURBIN DEPAN", 53.2, 57.9, [0, .39, 5.66], [[2, " lapis", "bilah turbin", 53.9], [19391, "", "pusingan seminit", 55.62]]],
 ["TURBIN BELAKANG", 58.7, 66.5, [0, .60, 7.4], [[1060, "°C", "suhu gas masuk turbin ni", 59.36], [3894, "", "pusingan seminit", 63.56]]],
]

# NARRATOR. SUARA = satu fail. POTONG = (dari, ke, mula dalam video): setiap ayat boleh diletak pada saat yang lain. None = main terus dari saat 0
SUARA = "bahan/narrator.mp3"
POTONG = [(0.0, 2.55, .4), (2.55, 7.05, 2.95), (7.05, 13.25, 7.35), (13.25, 26.5, 17.91), (26.5, 39.1, 31.76), (39.1, 46.8, 44.84), (46.8, 51.9, 52.92), (51.9, 60.28, 58.26), (60.28, 64.66, 71.26)]

# KEMASAN KAMERA (pilihan, supaya nampak macam dirakam). 0 = tiada, 1 = biasa. Tulisan nama dan nombor tak terusik
#   gred = color grade (bayang sejuk, cahaya hangat) | aberration = warna pecah nipis di tepi gambar | butir = butiran filem
KEMASAN = dict(gred=0, aberration=0, butir=0)

# BUNYI setiap kejadian. Engine letak pada saat yang betul. None = tiada bunyi tu
BUNYI = {n: f"bahan/{n}.mp3" for n in ["landasan", "penutup", "buka", "cantum", "kipas", "pemampat", "api", "turbin", "berlepas"]}
