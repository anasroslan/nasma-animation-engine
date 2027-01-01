# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Kopi Mak.
# Untuk cerita lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "kopi-mak"               # nama video dalam folder hasil
PANJANG = 10.2
SUARA = None                    # satu fail suara dari saat 0 sampai habis, contoh "../produk-saya/suara.mp3". None kalau tiada
MUZIK = "bahan/muzik.mp3"       # None kalau tak nak muzik. Muzik perlahan sendiri bila ada suara
RENTAK = 8                      # gerakan setiap saat. 8 nampak macam stop motion. 12 lagi licin

KERTAS = "bahan/kertas.jpg"     # tekstur kertas untuk semua lapisan
# WARNA. nota = kertas nota, nota_tulis = tulisan atas dia. huruf = pasangan [kertas, tulisan] yang bergilir untuk setiap huruf
WARNA = dict(nota="#fffaf0", nota_tulis="#2a1a10", garis="#fffaf0", butang="#1f1a16", butang_tulis="#fff6e4",
             huruf=[["#1f1a16", "#f6ead6"], ["#e2542a", "#fff6e4"], ["#fffaf0", "#1f1a16"], ["#2d6f74", "#fff6e4"], ["#f2b632", "#1f1a16"]])
FONT_NOTA = "Caveat"            # font tulisan tangan dalam Google Fonts, tebal 700

# BABAK, ikut turutan. Semua ada: jenis, mula, huruf (1 hingga 10 huruf, contoh tahun atau nama), nota (ayat pendek), gambar (PNG latar lutsinar), latar
#   bukit     lapisan kertas naik dari bawah, matahari dan sinar berputar. lapisan = 3 warna dari belakang ke depan, sinar, matahari
#   bingkai   kertas koyak di belakang gambar, dua anak panah dilukis. bingkai = warna kertas, panah=False untuk buang
#   jalur     jalur kertas masuk dari kiri dan kanan, bulatan di belakang gambar. huruf2 = perkataan di bawah, wap=True untuk minuman atau makanan panas
#   susun     gambar yang sama disusun satu demi satu. bilangan 1 hingga 10, butang = ayat ajakan
# lebar = lebar gambar atas skrin 540. naik = gerak gambar ke atas (negatif) atau ke bawah
BABAK = [
 dict(jenis="bukit", mula=0, huruf="2019", nota="goreng guna kuali Mak", gambar="bahan/biji-kopi.png", lebar=270, latar="#f4d9a0", sinar="#f2b632", matahari="#e2542a", lapisan=["#8fae5a", "#5f8a45", "#35633c"]),
 dict(jenis="bingkai", mula=2.0, huruf="2021", nota="pek pertama terjual", gambar="bahan/produk.png", lebar=270, latar="#2d6f74", bingkai="#f2b632"),
 dict(jenis="jalur", mula=3.9, huruf="KOPI", huruf2="MAK", gambar="bahan/latte.png", lebar=240, latar="#e2542a", jalur="#f6ead6", bulatan="#f2b632", wap=False),
 dict(jenis="susun", mula=6.0, huruf="2026", nota="masih guna kuali yang sama", gambar="bahan/produk.png", bilangan=6, latar="#f2b632", butang="Klik link di bawah"),
]
KAPSYEN = []                    # [mula, tamat, ayat]. Guna kalau ada suara
