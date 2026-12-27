# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Karipap Mak Teh.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "karipap-foto"           # nama video dalam folder hasil
PANJANG = 32.8
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "Karipap Mak Teh"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis besar

# WARNA: cerah = tulisan dan kad, kuat = perkataan penting, gelap = bayang bawah tulisan, aksen = butang
WARNA = dict(gelap="#5a1a1d", kuat="#ffc53d", cerah="#fff6e4", aksen="#c8321f")
SERDAK = ["#d9953f", "#f0c070", "#b36f24", "#e8ad55"]       # warna serpihan yang terpelanting, ikut warna produk

# BABAK, ikut turutan. Foto tegak 9:16 paling cantik. Video .mp4 pun boleh ganti foto
#   Setiap babak: jenis, mula, tumpu (saat baris kedua atau perubahan besar, ikut perkataan dalam suara)
#   foto     foto, teks=[baris 1, baris 2]. Tulis *perkataan* untuk warna kuat. ganti=True kalau baris 2 ganti baris 1
#            dari dan ke = (x, y, zum): titik tumpuan dalam foto (0 hingga 1) dan berapa dekat. pusat=(x, y) tempat wap atau serpihan keluar
#            kesan: "hentak", "serdak", "wap", "kelabu". Babak "hentak" bersambung terus tanpa gelap sekejap
#            gelora=dict(tengah, besar, kekal) untuk cecair menggelegak dalam foto. kekal = hue produk yang tak bergerak
#   buka     foto jadi foto2 pada tumpu. Sudut kamera kedua-dua foto mesti sama
#   habis    penuh dan kosong: dua foto dari sudut yang sama. susun=(lajur, baris), kawasan=(kiri, atas, kanan, bawah) tempat barang
#            kira=["6:00", "9:00"] atau [60, 0] dengan unit="kotak". teks2 keluar pada tumpu
#   penutup  gambar, tumpuan, teks=[2 baris], tawaran, butang, wap=True
BABAK = [
 dict(jenis="foto", mula=0, tumpu=1.85, foto="bahan/utuh.jpg", ganti=True, teks=["Sarapan pagi.", "Nampak *gebu…*"], dari=(.5, .40, 1.02), ke=(.5, .46, 1.30)),
 dict(jenis="foto", mula=3.09, tumpu=4.2, foto="bahan/belah-kosong.jpg", kesan=["hentak", "serdak"], pusat=(.5, .47), teks=["Gigit sekali,", "angin."], dari=(.5, .46, 1.30), ke=(.5, .46, 1.35)),
 dict(jenis="foto", mula=5.26, tumpu=6.4, foto="bahan/belah-kosong.jpg", kesan=["hentak", "serdak"], pusat=(.45, .47), teks=["Gigit dua kali,", "angin lagi."], dari=(.40, .45, 2.35), ke=(.41, .45, 2.62)),
 dict(jenis="foto", mula=7.85, tumpu=9.3, foto="bahan/belah-kosong.jpg", kesan=["kelabu"], teks=["Bayar karipap,", "dapat angin."], dari=(.5, .48, 1.34), ke=(.5, .48, 1.06)),
 dict(jenis="foto", mula=10.52, foto="bahan/isi.jpg", kesan=["wap"], pusat=(.48, .48), teks="Mak Teh *isi…*", dari=(.42, .44, 1.55), ke=(.46, .47, 1.16)),
 dict(jenis="foto", mula=13.22, tumpu=14.1, foto="bahan/kelim.jpg", teks=["…sampai susah", "nak tutup."], dari=(.46, .50, 1.12), ke=(.52, .47, 1.42)),
 dict(jenis="foto", mula=15.72, tumpu=16.7, foto="bahan/kuali.jpg", gelora=dict(tengah=(.50, .60), besar=(.355, .150), kekal=(5, 24)), kesan=["wap"], pusat=(.5, .58), teks=["Pukul *6* pagi,", "terus masuk kuali."], dari=(.5, .56, 1.42), ke=(.52, .52, 1.12)),
 dict(jenis="buka", mula=18.82, tumpu=20.0, foto="bahan/utuh.jpg", foto2="bahan/belah-penuh.jpg", teks=["Gigit pertama,", "terus jumpa kentang."]),
 dict(jenis="habis", mula=22.22, tumpu=24.95, penuh="bahan/dulang-penuh.jpg", kosong="bahan/dulang-kosong.jpg", susun=(3, 4), kawasan=(.08, .12, .92, .84), kira=["6:00", "9:00"], teks="Goreng pukul *6,*", teks2=["Pukul *9*", "dah habis."]),
 dict(jenis="penutup", mula=26.22, gambar="bahan/belah-penuh.jpg", wap=True, teks=["Esok, jangan", "sarapan angin."], tawaran="10 biji RM10", butang="Klik link di bawah untuk tempah"),
]
