# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Tudung Satin Melur.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Fail lain dalam folder enjin jangan diubah.
# Kedudukan dalam piksel, bingkai 1080 x 1920. Laluan fail dikira dari folder enjin.

NAMA = "tudung-melur"               # nama video dalam folder hasil
PANJANG = 52.5                      # panjang video, saat
SUARA = "bahan/suara.mp3"           # satu fail suara dari saat 0 sampai habis. None kalau belum ada
BUNYI = 1                           # kuat bunyi kecil. 0 = tiada

# WARNA DAN TULISAN. Tulisan yang tak kontra dengan background ditukar sendiri jadi WARNA_CERAH
WARNA_TULISAN = "#4b1127"
WARNA_CERAH = "#fff6ec"
WARNA_KAD = "#fffaf5"
FONT_BESAR = "Playfair Display"     # nama font di Google Fonts, mesti ada berat 700 dan 800

# DUA SEBELAH SKRIN: (nama, nota). Kiri yang bermasalah, kanan produk anda
KIRI = ("Kak Long", "Satin biasa")
KANAN = ("Adik", "Satin Melur")

# PENUTUP
JENAMA = "Melur"; SAIZ_JENAMA = 230
JENIS_PRODUK = "Tudung satin"
LOGO = "bahan/logo.svg"             # svg atau png lutsinar. None kalau tiada
SLOGAN = "Tak mudah berkedut."
BUTANG = "Klik link di bawah"

# BABAK, ikut turutan. mula = saat dalam video. Masa lain dalam babak dikira dari saat babak tu mula.
# Gambar: foto, klip, atau warna "#rrggbb" untuk kain yang dibina guna code. Iklan sebenar guna foto atau klip kain sebenar.
#   masuk      cara babak dibuka: "pudar", "sapu" atau "terus"
#   warna      tukar warna kain dalam foto atau klip, terang gelap kain kekal: warna, warna_kiri, warna_kanan
#   potong     (dari, ke) dalam saat, kalau guna sebahagian klip sahaja
#   tulisan    senarai baris yang dicetak atas kain; saiz setiap baris; letak = titik tengah; muncul = saat naik
#   kedut      0 licin hingga 1 berkedut. Huruf patah ikut lipatan
# jenis "cetak": satu gambar penuh, tulisan dicetak atasnya
#   laluan     [(saat, x, y), ...] tempat kain jadi licin, dan lebar
#   benda      (x, y) benda yang lalu atas kain dalam klip, pada gambar pertama. Contoh: seterika. Engine ikut benda tu sendiri, dan kain jadi licin di laluan dia
#   kain       (x, y) satu titik atas kain dalam klip. Engine kenal kawasan kain, dan tulisan ikut kain bergerak
# jenis "belah": dua gambar, garisan di tengah
#   garisan    [(saat, x%), ...] tempat garisan. 100 = kiri penuh, 0 = kanan penuh. goyang = bergerak sikit, px. turun = garisan turun dari atas
#   label_kiri, label_kanan   saat label naik. kedut_kiri, kedut_kanan
#   kira       nombor bertukar: dict(nama, dari, ke, mula, tamat, sebelah)
# jenis "jam": jam bergerak laju atas gambar, jam=("22:00", "3:00"), cahaya = gelapkan gambar
# jenis "klip": klip biasa, label=[dict(nama, nota, letak=(x, y), tunjuk=(x, y), mula)]
# jenis "jalur": pilihan produk, jalur=[(nama, warna atau foto), ...]
# jenis "penutup": logo, slogan dan butang. butang = saat butang naik
BABAK = [
 dict(jenis="cetak",  mula=0,    gambar="#a08886", tulisan=["Jumaat", "9 malam"], saiz=[190, 190], letak=(540, 860), kedut=1, lebar=330,
      laluan=[(.5, 540, 250), (1.7, 540, 1350), (2.3, 800, 300), (3.6, 800, 1350), (4.2, 270, 300), (5.6, 270, 1350)]),
 dict(jenis="belah",  mula=7,    kiri="#a08886", kanan="#e9ddce", garisan=[(0, 50)], turun=True, masuk="sapu", label_kiri=.7, label_kanan=2.5),
 dict(jenis="jam",    mula=14,   gambar="#4a3f55", jam=("22:00", "3:00")),
 dict(jenis="belah",  mula=19,   kiri="#a08886", kanan="#e9ddce", kedut_kiri=1, garisan=[(0, 100), (.6, 100), (1.6, 50)], goyang=26, tulisan=["Sabtu", "7.30 pagi"], saiz=[210, 190], label_kiri=2.6, label_kanan=5.3),
 dict(jenis="belah",  mula=26.3, kiri="#a08886", kanan="#e9ddce", kedut_kiri=1, garisan=[(0, 50)], kira=dict(nama="Giliran", dari=8, ke=5, mula=2.9, tamat=6.8), label_kanan=4.2, kibas=4),
 dict(jenis="belah",  mula=33.2, kiri="#a08886", kanan="#e9ddce", kedut_kiri=1, masuk="terus", sambung=True, garisan=[(0, 50), (1.2, 20)], kira=dict(nama="Giliran", dari=5, ke=1, mula=.6, tamat=3.8), tulisan=["8.30", "pagi"], saiz=[250, 150], letak=(650, 850), muncul=1),
 dict(jenis="jalur",  mula=39.5, gambar="#e9ddce", jalur=[("Putih", "#e9ddce"), ("Merah jambu", "#e3a5b1"), ("Hijau lembut", "#a9c6b1")], tulisan=["Tudung tu beli", "kat mana?"], saiz=[116, 150], letak=(540, 760), muncul=3),
 dict(jenis="penutup", mula=45, gambar="#e9ddce", butang=3.8),
]

# KAPSYEN: (mula, tamat, ayat). Ikut masa ayat disebut dalam suara
KAPSYEN = [
 (.45, 2.9, "Esok sepupu kahwin kat kampung."), (2.95, 6.3, "Malam ni dah siap-siap\ngosok tudung."),
 (7.65, 9.4, "Kak Long bawa satin biasa."), (9.45, 11.4, "Adik bawa satin Melur."), (11.45, 13.75, "Dua-dua masuk beg yang sama."),
 (14.45, 16.2, "Lima jam jalan balik."), (16.25, 18.75, "Beg tu pulak kena himpit\nbawah barang."),
 (19.55, 21.1, "Pagi tu buka beg."), (21.15, 24.3, "Alamak, Kak Long punya\ndah berkedut balik."), (24.35, 26.05, "Adik punya elok lagi."),
 (26.65, 28.6, "Seterika pulak ada satu je."), (28.65, 30.3, "Kak Long nombor lapan."), (30.35, 32.95, "Adik kibas sikit, terus pakai."),
 (33.85, 36.4, "Pukul 8.30 semua\ndah masuk kereta."), (36.45, 39.25, "Kak Long baru dapat seterika."),
 (39.95, 42.5, "Balik kenduri tu,\nKak Long terus tanya,"), (42.55, 44.75, "tudung tu beli kat mana?"),
 (45.85, 48.8, "Tudung satin Melur,\ntak mudah berkedut."), (48.85, 52.6, "Nak tengok warna lain,\nklik link di bawah."),
]
