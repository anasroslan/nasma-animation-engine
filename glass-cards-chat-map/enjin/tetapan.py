# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: servis aircond Dingin.
# Untuk perniagaan lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Semua masa dalam saat, ikut video siap. Kedudukan (x, y) dalam bingkai 540 x 960. Laluan fail dikira dari folder enjin.

NAMA = "dingin"                     # nama video dalam folder hasil
PANJANG = 48.6                      # panjang video
SUARA = "bahan/suara.wav"           # satu fail suara dari saat 0 sampai habis. None kalau belum ada

# JENAMA
JENAMA = "Dingin"
JENIS_PRODUK = "Servis aircond"
LOGO = "bahan/logo.svg"             # svg atau png lutsinar. None kalau tiada
LOGO_LATAR = None                   # "#ffffff" kalau logo anda warna gelap, supaya ia duduk atas petak putih
WARNA_JENAMA = "#1273e6"            # kad kaca, butang dan penutup ikut warna ni. Engine gelapkan sendiri supaya tulisan putih kontra
WARNA_KAPSYEN_LATAR = "#0b1f42"     # petak belakang kapsyen. Warna tulisan dipilih sendiri
AJAKAN = "Nak tempah?"
BUTANG = "Klik link di bawah"

# BABAK, ikut turutan
#   bahan      foto atau video menegak. Video pendek diperlahankan sendiri. potong=(dari, ke) untuk ambil sebahagian
#   mula       saat babak ni dibuka. Babak pertama mesti 0
#   buka       "pudar" atau "bulat" (terbuka dari tengah, elok selepas peta)
#   zum        (dari, ke), dan pusat = (x%, y%) titik zum
#   hadapan    supaya phone nampak di belakang orang: "auto" = engine scan orang, atau fail png/webp potongan sendiri
#              hadapan_titik=[(x, y)] tambah kerusi atau meja di titik tu
#   siang      (dari, ke) cahaya jadi pagi, kemudian perlahan-lahan jadi petang. angin=(x kiri, x kanan, y) udara sejuk turun
#   jenis      "peta" (peta=fail, jalan=(mula gerak, sampai)) atau "penutup". Babak terakhir mesti "penutup"
#   kad        senarai kad kaca. Setiap kad ada jenis, mula, pos=(x, y), dan tamat kalau habis sebelum atau selepas babak
#
# JENIS KAD
#   masa       teks=[(saat, "2:00", "pagi"), ...]   atau kira=(mula, tamat, minit dari, minit ke). 9.40 ialah 580
#   nilai      kad dengan butang tolak dan tambah. tajuk, dari, ke, tukar=(mula, tamat), langkah, unit
#   cincin     bulatan tolok. tajuk, dari, ke, tukar, had=(paling rendah, paling tinggi), warna=(rendah, tinggi), unit
#   undur      nombor besar bertukar sekali. tajuk, dari, ke, tukar=saat, unit
#   chat       phone. nama, mesej=[(saat, "aku"/"dia"/"hari", ayat, masa)], jam=[(saat, "9:00")], saiz, bawah=y tempat phone hilang
#   tempah     baris1, baris2, pilih=[(saat, nombor)], nombor dikira dari 0 dan sambung dari baris1 ke baris2, tekan=saat, butang, siap
#   notis      teks=[(saat, tajuk, ayat kecil), ...]
#   senarai    isi=[(saat siap, ikon, nama), ...] satu hingga tiga. Ikon: penapis paip tolok bintang jam rumah titis gunting alat hati kotak gambar
#   Setiap kad boleh tambah masuk= dan keluar= : "atas", "bawah", "kiri", "kanan"
BABAK = [
 dict(bahan="bahan/1-panas.jpg", mula=0, zum=(1,1.07), pusat=(60,70), kad=[
   dict(jenis="masa", mula=.09, tamat=5.33, pos=(20,54), lebar=184, masuk="atas", teks=[(0,"2:00","pagi")]),
   dict(jenis="nilai", mula=.61, tamat=5.33, pos=(26,238), tajuk="Remote", dari=24, ke=16, tukar=(2.34,3.91), unit="°"),
   dict(jenis="cincin", mula=.84, tamat=5.33, pos=(278,238), tajuk="Suhu bilik", dari=30, ke=30, tukar=(2,4), had=(14,34), unit="°")]),
 dict(bahan="bahan/2-tunggu.jpg", mula=5.47, zum=(1,1.09), pusat=(60,65), hadapan="bahan/2-depan.webp", siang=(8.74,12.47), kad=[
   dict(jenis="chat", mula=5.73, tamat=12.95, pos=(319,158), saiz=.72, bawah=700, nama="Hakim Servis Aircond", jam=[(9.1,"9:00"),(9.9,"11:00")],
        mesej=[(6.04,"hari","Khamis",""),(6.3,"aku","Bos, aircond saya tak sejuk. Bila boleh datang?","8:12 pagi"),(7.6,"dia","Esok pagi saya datang.","8:15 pagi"),
               (9.1,"hari","Jumaat",""),(10.68,"aku","Bos, jadi tak?","2:05 petang"),(11.82,"aku","Bos?","5:10 petang")]),
   dict(jenis="masa", mula=9.2, tamat=12.79, pos=(14,566), keluar="bawah", teks=[(9.2,"9:00","pagi"),(9.9,"11:00","pagi"),(10.6,"2:05","petang"),(11.6,"5:10","petang")]),
   dict(jenis="undur", mula=13.05, tamat=15.5, pos=(110,196), keluar="kiri", tajuk="Baki cuti tahunan", dari=8, ke=7, tukar=14.0, unit="hari"),
   dict(jenis="tempah", mula=15.65, tamat=23.6, pos=(24,56), masuk="kanan", baris1=["Jumaat","Sabtu","Ahad"], baris2=["8 pagi","10 pagi","12 tgh","2 petang","4 petang","6 petang"],
        pilih=[(19.95,1),(20.9,4)], tekan=22.1, butang="Tempah", siap="Sabtu, 10 pagi")]),
 dict(jenis="peta", mula=23.7, peta="bahan/peta.json", jalan=(24.7,29.2), kad=[
   dict(jenis="notis", mula=24.2, tamat=32.0, pos=(26,64), masuk="atas", teks=[(24.2,"Juruteknik on the way","Sampai pukul 10 pagi"),(29.5,"Juruteknik dah sampai","Sabtu, 10 pagi")]),
   dict(jenis="masa", mula=24.45, tamat=32.0, pos=(160,206), lebar=220, masuk="atas", teks=[(0,"9:40","pagi")], kira=(24.7,29.2,580,600))]),
 dict(bahan="bahan/4-sampai.jpg", mula=29.5, buka="bulat", zum=(1.12,1), pusat=(50,45)),
 dict(bahan="bahan/5-kerja.jpg", mula=32.09, zum=(1,1.12), pusat=(65,12), kad=[
   dict(jenis="senarai", mula=32.34, tamat=37.0, y=566, isi=[(33.4,"penapis","Filter"),(34.7,"paip","Coil"),(35.95,"tolok","Gas")])]),
 dict(bahan="bahan/6-sejuk.jpg", mula=37.2, zum=(1.06,1), pusat=(40,70), angin=(222,412,196), kad=[
   dict(jenis="masa", mula=37.6, tamat=42.0, pos=(20,54), lebar=184, masuk="atas", teks=[(0,"2:00","pagi")]),
   dict(jenis="nilai", mula=38.23, tamat=42.0, pos=(26,238), tajuk="Remote", dari=24, ke=24, unit="°"),
   dict(jenis="cincin", mula=38.45, tamat=42.0, pos=(278,238), tajuk="Suhu bilik", dari=30, ke=24, tukar=(39.2,40.7), had=(14,34), unit="°")]),
 dict(jenis="penutup", mula=42.5),
]

# KAPSYEN: (mula, tamat, ayat). Ikut masa ayat disebut dalam suara
KAPSYEN = [
 (.45,2.0,"Pukul 2 pagi."), (2.1,5.4,"Aircond dah 16, tapi bilik panas lagi."),
 (5.85,8.95,"Dah WhatsApp orang servis, dia kata esok pagi datang."), (9.05,10.35,"Tunggu punya tunggu,"), (10.35,12.8,"sampai petang tak datang-datang."),
 (12.85,15.3,"Hangus cuti sehari."), (15.95,17.2,"Kalau tempah dengan Dingin,"), (17.2,19.45,"anda boleh pilih nak dia datang pukul berapa."),
 (19.55,21.4,"Nak Sabtu, pukul 10 pagi?"), (21.55,23.5,"Tekan je."), (24.25,29.3,"Sabtu tu, 9.40 dia dah on the way."),
 (29.75,32.0,"Pukul 10, dah sampai depan rumah."), (32.55,33.9,"Dia cuci filter,"), (33.95,35.1,"cuci coil,"), (35.15,36.9,"check gas sekali."),
 (38.05,42.0,"Malam tu pasang 24 je pun dah sejuk."),
]
