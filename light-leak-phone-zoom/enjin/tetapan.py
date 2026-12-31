# SEMUA yang boleh ditukar ada dalam fail ni. Untuk video anda: salin jadi tetapan_saya.py dan ubah salinan tu.
# Fail lain dalam folder enjin jangan diubah. Masa dalam saat. Laluan fail dikira dari folder enjin.

NAMA = "contoh"                     # nama video dalam folder hasil
VIDEO = None                        # video muka yang dah dipotong: "../produk-saya/muka.mp4". None = latar kosong untuk contoh
PANJANG = 15                        # hanya untuk contoh tanpa VIDEO

# SUARA: suara asal sahaja, tiada satu pun ayat dibuang
LEMBUT = 0                          # 0 asal, 1 lembut, 2 lagi lembut. Untuk suara yang bingit
KETUK = 1                           # bunyi ketuk kecil bila bukti keluar. 0 = tiada

BAHASA = "ms"                       # bahasa yang disebut: "ms", "en", "zh", "ta". None = kenal sendiri

# WARNA DAN TULISAN
WARNA = "#FFC81E"                   # label, garisan dan butang
WARNA_PANEL = "#181818"
FONT = "Outfit"                     # nama font di Google Fonts, berat 800
SAIZ_KAPSYEN = 84
KAPSYEN_Y = 1640                    # titik tengah kapsyen, bingkai 1080 x 1920
PANEL = 960                         # tinggi panel bukti
MUKA_ATAS = 540                     # paras atas kepala dalam rakaman, piksel. Muka turun sampai kepala duduk betul-betul bawah panel

# BUKTI, ikut turutan masa. mula dan tamat elok kena tepat pada potongan video (python enjin/buat.py dengar senaraikan)
#   jenis  "split"   panel turun dari atas, muka turun sekali ke bawah. Dua split yang bersambung tak naik semula di tengah
#          "penuh"   rakaman skrin ambil satu skrin, tanpa muka
#          "mesej"   gambar mesej atau komen atas rakaman muka yang dikaburkan
#          "dekat"   kamera zoom ke skrin phone yang dipegang dalam rakaman, dan luruskan skrin tu. Tiada gambar tambahan
#   gambar  foto atau klip
#   potong  (dari, ke) saat dalam klip. Klip dilajukan atau diperlahankan ikut panjang bukti
#   dari, ke   (x, y, lebar) kawasan yang ditunjuk, dalam piksel gambar asal. Kamera bergerak dari kawasan pertama ke kawasan kedua. None = satu gambar
#   muka_atas   untuk "split" (pilihan): paras kepala masa bukti ni, kalau rakaman tu lain daripada MUKA_ATAS. Contohnya hook dan isi dari dua rakaman
#   label   tulisan kuning kecil di atas
#   garis   untuk "mesej": [(x0, y, x1, saat), ...] garisan bawah ayat penting, piksel gambar asal
#   acuan   untuk "dekat": (saat, x, y, lebar, tinggi, sudut) skrin phone dalam rakaman pada satu saat yang jelas. x, y ialah titik yang nak ditonjolkan
#   tuju, lebar   untuk "dekat": titik tu duduk di mana dalam video, dan lebar skrin phone lepas zoom. lepas, lama: bila zoom mula dan berapa saat
#   malap   untuk "dekat" (pilihan): bawah paras y ni skrin dimalapkan, untuk tutup bahagian yang tak perlu
BUKTI = [
 dict(jenis="dekat", mula=4, tamat=8, acuan=(5, 560, 1130, 340, 700, 12.8), lebar=760, tuju=(540, 860), lepas=.35, lama=1.1),
 dict(jenis="mesej", mula=9.5, tamat=12, gambar="bahan/mesej.png", label="MESEJ CUSTOMER", garis=[(60, 128, 478, .5)]),
]

# KAPSYEN: (mula, ayat). 1 hingga 3 perkataan, ikut masa disebut. Kosong = guna transkrip
KAPSYEN = [(0, "HOOK DI DEPAN"), (2, "BARU MULA ISI"), (4, "PHONE DI TANGAN"), (5, "ZOOM KE SKRIN"), (6.4, "BOLEH DIBACA"), (8, "MUKA SEMULA"), (9.5, "MESEJ CUSTOMER"), (12, "BARU AJAK")]

# SAIZ LAIN. 1920 = 9:16 (Story, Reels). 1350 = 4:5 (feed Instagram). 1620 = 2:3 (feed Facebook). Jangan potong dari video 9:16 yang dah siap: render semula dengan susunan sendiri
TINGGI = 1920
MUKA_Y = [(0, 0)]                   # hanya untuk 1350 dan 1620: (saat, y) paras atas rakaman yang nampak, supaya muka atau phone sentiasa dalam bingkai. Bergerak perlahan antara dua titik
# Untuk 1350, permulaan yang elok: PANEL 580, KAPSYEN_Y 1205, SAIZ_KAPSYEN 60
# Untuk 1620, permulaan yang elok: PANEL 760, KAPSYEN_Y 1445, SAIZ_KAPSYEN 70

# ZOOM MUKA: (mula, tamat, saiz mula, saiz akhir). 1 = saiz asal. Contoh hook: zoom in perlahan sampai perkataan penting, kemudian zoom out pada ayat baru.
# Duduk tepat pada potongan video, 1.12 paling besar, satu gerakan setiap ayat. Jangan bertindih dengan bukti jenis dekat. Kosong = engine zoom sikit sendiri bila muka penuh lama
ZUM = []            # contoh: [(0, 3.5, 1, 1.1), (3.5, 7, 1.1, 1)]

# TRANSITION CAHAYA API (light leak): (saat potongan, panjang). Sekali sahaja, contohnya antara hook dan isi. Kosong = tiada
CAHAYA = [(2, .45)]

# HUJUNG VIDEO
BUTANG = "Klik link di bawah"
BUTANG_MULA = 13
