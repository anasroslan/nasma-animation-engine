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
#   padam = kotak tulisan yang nak dibuang (jenama orang lain). dekat, luas = jarak kamera (kecil = dekat). kabur, gelap = latar masa beku
#   Klip contoh: pexels.com/video/8134891 (muat turun sendiri, simpan sebagai produk-saya/klip-jam.mp4)
KLIP = dict(fail="../produk-saya/klip-jam.mp4", mula=0.2, beku=1.64, perlahan=.9,
            atas=(864, 1402), kanan=(679, 1239), bawah=(880, 1052), kiri=(1070, 1215), jejari=1.62, tinggi=.26,
            padam=[(815, 1255, 915, 1322)], dekat=23, luas=37, regang=2.3, tiang=[0, .9, 4], kabur=.35, gelap=.6, dedah=1.2)
# jalan = [mula, tamat, laju mesin]. 1 = laju sebenar. Gear dilajukan supaya nampak semua berkait, roda imbang diperlahankan supaya nampak sauh lepaskan gigi satu-satu
MASA = dict(masuk=.5, beku=2.1, buka=(3.5, 6.5), cantum=(34.8, 37.6), hidup=38.8, jalan=[[7.4, 11.8, 1], [12.8, 18.1, 3], [18.2, 28.6, .14], [28.9, 34.4, 1]])

_E, _K = "#cdb288", "#d6cfc2"
B_ = {b["nama"]: copy.deepcopy(b) for b in BAHAGIAN}
B_["jarum"]["isi"] = [
   dict(bentuk="kontur", titik=[[-.035, -.1], [.035, -.1], [.035, .3], [.10, .42], [0, .92], [-.10, .42], [-.035, .3]], tebal=.03, warna=_E, kemas="logam", pusing=[0, 157, 0]),
   dict(bentuk="kontur", titik=[[-.035, -.1], [.035, -.1], [.035, .26], [.095, .36], [.05, 1.36], [-.05, 1.36], [-.095, .36], [-.035, .26]], tebal=.03, warna=_E, kemas="logam", di=[0, .045, 0], pusing=[0, 90, 0]),
   dict(bentuk="kontur", titik=[[-.07, -.55], [.07, -.55], [.07, -.48], [.03, -.44], [.022, 1.45], [-.022, 1.45], [-.03, -.44], [-.07, -.48]], tebal=.016, bucu=0, warna=_E, kemas="logam", di=[0, .085, 0], pusing=[0, 28, 0]),
   dict(bentuk="silinder", jejari=.1, tebal=.14, warna=_E, kemas="logam", di=[0, .04, 0])]
B_["dail"]["isi"] = [dict(bentuk="silinder", jejari=1.7, tebal=.05, warna="#0e0e0d", kemas="plastik"), dict(bentuk="cakera", jejari=1.69, gambar="bahan/dail.png", kemas="getah", di=[0, .028, 0])]
for n in ("bezel", "badan"):
    for d in B_[n]["isi"]: d["warna"] = _K; d["kemas"] = "logam"
B_["bezel"]["isi"][0]["profil"] = [[1.72, -.14], [1.98, -.14], [2.05, -.10], [2.05, -.05], [1.80, .105], [1.75, .11], [1.72, .08], [1.72, -.14]]
B_["badan"]["isi"] = [dict(bentuk="putar", profil=[[1.74, -.38], [1.90, -.38], [2.02, -.26], [2.05, -.1], [2.05, .24], [2.0, .3], [1.74, .3], [1.74, -.38]], warna=_K, kemas="logam"),
   *[dict(bentuk="kontur", titik=[[-.23, -.1], [.23, -.1], [.22, .35], [.18, .82], [.14, .88], [-.14, .88], [-.18, .82], [-.22, .35]], tebal=.26, bucu=.05, warna=_K, kemas="logam", di=[x, -.06, z], pusing=[s*13, r, 0]) for x, z, r, s in [(1.27, -1.55, 0, -1), (-1.27, -1.55, 0, -1), (1.27, 1.55, 180, 1), (-1.27, 1.55, 180, 1)]],
   dict(bentuk="gear", jejari=.21, gigi=30, dalam_gigi=.012, tebal=.2, lubang=.01, warna=_K, kemas="logam", di=[2.16, .04, 0], pusing=[0, 0, 90]), dict(bentuk="silinder", jejari=.045, tebal=.75, warna=_K, kemas="logam", di=[1.72, .04, 0], pusing=[0, 0, 90])]
B_["kaca"]["isi"] = [dict(bentuk="silinder", jejari=1.72, tebal=.1, warna="#fff6e8", kemas="kaca"), dict(bentuk="cincin", jejari=1.73, dalam=1.69, tebal=.1, warna="#6f6c66", kemas="logam")]
# jarak = selang dari bahagian di bawahnya masa terbuka. diam = kekal atas tangan. kamera = lebih kecil lebih dekat
for n, j in dict(rotor=.5, skru=.75, gear=.8, spring=1.15, plat=.95, dail=.85, jarum=.6, bezel=.7, kaca=.55).items(): B_[n]["jarak"] = j
B_["spring"]["pasang"] = ["gear", 12.2, 13.1]
B_["badan"]["diam"] = B_["penutup"]["diam"] = True
B_["penutup"]["isi"] = [dict(bentuk="silinder", jejari=1.86, tebal=.1, warna="#2c2a28", kemas="plastik", bayang=False)] + [dict(bentuk="cincin", jejari=r, dalam=r-.03, tebal=.12, warna="#4a4743", kemas="plastik", bayang=False) for r in (1.6, 1.15, .7)]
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
