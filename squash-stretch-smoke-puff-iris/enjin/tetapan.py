# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Karipap Mak Teh.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "karipap-kartun"         # nama video dalam folder hasil
PANJANG = 30.3
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada
MUZIK = "bahan/muzik.mp3"       # muzik lembut di belakang, turun sendiri masa watak bercakap. None kalau tak nak

JENAMA = "Karipap Mak Teh"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis atas papan tanda

# WARNA: gelap = garisan luar dan sapuan bulat, kuat = tulisan hentakan, cerah = kapsyen dan asap, aksen = kaunter
WARNA = dict(gelap="#4a1016", kuat="#ffc53d", cerah="#fff6e2", aksen="#cb4540")

# WATAK kartun, PNG latar lutsinar, separuh badan. Satu gaya lukisan yang sama. Pose yang tiada guna pose pertama
PEMBELI = dict(gembira="bahan/ad-gembira.png", gigit="bahan/ad-gigit.png", terkejut="bahan/ad-angin.png", hampa="bahan/ad-hampa.png", puas="bahan/ad-kunyah.png", sorak="bahan/ad-sorak.png")
PENJUAL = dict(lambai="bahan/mt-lambai.png", tuang="bahan/mt-tuang.png", tekan="bahan/mt-tekan.png", lap="bahan/mt-lap.png", masak="bahan/mt-sudip.png", tunjuk="bahan/mt-tunjuk.png")
PROP = dict(dulang="bahan/p-dulang.png", periuk="bahan/p-kuali.png", jam="bahan/p-jam.png")
LATAR = dict(luar="bahan/jalan.jpg", dalam="bahan/dapur.jpg", siang="bahan/dapur-siang.jpg")     # siang = tempat dalam yang sama, waktu lain

# PRODUK: foto sebenar, PNG latar lutsinar. Yang tiada letak None
#   utuh, kiri dan kanan (belahan kosong), penuh (dua belahan sebelah menyebelah dalam satu gambar), mentah (sebelum siap), isi=[benda kecil], alas (doh, kotak atau bekas), timbun (isi bertimbun dari atas)
PRODUK = dict(utuh="bahan/produk.png", kiri="bahan/produk-kiri.png", kanan="bahan/produk-kanan.png", penuh="bahan/produk-penuh.png", mentah="bahan/produk-mentah.png",
              isi=[f"bahan/isi-{i}.png" for i in range(1, 6)], alas="bahan/alas.png", timbun="bahan/timbun.png")

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tumpu (saat benda besar tu jadi, ikut suara)
#   pagi      pembeli pegang produk, dibuka pada tumpu, sekali lagi pada tumpu2. tulis=[2 perkataan bunyi]. kesan="angin" atau "tiada"
#   terbang   produk kempis dan terbang, skrin tutup bulat. tulis
#   isi       penjual isi produk, tekan sampai tertutup pada tumpu
#   masak     produk masuk periuk, melompat keluar pada tumpu. jam=6 atau None, cecair=warna percikan
#   hentak    produk jatuh berat, dibuka penuh pada tumpu. tulis=[masa jatuh, masa dibuka]
#   habis     jam dari dan ke, produk atas dulang hilang, tulis keluar pada tumpu
#   penutup   tawaran, teks, butang
BABAK = [
 dict(jenis="pagi", mula=0, tumpu=1.75, tumpu2=3.25, tulis=["Pfft!", "Pffffft!"]),
 dict(jenis="terbang", mula=4.7, tulis="Pffft"),
 dict(jenis="isi", mula=7.3, tumpu=12.12),
 dict(jenis="masak", mula=13.0, tumpu=15.35, jam=6),
 dict(jenis="hentak", mula=16.3, tumpu=17.62, tulis=["Debuk!", "Penuh!"]),
 dict(jenis="habis", mula=19.9, tumpu=22.95, dari=6, ke=9, tulis="Habis!"),
 dict(jenis="penutup", mula=24.3, tawaran="10 biji RM10", teks="Esok, jangan sarapan angin.", butang="Klik link di bawah untuk tempah"),
]

# KAPSYEN: [mula, tamat, ayat]. <br> untuk baris baru
KAPSYEN = [
 [.12, 1.68, "Sarapan pagi.<br>Nampak gebu…"], [1.85, 3.2, "Gigit sekali, angin."], [3.35, 4.65, "Gigit dua kali,<br>angin lagi."], [4.85, 6.75, "Bayar karipap,<br>dapat angin."],
 [8.55, 10.2, "Mak Teh isi…"], [10.35, 12.9, "…sampai susah<br>nak tutup."], [13.35, 15.6, "Pukul 6 pagi,<br>terus masuk kuali."], [17.8, 19.8, "Gigit pertama,<br>terus jumpa kentang."],
 [20.1, 22.5, "Goreng pukul 6,"], [23.1, 24.25, "pukul 9 dah habis."],
]
