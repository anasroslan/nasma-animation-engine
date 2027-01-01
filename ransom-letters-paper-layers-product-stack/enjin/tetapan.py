# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Kopi Mak.
# Untuk cerita lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "kopi-mak"               # nama video dalam folder hasil
PANJANG = 37.6
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau tiada
MUZIK = "bahan/muzik.mp3"       # None kalau tak nak muzik. Muzik perlahan sendiri bila ada suara
RENTAK = 8                      # gerakan setiap saat. 8 nampak macam stop motion. 12 lagi licin

KERTAS = "bahan/kertas.jpg"     # tekstur kertas untuk semua lapisan
# WARNA. nota = kertas nota, nota_tulis = tulisan atas dia. huruf = pasangan [kertas, tulisan] yang bergilir untuk setiap huruf
WARNA = dict(nota="#fffaf0", nota_tulis="#2a1a10", garis="#fffaf0", butang="#1f1a16", butang_tulis="#fff6e4",
             huruf=[["#1f1a16", "#f6ead6"], ["#e2542a", "#fff6e4"], ["#fffaf0", "#1f1a16"], ["#2d6f74", "#fff6e4"], ["#f2b632", "#1f1a16"]])
FONT_NOTA = "Caveat"            # font tulisan tangan dalam Google Fonts, tebal 700

