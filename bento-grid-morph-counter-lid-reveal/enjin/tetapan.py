# SEMUA yang boleh ditukar ada dalam fail ni. Contoh: Kuih raya Dapur Kak Ton.
# Untuk produk lain: salin jadi tetapan_saya.py dan ubah salinan tu. Jangan ubah fail lain.
# Masa dalam saat, ikut video siap. Laluan fail dikira dari folder enjin.

NAMA = "kuih-raya"              # nama video dalam folder hasil
PANJANG = 32.7
SUARA = "bahan/suara.mp3"       # satu fail suara dari saat 0 sampai habis. None kalau belum ada

JENAMA = "Dapur Kak Ton"
LOGO = "bahan/logo.png"         # latar lutsinar. None kalau tiada, nama jenama ditulis sendiri

# WARNA jenama. Nama warna ni dipakai dalam KOTAK dan BABAK. Boleh tambah nama lain. Warna huruf dipilih sendiri supaya kontra
WARNA = dict(latar="#fff3da", utama="#d8412a", hijau="#0f6b4a", kuat="#f6b21b", ungu="#74285a", daun="#b9dba0", gelap="#1f1512")

# KOTAK: setiap petak dalam grid, bagi nama sendiri
#   kira      nombor besar yang berputar. titik=[[saat, nombor], ...], ayat di bawah, amaran=(dari, hingga) kotak bergegar
#   stok      produk dan baki. titik=[[saat, baki], ...], ayat guna {n}, habis=(dari, hingga) keluar cop
#   foto      satu gambar, atau dua gambar yang bertukar pada saat tukar (tulis dalam BABAK)
#   buka      penutup terbuka pada tumpu babak: luar (nampak penutup dari atas), dalam (gambar sama, dah terbuka). bentuk="bulat" atau "kotak"
#   lari      produk kecil bergolek. gambar latar lutsinar
#   anyam, bunga   corak bergerak
#   tulisan, butang
KOTAK = dict(
 hari=dict(jenis="kira", warna="utama", titik=[[0, 10], [4.8, 5], [9.12, 1], [20.75, 10]], ayat="hari lagi", amaran=(8.9, 10.4)),
 stok=dict(jenis="stok", warna="hijau", gambar="bahan/produk.png", ayat="Tinggal {n} balang", titik=[[0, 60], [1.6, 60], [3.2, 41], [4.7, 38], [5, 38], [6.3, 21], [6.6, 20], [8.6, 7], [9.2, 6], [10.5, 0], [20.5, 0], [20.9, 60]], habis=(10.5, 20.5), cop="HABIS"),
 kuih=dict(jenis="lari", warna="kuat", gambar="bahan/produk-kecil.png"),
 anyam=dict(jenis="anyam", warna="daun", warna2="#6fae46"),
 bunga=dict(jenis="bunga", warna="ungu"),
 tetamu=dict(jenis="foto", gambar="bahan/tetamu.jpg"),
 meja=dict(jenis="foto", gambar=["bahan/meja-penuh.jpg", "bahan/meja-licin.jpg"]),
 tin=dict(jenis="buka", luar="bahan/tin-tutup.jpg", dalam="bahan/tin-buka.jpg", bentuk="bulat", saiz="38.9%"),
 kata=dict(jenis="tulisan"),
 beli=dict(jenis="butang", warna="hijau", ayat="Klik link di bawah untuk tempah"),
)

# BABAK: mula, grid = {nama kotak: [x, y, lebar, tinggi]} dalam petak 6 lebar x 11 tinggi, tak boleh bertindih.
#   tulisan (kecil sendiri ikut kotak), warna kotak tulisan, keluar = saat perkataan pertama disebut, huruf = warna huruf (pilihan)
#   tumpu = saat penutup dibuka, tukar = saat gambar kedua keluar, papar = "stok", "produk" (besar, tanpa baki) atau "jenama" (dengan logo)
BABAK = [
 dict(mula=0, grid=dict(hari=[0, 0, 6, 8], stok=[0, 8, 3, 3], anyam=[3, 8, 3, 3])),
 dict(mula=1.6, grid=dict(hari=[0, 0, 6, 6], kata=[0, 6, 6, 2], stok=[0, 8, 3, 3], anyam=[3, 8, 3, 3]), tulisan="Dah beli kuih?", warna="gelap", keluar=1.75, saiz=56),
 dict(mula=3.0, grid=dict(kata=[0, 0, 6, 4], hari=[0, 4, 3, 3], stok=[3, 4, 3, 3], kuih=[0, 7, 6, 4]), tulisan="Nanti lah…", warna="kuat", keluar=3.05, saiz=88),
 dict(mula=4.75, grid=dict(hari=[0, 0, 6, 5], stok=[0, 5, 4, 4], bunga=[4, 5, 2, 4], kata=[0, 9, 6, 2]), tulisan="Belum beli lagi?", warna="gelap", keluar=5.3, saiz=50),
 dict(mula=6.45, grid=dict(stok=[0, 0, 3, 4], hari=[3, 0, 3, 4], kata=[0, 4, 6, 4], anyam=[0, 8, 2, 3], kuih=[2, 8, 4, 3]), tulisan="Esok lah…", warna="ungu", keluar=7.35, saiz=92),
 dict(mula=9.1, grid=dict(hari=[0, 0, 6, 7], stok=[0, 7, 6, 4])),
 dict(mula=10.55, grid=dict(stok=[0, 0, 6, 7], kata=[0, 7, 6, 4]), tulisan="Alamak!", warna="kuat", keluar=10.9),
 dict(mula=13.0, grid=dict(tetamu=[0, 0, 6, 7], kata=[0, 7, 6, 2], anyam=[0, 9, 2, 2], bunga=[2, 9, 2, 2], kuih=[4, 9, 2, 2]), tulisan="Assalamualaikum!", warna="hijau", keluar=13.7, saiz=45),
 dict(mula=15.75, grid=dict(tin=[0, 0, 6, 6], kata=[0, 6, 6, 3], bunga=[0, 9, 3, 2], kuih=[3, 9, 3, 2]), tulisan="Nasib baik ada biskut tin.", warna="gelap", keluar=15.85, saiz=54),
 dict(mula=17.9, grid=dict(tin=[0, 0, 6, 8], kata=[0, 8, 6, 3]), tumpu=17.95, tulisan="Benang. Dengan jarum.", warna="utama", keluar=18.35, saiz=62),
 dict(mula=20.5, grid=dict(hari=[0, 0, 3, 4], anyam=[3, 0, 3, 4], kata=[0, 4, 6, 3], stok=[0, 7, 6, 4]), tulisan="Tahun ni, tempah awal.", warna="kuat", keluar=20.65, saiz=60),
 dict(mula=22.55, grid=dict(stok=[0, 0, 6, 7], kata=[0, 7, 6, 4]), papar="produk", tulisan="Kuih sampai sebelum tetamu.", warna="ungu", keluar=22.65, saiz=64),
 dict(mula=24.7, grid=dict(meja=[0, 0, 6, 8], kata=[0, 8, 6, 3]), tukar=25.55, tulisan="Balang licin, tetamu belum balik.", warna="gelap", keluar=25.7, saiz=52),
 dict(mula=28.5, grid=dict(stok=[0, 0, 6, 7], kata=[0, 7, 6, 2], beli=[0, 9, 6, 2]), papar="jenama", tulisan="Tempahan raya dah buka", warna="kuat", keluar=28.8, saiz=34),
]
