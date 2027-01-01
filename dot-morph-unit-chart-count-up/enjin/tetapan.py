# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: kos sebiji karipap.
# Untuk cerita lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "kos-karipap"            # nama video dalam folder hasil
PANJANG = 10.8
SUARA = None                    # satu fail suara dari saat 0 sampai habis, contoh "../produk-saya/suara.mp3". None kalau tiada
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

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tajuk (ayat kecil di atas)
#   bentuk    titik jatuh dan membentuk perkataan. perkataan pendek, 2 hingga 4 huruf
#   susun     titik beratur, kemudian diwarnakan ikut kategori
#   carta     titik berpecah jadi tiang, satu tiang satu kategori, nombor naik
#   fokus     satu kategori sahaja yang tinggal. kategori = nombor dalam KATEGORI (0 = pertama, -1 = akhir), depan dan unit untuk nombor besar
#   ganda     kumpulan tu digandakan. bilangan, unit, depan, hasil, label. hasil mesti sama dengan kiraan sebenar
#   penutup   teks = 1 hingga 4 baris, butang
BABAK = [
 dict(jenis="bentuk", mula=0, perkataan="RM1", tajuk="Harga jual sebiji"),
 dict(jenis="susun", mula=1.25, tajuk="Satu titik, satu sen"),
 dict(jenis="carta", mula=2.75, tajuk="Ke mana duit tu pergi"),
 dict(jenis="fokus", mula=4.35, kategori=-1, depan="", unit=" sen", tajuk="Tinggal ni untuk anda"),
 dict(jenis="ganda", mula=5.55, bilangan=200, unit="biji sehari", depan="RM", hasil=90, label="untung"),
 dict(jenis="penutup", mula=8.0, teks=["Kira kos dulu,", "baru letak", "harga."], butang="Klik link di bawah"),
]
KAPSYEN = []                    # [mula, tamat, ayat]. Guna kalau ada suara
