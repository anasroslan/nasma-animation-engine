# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: beg Galas.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Semua masa dalam saat, ikut video siap. Kedudukan (x, y) dalam bingkai 540 x 960. Laluan fail dikira dari folder enjin.

NAMA = "beg-galas"                  # nama video dalam folder hasil
PANJANG = 63                        # panjang video
SUARA = "bahan/suara.wav"           # satu fail suara dari saat 0 sampai habis. None kalau belum ada

# PRODUK
PRODUK = "bahan/produk.png"         # foto depan produk sebenar, png lutsinar. Garisan pelan dilukis ikut foto ni
TINGGI_CM = 51                      # tinggi produk dari hujung atas sampai bawah foto, termasuk pemegang
UKURAN = ("46 cm", "31 cm", "16 cm")   # tinggi, lebar, dalam. None untuk ukuran yang tak nak tunjuk

# TEMPAT BARANG DATANG: beg lama, kotak, rak. Maksimum 3. [] kalau tiada
SUMBER = [dict(gambar="bahan/beg1.png"), dict(gambar="bahan/beg2.png")]

# BARANG yang masuk dalam produk, png lutsinar. [] kalau produk anda tak simpan barang (kasut, kerusi, kipas)
#   cm       tinggi barang tu, ikut arah foto. Engine guna untuk saiz yang betul
#   dari     nombor SUMBER, mula dari 0
#   susun    (tengah x, bawah y) masa dibentang, skala = px untuk 1 cm. Buang kedua-duanya kalau nak engine susun sendiri
#   dalam    (x, y, pusing) dalam produk. x dan y dari 0 hingga 1. Buang kalau nak engine susun sendiri
#   lapis    nombor besar duduk di depan
BARANG = [
 dict(gambar="bahan/laptop.png",  nama="Laptop 16 inci", cm=25.7, dari=0, susun=(140,500), skala=5.4, dalam=(.5,.49,90), lapis=1),
 dict(gambar="bahan/charger.png", nama="Charger",   cm=17,   dari=0, susun=(300,500), skala=5.4, dalam=(.69,.70), lapis=6),
 dict(gambar="bahan/buku.png",    nama="Buku nota", cm=21,   dari=0, susun=(425,500), skala=5.4, dalam=(.41,.72), lapis=5),
 dict(gambar="bahan/dompet.png",  nama="Dompet",    cm=9,    dari=0, susun=(270,868), skala=5.4, dalam=(.62,.885), lapis=7),
 dict(gambar="bahan/kunci.png",   nama="Kunci",     cm=8,    dari=0, susun=(395,868), skala=5.4, dalam=(.45,.90,20), lapis=8),
 dict(gambar="bahan/botol.png",   nama="Botol air", cm=25,   dari=0, susun=(140,868), skala=5.4, dalam=(.885,.70), lapis=9),
 dict(gambar="bahan/sarung.png",  nama="Kasut gym", cm=28,   dari=1, susun=(125,694), skala=5.4, dalam=(.5,.79,-90), lapis=2),
 dict(gambar="bahan/baju.png",    nama="Baju gym",  cm=26,   dari=1, susun=(290,694), skala=5.4, dalam=(.5,.40,90), lapis=3),
 dict(gambar="bahan/tuala.png",   nama="Tuala",     cm=23.5, dari=1, susun=(430,694), skala=5.4, dalam=(.5,.225,90), lapis=4),
]

# JENAMA DAN WARNA. Engine gelapkan sendiri kalau tulisan tak cukup kontra
JENAMA = "Galas"
LOGO = "bahan/logo.svg"             # svg atau png lutsinar. None kalau tiada
WARNA_JENAMA = "#1d3557"            # nama jenama dan butang
WARNA_PELAN = "#1a5aa8"             # kertas pelan. Garisan sentiasa putih
WARNA_UKURAN = "#ffc53d"
WARNA_KERTAS = "#faf7f1"            # latar cerah masa produk sebenar keluar
WARNA_LABEL = "#b5692f"             # petak label yang tunjuk bahagian produk
AYAT_PENUTUP = "Satu beg, dari ofis sampai gym."
BUTANG = "Klik link di bawah"

