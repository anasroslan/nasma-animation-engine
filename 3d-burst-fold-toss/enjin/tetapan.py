# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Karipap Mak Teh.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "karipap-3d"             # nama video dalam folder hasil
PANJANG = 35.25
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "Karipap Mak Teh"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis atas papan tanda

# WARNA: cerah = huruf putih, kuat = huruf besar dan butang, gelap = sisi huruf 3D, sejuk = sisi huruf babak kosong
WARNA = dict(cerah="#ffffff", kuat="#ffc53d", gelap="#7a1406", sejuk="#3f727d")
SERPIH = ["#d98a35", "#b8651f", "#eab061", "#9a4c14"]       # warna serpihan yang berterbangan, ikut warna produk

# PRODUK: foto sebenar, PNG latar lutsinar. Yang tiada letak None, engine guna gambar utuh
#   utuh, kiri dan kanan (belahan kosong), penuh (dua belahan sebelah menyebelah, belah = tempat potong), mentah (sebelum siap)
#   isi = benda yang meletup keluar, alas = doh, kertas pembalut atau kotak dari atas, timbun = isi bertimbun (None: disusun sendiri dari isi)
#   rongga = lubang dalam belahan kosong: (tengah x, tengah y, lebar, tinggi) dalam pecahan gambar. None kalau tiada
PRODUK = dict(utuh="bahan/produk.png", kiri="bahan/produk-kiri.png", kanan="bahan/produk-kanan.png", penuh="bahan/produk-penuh.png", belah=.485, mentah="bahan/produk-mentah.png",
              isi=[f"bahan/isi-{i}.png" for i in range(1, 6)], alas="bahan/alas.png", timbun=None,
              rongga=dict(kiri=(.643, .479, .233, .334), kanan=(.339, .490, .231, .344)))

# LATAR: meja dari atas, dinding belakang, luar (babak pertama, dikaburkan), goreng (tempat produk dibuat; goreng_dalam = gambar kelabu, cerah maksudnya dekat, boleh None)
#   dulang dan papan ialah PNG latar lutsinar. panel = ruang logo atas papan: (kiri, atas, kanan, bawah) dalam pecahan gambar
LATAR = dict(meja="bahan/meja.jpg", dinding="bahan/dinding.jpg", luar="bahan/kuali.jpg", goreng="bahan/kuali.jpg", goreng_dalam="bahan/kuali-dalam.png",
             dulang="bahan/dulang.png", papan="bahan/papan.png", panel=(.0776, .6269, .9338, .9696))

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tumpu (saat benda besar tu jadi, ikut suara)
#   kosong    produk masuk, terbelah kosong pada tumpu, angin keluar lagi pada tumpu2. perkataan
#   terbang   dua belahan tu terbang keluar (letak selepas kosong)
#   isi       isi jatuh atas alas, alas dilipat, siap pada tumpu. lipat=False kalau produk tak dilipat
#   goreng    kamera masuk tempat masak, produk dilambung keluar pada tumpu. perkataan
#   penuh     produk meletup pada tumpu, isi berterbangan. perkataan
#   habis     jam bertukar, produk atas dulang hilang satu-satu, perkataan jatuh pada tumpu
#   penutup   papan tanda, tawaran, teks, butang
BABAK = [
 dict(jenis="kosong", mula=0, tumpu=2.92, tumpu2=5.14, perkataan="Angin"),
 dict(jenis="terbang", mula=7.85),
 dict(jenis="isi", mula=10.52, tumpu=15.30),
 dict(jenis="goreng", mula=16.22, tumpu=18.02, perkataan="6 pagi"),
 dict(jenis="penuh", mula=19.52, tumpu=20.47, perkataan="Kentang"),
 dict(jenis="habis", mula=23.12, tumpu=26.42, jam=["Pukul 6", "Pukul 7", "Pukul 8", "Pukul 9"], perkataan="Habis"),
 dict(jenis="penutup", mula=27.52, tawaran="10 biji RM10", teks="Esok, jangan sarapan angin.", butang="Klik link di bawah untuk tempah"),
]

# KAPSYEN: [mula, tamat, ayat]. <br> untuk baris baru
KAPSYEN = [
 [.15, 2.75, "Sarapan pagi.<br>Nampak gebu…"], [3.09, 5.01, "Gigit sekali, angin."], [5.26, 7.66, "Gigit dua kali,<br>angin lagi."], [8.0, 10.41, "Bayar karipap,<br>dapat angin."],
 [11.57, 13.17, "Mak Teh isi…"], [13.52, 16.05, "…sampai susah<br>nak tutup."], [16.57, 18.82, "Pukul 6 pagi,<br>terus masuk kuali."], [20.62, 23.02, "Gigit pertama,<br>terus jumpa kentang."],
 [23.32, 25.72, "Goreng pukul 6,"], [25.87, 27.4, "pukul 9 dah habis."],
]
