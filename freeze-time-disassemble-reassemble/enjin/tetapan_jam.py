# CONTOH BENDA LAIN: jam automatik (nombor ikut jentera ETA 2824-2). Salin fail ni jadi tetapan_saya.py dan tukar BAHAGIAN ikut benda anda.
# Masa dalam saat video. Laluan fail dikira dari folder enjin.

ADEGAN = "benda"
NAMA = "jam-automatik"
PANJANG = 31.5
SAIZ = 1.75                     # besar benda atas lantai (tajuk selebar 3.35)

TAJUK = [["DALAM JAM", 1], ["AUTOMATIK", 1], ["ADA APA?", 2]]
METER = dict(kuasa=0, unit="")
WARNA = dict(tajuk="#f3f3ee", tajuk2="#ffc83d", tulisan="#ffffff", nombor="#ffc83d", siap="#5dff9a", gelap="#262d35", sorot="#3aa0ff", lantai="#3b4048")

# MASA: masuk = benda sampai | beku = lampu jadi gelap | buka, cantum = (mula, tamat) | hidup = lampu terang balik, kemudian benda pergi
#   jalan = [mula, tamat, laju mesin]. 1 = laju sebenar. Gear laju sikit, roda imbang perlahan supaya nampak sauh lepaskan gigi satu-satu
MASA = dict(masuk=1.5, beku=2.4, buka=(4.2, 7.2), cantum=(24.8, 27.6), hidup=28.1, jalan=[[8.2, 11.2, 1], [12.4, 16.1, 3], [16.2, 20.3, .14], [20.6, 24.4, 1]])

# BAHAGIAN: dari atas ke bawah. rapat = tempat masa bercantum, keluar = sejauh mana dia bergerak masa terbuka. y ialah atas-bawah
#   Satu bahagian boleh ada beberapa bentuk dalam isi=[...]. Ukuran bebas (contoh ni sentimeter), engine besarkan ikut SAIZ
#   bentuk: silinder, cincin(jejari, dalam, tebal), kotak(saiz=[lebar, tebal, panjang], bulat), bola, kubah(jejari, tinggi), gear(jejari, gigi, tebal), bilah(dalam, jejari, lebar, berapa),
#           gegelung(jejari, tinggi, lilitan, dawai), lingkar(spring leper: dalam, jejari, lilitan, dawai), paip(titik, jejari), putar(profil), kontur(titik, tebal), rata(saiz), cakera(jejari). gambar = foto atas permukaan
#   titik = tempat garisan label kena (kalau tak ditulis, engine cari sendiri), tengok = tinggi kamera
#   di = kedudukan, pusing = darjah, ulang = salin keliling bulatan, putar = pusingan sesaat. kemas: logam, berus, cat, plastik, getah, kaca, kain
E_, K_, H_, P_ = "#d9b36a", "#c9ced6", "#14181f", "#a8adb5"
from math import cos, sin, pi
import jentera_jam as jj
MESIN = dict(hz=4, gigi=20, kunci=3)   # 4 ayunan sesaat = 28,800 sejam. gigi = roda pelepas
def _tanda(r, z): return [dict(bentuk="kotak", saiz=[.07 if i % 3 else .13, .03, .24 if i % 3 else .32], bulat=.02, warna="#f6f2e6", kemas="cat", di=[r*sin(i*pi/6), .035, r*cos(i*pi/6)], pusing=[0, i*30, 0]) for i in range(12)]
BAHAGIAN = [
 dict(nama="kaca", rapat=[0, .52, 0], keluar=[0, 3.3, 0], isi=[dict(bentuk="silinder", jejari=1.72, tebal=.12, warna="#dfefff", kemas="kaca"), dict(bentuk="cincin", jejari=1.73, dalam=1.68, tebal=.13, warna="#dfefff", kemas="logam")]),
 dict(nama="bezel", rapat=[0, .44, 0], keluar=[0, 2.55, 0], isi=[dict(bentuk="putar", profil=[[1.72, -.14], [2.04, -.14], [2.06, -.08], [1.86, .14], [1.74, .14], [1.72, .10], [1.72, -.14]], warna=K_, kemas="logam")]),
 dict(nama="jarum", rapat=[0, .34, 0], keluar=[0, 1.95, 0], isi=[
   dict(bentuk="kontur", titik=[[-.05, -.28], [.05, -.28], [.1, .55], [0, .98], [-.1, .55]], tebal=.03, warna="#f6f2e6", kemas="cat", pusing=[0, 55, 0]),
   dict(bentuk="kontur", titik=[[-.045, -.32], [.045, -.32], [.08, .9], [0, 1.42], [-.08, .9]], tebal=.03, warna="#f6f2e6", kemas="cat", di=[0, .045, 0], pusing=[0, -60, 0]),
   dict(bentuk="kontur", titik=[[-.012, -.45], [.012, -.45], [.008, 1.5], [-.008, 1.5]], tebal=.014, bucu=0, warna="#d8432f", kemas="cat", di=[0, .085, 0], putar=-.0167),
   dict(bentuk="silinder", jejari=.1, tebal=.14, warna=E_, kemas="logam", di=[0, .04, 0])]),
 dict(nama="dail", rapat=[0, .24, 0], keluar=[0, 1.35, 0], isi=[dict(bentuk="silinder", jejari=1.7, tebal=.05, warna="#123a5e", kemas="cat"), dict(bentuk="cincin", jejari=1.7, dalam=1.58, tebal=.07, warna="#0c2a45", kemas="cat"), dict(bentuk="cincin", jejari=.62, dalam=.6, tebal=.06, warna=E_, kemas="logam"), *_tanda(1.36, 0)]),
 # Dari sini jentera sebenar, dibina dalam jentera_jam.py. pasang = laras spring turun dan berkait dengan gear sebelum mesin jalan
 dict(nama="plat", rapat=[0, 0, 0], keluar=[0, .85, 0], isi=jj.plat_utama("bahan/tarikh.png")),
 dict(nama="spring", rapat=[jj.LARAS[0], -.14, -jj.LARAS[1]], keluar=[0, .42, 0], tengok=.62, pasang=["gear", 11.8, 12.7], isi=jj.laras()),
 dict(nama="gear", rapat=[0, -.14, 0], keluar=[0, -.35, 0], tengok=.7, isi=jj.jentera()),
 dict(nama="skru", rapat=[0, -.36, 0], keluar=[0, -.55, 0], isi=jj.skru_jambatan()),
 dict(nama="rotor", rapat=[0, -.38, 0], keluar=[0, -1.1, 0], tengok=.5, titik=[0, .03, 1.3], isi=jj.automatik()),
 dict(nama="badan", rapat=[0, 0, 0], keluar=[0, -1.75, 0], isi=[dict(bentuk="putar", profil=[[1.74, -.38], [1.96, -.38], [2.08, -.24], [2.1, .2], [2.02, .3], [1.74, .3], [1.74, -.38]], warna=K_, kemas="berus"),
   *[dict(bentuk="kontur", titik=[[-.21, -.1], [.21, -.1], [.19, .3], [.13, .66], [.06, .74], [-.06, .74], [-.13, .66], [-.17, .3]], tebal=.24, bucu=.05, warna=K_, kemas="logam", di=[x, -.1, z], pusing=[s*16, r, 0]) for x, z, r, s in [(1.08, -1.72, 0, -1), (-1.08, -1.72, 0, -1), (1.08, 1.72, 180, 1), (-1.08, 1.72, 180, 1)]],
   dict(bentuk="gear", jejari=.26, gigi=26, tebal=.26, lubang=.01, warna=K_, kemas="logam", di=[2.26, -.02, 0], pusing=[0, 0, 90])]),
 dict(nama="penutup", rapat=[0, -.50, 0], keluar=[0, -2.3, 0], isi=[dict(bentuk="silinder", jejari=1.86, tebal=.1, warna=P_, kemas="berus"), dict(bentuk="cincin", jejari=1.6, dalam=1.5, tebal=.13, warna=K_, kemas="logam"), dict(bentuk="silinder", jejari=.1, tebal=.13, warna=H_, kemas="plastik", di=[0, 0, 1.72], ulang=6)]),
]

