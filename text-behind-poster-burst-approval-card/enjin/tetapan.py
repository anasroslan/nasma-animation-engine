# TETAPAN. Salin fail ni jadi tetapan_saya.py, kemudian ubah salinan tu. Laluan fail dikira dari folder enjin.
# Contoh: servis aircond. Semua ayat, nombor dan masa di bawah hanya contoh.

NAMA = "contoh"            # nama fail video
VIDEO = None               # video muka untuk hook, contoh "../produk-saya/saya.mp4". None: bayang orang
SUARA = None               # suara penuh video ni. None: suara dari VIDEO
PANJANG = 50.0             # saat. Ikut panjang suara
BAHASA = "ms"              # bahasa yang disebut: ms, en, id, zh, ta. None: kenal sendiri
WARNA = "#2aa7c9"          # warna jenama. Warna cerah, gelap dan gradien dikira sendiri
LATAR = "#050b14"          # latar gelap selepas hook. Pilih hampir hitam, kena dengan WARNA
LEMBUT = 0                 # 1 atau 2 kalau suara bingit. Nada tak berubah
MUZIK = "auto"             # muzik perlahan di belakang suara. Nama fail: muzik sendiri. None: tiada
BUNYI = 1                  # kuat bunyi kecil. 0: tiada

NAMA_AI = "Claude"         # nama AI atau sistem yang bertanya
JENAMA = "Servis Dingin"   # nama akaun dalam telefon
NOMBOR = "No. #"           # label bawah setiap poster, # jadi 1, 2, 3. "": tiada
SOALAN = ["No. 5 belum ada headline.", "Nak post juga?"]      # soalan yang keluar atas kad, 1 atau 2 baris
PILIHAN = ("Tambah headline", "Post juga")                    # butang yang ditekan, dan butang satu lagi

# POSTER: 3 hingga 5. Ada dua cara tulis:
#   "../produk-saya/poster1.jpg"   poster yang dah siap, segi empat sama
#   dict(gambar, kecil, besar, pil, logo, reben)   foto sahaja. Engine tambah reben, tulisan dan logo. reben: dua warna, atau ikut WARNA
# Poster siap yang nak ditunjuk tempat tulisan dia: dict(gambar=..., siap=1, kawasan=(kiri, atas, lebar, tinggi)), semua 0 hingga 1
POSTER = [
 dict(gambar="bahan/foto-1.jpg", kecil="Dah on lama", besar="TAK SEJUK JUGA?", pil="masa untuk servis"),
 dict(gambar="bahan/foto-2.jpg", kecil="Tak payah ambil cuti", besar="PILIH MASA ANDA", pil="kami datang"),
 dict(gambar="bahan/foto-3.jpg", kecil="Servis di rumah", besar="DAH SAMPAI", pil="siap dengan alat"),
 dict(gambar="bahan/foto-4.jpg", kecil="Kotoran lama", besar="CUCI SAMPAI BERSIH", pil="dalam dan luar"),
 dict(gambar="bahan/foto-5.jpg", kecil="Lepas servis", besar="BARU LENA TIDUR", pil="bilik sejuk balik"),
]

