# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: kos sebiji karipap.
# Untuk cerita lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "kos-karipap"            # nama video dalam folder hasil
PANJANG = 46.0
SUARA = "bahan/suara.mp3"                    # satu fail suara dari saat 0 sampai habis, contoh "../produk-saya/suara.mp3". None kalau tiada
MUZIK = "bahan/muzik.mp3"       # None kalau tak nak muzik. Muzik perlahan sendiri bila ada suara

# WARNA: latar, tulis = tulisan dan titik sebelum diwarnakan, penutup = latar babak akhir, penutup_tulis = tulisan atas dia
WARNA = dict(latar="#f3eee4", tulis="#1c1a17", penutup="#0f8f62", penutup_tulis="#f3eee4")
FONT = "Space Grotesk"          # nama font dalam Google Fonts, mesti ada tebal 500 dan 700
LOGO = None                     # logo di babak penutup, latar lutsinar. None kalau tiada

# DATA. Setiap titik mewakili nilai yang sama. Contoh: satu titik = 1 sen, jadi 28 sen = 28 titik
#   SATU_TITIK: nilai satu titik. Jumlah semua titik paling sesuai 40 hingga 200. RM4,500 guna SATU_TITIK = 50
#   KATEGORI: [nilai, nama, warna], 2 hingga 6 kategori. Yang nak ditonjolkan letak paling akhir
SATU_TITIK = 1
KATEGORI = [
 [28, "Kentang & rempah", "#e8a317"],
 [17, "Tepung & minyak", "#d9662b"],
 [10, "Bungkusan", "#5b6fd6"],
 [45, "Untung", "#0f8f62"],
]

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tajuk (ayat kecil di atas). Masa dalam saat, ikut suara
#   jual      gambar produk habis satu demi satu, duit naik sampai `jumlah` pada saat `tamat`
#   susut     duit tu turun sampai kosong
#   bentuk    titik membentuk perkataan pendek, 2 hingga 4 huruf. Ada `gambar`: produk keluar dulu, kemudian jadi titik pada saat `pecah`
#   susun     titik beratur, kemudian diwarnakan ikut kategori
#   carta     titik berpecah jadi tiang, satu tiang satu kategori. masuk = saat setiap tiang keluar, ikut suara
#   fokus     satu kategori sahaja yang tinggal. kategori = nombor dalam KATEGORI (0 = pertama, -1 = akhir), depan dan unit untuk nombor besar
#   ganda     kumpulan tu digandakan. bilangan, unit, depan, hasil, label. hasil mesti sama dengan kiraan sebenar
#   bahagi    jumlah besar berpecah dua longgok pada saat `pecah`. satu = nilai satu titik
#   habis     longgok kedua habis dulu, kemudian longgok pertama pada saat `ambil`. Lepas tu `gambar` jadi kosong, dan penuh balik pada saat `balik`
#   balang    dua longgok tu disimpan dalam dua balang
#   penutup   teks = 1 hingga 4 baris, butang. Ada `skrin`: tunjuk produk sebenar, contoh screenshot template atau app.
#             ikon = ikon produk atau app sebenar, skrin = gambar ikut turutan, saat = bila bertukar ke gambar seterusnya, tonjol = [kiri, atas, kanan, bawah] 0 hingga 1
G = "bahan/karipap.png"
DUA = [[110, "Modal esok", "#d9662b"], [90, "Untung", "#0f8f62"]]       # [nilai, nama, warna]
BABAK = [
 dict(jenis="jual", mula=0, tamat=5.6, gambar=G, jumlah=200, depan="RM", tajuk="Hari ni habis 200 biji"),
 dict(jenis="susut", mula=7.2, jumlah=200, depan="RM", tajuk="Hujung bulan"),
 dict(jenis="bentuk", mula=10.9, gambar=G, pecah=11.6, perkataan="RM1", tajuk="Harga jual sebiji"),
 dict(jenis="susun", mula=13.0, tajuk="Satu titik, satu sen"),
 dict(jenis="carta", mula=14.75, tajuk="Ke mana duit tu pergi", masuk=[15.1, 17.5, 19.7, 20.9]),
 dict(jenis="fokus", mula=21.5, kategori=-1, depan="", unit=" sen", tajuk="Yang tinggal"),
 dict(jenis="bahagi", mula=26.1, pecah=28.0, jumlah=200, satu=1, depan="RM", tajuk="Duit jualan hari ni", tajuk2="Sebenarnya ada dua bahagian", bahagian=DUA),
 dict(jenis="habis", mula=32.9, ambil=33.9, satu=1, depan="RM", tajuk="Modal pun terguna", tajuk2="Esok", tajuk3="Kalau modal disimpan", balik=36.4, gambar=G, bahagian=DUA),
 dict(jenis="balang", mula=37.9, satu=1, depan="RM", tajuk="Asingkan dulu", bahagian=[[110, "Modal", "#d9662b"], [90, "Untung", "#0f8f62"]]),
 dict(jenis="penutup", mula=40.5, teks=["Template Kira Kos"], ikon="bahan/ikon-template.png", butang="Klik link di bawah", butang_masuk=42.25,
  skrin=["bahan/template-1.png", "bahan/template-2.png", "bahan/template-3.png", "bahan/template-4.png", "bahan/template-5.png"], saat=[42.0, 42.45, 42.9, 43.4], tonjol=[0.055, 0.832, 0.938, 0.957]),
]
KAPSYEN = []                    # [mula, tamat, ayat]. Guna kalau nak ayat penuh atas skrin
