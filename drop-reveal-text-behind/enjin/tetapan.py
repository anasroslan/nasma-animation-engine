# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Serum Seri.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah animation.py, render.py dan bunyi.py.
# Semua masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "serum-seri"                 # nama video dalam folder hasil
PANJANG = 33.4                      # panjang video
SUARA = "bahan/suara.wav"           # satu fail suara dari saat 0 sampai habis. None kalau belum ada

# DROP REVEAL
BENDA_JATUH = "titisan"             # "titisan", "serbuk" atau "serpihan"
WARNA_BENDA = ["#8a5206", "#d9962a", "#f6cf73", "#fff6dc"]   # gelap, utama, cerah, kilat
WARNA_AIR = ["#6f8ea0", "#a9c6d4", "#dcecf3", "#ffffff"]     # untuk babak yang dibuka dengan cara "air"
BUNYI_LETAK = 13.86                 # saat produk diletak atas meja. None kalau tiada

# TEXT BEHIND
# Warna ni untuk background cerah. Kalau background babak tu gelap, engine tukar tulisan jadi cerah sendiri supaya kontra.
# Nak tetapkan sendiri untuk satu babak: tambah warna_perkataan="#ffffff" atau warna_kapsyen="#ffffff" dalam babak tu
WARNA_PERKATAAN = "#7a4a26"
WARNA_KAPSYEN = "#43260f"
WARNA_CERAH = "#fff8ee"             # tulisan bila background gelap, dan tulisan atas butang

# PENUTUP
JENAMA = "Seri"
JENIS_PRODUK = "SERUM MUKA"
LOGO = "bahan/logo.svg"             # svg atau png lutsinar. None kalau tiada
WARNA_JENAMA = "#5a3316"
AJAKAN = "Nak cuba?"
BUTANG = "Klik link di bawah"

# BABAK, ikut turutan
#   klip       video menegak. Kalau lebih pendek daripada babak, engine perlahankan sendiri
#   potong     (dari, ke) dalam saat, kalau nak guna sebahagian klip sahaja. Contoh: potong=(0.2, 0.9)
#   mula       saat babak ni dibuka. Babak pertama mesti 0
#   buka       (x, y, cara) tempat benda pecah dalam bingkai 540 x 960
#              cara: "jatuh" = benda jatuh dulu, "terus" = terbuka tanpa benda jatuh, "air" = titisan air
#   zum        (dari, ke), dan pusat = (x%, y%) titik zum
#   anjak      turunkan gambar supaya ada ruang kosong di atas kepala atau produk (px). "auto": engine kira sendiri
#   cahaya     "suram" untuk masa ada masalah, "cerah" untuk selepas guna produk
#   perkataan  (teks, saiz, garis bawah huruf px, saat naik selepas babak dibuka, kesan)
#              engine scan benda paling besar di tengah klip: orang atau produk. Perkataan duduk di belakang benda tu
#              saiz dan garis boleh tulis "auto": engine cari bahagian atas benda tu dan pilih sendiri
#   depan      tulis "orang" atau "produk" kalau engine tersilap pilih. Biasanya tak perlu
#              kesan: "" biasa, "melekit", "bertompok", "serap"
#   jenis      "penutup" untuk babak terakhir. Babak lain tak perlu tulis
BABAK = [
 dict(klip="bahan/1-solek.mp4",  mula=0,    buka=None,              zum=(1.0,1.08),  pusat=(45,52),  anjak=0,   cahaya="suram", perkataan=("7.10",212,372,.49,"")),
 dict(klip="bahan/2-tisu.mp4",   mula=3.3,  buka=(270,470,"jatuh"), zum=(1.0,1.08),  pusat=(56,31),  anjak=100, cahaya="suram", perkataan=("Melekit",148,300,1.07,"melekit")),
 dict(klip="bahan/3-tompok.mp4", mula=6.7,  buka=(372,610,"terus"), zum=(1.08,1.02), pusat=(56,31),  anjak=100, cahaya="suram", perkataan=("Bertompok",97,290,1.22,"bertompok")),
 dict(klip="bahan/4-sinki.mp4",  mula=9.4,  buka=(430,420,"air"),   zum=(1.0,1.08),  pusat=(50,55),  anjak=0,   cahaya="suram", perkataan=("7.20",212,340,.70,"")),
 dict(klip="bahan/5-produk.mp4", mula=12.3, buka=(270,500,"jatuh")),
 dict(klip="bahan/6-titik.mp4",  mula=17.2, buka=(300,560,"jatuh"), zum=(1.02,1.09), pusat=(56,31),  anjak=100, cahaya="cerah", perkataan=("Dua titik",122,298,.93,"")),
 dict(klip="bahan/7-licin.mp4",  mula=20.2, buka=(330,610,"terus"), zum=(1.09,1.03), pusat=(56,31),  anjak=100, cahaya="cerah", perkataan=("Serap",184,300,1.2,"serap")),
 dict(klip="bahan/8-rata.mp4",   mula=23.6, buka=(372,610,"terus"), zum=(1.03,1.09), pusat=(56,31),  anjak=100, cahaya="cerah", perkataan=("Rata",206,300,.8,"")),
 dict(klip="bahan/9-siap.mp4",   mula=26.0, buka=(270,480,"jatuh"), zum=(1.05,1.0),  pusat=(45,100), anjak=0,   cahaya="cerah", perkataan=("7.25",212,322,.71,"")),
 dict(klip="bahan/10-penutup.mp4", mula=29.0, buka=(268,640,"jatuh"), jenis="penutup"),
]

# KAPSYEN: (mula, tamat, ayat). Ikut masa ayat disebut dalam suara
KAPSYEN = [
 (.35,3.3,"7.10 pagi. Lagi 20 minit kena keluar."), (3.75,6.7,"Serum tak kering lagi. Tisu pun melekat."),
 (7.15,9.4,"Dah lambat, sapu je lah bedak."), (10.2,12.3,"Kena basuh muka balik."),
 (12.7,14.95,"Esoknya, 7.10 pagi."), (15.0,17.2,"Kali ni, pakai Serum Seri."),
 (17.8,20.2,"Dua titik je, cukup satu muka."), (20.65,23.6,"Cepat serap. Tisu pun tak melekat."),
 (24.2,26.0,"Terus boleh pakai bedak."), (26.5,29.0,"Dah siap. Awal 5 minit."),
]