# AYAT setiap babak: (baris putih, baris berwarna, saat baris 1, saat baris 2, saat hilang). Dalam babak muka tambah "atas" atau "bawah".
# Dua baris ikut apa yang disebut. Ayat panjang dikecilkan sendiri. "mula" ialah saat babak tu masuk. Babak boleh dibuang atau diulang.
# cta=("Klik link di bawah", saat) boleh diletak dalam mana-mana babak.
BABAK = [
 # muka: rakaman penuh. besar: (perkataan pendek, saat masuk, saat keluar), duduk di belakang kepala. kad: saat kad soalan keluar. klip, dari: guna klip lain
 dict(jenis="muka", mula=0, besar=("AI", 1.2, 3.0), kad=3.8, ayat=[("Saya ingat", "main buat je.", .5, 1.8, 3.0, "bawah"), ("Rupanya", "dia tanya dulu.", 3.1, 3.7, 5.6, "atas")]),
 # taip: arahan ditaip (baris, mula, tamat), paling banyak 4 baris. hantar: saat butang ditekan. kotak: sampai 6 perkara yang diminta
 dict(jenis="taip", mula=5.5, tulis=[("Buat 5 poster", 6.2, 7.3), ("untuk servis aircond,", 7.4, 8.8), ("lima idea yang berbeza.", 8.9, 10.5)], hantar=11.0, kotak=["Tak sejuk", "Pilih masa", "Dah sampai", "Cuci bersih", "Tidur lena"], kotak_mula=7.6,
      ayat=[("Saya suruh AI", "buat 5 poster.", 5.7, 6.5, 11.5)]),
 # lambak: poster keluar satu-satu dari laptop, kemudian disemak. keluar: saat poster pertama. semak: saat setiap poster disemak
 #   masalah: nombor poster yang tak lengkap. rapat: saat poster tu dibesarkan. kurang: (tulisan, kawasan yang kosong). banding: saat poster lain ditunjuk
 #   orang: PNG lutsinar orang pegang laptop, skrin: kedudukan skrin laptop dalam PNG tu (kiri, atas, lebar, tinggi), 0 hingga 1. None: laptop sahaja
 dict(jenis="lambak", mula=11.6, keluar=12.4, semak=[16.0, 16.7, 17.4, 18.1, 19.0], tajuk_skrin="5 poster", masalah=5, rapat=20.2, kurang=("Headline?", (.06, .69, .88, .24)), banding=22.0,
      ayat=[("5 poster siap.", "AI semak satu-satu.", 12.9, 15.8, 20.2), ("Yang ni", "tertinggal headline.", 20.5, 20.9, 24.6)]),
 # soalan: kad soalan dengan dua butang. klik: saat butang pertama ditekan, None kalau dia baru bertanya. taip=False: soalan terus penuh
 dict(jenis="soalan", mula=24.6, poster=5, ayat=[("Belum post.", "Dia tanya saya.", 24.9, 26.0, 28.9)]),
 # telefon: feed (poster, kapsyen), skrol sampai yang terakhir. komen: apa orang kata. tahan: saat posting ditahan, None kalau tiada
 dict(jenis="telefon", mula=29.0, feed=[(2, "Pilih masa yang anda lapang."), (4, "Cuci dalam dan luar."), (5, "Selamat malam semua.")], komen=[("Ni jual apa?", 31.2), ("Skip je lah.", 31.9)], tahan=33.4, tahan_teks="Belum dipost",
      ayat=[("Kalau terus post,", "orang tak faham.", 29.2, 30.8, 33.3), ("Jadi AI tahan dulu.", "Tunggu jawapan.", 33.4, 34.2, 35.9)]),
 dict(jenis="soalan", mula=35.9, poster=5, taip=False, klik=38.2, ayat=[("Saya jawab:", "tambah headline.", 36.1, 37.0, 39.2)]),
 # hasil: poster yang tadi tak lengkap jadi siap. telefon: saat dia jadi posting, None kalau tak perlu. serpihan: "salji", "bintang", "kertas" atau None
 #   angin: (x, y, lebar) tempat angin sejuk keluar dalam foto, khas untuk aircond dan kipas. None: tiada
 dict(jenis="hasil", mula=39.3, poster=5, telefon=42.0, kapsyen="Servis aircond di rumah anda.", butang="Tempah", serpihan="salji", angin=None, ayat=[("Sekarang", "orang terus faham.", 40.6, 41.1, 44.0)]),
 # jadual: sampai 5 baris (tajuk, masa, poster). klik: saat butang ditekan. butang: (sebelum, selepas)
 dict(jenis="jadual", mula=44.0, baris=[("Isnin", "9.00 pagi", 1), ("Selasa", "12.00 tengah hari", 2), ("Rabu", "3.00 petang", 3), ("Khamis", "9.00 pagi", 4), ("Jumaat", "8.00 malam", 5)], klik=45.0, butang=("Luluskan 5 posting", "Diluluskan"), cta=("Klik link di bawah", 48.4),
      ayat=[("Saya luluskan.", "AI susun jadual.", 44.2, 45.2, 48.0), ("Kata putus", "di tangan anda.", 48.0, 48.3, 50.3)]),
]
