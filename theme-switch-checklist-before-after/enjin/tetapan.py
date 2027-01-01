# TETAPAN. Salin fail ni jadi tetapan_saya.py, kemudian ubah salinan tu. Laluan fail dikira dari folder enjin.
# Contoh: video pasal edit gambar produk. Semua ayat, nombor dan masa di bawah hanya contoh.

NAMA = "contoh"            # nama fail video
TEMA = "keynote"           # keynote: gelap, moden, kemas | berita: hitam kuning, tegas | poster: merah, kertas cetak
                           # cetak: kuning dan kertas koyak, ceria | cat: cat air dan tulisan tangan, lembut | game: piksel retro
VIDEO = None               # video muka, contoh "../produk-saya/saya.mp4". None: bayang orang
SUARA = None               # fail suara berasingan. None: suara dari VIDEO
PANJANG = 24.0             # saat. Ikut panjang suara
BAHASA = "ms"              # bahasa yang disebut: ms, en, id, zh, ta. None: kenal sendiri
WARNA = None               # warna jenama, contoh "#0b7a5c". None: warna asal tema
JENAMA = "Jenama Anda"     # tema berita sahaja, di atas kiri. "": tiada
LABEL = "Foto produk"      # sebelah jenama
NAMA_ORANG = "Anda"        # tema game sahaja, atas kotak dialog. "": tiada
LEMBUT = 0                 # 1 atau 2 kalau suara bingit. Nada tak berubah
MUZIK = "auto"             # "auto": muzik ikut tema, sentiasa di belakang suara. Nama fail: muzik sendiri. None: tiada
BUNYI = 1                  # kuat bunyi kecil. 0: tiada

G = [f"bahan/gambar-{i}.jpg" for i in range(1, 7)]
GARIS_MASA = G             # gambar dalam garis masa (babak kerja, garis_masa=True)
BROLL = G[:3]              # tiga gambar kecil atas garis masa

# AYAT: (perkataan, saat disebut) atau (perkataan, saat, 1) untuk perkataan yang ditekankan. "/" ialah baris baru.
# Tulis hanya apa yang disebut dalam suara. Ayat panjang dikecilkan sendiri supaya muat.
# BABAK: susun ikut cerita. Jenis boleh diulang, dibuang atau ditukar tempat. "mula" ialah saat babak tu masuk.
BABAK = [
 # tajuk: muka penuh, ayat besar di bawah. klip: ganti muka dengan klip atau gambar lain (dari: mula saat ke berapa). zum: saiz mula dan akhir
 dict(jenis="tajuk", mula=0, zum=(1, 1.04), ayat=[("Gambar", .1), ("ni", .5, 1), "/", ("diambil guna", .8), "/", ("phone.", 1.3, 1)]),
 # nombor: satu nombor besar naik. kira: saat mula dan saat sampai
 dict(jenis="nombor", mula=2.2, label="Diedit guna AI", nombor=100, unit="%", kira=(2.3, 4.0), ayat=[("Semua diedit", 3.2), "/", ("guna", 3.9), ("AI.", 4.2, 1)]),
 dict(jenis="tajuk", mula=5.2, gelap=True, klip="bahan/mentah.jpg", zum=(1.05, 1.1), ayat=[("Cara", 5.3), "/", ("biasa.", 5.7, 1)]),
 # senarai: muka turun ke bawah, 1 hingga 3 perkara di atas. turun: berapa jauh muka turun. kotak: nombor di hujung, None kalau tak perlu. ikon=True: ikon gunting, filem dan carta (untuk kerja edit video)
 dict(jenis="senarai", mula=6.7, turun=590, ayat=[("Buat", 6.8), ("sendiri...", 7.1, 1)],
      senarai=[("Betulkan cahaya", "setiap gambar", 7.3), ("Tukar latar", "satu per satu", 7.8), ("Samakan warna", "supaya sekata", 8.3)],
      kotak=dict(label="Masa untuk 6 gambar", nombor=90, unit="minit", tulis="1 jam 30 minit", mula=8.8)),
 # kotak: 1 hingga 6 gambar jatuh masuk dalam tetingkap
 dict(jenis="kotak", mula=10.2, ayat=[("Dengan", 10.3), "/", ("Claude", 10.7, 1), ("Code.", 11.0, 1)],
      tetingkap="Foto produk", letak="Letak gambar", buka=10.9, gambar=G, jatuh=11.7, semak="Menyemak gambar...", baca=12.7),
 # kerja: senarai kerja ditanda satu-satu. langkah: (kerja, saat, kesan). 3 hingga 8 langkah, habis: saat langkah akhir siap
 #   kesan "warna": klip bertukar jadi "siap". garis_masa=True (untuk kerja edit video): kesan lain potong, susun, broll, grafik, bunyi
 #   garis_masa=False: "gambar" (sampai 4) keluar satu-satu di bawah senarai
 dict(jenis="kerja", mula=13.4, klip="bahan/mentah.jpg", siap="bahan/siap.jpg", label=("Gambar asal", "Dah siap"), tetingkap="Foto produk", ejen="Claude", fokus=.5,
      langkah=[("Semak gambar", 13.6, ""), ("Betulkan cahaya", 14.3, "warna"), ("Kemaskan latar", 15.1, ""), ("Samakan warna", 15.9, ""), ("Potong saiz", 16.6, ""), ("Simpan semua", 17.3, "")], habis=17.9,
      garis_masa=False, gambar=G[:4], ayat=[("Semua siap", 15.2), "/", ("sekali gus.", 16.0, 1)]),
 # banding: sebelum jadi selepas, kemudian nombor lama dipotong dan nombor baru keluar. baru: (dari, sampai, unit)
 dict(jenis="banding", mula=18.3, klip="bahan/mentah.jpg", siap="bahan/siap.jpg", fokus=.5, label=("Asal", "Siap"), tukar=19.0, kapsyen="Diedit guna *AI*",
      lama="1 jam 30 minit", baru=(90, 10, "minit"), hasil=19.7, ayat=[("Asal", 18.4), ("→", 18.9), "/", ("siap.", 19.1, 1)]),
 dict(jenis="tajuk", mula=21.4, zum=(1, 1.03), ayat=[("Klik link", 21.6), "/", ("di bawah.", 22.1, 1)]),
]
