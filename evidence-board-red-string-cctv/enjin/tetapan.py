# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Karipap Mak Teh, kes 12 biji jadi 1.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "fail-kes"               # nama video dalam folder hasil
PANJANG = 47.0
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "Karipap Mak Teh"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis sendiri
KERTAS = "bahan/kertas.jpg"     # tekstur kertas. Boleh kekal

# WARNA: merah = benang, pin dan cop, hijau = cop tak bersalah, kuat = poster dan butang
WARNA = dict(kayu="#40281a", kertas="#efe0bd", dakwat="#2a1d12", merah="#c81e1e", hijau="#1f6b3a", kuat="#f2b632")

# BABAK, ikut turutan. Setiap babak: jenis, mula, dan tumpu (saat benda besar tu jadi, ikut suara)
#   fail       kertas pertama ditaip. tajuk, isi (\n = baris baru, █ = tulisan dihitamkan), jari = tulisan bawah cap jari
#   foto       gambar jatuh dan disambung benang merah, paling banyak dua. gambar, ayat
#   saksi      kad orang, paling banyak tiga. nama, ayat ditaip mula tumpu, lama = berapa saat dia bercakap
#   bukti      gambar bukti dan cop pada tumpu, paling banyak tiga. gambar, ayat, cop, betul=True untuk cop hijau
#   kamera     rakaman CCTV. latar = tempat kosong dari atas, keping = [x, y, lebar, gambar] dalam skrin 540 x 960,
#              giliran = siapa ambil: nama, jam, mula, tangan (PNG menghala ke bawah), lebar, hujung jari dalam pecahan gambar, ambil = nombor keping (mula 0)
#   keputusan  kertas keputusan. jawapan ditaip, cop pada tumpu
#   penutup    poster jenama. gambar (satu atau dua), teks, butang
BABAK = [
 dict(jenis="fail", mula=0, tajuk="FAIL KES 07", isi="Karipap hilang\n12 biji jadi 1\n\nSaksi: ██████\nKawasan: dapur", jari="Kesan minyak"),
 dict(jenis="foto", mula=3.0, gambar="bahan/malam.jpg", ayat="Isnin malam: 12 biji"),
 dict(jenis="foto", mula=6.95, gambar="bahan/pagi.jpg", ayat="Selasa pagi: tinggal 1"),
 dict(jenis="saksi", mula=9.75, tumpu=10.95, lama=1.5, nama="AYAH", ayat="Saya… tidur."),
 dict(jenis="saksi", mula=12.93, tumpu=13.75, lama=1.0, nama="KAKAK", ayat="Saya tengah diet!"),
 dict(jenis="saksi", mula=15.3, tumpu=16.30, lama=1.7, nama="ABANG", ayat="Err… kucing yang makan."),
 dict(jenis="bukti", mula=18.4, tumpu=20.3, gambar="bahan/bukti-1.jpg", letak="50% 62%", ayat="Remote berminyak", cop="TIPU"),
 dict(jenis="bukti", mula=20.95, tumpu=22.95, gambar="bahan/bukti-2.jpg", letak="50% 55%", ayat="Serbuk atas buku", cop="TIPU"),
 dict(jenis="bukti", mula=23.7, tumpu=25.55, gambar="bahan/bukti-3.jpg", letak="50% 72%", ayat="Kucing", cop="TAK BERSALAH", betul=True),
 dict(jenis="kamera", mula=27.0, nama="KAMERA DAPUR", jam="01:59", latar="bahan/dulang-kosong.jpg", baki="Tinggal {n} biji",
  keping=[[85.0, 186.7, 142.5, "bahan/keping-01.png"], [208.3, 179.6, 117.5, "bahan/keping-02.png"], [328.8, 182.1, 119.2, "bahan/keping-03.png"], [80.8, 333.3, 130.0, "bahan/keping-04.png"], [205.0, 336.7, 121.7, "bahan/keping-05.png"], [318.8, 331.2, 137.9, "bahan/keping-06.png"],
   [77.5, 475.8, 126.2, "bahan/keping-07.png"], [199.2, 478.3, 125.8, "bahan/keping-08.png"], [325.8, 475.4, 127.5, "bahan/keping-09.png"], [76.7, 622.5, 132.5, "bahan/keping-10.png"], [212.5, 616.2, 118.8, "bahan/keping-11.png"], [327.9, 609.6, 132.5, "bahan/keping-12.png"]],
  giliran=[dict(nama="AYAH", jam="02:00", mula=28.95, tangan="bahan/tangan-1.png", lebar=190, hujung=[.31, .93], ambil=[0, 2, 4, 1]),
   dict(nama="KAKAK", jam="02:15", mula=31.75, tangan="bahan/tangan-2.png", lebar=252, hujung=[.43, .93], ambil=[6, 3, 7, 5]),
   dict(nama="ABANG", jam="02:30", mula=34.55, tangan="bahan/tangan-3.png", lebar=160, hujung=[.22, .97], ambil=[8, 10, 9])]),
 dict(jenis="keputusan", mula=37.0, tumpu=39.35, jawapan="semua orang", cop="BERSALAH"),
 dict(jenis="penutup", mula=40.2, gambar=["bahan/poster.jpg", "bahan/poster.jpg"], teks="Lain kali,<br>beli dua dulang.", butang="Klik link di bawah untuk tempah"),
]
KAPSYEN = []                    # pilihan: [mula, tamat, ayat]
