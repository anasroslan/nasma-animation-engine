# CONTOH BENDA LAIN: jam automatik (nombor ikut jentera ETA 2824-2). Salin fail ni jadi tetapan_saya.py dan tukar BAHAGIAN ikut benda anda.
# Masa dalam saat video. Laluan fail dikira dari folder enjin.

ADEGAN = "benda"
NAMA = "jam-automatik"
PANJANG = 27.0
SAIZ = 1.75                     # besar benda atas lantai (tajuk selebar 3.35)

TAJUK = [["DALAM JAM", 1], ["AUTOMATIK", 1], ["ADA APA?", 2]]
METER = dict(kuasa=0, unit="")
WARNA = dict(tajuk="#f3f3ee", tajuk2="#ffc83d", tulisan="#ffffff", nombor="#ffc83d", siap="#5dff9a", gelap="#262d35", sorot="#3aa0ff", lantai="#3b4048")

# MASA: masuk = benda sampai | beku = lampu jadi gelap | buka, cantum = (mula, tamat) | hidup = lampu terang balik, kemudian benda pergi
MASA = dict(masuk=1.5, beku=2.4, buka=(4.2, 7.2), cantum=(20.4, 23.2), hidup=23.7)

# BAHAGIAN: dari atas ke bawah. rapat = tempat masa bercantum, keluar = sejauh mana dia bergerak masa terbuka. y ialah atas-bawah
#   Satu bahagian boleh ada beberapa bentuk dalam isi=[...]. Ukuran bebas (contoh ni sentimeter), engine besarkan ikut SAIZ
#   bentuk: silinder, cincin(jejari, dalam, tebal), kotak(saiz=[lebar, tebal, panjang], bulat), bola, kubah(jejari, tinggi), gear(jejari, gigi, tebal), bilah(dalam, jejari, lebar, berapa),
#           gegelung(jejari, tinggi, lilitan, dawai), lingkar(spring leper: dalam, jejari, lilitan, dawai), paip(titik, jejari), putar(profil), kontur(titik, tebal), rata(saiz), cakera(jejari). gambar = foto atas permukaan
#   titik = tempat garisan label kena (kalau tak ditulis, engine cari sendiri), tengok = tinggi kamera
#   di = kedudukan, pusing = darjah, ulang = salin keliling bulatan, putar = pusingan sesaat. kemas: logam, berus, cat, plastik, getah, kaca, kain
E_, K_, H_, P_ = "#d9b36a", "#c9ced6", "#14181f", "#a8adb5"
from math import cos, sin, pi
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
 dict(nama="spring", rapat=[-.75, .08, -.55], keluar=[.75, .55, .55], tengok=.62, isi=[dict(bentuk="cincin", jejari=.66, dalam=.6, tebal=.22, warna=E_, kemas="berus"), dict(bentuk="lingkar", dalam=.12, jejari=.58, lilitan=7, dawai=.022, warna="#7f8c9c", kemas="logam"), dict(bentuk="silinder", jejari=.11, tebal=.26, warna=P_, kemas="logam"), dict(bentuk="gear", jejari=.78, gigi=64, tebal=.05, warna=E_, kemas="berus", di=[0, -.13, 0], putar=.05, lubang=.12)]),
 dict(nama="gear", rapat=[0, -.02, 0], keluar=[0, -.35, 0], tengok=.62, isi=[dict(bentuk="silinder", jejari=1.62, tebal=.07, warna=P_, kemas="berus", di=[0, -.1, 0]),
   dict(bentuk="gear", jejari=.62, gigi=48, tebal=.07, warna=E_, kemas="berus", di=[-.55, .02, .5], putar=.12), dict(bentuk="gear", jejari=.46, gigi=36, tebal=.07, warna=E_, kemas="berus", di=[.45, .06, .75], putar=-.2), dict(bentuk="gear", jejari=.34, gigi=28, tebal=.07, warna=K_, kemas="logam", di=[.95, .02, .15], putar=.3),
   dict(bentuk="gear", jejari=.2, gigi=16, tebal=.12, warna=K_, kemas="logam", di=[-.55, .08, .5], putar=.12), dict(bentuk="cincin", jejari=.5, dalam=.43, tebal=.06, warna=E_, kemas="logam", di=[.25, .1, -.72]), dict(bentuk="kotak", saiz=[.9, .035, .06], bulat=.02, warna=E_, kemas="logam", di=[.25, .1, -.72], putar=.6), dict(bentuk="lingkar", dalam=.08, jejari=.32, lilitan=6, dawai=.01, warna="#3f6fd0", kemas="logam", di=[.25, .15, -.72]),
   *[dict(bentuk="silinder", jejari=.055, tebal=.05, warna="#c81e4a", kemas="cat", di=[x, .13, z]) for x, z in [(-.55, .5), (.45, .75), (.95, .15), (.25, -.72), (-.9, -.6)]]]),
 dict(nama="rotor", rapat=[0, -.2, 0], keluar=[0, -1.0, 0], tengok=.5, titik=[0, .1, 0], isi=[dict(bentuk="kontur", titik=[[1.5*cos(a*pi/24), 1.5*sin(a*pi/24)] for a in range(25)] + [[-1.15, 0], [-.2, -.12], [.2, -.12], [1.15, 0]], tebal=.1, warna=E_, kemas="berus", putar=.35), dict(bentuk="silinder", jejari=.2, tebal=.16, warna=K_, kemas="logam")]),
 dict(nama="badan", rapat=[0, 0, 0], keluar=[0, -1.75, 0], isi=[dict(bentuk="putar", profil=[[1.74, -.38], [1.96, -.38], [2.08, -.24], [2.1, .2], [2.02, .3], [1.74, .3], [1.74, -.38]], warna=K_, kemas="berus"),
   *[dict(bentuk="kontur", titik=[[-.21, -.1], [.21, -.1], [.19, .3], [.13, .66], [.06, .74], [-.06, .74], [-.13, .66], [-.17, .3]], tebal=.24, bucu=.05, warna=K_, kemas="logam", di=[x, -.1, z], pusing=[s*16, r, 0]) for x, z, r, s in [(1.08, -1.72, 0, -1), (-1.08, -1.72, 0, -1), (1.08, 1.72, 180, 1), (-1.08, 1.72, 180, 1)]],
   dict(bentuk="gear", jejari=.26, gigi=26, tebal=.26, lubang=.01, warna=K_, kemas="logam", di=[2.26, -.02, 0], pusing=[0, 0, 90])]),
 dict(nama="penutup", rapat=[0, -.42, 0], keluar=[0, -2.3, 0], isi=[dict(bentuk="silinder", jejari=1.86, tebal=.1, warna=P_, kemas="berus"), dict(bentuk="cincin", jejari=1.6, dalam=1.5, tebal=.13, warna=K_, kemas="logam"), dict(bentuk="silinder", jejari=.1, tebal=.13, warna=H_, kemas="plastik", di=[0, 0, 1.72], ulang=6)]),
]