# BABAK, ikut turutan. Semua ada: jenis, mula, latar. Masa ikut suara
#   bukit     lapisan kertas naik dari bawah, matahari dan sinar berputar. lapisan = 3 warna dari belakang ke depan, sinar, matahari
#   bingkai   kertas koyak di belakang gambar, dua anak panah dilukis. bingkai = warna kertas, panah=False untuk buang
#   jalur     jalur kertas masuk dari kiri dan kanan, bulatan di belakang gambar. huruf2 = perkataan di bawah
#   susun     gambar yang sama disusun satu demi satu. bilangan 1 hingga 10, butang = ayat ajakan
#   empat jenis ni ada juga: huruf (1 hingga 10 huruf), nota (ayat pendek), gambar (PNG latar lutsinar), lebar, naik
#   bebas     latar kosong, semua isi dari `benda`. sinar = warna sinar berputar, bulatan = warna bulatan di belakang
# Semua jenis boleh tambah:
#   benda     senarai benda yang masuk ikut suara. Setiap satu: gambar / nota / huruf, x dan y = titik tengah atas skrin 540 x 960,
#             lebar, masuk dan keluar = saat dalam video, dari = kiri, kanan, atas, bawah atau besar, sudut, wap=True untuk minuman panas,
#             tangan="kiri" atau "kanan" = tangan kertas yang menghulur, ke = arah keluar,
#             lambung=True supaya dia bergoyang, butang=True untuk ayat ajakan, warna dan tulis = warna kertas nota
#   koyak     True = babak sebelum dikoyak dua, babak ni nampak di belakang dia
#   pudar     saat bila semua warna jadi kelabu
P = "bahan/produk.png"; K = "bahan/kuali.png"; C = "bahan/cawan.png"
def order(s, x, y, m, r, w="#fffaf0", f="#2a1a10"): return dict(nota=s, x=x, y=y, masuk=m, sudut=r, dari="atas", lebar=170, tinggi=92, saiz=50, warna=w, tulis=f)
BABAK = [
 dict(jenis="bukit", mula=0, huruf="2019", nota="goreng guna kuali Mak", gambar=K, lebar=350, latar="#f4d9a0", sinar="#f2b632", matahari="#e2542a", lapisan=["#8fae5a", "#5f8a45", "#35633c"], benda=[
   dict(gambar=C, x=432, y=690, lebar=185, masuk=4.15, dari="kanan", wap=True)]),
 dict(jenis="bebas", mula=5.6, latar="#2d6f74", bulatan="#f2b632", bulatan_y=480, bulatan_saiz=470, benda=[
   dict(nota="jiran minum secawan", y=150, masuk=6.6, dari="kiri", sudut=-3),
   dict(gambar=C, x=270, y=380, lebar=270, masuk=5.9, dari="kiri", wap=True, tangan="kiri"),
   dict(gambar=C, x=280, y=625, lebar=270, masuk=7.9, dari="kanan", sudut=2, wap=True, tangan="kanan"),
   dict(nota="boleh beli tak?", y=820, masuk=9.1, dari="bawah", sudut=-2, saiz=60, tinggi=104, warna="#e2542a", tulis="#fff6e4")]),
 dict(jenis="bingkai", mula=10.45, huruf="2021", nota="pek pertama terjual", gambar=P, lebar=270, latar="#35633c", bingkai="#f2b632"),
 dict(jenis="bebas", mula=15.1, latar="#f2b632", benda=[
   dict(huruf="ORDER", y=140, masuk=15.4), dict(gambar=K, y=560, lebar=430, masuk=15.3, dari="bawah", lambung=True),
   order("2 pek", 150, 420, 15.9, -9), order("1 pek", 370, 480, 16.1, 7, "#2d6f74", "#fff6e4"), order("5 pek", 250, 560, 16.35, -4), order("3 pek", 120, 620, 16.6, 10, "#e2542a", "#fff6e4"),
   order("2 pek", 420, 620, 16.85, -8), order("4 pek", 270, 400, 17.1, 5, "#1f1a16", "#f6ead6"), order("1 pek", 160, 520, 17.35, -12, "#2d6f74", "#fff6e4"), order("6 pek", 390, 390, 17.55, 11),
   order("3 pek", 270, 660, 17.75, -3, "#e2542a", "#fff6e4"), order("2 pek", 420, 530, 17.95, 8), order("5 pek", 130, 710, 18.1, -7), order("4 pek", 400, 710, 18.25, 6, "#1f1a16", "#f6ead6"),
   dict(nota="tak menang tangan", y=840, masuk=18.1, dari="bawah", sudut=-2)]),
 dict(jenis="bebas", mula=19.1, latar="#e2542a", bulatan="#f2b632", bulatan_y=440, bulatan_saiz=480, pudar=22.1, benda=[
   dict(gambar="bahan/mesin.png", y=430, lebar=360, masuk=19.4, dari="kanan", lambung=True), dict(huruf="LAJU", y=120, masuk=20.7),
   dict(gambar=P, x=130, y=740, lebar=105, masuk=20.9, keluar=21.9, dari="kiri", sudut=-4), dict(gambar=P, x=270, y=740, lebar=105, masuk=21.15, keluar=21.95, dari="kiri", sudut=2), dict(gambar=P, x=410, y=740, lebar=105, masuk=21.4, keluar=22.0, dari="kiri", sudut=-2),
   dict(gambar=C, y=735, lebar=215, masuk=22.05, keluar=23.3, dari="kanan", tangan="kanan"),
   dict(nota="rasa dia dah lain", y=880, masuk=22.3, dari="bawah", sudut=-2)]),
 dict(jenis="bebas", mula=23.95, koyak=True, latar="#f4d9a0", sinar="#f2b632", bulatan="#e2542a", bulatan_y=440, bulatan_saiz=430, benda=[
   dict(gambar=K, y=440, lebar=430, lambung=True), dict(nota="balik guna kuali Mak", y=150, masuk=25.1, dari="kiri", sudut=-3)]
   + [dict(nota=s, x=[75, 205, 335, 465, 140, 270, 400][i], y=730 if i < 4 else 840, masuk=26.4+i*.22, dari="bawah", sudut=[-5, 4, -3, 6, 4, -4, 3][i], lebar=116, tinggi=92, saiz=46, warna=["#35633c", "#2d6f74"][i % 2], tulis="#fff6e4") for i, s in enumerate(["Isn", "Sel", "Rab", "Kha", "Jum", "Sab", "Ahd"])]),
 dict(jenis="susun", mula=28.45, huruf="2026", gambar=P, bilangan=6, latar="#f2b632", benda=[
   dict(gambar=C, x=92, y=330, lebar=165, masuk=30.1, dari="kiri", wap=True), dict(gambar="bahan/latte.png", x=455, y=330, lebar=112, masuk=30.6, dari="kanan"),
   dict(gambar=K, y=745, lebar=330, masuk=31.45, dari="bawah", lambung=True), dict(nota="kuali yang sama", y=895, masuk=32.1, dari="kiri", sudut=-2)]),
 dict(jenis="jalur", mula=32.95, huruf="KOPI MAK", nota="Nak rasa?", gambar=P, lebar=270, latar="#e2542a", jalur="#f6ead6", bulatan="#f2b632", naik=-20, benda=[
   dict(gambar=C, x=400, y=650, lebar=230, masuk=33.7, dari="kanan", wap=True), dict(nota="Klik link di bawah", y=922, tinggi=66, masuk=34.95, dari="bawah", butang=True)]),
]
KAPSYEN = []                    # [mula, tamat, ayat]. Guna kalau nak ayat penuh atas skrin