# BABAK, ikut turutan. Babak video tak perlu tulis jenis
#   bahan      video atau foto menegak. Video pendek diperlahankan sendiri. potong=(dari, ke) untuk ambil sebahagian
#   beku       saat dalam video untuk berhenti. laju=1.4 kalau nak lebih laju
#   zum        (dari, ke), dan pusat = (x%, y%) titik zum
#   garis      garisan putih ikut tepi benda, perlukan beku. mula=saat, label=[(teks, x, y)], dan salah satu:
#              bentuk=[[(x, y), ...]] 12 hingga 18 titik keliling tepi setiap benda, dilihat dari gambar yang beku. Paling tepat
#              titik=[(x, y, saiz)] engine scan benda di titik tu. Elok untuk benda yang berasingan, bukan yang dipakai orang
#              Kalau garis ada dalam babak sebelum "barang", SUMBER muncul dari tempat garisan tu
#   jenis "barang"   SUMBER keluar atas kertas pelan, BARANG tersusun satu demi satu. keluar=(barang pertama, barang terakhir)
#   jenis "pelan"    barang rapat, garisan melukis satu produk dan ukuran. Wajib, 4 saat ke atas
#   jenis "siap"     lukisan jadi foto produk sebenar. Wajib
#   jenis "isi"      produk jadi lut sinar. masuk=[saat setiap barang], tunjuk=[(saat, teks, (x, y) pada produk 0 hingga 1, (x, y) label, saat hilang)]
#                    Tiada BARANG, atau xray=False: produk kekal penuh dan label tunjuk bahagian dia
#   jenis "penutup"  wajib, paling akhir
BABAK = [
 dict(bahan="bahan/1-lrt.mp4",   mula=0,     beku=3.0, garis=dict(mula=3.05, bentuk=[[(298, 411),(314, 409),(331, 422),(356, 443),(376, 472),(386, 518),(388, 589),(388, 625),(377, 642),(335, 656),(289, 658),(264, 637),(256, 602),(253, 552),(255, 501),(260, 459),(277, 426)],
        [(92, 920),(92, 879),(94, 841),(109, 813),(151, 803),(174, 750),(193, 743),(220, 750),(250, 818),(289, 832),(299, 858),(304, 912),(304, 957),(201, 959),(99, 957)]], label=[("Beg laptop",262,670),("Beg gym",312,810)])),
 dict(bahan="bahan/2-pov.mp4",   mula=4.7,   potong=(.35,5), zum=(1,1.03)),
 dict(bahan="bahan/3-ofis.mp4",  mula=6.75,  potong=(1.3,5), zum=(1,1.05)),
 dict(bahan="bahan/4-kaki.mp4",  mula=9.75,  potong=(.7,5), beku=4.46, laju=1.6, garis=dict(mula=12.15, bentuk=[[(145, 220),(100, 260),(65, 350),(60, 450),(80, 520),(115, 555),(200, 562),(260, 540),(272, 450),(270, 350),(260, 280),(220, 225)],
        [(350, 265),(305, 300),(285, 375),(300, 475),(320, 550),(350, 572),(450, 570),(500, 545),(500, 450),(472, 380),(430, 305),(390, 268)]])),
 dict(bahan="bahan/5-balik.mp4", mula=13.25, potong=(.2,5), zum=(1.12,1.3), pusat=(50,34)),
 dict(bahan="bahan/6-gym.mp4",   mula=16.25, potong=(.08,3), beku=2.875, laju=1.15, garis=dict(mula=18.25, bentuk=[[(269, 385),(286, 375),(303, 386),(320, 400),(332, 430),(340, 465),(345, 500),(340, 538),(332, 561),(305, 571),(270, 564),(235, 553),(226, 530),(224, 480),(231, 435),(246, 400)],
        [(386, 598),(400, 592),(412, 620),(425, 650),(435, 675),(438, 705),(428, 735),(408, 760),(378, 762),(350, 754),(344, 728),(347, 692),(356, 665),(369, 645),(378, 620)]])),
 dict(jenis="barang", mula=18.95, keluar=(22.43,26.31)),
 dict(jenis="pelan",  mula=27.55),
 dict(jenis="siap",   mula=33.3),
 dict(jenis="isi",    mula=36.1, masuk=[36.9,42.88,42.48,43.28,43.63,44.61,39.47,40.53,41.06],
      tunjuk=[(37.7,"Laptop",(.3,.2),(20,215),39.3),(39.91,"Kasut",(.22,.74),(20,770)),(41.33,"Baju dan tuala",(.76,.2),(318,215)),(43.37,"Poket depan",(.63,.79),(195,835)),(45.14,"Botol",(.98,.62),(415,770))]),
 dict(bahan="bahan/11-enam.mp4", mula=47.0,  potong=(.3,5), zum=(1,1.05)),
 dict(bahan="bahan/12-lrt.mp4",  mula=50.4,  potong=(.5,5), beku=2.55, garis=dict(mula=52.45, bentuk=[[(317, 438),(334, 426),(359, 430),(392, 451),(409, 476),(418, 526),(421, 593),(418, 637),(397, 656),(350, 665),(309, 656),(293, 631),(288, 577),(288, 493),(296, 455)]])),
 dict(bahan="bahan/13-gym.mp4",  mula=53.5,  potong=(0,3), beku=2.95, laju=.94),
 dict(jenis="penutup", mula=56.6),
]

# KAPSYEN: (mula, tamat, ayat). Ikut masa ayat disebut dalam suara. Tambah nombor keempat untuk tukar jarak dari atas
KAPSYEN = [
 (.35,3.2,"Naik LRT pagi-pagi, bawa dua beg."), (3.25,6.75,"Nak berpaut pun tak ada tangan."), (6.9,9.75,"Sampai ofis, sumbat dua-dua bawah meja.",384),
 (9.95,13.25,"Kaki pun dah tak muat."), (13.4,16.25,"Balik kerja, berhimpit lagi."), (16.4,18.95,"Belum sampai gym, dah berpeluh."),
 (20.35,22.39,"Cuba keluarkan semua barang tu."), (22.43,27.45,"Dua beg, tapi ni je isinya."), (27.63,29.22,"Jadi kami lukis satu beg,"),
 (29.26,33.22,"ikut barang yang anda bawa hari-hari."), (36.72,39.2,"Laptop ada ruang sendiri."), (39.29,42.3,"Kasut kat bawah, baju gym kat atas."),
 (44.25,46.65,"Botol kat tepi, senang nak capai."), (47.2,50.39,"Pukul enam, tutup laptop, capai satu beg."), (53.65,56.6,"Sampai gym, baru nak berpeluh."),
]
