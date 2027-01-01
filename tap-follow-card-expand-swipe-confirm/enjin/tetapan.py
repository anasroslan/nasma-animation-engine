# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: app order Kopi Mak.
# Untuk app atau sistem lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "app-kopi-mak"           # nama video dalam folder hasil
PANJANG = 29.0
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau tiada
MUZIK = "bahan/muzik.mp3"       # None kalau tak nak muzik. Muzik perlahan sendiri bila ada suara

# WARNA: latar = belakang phone (tengah ke tepi), skrin = latar app, kad, kotak = belakang gambar kecil, tulis, harga = tulisan kedua,
#   halaman = latar halaman produk, butang = butang gelap, aksen = tombol seret, siap = warna berjaya, siap_tulis = tulisan kecil atas dia
WARNA = dict(latar=["#d58f4e", "#6d3c1b", "#3c1f0d"], skrin="#fbf3e6", kad="#ffffff", kotak="#f2e2c9", tulis="#2b170c", harga="#a26a3c",
             halaman="#f2b662", butang="#2b170c", butang_tulis="#ffffff", aksen="#ffc53d", siap="#167a4e", siap_tulis="#d4f3e2",
             meja=["#e9b877", "#b87a3d", "#f6cf98"], tajuk_akhir="#fff3df", ajakan="#ffc53d", ajakan_tulis="#2b170c",
             orang="#fbe3bf", amaran="#d8432b", ofis=["#fdf3e1", "#efd3a4"])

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
# SIAP: ayat = ayat kecil, {n} jadi nombor yang turun dari `dari` ke 0. tajuk2 dan ayat2 keluar bila sampai 0.
#   gambar = produk yang penuh sikit demi sikit ikut nombor tu. Buang kalau tak perlu
SIAP = dict(tajuk="Order masuk", ayat="Siap dalam {n} minit", dari=8, tajuk2="Kopi anda", ayat2="Dah siap", gambar="bahan/latte.png")
# PENUTUP: hasil sebenar yang orang dapat, atas kaunter. gambar = PNG latar lutsinar, teks paling banyak 3 baris
#   label = kertas kecil atas produk, ambil = saat produk diangkat. butang=None kalau ada babak meja
PENUTUP = dict(gambar="bahan/latte.png", lebar=294, teks=["Sampai kaunter,", "terus ambil."], butang=None, label=["Latte ais", "Saiz L"], ambil=22.95)
# GILIRAN: masalah sebelum guna app. Dipakai oleh babak giliran dan tunggu. Beza dua nombor tu = bilangan orang di depan
GILIRAN = dict(jam="8.40", jam_lewat="8.58", jam_akhir="12.00", anda=27, sekarang=12, tajuk_anda="NOMBOR ANDA", tajuk_sekarang="SEKARANG",
               ayat="{n} orang lagi", ayat_akhir="Mengantuk sampai tengah hari")

# BABAK, ikut turutan. Masa ikut suara. Babak phone yang dipanjangkan akan tunggu sebelum jari bergerak, bukan jadi perlahan
#   giliran   jam, skrin nombor, tiket dan orang beratur. tiket, skrin, orang = saat setiap satu keluar          (boleh dibuang)
#   tunggu    jam terus berjalan. naik = saat nombor kedai bertambah, koyak = saat tiket dikoyak                 (boleh dibuang)
#   senarai   jari tekan satu barang. nota = ayat pendek bawah phone       produk   kad jadi halaman penuh, pilih saiz
#   sahkan    jari seret butang       siap   skrin berjaya, nombor turun       penutup   produk sebenar atas kaunter
#   meja      produk tu di tempat orang guna. jam, teks, butang, hiasan = gambar di belakang, ajakan = saat butang keluar   (boleh dibuang)
BABAK = [
 dict(jenis="giliran", mula=0, skrin=1.5, tiket=2.2, orang=3.7),
 dict(jenis="tunggu", mula=5.5, naik=[6.1, 7.1], koyak=7.75),
 dict(jenis="senarai", mula=10.4, nota="Esok, sebelum keluar rumah"),
 dict(jenis="produk", mula=13.75),
 dict(jenis="sahkan", mula=15.2),
 dict(jenis="siap", mula=16.45),
 dict(jenis="penutup", mula=20.0),
 dict(jenis="meja", mula=23.5, jam="8.50", teks="Kopi dah ada kat meja", butang="Klik link di bawah", hiasan="bahan/laptop.png", ajakan=26.0),
]
KAPSYEN = []                    # [mula, tamat, ayat]. Guna kalau nak ayat penuh atas skrin
