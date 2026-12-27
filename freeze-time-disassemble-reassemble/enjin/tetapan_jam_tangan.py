# CONTOH DENGAN ORANG SEBENAR: orang pakai jam, masa berhenti, jam atas tangan dia terbuka. Salin fail ni kalau anda ada klip orang guna benda anda.
# Bahagian jam ada dalam tetapan_jam.py. Di sini cuma yang berlainan.
from tetapan_jam import *
import copy

ADEGAN = "klip"
NAMA = "jam-atas-tangan"
PANJANG = 40.7
WARNA = dict(tajuk="#f3f3ee", tajuk2="#ffc83d", tulisan="#ffffff", nombor="#ffd36a", siap="#5dff9a", gelap="#1c2733", sorot="#ffd9a0", lantai="#3b4048")

# KLIP: klip menegak, benda tu nampak jelas masa beku. mula, beku = saat dalam klip asal. Masa di hujung, klip yang sama jalan ke belakang supaya video berulang
#   atas, kanan, bawah, kiri = empat titik pada benda dalam gambar beku (piksel), sama jauh dari tengah. jejari dan tinggi titik tu ikut ukuran BAHAGIAN. Engine cari kedudukan 3D dari situ
#   padam = kotak tulisan yang nak dibuang (jenama orang lain). dekat, luas = jarak kamera (kecil = dekat). kabur, gelap = latar masa beku. kabur=0: gambar beku yang tajam dipakai masa kamera bergerak, jadi tak kabur. kabur_gerak = kabur gerakan 3D. bayang = bayang atas kulit (0 kalau badan benda ialah yang sebenar)
#   Klip contoh: pexels.com/video/6328383, dipotong menegak pada jam (muat turun sendiri, simpan sebagai produk-saya/klip-jam.mp4)
KLIP = dict(fail="../produk-saya/klip-jam.mp4", mula=1.88, beku=3.36, perlahan=.9,
            atas=(806.8, 1217.7), kanan=(957.6, 1536.7), bawah=(640.3, 1685.9), kiri=(493.1, 1368.4), jejari=1.62, tinggi=.26,
            padam=[[(709, 1300), (738, 1308), (732, 1339), (706, 1333)], [(759, 1320), (815, 1335), (812, 1366), (755, 1352)], [(647, 1545), (726, 1569), (722, 1586), (644, 1561)], [(632, 1671), (622, 1666), (611, 1661), (601, 1655), (592, 1649), (582, 1642), (573, 1634), (562, 1648), (572, 1656), (582, 1663), (592, 1670), (603, 1676), (614, 1682), (626, 1687)], [(733, 1690), (725, 1690), (718, 1690), (710, 1690), (703, 1689), (695, 1688), (688, 1687), (685, 1705), (693, 1706), (701, 1707), (709, 1708), (717, 1708), (725, 1708), (734, 1708)]],
            dekat=23, luas=39, regang=2.0, tiang=[0, .2, 4], kabur=0, gelap=.62, dedah=1.2, kabur_gerak=.18, bayang=0, tajuk="#1d2a38", tajuk2="#8a4a10")
# jalan = [mula, tamat, laju mesin]. 1 = laju sebenar. Gear dilajukan supaya nampak semua berkait, roda imbang diperlahankan supaya nampak sauh lepaskan gigi satu-satu
MASA = dict(masuk=.5, beku=2.1, buka=(3.5, 6.5), cantum=(34.8, 37.6), hidup=38.8, jalan=[[7.4, 11.8, 1], [12.8, 18.1, 3], [18.2, 28.6, .14], [28.9, 34.4, 1]])

_E, _K, _H = "#8d6a4c", "#d6c3a6", "#0e1317"   # emas jarum, emas badan, hitam garisan
B_ = {b["nama"]: copy.deepcopy(b) for b in BAHAGIAN}
def _jarum(p, w, y, sudut, warna="#5a4b42"):   # jarum leper emas dengan jalur hitam di tengah
    return [dict(bentuk="kontur", titik=[[-.055, -.27], [.055, -.27], [.035, 0], [w, .2], [w, p], [-w, p], [-w, .2], [-.035, 0]], tebal=.03, warna=warna, kemas="logam", di=[0, y, 0], pusing=[0, sudut, 0]),
            dict(bentuk="kontur", titik=[[-w*.42, .25], [w*.42, .25], [w*.42, p-.07], [-w*.42, p-.07]], tebal=.006, bucu=0, warna=_H, kemas="plastik", di=[0, y+.017, 0], pusing=[0, sudut, 0])]
