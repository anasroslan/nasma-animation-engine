# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: kelas bina sales page, cerita Cili Kering Mak Teh.
# Untuk bisnes lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Semua masa dalam saat, ikut video siap. Kedudukan (x, y) dalam bingkai 540 x 960. Laluan fail dikira dari folder enjin.

NAMA = "cili-mak-teh"               # nama video dalam folder hasil
PANJANG = 69.3                      # panjang video

# SUARA: None kalau belum ada | "bahan/suara.mp3" satu fail dari saat 0 | senarai (mula, fail, dari, hingga) kalau dua watak bercakap
C, M = "bahan/pencerita.mp3", "bahan/mak-teh.mp3"
SUARA = [
 (0.5, C, 0.03, 1.72), (2.45, C, 1.74, 2.72), (3.7, M, 0, 1.7), (6.4, C, 2.8, 5.17), (9.05, M, 1.83, 5.52),
 (13.2, C, 5.7, 8.5), (16.1, M, 5.66, 7.78), (18.6, C, 8.8, 10.55), (20.55, M, 8.13, 10.1), (23.5, C, 10.66, 12.62),
 (25.75, M, 10.36, 12.72), (28.6, C, 12.83, 15.66), (31.5, C, 15.67, 16.72), (32.8, M, 13.13, 14.6), (37.3, C, 16.82, 20.4),
 (43.4, M, 14.78, 17.74), (47.0, C, 20.58, 23.2), (49.8, M, 17.85, 20.0), (54.1, C, 23.3, 25.3), (56.35, C, 25.37, 26.68),
 (57.75, C, 26.8, 28.33), (59.3, M, 20.15, 22.93), (63.1, C, 28.45, 30.75), (65.45, C, 30.8, 31.6), (66.45, C, 31.7, 32.86),
]

# JENAMA. Engine tukar warna tulisan sendiri kalau tak cukup kontra
WARNA_JENAMA = "#a81714"            # kepala page, butang, kursor
WARNA_AKSEN = "#ffd35c"             # harga dan butang penutup
WARNA_PAGE = "#fff6e6"              # latar page yang dibina
KAPSYEN_CERITA = ("#7c0f10", "#fff6e6")     # petak dan tulisan kapsyen pencerita
KAPSYEN_WATAK = ("#fff6e6", "#8d1011")      # petak dan tulisan kapsyen watak kedua
AJAKAN = "Nak belajar?"
BUTANG = "Klik link di bawah"

