# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Karipap Mak Teh.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "karipap-kertas"         # nama video dalam folder hasil
PANJANG = 33.6
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "Karipap Mak Teh"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis besar
LOGO_LATAR = None               # warna bulatan belakang logo. None = warna cerah
GUNTING = 0                     # lebar tepi putih macam digunting. 0 kalau gambar memang dibuat dari kertas, 6 untuk foto produk biasa
MEJA = "bahan/meja.jpg"         # gambar meja, melintang. None = meja kertas ikut warna papan

# WARNA kertas. Tulisan digelapkan atau dicerahkan sendiri kalau tak kontra
WARNA = dict(gelap="#5a1a1d", kuat="#f5b82e", cerah="#fbf0da", aksen="#cf3b30", langit="#9cc9d8", papan="#2f6d6c")

_isi = [f"bahan/isi-{i}.png" for i in range(1, 6)]
_utuh, _kosong = "bahan/produk.png", dict(kiri="bahan/kosong-kiri.png", kanan="bahan/kosong-kanan.png")
_penuh = dict(penuh_kiri="bahan/penuh-kiri.png", penuh_kanan="bahan/penuh-kanan.png")

# BABAK, ikut turutan. Setiap babak: jenis, mula, teks, dan tumpu (saat benda besar tu jadi, ikut perkataan dalam suara)
#   temu     watak muncul, produk jatuh atas meja, membesar pada tumpu. watak, produk
#   buka     produk dibuka dua pada tumpu. kiri, kanan (tiada = engine gunting produk dua). watak2 = muka lepas dibuka. kesan="angin", "serpih" atau "tiada". dua=True untuk kali kedua
#   resit    tajuk, nota=[[kiri, kanan], ...] sampai 4 baris, bulat=baris yang dibulatkan (0 = baris pertama), siap dibulatkan pada tumpu
#   isi      isi=[gambar kecil], saiz. jatuh penuhkan produk, ditutup pada tumpu. teks2 ganti teks
#   celup    produk masuk periuk. cecair=warna, api=False kalau tak dimasak, jam=6, bilangan 1 hingga 5
#   penuh    produk dibuka pada tumpu, isi melimpah
#   habis    dulang penuh, jam dari dan ke, produk hilang. teks2 keluar pada tumpu
#   penutup  teks=[2 baris], gambar, tawaran=[2 baris], butang
# latar="langit", "#warna" atau gambar. Watak boleh dibuang (None), produk kekal di tengah
BABAK = [
 dict(jenis="temu", mula=0, tumpu=1.6, teks=["Sarapan pagi.", "Nampak gebu…"], watak="bahan/watak-suka.png", produk=_utuh),
 dict(jenis="buka", mula=3.6, tumpu=4.7, teks=["Gigit sekali,", "Angin."], watak="bahan/watak-suka.png", watak2="bahan/watak-hampa.png", produk=_utuh, **_kosong),
 dict(jenis="buka", mula=5.98, tumpu=7.0, dua=True, teks=["Gigit dua kali,", "Angin lagi."], watak="bahan/watak-hampa.png", produk=_utuh, **_kosong),
 dict(jenis="resit", mula=8.78, tumpu=10.2, teks=["Bayar karipap,", "Dapat angin."], tajuk="Resit", nota=[["Karipap", "1 biji"], ["Gigit", "2 kali"], ["Inti", "ANGIN"]], bulat=2),
 dict(jenis="isi", mula=11.42, tumpu=15.6, teks="Mak Teh isi…", teks2=["Sampai susah", "nak tutup."], latar="bahan/dapur.jpg", watak="bahan/penjual.png", produk=_utuh, isi=_isi, **_kosong, **_penuh),
 dict(jenis="celup", mula=16.27, teks=["Pukul 6 pagi,", "terus masuk kuali."], latar="bahan/dapur.jpg", produk=_utuh, jam=6),
 dict(jenis="penuh", mula=19.27, tumpu=20.6, teks=["Gigit pertama,", "terus jumpa kentang."], watak="bahan/watak-suka.png", produk=_utuh, isi=_isi, **_penuh),
 dict(jenis="habis", mula=22.57, tumpu=25.2, dari=6, ke=9, teks="Goreng pukul 6,", teks2="pukul 9 dah habis.", produk=_utuh),
 dict(jenis="penutup", mula=26.57, teks=["Esok, jangan", "sarapan angin."], gambar="bahan/foto.jpg", tawaran=["10 biji", "RM10"], butang="Klik link di bawah untuk tempah"),
]