# LABEL: [nama atas skrin, mula, tamat, nama bahagian, [[nombor, akhiran, keterangan, saat nombor naik]]]. Engine cari titik dan kamera sendiri
# Tambahan pilihan di hujung label: dict(titik=[x, y, z] tempat garisan kena, kamera=0.6 lebih dekat)
LABEL = [
 ["SPRING UTAMA", 8.0, 11.4, "spring", [[38, " jam", "simpan tenaga bila penuh", 8.5]]],
 ["GEAR", 12.7, 16.0, "gear", [[25, " biji", "batu permata", 13.2]], dict(titik=[-.347, -.1, .316], kamera=.92)],
 ["RODA IMBANG", 16.5, 20.1, "gear", [[28800, "", "ayunan sejam", 17.0]], dict(titik=[.053, .02, -.829], kamera=.6)],
 ["ROTOR", 20.8, 24.2, "rotor", [[360, "°", "pusing ikut gerak tangan", 21.3]], dict(titik=[0, .03, .12], kamera=1.05)],
]

SUARA, POTONG = None, None
# BUNYI: masuk, dengung (masa berhenti), buka, cantum, pergi = satu fail setiap kejadian, atau None
#   kerja = bunyi benda tu bergerak: [fail, dB, [(saat, kuat 0 hingga 1), ...]]. tambah = [fail, saat, dB]
#   detik = bunyi jam. Engine letak satu detik setiap kali sauh berhentak, ikut MASA jalan
BUNYI = dict(buka="bahan/buka.mp3", cantum="bahan/cantum.mp3", detik="bahan/detik.mp3", masuk=None, dengung=None, pergi=None)