# BABAK, ikut turutan. Setiap babak ada bahan (foto atau klip latar 9:16) dan mula
#   kamera   [(saat, x, y, zum, y skrin)]  titik (x, y) dalam foto dibawa ke tengah skrin. Boleh tinggal
#   kabur    kaburkan latar sikit bila phone besar di depan. buka="pudar" kalau nak bertukar perlahan
#   skrin    phone yang memang ada dalam foto, skrin dia hitam kosong. "auto" = engine cari sendiri, atau empat bucu [(x, y), ...]
#   jenis    foto     latar sahaja
#            notis    phone atas meja menyala, notifikasi keluar. notis=(nama, ayat), saat, getar, jam. gembira=True untuk bunyi order
#            senarai  senarai chat masuk satu demi satu. chat=[(saat, nama, ayat, jam)]. kira=(mula, tamat, dari, ke) bilangan mesej naik
#            chat     nama, mesej=[(saat, "dia"/"aku", ayat, masa)]. Tambah dict(gambar, tajuk, ayat) di hujung untuk kad link
#            page     3D PHONE SCROLL: satu hingga tiga page sebenar keluar dari phone dan discroll. page=[gambar panjang dari buat.py tangkap]
#                     asal=(x, y) tempat phone keluar. henti=[[0, 800, 1500], ...] kalau nak pilih sendiri bahagian yang berhenti
#            bina     BUBBLE MORPH + PAGE ASSEMBLE: prompt ditaip, page naik, setiap soalan bertukar jadi satu bahagian page (dua hingga empat)
#                     soalan: tanya, tajuk, isi. isi = ayat | ("tahap", 3, 5, "ayat") | [("kiri", "kanan"), ...] jadual. gambar tak wajib
#            penutup  page=["bina", ...] page yang siap tadi di tengah. Babak terakhir mesti penutup
MEJA = [(190.7,691.5), (268.4,651.9), (440.0,745.1), (363.9,799.7)]       # phone senget atas meja: empat bucu ditulis sendiri
PAGE = ["bahan/page-tudung.jpg", "bahan/page-hartanah.jpg", "bahan/page-takaful.jpg"]
BABAK = [
 dict(jenis="notis", bahan="bahan/dapur.mp4", mula=0, kamera=[(0,262,300,1.95), (1.5,262,310,1.75,470), (3.1,300,560,1.18,520), (5.3,306,610,1.26,520), (6.15,316,728,5.4)],
      skrin=MEJA, jam="9:12", tarikh="Isnin, 14 Jun", getar=2.4, saat=2.74, notis=("Kak Siti", "Pedas tak Mak Teh?")),
 dict(jenis="senarai", bahan="bahan/tangan.jpg", mula=6.15, kamera=[(6.15,270,470,3.3,440), (6.9,270,452,2.72,400), (12.9,270,452,2.86,400)], skrin="auto",
      chat=[(5.8,"Kak Siti","Pedas tak Mak Teh?","9:12"), (7.48,"Azlan","Tahan berapa lama?","9:20"), (8.75,"Puan Rozi","Pos Sabah boleh?","9:31"), (10.02,"Haikal","Pedas tak ni?","9:44"), (11.05,"Kak Yam","Boleh tahan lama ke?","9:52")]),
 dict(jenis="senarai", bahan="bahan/tangan.jpg", mula=12.9, kamera=[(12.9,270,508,1.16,470), (18.3,270,500,1.28,470)], skrin="auto", jam="11:05", kira=(13.66,17.4,3,12),
      chat=[(0,"Kak Siti","Pedas tak Mak Teh?","9:12"), (0,"Azlan","Tahan berapa lama?","9:20"), (0,"Puan Rozi","Pos Sabah boleh?","9:31"), (0,"Haikal","Pedas tak ni?","9:44"), (0,"Kak Yam","Boleh tahan lama ke?","9:52")]),
 dict(jenis="chat", bahan="bahan/dapur-malam.jpg", mula=18.3, kamera=[(18.3,300,500,1.1,470), (28.2,290,500,1.2,470)], nama="Puan Rozi", jam=[(0,"10:42"), (23.5,"10:43")],
      mesej=[(18.3,"dia","Pos Sabah boleh?","9:31 AM"), (21.5,"aku","Boleh kak. Nak berapa botol?","10:42 PM"), (23.5,"dia","Takpe Mak Teh, saya dah beli kat kedai lain","10:43 PM")]),
 dict(jenis="page", bahan="bahan/dapur-kosong.jpg", mula=28.2, kabur=2.4, kamera=[(28.2,280,620,1.06,520), (29.8,270,600,1.12), (34.4,270,595,1.15)], asal=(238,781), page=PAGE, henti=[[0,754,1528], [0,1018,1939], [0,842,1420]]),
 dict(jenis="bina", bahan="bahan/dapur-kosong.jpg", mula=34.4, kabur=2.4, kamera=[(34.4,270,595,1.15), (46.7,270,580,1.3)],
      prompt=(35.0,36.35,"Buat sales page untuk Pes Cili Kering Mak Teh. Jawab siap-siap soalan pelanggan: pedas ke tak, tahan berapa lama, harga pos."), page_mula=36.95,
      produk=dict(gambar="bahan/botol-depan.webp", nama="Pes Cili\nKering\nMak Teh", ayat="Tumis je\ndengan bawang.", harga="RM15", saiz="350 g"),
      soalan=[dict(saat=39.05, tanya="Pedas tak Mak Teh?", tajuk="Tahap pedas", isi=("tahap",3,5,"Pedas sedang")),
              dict(saat=40.6, tanya="Tahan berapa lama?", tajuk="Cara simpan", isi="Tahan 3 bulan.\nSimpan dalam peti ais.", gambar="bahan/botol-belakang.webp"),
              dict(saat=42.15, tanya="Pos Sabah boleh?", tajuk="Harga pos", isi=[("Semenanjung","RM8"), ("Sabah dan Sarawak","RM15")])], butang=(43.6,"Beli sekarang")),
 dict(jenis="chat", bahan="bahan/dapur-kosong.jpg", mula=46.7, kamera=[(46.7,270,700,1.95), (53.9,270,690,1.95)], masuk="tepi", nama="Faizal", jam=[(0,"11:20"), (52.3,"11:22")],
      mesej=[(47.4,"dia","Mak Teh, pedas tak? Tahan berapa lama?","11:20 AM"), (50.0,"aku","Semua ada kat sini ya","11:20 AM",dict(gambar="bahan/botol-depan.webp", tajuk="Pes Cili Kering Mak Teh", ayat="Tahap pedas, cara simpan, harga pos")), (52.3,"dia","Ok Mak Teh, saya order","11:22 AM")]),
 dict(jenis="notis", bahan="bahan/dapur.mp4", mula=53.9, kamera=[(53.9,262,320,1.7,470), (55.4,262,330,1.6,470), (57.2,300,560,1.18,520), (62.4,304,590,1.24,520)],
      skrin=MEJA, jam="10:18", tarikh="Isnin, 14 Jun", getar=56.3, saat=56.65, notis=("Order masuk", "Pes Cili Kering, 2 botol"), gembira=True),
 dict(jenis="penutup", bahan="bahan/dapur-kosong.jpg", mula=62.45, kabur=2.4, kamera=[(62.45,304,590,1.24,520), (63.6,270,520,1.08,500), (69.3,270,560,1.12,520)], asal=(290,800),
      page=["bina", "bahan/page-hartanah.jpg", "bahan/page-takaful.jpg"], atas="Kelas Bina Sales Page\nDengan AI"),
]

