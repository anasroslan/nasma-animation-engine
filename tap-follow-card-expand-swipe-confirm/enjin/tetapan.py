# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: app order Kopi Mak.
# Untuk app atau sistem lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "app-kopi-mak"           # nama video dalam folder hasil
PANJANG = 11.0
SUARA = None                    # satu fail suara dari saat 0 sampai habis, contoh "../produk-saya/suara.mp3". None kalau tiada
MUZIK = "bahan/muzik.mp3"       # None kalau tak nak muzik. Muzik perlahan sendiri bila ada suara

# WARNA: latar = belakang phone (tengah ke tepi), skrin = latar app, kad, kotak = belakang gambar kecil, tulis, harga = tulisan kedua,
#   halaman = latar halaman produk, butang = butang gelap, aksen = tombol seret, siap = warna berjaya, siap_tulis = tulisan kecil atas dia
WARNA = dict(latar=["#d58f4e", "#6d3c1b", "#3c1f0d"], skrin="#fbf3e6", kad="#ffffff", kotak="#f2e2c9", tulis="#2b170c", harga="#a26a3c",
             halaman="#f2b662", butang="#2b170c", butang_tulis="#ffffff", aksen="#ffc53d", siap="#167a4e", siap_tulis="#d4f3e2",
             meja=["#e9b877", "#b87a3d", "#f6cf98"], tajuk_akhir="#fff3df", ajakan="#ffc53d", ajakan_tulis="#2b170c")

# APP: nama di atas, soalan di bawah dia, 2 atau 3 barang. Setiap barang: gambar (PNG latar lutsinar), nama, harga
APP = dict(nama="Kopi Mak", soalan="Nak minum apa?", barang=[
 dict(gambar="bahan/latte.png", nama="Latte ais", harga="RM9"),
 dict(gambar="bahan/biji-kopi.png", nama="Biji 250 g", harga="RM28"),
 dict(gambar="bahan/produk.png", nama="Pek kopi", harga="RM18"),
])
PILIH = 0                       # barang yang ditekan, 0 = pertama
PILIHAN = ["S", "M", "L"]       # 2 atau 3 pilihan (saiz, warna, masa). [] kalau tiada
PILIHAN_AWAL, PILIHAN_AKHIR = 1, 2      # jari tukar dari yang awal ke yang akhir. Sama nombor = tak tukar
SERET = "Seret untuk bayar"     # ayat atas butang seret
# SIAP: ayat = ayat kecil, {n} jadi nombor yang turun dari `dari` ke 0. tajuk2 dan ayat2 keluar bila sampai 0
SIAP = dict(tajuk="Order masuk", ayat="Siap dalam {n} minit", dari=8, tajuk2="Kopi anda", ayat2="Dah siap")
# PENUTUP: hasil sebenar yang orang dapat. gambar = PNG latar lutsinar, teks paling banyak 3 baris
PENUTUP = dict(gambar="bahan/latte.png", lebar=294, teks=["Sampai kaunter,", "terus ambil."], butang="Klik link di bawah")

# BABAK: turutan tetap. Ubah `mula` sahaja. Babak yang dipanjangkan akan tunggu sebelum jari bergerak, bukan jadi perlahan
#   senarai   jari tekan satu barang       produk   kad jadi halaman penuh, pilih saiz
#   sahkan    jari seret butang            siap     skrin berjaya, nombor turun          penutup   produk sebenar
BABAK = [
 dict(jenis="senarai", mula=0),
 dict(jenis="produk", mula=1.1),
 dict(jenis="sahkan", mula=2.85),
 dict(jenis="siap", mula=3.85),
 dict(jenis="penutup", mula=7.0),
]
KAPSYEN = []                    # [mula, tamat, ayat]. Guna kalau ada suara
