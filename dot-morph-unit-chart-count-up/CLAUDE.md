# Arahan untuk Claude

Folder ni ada satu animation: **Dot Morph + Unit Chart + Count-Up**. Titik yang sama bertukar bentuk, dari perkataan jadi carta. Satu titik satu nilai, jadi orang nampak banyak mana sebenarnya. Nombor naik sampai angka sebenar. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh kos karipap, dan penerangan setiap tetapan. Baca semua penerangan tu dulu.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `potong`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh kos karipap. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong. Jangan reka harga, kelebihan, testimoni, stok atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Nombor dan pecahan: dari storyboard, resit, jadual atau fail Excel. Kira semula jumlah dia.
   - Warna jenama: dari logo. Setiap kategori satu warna yang jelas beza.
   - Apa yang ditawarkan di hujung (template, app, borang, produk): ambil screenshot atau gambar sebenar dari folder pengguna. Kalau ada fail Excel, buka fail tu dan ambil gambar setiap kali satu angka diisi.
   - Nilai satu titik: pilih sendiri supaya jumlah titik antara 40 hingga 200.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/produk.png`.
   Gambar yang masih ada latar kosong: `python enjin/buat.py potong produk-saya/produk.jpg`, kemudian tengok tepi potongan tu dalam saiz penuh.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. `mula`, `tumpu` dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Jumlah semua kategori sama dengan jumlah penuh, dan hasil babak `ganda`, `bahagi` dan `balang` sama dengan kiraan sebenar.
   - Ayat pasal satu titik sama dengan nilai `SATU_TITIK`.
   - Nama kategori boleh dibaca, tiada yang bertindih.
   - Kategori yang ditonjolkan ialah perkara paling penting dalam cerita.
   - Cerita sampai: masalah dulu, kemudian pecahan nombor, kemudian apa orang patut buat. Orang yang tengok kali pertama mesti faham.
   - Babak penutup tunjuk benda sebenar yang ditawarkan, guna `skrin`. Nombor dalam screenshot sama dengan nombor dalam carta, dan `tonjol` kena tepat pada baris dia.
   - Setiap nombor keluar masa dia disebut: `masuk`, `tamat`, `pecah`, `ambil` dan `balik` ikut suara.
   - Tulisan mesti kontra dengan background. Engine laraskan sendiri dan beritahu kalau ada warna yang ditukar. Tengok gambar juga.
   - Tiada bahan contoh kos karipap yang tertinggal: jenama, logo, warna, ayat, gambar.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Carta boleh jalan dengan nombor sahaja. Gambar produk buat babak `jual` dan `habis` lagi mudah difaham.
- Babak bebas: buang atau tambah ikut cerita. `ganda` pun ada, kalau nak gandakan satu kumpulan.
- Satu video satu set nombor. Dua set nombor buat orang keliru.
- Perlu internet masa render, untuk font.
