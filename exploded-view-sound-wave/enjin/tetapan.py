# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: earbud Hening.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "earbud"                 # nama video dalam folder hasil
PANJANG = 28.2
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "hening"
LOGO = "bahan/logo.png"         # latar lutsinar, warna cerah. None kalau tiada, nama jenama ditulis sendiri

# WARNA: cahaya = gelombang baik dan butang, bising = gelombang masalah, gelap = latar
WARNA = dict(cahaya="#8fe6ff", bising="#ff7a52", gelap="#02060d")

# LAPISAN produk, dari atas ke bawah. nama, bentuk, warna.
#   bentuk elektronik: kubah (cangkerang), papan (papan litar, ada mikrofon dan cip), silinder (bateri), gegelung, membran, corong, getah
#   bentuk umum:       kepingan (petak, saiz=[lebar, tebal, panjang]), bulat (saiz=[garis pusat, tebal]), gambar (foto latar lutsinar, diletak rata)
#   kepingan dan bulat boleh tampal foto permukaan sebenar: gambar="../produk-saya/kain.jpg"
#   tulisan = tulisan atas cip atau bateri. rapat dan buka = tinggi masa tertutup dan terurai (pilihan, engine susun sendiri)
LAPISAN = [
 dict(nama="cangkerang", bentuk="kubah", warna="#14181f", rapat=.12, buka=2.75),
 dict(nama="papan litar", bentuk="papan", warna="#06402f", tulisan="ANC", rapat=.18, buka=1.72),
 dict(nama="bateri", bentuk="silinder", warna="#1e6fe0", tulisan="55 mAh  +", rapat=.02, buka=.95),
 dict(nama="gegelung", bentuk="gegelung", warna="#e07a34", rapat=-.02, buka=.12),
 dict(nama="pembesar suara", bentuk="membran", warna="#f3e3c0", rapat=-.12, buka=-.62),
 dict(nama="muncung", bentuk="corong", warna="#14181f", rapat=0, buka=-1.42),
 dict(nama="silikon", bentuk="getah", warna="#39424e", rapat=-.72, buka=-2.3),
]

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tumpu (saat benda besar tu jadi, ikut suara)
#   pembuka   gelombang masalah. gambar = foto atau klip produk sebenar (None: produk 3D), titik = tempat kamera masuk, dalam pecahan gambar
#   buka      produk terurai pada tumpu
#   bahagian  kamera dekat pada satu lapisan. sasaran = "mikrofon" atau "cip" (untuk papan), dekat = jarak kamera (kecil = lebih dekat)
#             gelombang = "masuk", "tukar" (masuk masalah, keluar penyelesaian pada tumpu), "keluar" atau None
#   lawan     dua gelombang bertemu dan jadi garis lurus pada tumpu. label = nama dua gelombang
#   sentuh    gelombang masalah terus tenang pada tumpu. gambar = foto atau klip orang guna produk (None: produk 3D)
#   penutup   logo, butang
BABAK = [
 dict(jenis="pembuka", mula=0, gambar=None),
 dict(jenis="buka", mula=1.5, tumpu=3.3),
 dict(jenis="bahagian", mula=4.7, lapisan="papan litar", sasaran="mikrofon", dekat=4.7, gelombang="masuk"),
 dict(jenis="bahagian", mula=7.3, tumpu=8.3, lapisan="papan litar", sasaran="cip", dekat=5.1, gelombang="tukar"),
 dict(jenis="bahagian", mula=11.0, lapisan="pembesar suara", dekat=9.4, gelombang="keluar"),
 dict(jenis="lawan", mula=13.6, tumpu=15.75, label=["Bising", "Lawan"]),
 dict(jenis="sentuh", mula=18.2, tumpu=20.9, gambar=None),
 dict(jenis="penutup", mula=23.2, butang="Klik link di bawah untuk beli"),
]

# KAPSYEN: [mula, tamat, ayat, jarak dari atas, saiz]. <br> untuk baris baru
B, R = "<span style='color:#8fe6ff'>", "<span style='color:#ff9a78'>"
KAPSYEN = [
 [.15, 1.35, "Bising di luar?", 690, 54], [1.65, 3.3, "Dalam benda<br>sekecil ni…", 690, 48], [4.75, 7.25, R+"Mikrofon</span><br>dengar bising dulu", 92, 46], [7.45, 10.85, B+"Cip</span> kira<br>gelombang lawan", 92, 46],
 [11.1, 13.5, B+"Pembesar suara</span><br>mainkan gelombang tu", 92, 40], [13.8, 15.75, "Bila dua‑dua bertemu…", 150, 42], [15.95, 17.8, "senyap.", 250, 64], [18.75, 20.2, "Sekali sentuh…", 690, 48], [20.75, 23.1, "dunia luar pun diam.", 690, 44],
]