B_["jarum"]["isi"] = [*_jarum(.71, .047, 0, 32), *_jarum(1.12, .043, .045, 10),
   dict(bentuk="kontur", titik=[[-.012, -.1], [-.036, -.39], [.036, -.39], [.012, -.1], [.008, 1.38], [-.008, 1.38]], tebal=.014, bucu=0, warna="#4a2a2c", kemas="plastik", di=[0, .085, 0], pusing=[0, 108.5, 0]),
   dict(bentuk="silinder", jejari=.11, tebal=.1, warna=_E, kemas="logam", di=[0, .02, 0]), dict(bentuk="silinder", jejari=.07, tebal=.12, warna="#4a2226", kemas="cat", di=[0, .045, 0])]
import math as _m
B_["dail"]["isi"] = [dict(bentuk="silinder", jejari=1.7, tebal=.05, warna="#d8cbb6", kemas="plastik"), dict(bentuk="cakera", jejari=1.69, gambar="bahan/dail.png", kemas="getah", di=[0, .028, 0]),
   *[dict(bentuk="kotak", saiz=[.115 if j == 0 else .08, .03, .43], bulat=.01, warna=_H, kemas="plastik", di=[1.355*_m.sin(j*_m.pi/6), .035, -1.355*_m.cos(j*_m.pi/6)], pusing=[0, -30*j, 0]) for j in range(12) if j != 3]]
B_["bezel"]["isi"] = [dict(bentuk="putar", profil=[[1.695, -.13], [1.74, -.13], [1.74, .05], [1.725, .05], [1.695, -.13]], warna="#d9c8ad", kemas="plastik"), dict(bentuk="putar", profil=[[1.735, -.12], [1.80, -.12], [1.80, .03], [1.785, .06], [1.75, .06], [1.735, .04], [1.735, -.12]], warna=_K, kemas="logam")]
# badan luar, butang dan tali ialah yang sebenar dalam klip. 3D cuma dinding dalam badan tu, tempat jentera duduk
B_["badan"]["isi"] = [dict(bentuk="putar", profil=[[1.73, -.38], [1.81, -.38], [1.81, .28], [1.79, .31], [1.75, .31], [1.73, .28], [1.73, -.38]], warna=_K, kemas="logam")]
B_["kaca"]["isi"] = [dict(bentuk="silinder", jejari=1.70, tebal=.1, warna="#fff6e8", kemas="kaca"), dict(bentuk="cincin", jejari=1.71, dalam=1.68, tebal=.1, warna="#cdb68f", kemas="plastik")]
# jarak = selang dari bahagian di bawahnya masa terbuka. diam = kekal atas tangan. kamera = lebih kecil lebih dekat
for n, j in dict(rotor=.46, skru=.68, gear=.74, spring=1.06, plat=.88, dail=.78, jarum=.54, bezel=.58, kaca=.46).items(): B_[n]["jarak"] = j
B_["spring"]["pasang"] = ["gear", 12.2, 13.1]
B_["badan"]["diam"] = B_["penutup"]["diam"] = True
B_["penutup"]["isi"] = [dict(bentuk="silinder", jejari=1.74, tebal=.1, warna="#2c2a28", kemas="plastik", bayang=False)] + [dict(bentuk="cincin", jejari=r, dalam=r-.03, tebal=.12, warna="#4a4743", kemas="plastik", bayang=False) for r in (1.6, 1.15, .7)]
BAHAGIAN = list(B_.values())

LABEL = [
 ["SPRING UTAMA", 7.2, 12.0, "spring", [[38, " jam", "tahan lepas jam ditanggalkan", 8.9]], dict(fungsi="Punca kuasa jam. Bila spring ni mengembang, dia pusingkan semua gear.")],
 ["GEAR", 13.1, 18.0, "gear", [[25, " biji", "batu permata kurangkan geseran", 14.8]], dict(titik=[-.347, -.1, .316], kamera=.92, fungsi="Hantar kuasa spring ke jarum jam, minit dan saat pada kelajuan berlainan.")],
 ["SAUH", 18.6, 23.3, "gear", [[8, " kali", "tahan dan lepas dalam sesaat", 20.3]], dict(titik=[-.166, .07, -.5425], kamera=.3, fungsi="Tahan gear dan lepaskan gigi dia satu-satu, supaya spring tak habis sekaligus.")],
 ["RODA IMBANG", 23.9, 28.4, "gear", [[28800, "", "ayunan sejam", 25.4]], dict(titik=[.053, .02, -.829], kamera=.6, fungsi="Berayun kiri kanan sama laju. Setiap ayunan gerakkan sauh, jadi jarum jalan tepat.")],
 ["ROTOR", 29.1, 34.2, "rotor", [[2, " arah", "pusing ke mana pun, spring diketatkan", 31.0]], dict(titik=[0, .03, .12], kamera=1.05, fungsi="Pusing bila tangan bergerak, dan ketatkan spring. Sebab tu tak perlu bateri.")],
]
# detik = satu bunyi detik jam. Engine letak satu detik setiap kali sauh berhentak, ikut MASA jalan
BUNYI = dict(buka="bahan/buka.mp3", cantum="bahan/cantum.mp3", detik="bahan/detik.mp3", masuk=None, dengung=None, pergi=None)
