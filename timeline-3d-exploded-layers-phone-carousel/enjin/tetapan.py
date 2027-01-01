# TETAPAN. Salin fail ni jadi tetapan_saya.py, kemudian ubah salinan tu. Laluan fail dikira dari folder enjin.
# Contoh: servis aircond yang buat video iklan sendiri. Semua ayat, nombor dan masa di bawah hanya contoh.

NAMA = "contoh"            # nama fail video
VIDEO = None               # video muka penuh, contoh "../produk-saya/saya.mp4". Semua babak muka ambil dari sini. None: bayang orang
SUARA = None               # suara penuh video ni. None: suara dari VIDEO
PANJANG = 48.0             # saat. Ikut panjang suara
BAHASA = "ms"              # bahasa yang disebut: ms, en, id, zh, ta. None: kenal sendiri
TINGGI = 1920              # 1920 Story dan Reels, 1620 feed Facebook, 1350 feed Instagram
WARNA = None               # None: gradien biru, ungu, oren. Atau warna jenama "#2aa7c9", atau 2 hingga 4 warna ["#2aa7c9", "#7bd3ea"]
WARNA_BUTANG = "#12b45f"   # butang ajakan
LEMBUT = 0                 # 1 atau 2 kalau suara bingit. Nada tak berubah
MUZIK = "auto"             # muzik perlahan di belakang suara. Nama fail: muzik sendiri. None: tiada
BUNYI = 1                  # kuat bunyi kecil. 0: tiada

# PETAK: gambar atau klip untuk jalur filem dalam timeline. [] : diambil sendiri dari VIDEO
PETAK = [f"bahan/gambar-{i}.jpg" for i in range(1, 9)]
TREK = ["Grafik", "Rakaman", "Suara", "Muzik & SFX"]           # nama empat trek
GRAFIK = [f"bahan/gambar-{i}.jpg" for i in (1, 3, 4, 5, 7)]    # gambar atau klip kecil atas trek pertama, sampai 7

# AYAT setiap babak: (saat hilang, [perkataan, ...]). Setiap perkataan: (tulisan, saat disebut) atau (tulisan, saat, 1) untuk warna gradien. "/" ialah baris baru.
# "mula" ialah saat babak tu masuk. Babak boleh dibuang atau ditukar tempat.
# Babak yang ada muka: klip="fail.mp4" dan dari=saat untuk guna klip lain. fokus: 0 atas, 1 bawah, bahagian rakaman yang dikekalkan.
BABAK = [
 # muka: rakaman penuh. bingkai=True: garisan cahaya di tepi. gaya="tiga": tiga baris, baris tengah paling besar
 dict(jenis="muka", mula=0, bingkai=True, gaya="tiga", ayat=[(3.2, [("Video ni", .2), "/", ("100%", .6, 1), "/", ("AI yang edit.", 1.1)])]),
 # potong: timeline 3D. buang: saat bahagian silap mula tercabut. rapat: saat ruang senyap mula ditutup. susun: saat klip disusun semula
 #   jam: panjang video dalam saat (rakaman asal, lepas buang silap, lepas rapat)
 dict(jenis="potong", mula=3.2, buang=5.7, rapat=9.8, susun=13.8, jam=(95, 78, 52),
      ayat=[(5.3, [("Saya bagi", 3.5), "/", ("rakaman asal je.", 3.9, 1)]), (9.6, [("Mana yang silap,", 5.5), "/", ("dia buang.", 7.2, 1)]), (13.6, [("Yang senyap lama", 9.9), "/", ("pun dia potong.", 11.4, 1)]), (16, [("Lepas tu dia", 13.8), "/", ("susun sendiri.", 14.3, 1)])]),
 # gred: garisan menyapu dari warna asal ke warna siap. sapu: saat garisan mula. mentah: klip sebelum dibetulkan warna. None: engine pudarkan sendiri
 dict(jenis="gred", mula=16, sapu=17, mentah=None, label=("Asal", "Siap"), ayat=[(19.2, [("Warna", 16.3, 1), "/", ("pun dia betulkan.", 16.8)])]),
 # trek: kamera undur, semua trek nampak. Duduk selepas potong atau gred
 dict(jenis="trek", mula=19.2, ayat=[(22.4, [("Grafik, suara, muzik,", 19.5), "/", ("semua dia susun.", 20.5, 1)])]),
 # lapisan: video pecah jadi lapisan kaca, kemudian kamera masuk ke dalam. masuk: saat kamera masuk. tulisan: tiga baris kecil atas lapisan depan
 dict(jenis="lapisan", mula=22.4, masuk=24.0, tulisan=("Video ni", "100%", "AI yang edit."), ayat=[(27.8, [("Saya tak buka", 25.2), "/", ("apa-apa editor.", 25.9, 1)])]),
 # ejen: arahan ditaip, kemudian kerja siap satu-satu. hantar: saat arahan dihantar
 #   kerja: sampai 5 (nama pendek, ikon, saat siap). Ikon: suara, potong, warna, grafik, bunyi, tulis, gambar, orang, hantar
 dict(jenis="ejen", mula=27.8, hantar=30.0, arahan="Edit video servis aku.", kerja=[("Transkrip", "suara", 31.2), ("Potong", "potong", 31.9), ("Warna", "warna", 32.5), ("Grafik", "grafik", 33.1), ("Bunyi", "bunyi", 33.7)],
      ayat=[(32.2, [("Saya cakap je", 30.1), "/", ("nak macam mana.", 30.7, 1)]), (35, [("Dia buat", 32.4), "/", ("sampai siap.", 32.9, 1)])]),
 # masa: nombor lama dipotong dua, nombor baru keluar. potong: saat nombor lama dipotong. paras: kedudukan muka, lebih besar lebih rendah
 dict(jenis="masa", mula=35, potong=36.6, baru_mula=37.2, paras=335, dulu=("Dulu satu video", "Satu hari"), baru=("Sekarang", "Satu petang")),
 # telefon: sampai 5 skrin (gambar atau klip 9:16, nama, saat skrin tu ke tengah)
 dict(jenis="telefon", mula=39.2, skrin=[("bahan/gambar-1.jpg", "TikTok", 39.2), ("bahan/gambar-4.jpg", "Facebook", 40.6), ("bahan/gambar-3.jpg", "Instagram", 41.4), ("bahan/gambar-5.jpg", "Iklan", 42.2)], ayat=[(43.2, [("Satu rakaman,", 39.4), "/", ("banyak tempat.", 40.0, 1)])]),
 # produk: gambar produk berpusing. tebal: 40 untuk buku, kotak nipis. 0 untuk poster, kad atau skrin. tekan: saat butang keluar
 dict(jenis="produk", mula=43.2, gambar="bahan/produk.jpg", tebal=40, tekan=45.2, butang="Klik link di bawah", ayat=[(48.3, [("Semua langkah", 43.5), "/", ("ada dalam ni.", 44.1, 1)])]),
]