# KAPSYEN: (mula, tamat, ayat). Tambah 1 di hujung kalau watak kedua yang bercakap
KAPSYEN = [
 (0.45, 3.55, "Mak Teh tengah kisar cili, phone berbunyi."), (3.65, 5.6, "Eh, siapa pulak ni?", 1), (6.35, 8.95, "Hari-hari orang tanya benda yang sama."),
 (9.0, 12.8, "Mestilah pedas, nama pun cili!", 1), (13.15, 16.0, "Nak balas, tangan penuh cili."), (16.05, 18.2, "Aduh, kejap, kejap! Tangan aku ni!", 1),
 (18.55, 20.4, "Malam baru sempat balas."), (20.5, 22.9, "Boleh kak, nak berapa botol?", 1), (23.45, 25.6, "Orang tu dah beli kat kedai lain."),
 (25.7, 28.1, "Alahai... melepas.", 1), (28.55, 30.05, "Hujung minggu tu, dia belajar"), (30.05, 32.7, "buat sales page sendiri guna AI."),
 (32.75, 34.3, "Boleh ke aku buat ni?", 1), (37.25, 38.55, "Semua soalan tadi,"), (38.55, 41.6, "dia jawab siap-siap dalam satu page."),
 (43.35, 46.4, "Eh, jadi! Cantiknya!", 1), (46.95, 49.7, "Lepas ni siapa tanya, dia bagi link je."), (49.75, 52.5, "Nah, semua ada kat sini ya.", 1),
 (54.05, 56.2, "Mak Teh kisar cili macam biasa."), (56.3, 59.2, "Phone berbunyi lagi, kali ni order!"), (59.25, 62.1, "Alhamdulillah, ada order!", 1),
]
