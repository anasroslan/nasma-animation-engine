# Arahan untuk Claude

Folder ni ada satu animation: **Drop Reveal + Text Behind**. Satu benda jatuh, pecah dan buka babak baru. Perkataan besar naik dari belakang orang atau produk. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Serum Seri, dan penerangan setiap tetapan.
- `enjin/buat.py`: jalankan `semak`, `video` atau `ayat`.
- `enjin/orang.py`: scan benda paling besar di tengah klip (orang atau produk), potong bentuk dia, dan letak perkataan di belakang dia.
- `enjin/animation.py`, `render.py`, `bunyi.py`, `warna.py`, `orang.py`, `perlahan.py`: enjin. Jangan ubah, kecuali pengguna minta bentuk benda jatuh yang belum ada.
- `enjin/bahan/`: bahan contoh Serum Seri. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna (video, suara, logo, storyboard) ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong. Jangan reka harga, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Kegunaan setiap fail, dan babak mana dia masuk. Benda yang jatuh ikut produk: titisan, serbuk atau serpihan.
   - Perkataan besar, nombor dan ayat: dari storyboard dan suara.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. `1.mp4` untuk babak 1, `2.mp4` untuk babak 2, dan seterusnya. Kalau storyboard belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/1.mp4`.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. Babak dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dan betulkan sendiri dulu:
   - Perkataan tak terkeluar di tepi. Perkataan panjang perlu saiz lebih kecil.
   - Mula dengan `perkataan=("...", "auto", "auto", ...)` dan `anjak="auto"`. Engine cari bahagian atas orang atau produk dan pilih saiz sendiri. Lepas tu laraskan dengan nombor kalau perlu.
   - Semak `babak N: orang` atau `produk` yang engine tulis. Kalau tersilap, tambah `depan="orang"` atau `depan="produk"` dalam babak tu.
   - Bahagian bawah perkataan duduk sikit di belakang kepala atau produk, dan masih boleh dibaca. Tengok tepi rambut, tudung dan produk: potongan mesti kemas.
   - Tengok setiap klip dari mula sampai habis. Kalau ada bahagian yang tak kena (tangan pelik, ekspresi lari dari cerita, produk berubah bentuk), guna `potong=(dari, ke)` untuk ambil bahagian yang elok.
   - Klip pendek diperlahankan sendiri. Kalau engine tulis "Perlahan sangat", pendekkan babak tu atau guna klip lebih panjang.
   - Produk dalam klip mesti sama dengan produk sebenar pengguna: bentuk, warna dan tulisan label. Kalau lain, beritahu dia.
   - Tulisan mesti kontra dengan background. Engine pilih warna sendiri dan tulis nilai kontra setiap babak. Kalau keluar KURANG, betulkan sebelum tunjuk. Tengok gambar juga, jangan percaya nombor sahaja.
   - Tiada bahan contoh Serum Seri yang tertinggal: jenama, logo, warna, kapsyen, klip.
   - Ekspresi orang kena dengan cerita: ada masalah guna `suram`, dah selesai guna `cerah`.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna.

## Ingat
- Bilangan babak bebas. Tak perlu sepuluh.
- Klip paling cantik ada ruang kosong di atas kepala atau produk, dan kamera yang diam. Tudung, topi, apa-apa warna rambut dan background gelap pun boleh. Background yang terlalu sibuk buat perkataan susah dibaca: beritahu pengguna dan cadangkan klip lain.
- Scan kali pertama perlukan internet untuk muat turun model (kira-kira 35 MB). Lepas tu ia disimpan. Scan jalan dalam komputer pengguna, klip tak dihantar keluar.
- `anjak` hanya untuk dinding kosong. Ia pantulkan bahagian atas gambar, jadi benda di belakang akan nampak berulang.
- `BUNYI_LETAK = None` kalau tiada babak produk diletak atas meja.
- Perlu internet masa render, untuk font.
