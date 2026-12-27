# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Karipap Mak Teh.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "karipap-tipografi"      # nama video dalam folder hasil
PANJANG = 32.9
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "Karipap Mak Teh"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis besar
LOGO_LATAR = None               # warna bulatan belakang logo. None = warna cerah

# WARNA: empat sahaja. Kalau tulisan tak kontra dengan latar, engine gelapkan atau cerahkan sendiri
WARNA = dict(gelap="#4a1016", kuat="#ffc53d", cerah="#fff3da", aksen="#d63a2f")

_isi = [f"bahan/isi-{i}.png" for i in range(1, 6)]      # benda kecil yang keluar dari produk

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tumpu (saat benda besar tu jadi, ikut perkataan dalam suara)
#   tajuk     teks=[1 hingga 3 baris], gambar
#   kembung   teks, kata (mengembang macam ditiup), gambar
#   gigit     teks=[baris 1, baris 2], gambar, selepas (gambar produk dibuka), keluar=perkataan yang terbang keluar pada tumpu
#             dua=True untuk gigitan kedua, lagi=perkataan kecil di bawah
#   belon     teks=[2 baris], kata (kembung, kemudian terbang pada tumpu), akhir=perkataan yang tinggal, gambar
#   isi       teks, kata=["KARI","PAP"] satu hingga tiga baris, isi=[gambar kecil], saiz. Ditutup rapat pada tumpu. tutup=False kalau tak perlu
#             teks2=[2 baris] ganti teks bila dah penuh
#   celup     teks=[2 baris], gambar jatuh dalam cecair dan jadi selepas. cecair=warna, bilangan 1 hingga 6
#   penuh     teks=[sampai 3 baris], kemudian pada tumpu: kata berulang penuh skrin, selepas, isi terpelanting keluar
#   nombor    dari, ke (nombor atau harga), gambar hilang satu-satu, siap pada tumpu. teks, teks2=[atas, bawah]. hilang=False kalau gambar kekal
#   penutup   teks=[2 baris], tawaran, butang
# Setiap babak boleh tambah latar="#..." untuk warna latar sendiri
BABAK = [
 dict(jenis="tajuk", mula=0, teks=["Sarapan", "pagi."], gambar="bahan/produk.png"),
 dict(jenis="kembung", mula=1.35, teks="Nampak", kata="Gebu", gambar="bahan/produk.png"),
 dict(jenis="gigit", mula=2.84, tumpu=4.2, teks=["Gigit", "sekali,"], gambar="bahan/produk.png", selepas="bahan/produk-kosong.png", keluar="Angin."),
 dict(jenis="gigit", mula=5.64, tumpu=6.75, dua=True, latar="#4a1016", warna="#ffc53d", teks=["Gigit", "dua kali,"], gambar="bahan/produk.png", selepas="bahan/produk-kosong.png", keluar="Angin", lagi="Lagi."),
 dict(jenis="belon", mula=8.19, tumpu=9.9, teks=["Bayar karipap,", "dapat"], kata="Angin", akhir="Kosong.", gambar="bahan/produk-kosong-2.png"),
 dict(jenis="isi", mula=10.79, tumpu=14.8, teks="Mak Teh isi", teks2=["Sampai susah", "nak tutup."], kata=["Kari", "pap"], isi=_isi),
 dict(jenis="celup", mula=15.64, teks=["Pukul 6 pagi,", "terus masuk kuali."], gambar="bahan/produk-mentah.png", selepas="bahan/produk.png"),
 dict(jenis="penuh", mula=18.54, tumpu=20.0, teks=["Gigit", "pertama,", "Terus jumpa"], kata="Kentang", gambar="bahan/produk.png", selepas="bahan/produk-penuh.png", isi=_isi),
 dict(jenis="nombor", mula=21.94, tumpu=24.6, dari=6, ke=9, gambar="bahan/produk.png", teks="Goreng pukul", teks2=["Pukul", "Dah habis."]),
 dict(jenis="penutup", mula=26.34, teks=["Esok, jangan", "sarapan angin."], tawaran="10 biji RM10", butang="Klik link di bawah untuk tempah"),
]