# LABEL: [nama atas skrin, mula, tamat, nama bahagian, [[nombor, akhiran, keterangan, saat nombor naik]]]. Engine cari titik dan kamera sendiri
LABEL = [
 ["SPRING UTAMA", 8.0, 11.6, "spring", [[38, " jam", "simpan tenaga bila penuh", 8.5]]],
 ["GEAR", 12.2, 15.8, "gear", [[28800, "", "ayunan sejam", 12.7], [25, " biji", "batu permata", 13.1]]],
 ["ROTOR", 16.4, 19.8, "rotor", [[360, "°", "pusing ikut gerak tangan", 16.9]]],
]

SUARA, POTONG = None, None
# BUNYI: masuk, dengung (masa berhenti), buka, cantum, pergi = satu fail setiap kejadian, atau None
#   kerja = bunyi benda tu bergerak: [fail, dB, [(saat, kuat 0 hingga 1), ...]]. tambah = [fail, saat, dB]
BUNYI = dict(buka="bahan/buka.mp3", cantum="bahan/cantum.mp3", masuk=None, dengung=None, pergi=None,
             kerja=[["bahan/detik.mp3", -27, [(0, 0), (.8, .8), (2.2, .8), (3.0, 0), (11.9, 0), (12.6, 1), (15.2, 1), (16.0, .35), (19.6, .35), (20.4, 0), (23.3, 0), (23.8, .9), (25.6, .8), (26.8, 0)]]])
