# Arahan untuk Claude

Folder ni ada satu animation: **Squash & Stretch + Smoke Puff + Iris**. Watak dan produk memampat dan meregang masa bergerak. Asap kecil keluar bila produk dibuka atau dihentak. Skrin tutup dan buka dalam bentuk bulat bila tukar babak. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Karipap Mak Teh, dan penerangan setiap tetapan. Baca semua penerangan tu dulu.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `potong`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh Karipap Mak Teh. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong. Jangan reka harga, kelebihan, testimoni, stok atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Kegunaan setiap fail, dan babak mana dia masuk. Cari watak pembeli dan penjual, dan padankan perasaan muka dia dengan storyboard.
   - Perkataan besar, nombor dan ayat: dari storyboard dan suara.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/produk.png`.
   Gambar yang masih ada latar kosong: `python enjin/buat.py potong produk-saya/produk.jpg`, kemudian tengok tepi potongan tu dalam saiz penuh.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. `mula`, `tumpu` dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Watak yang sama kekal rupa dan baju dia dalam semua babak.
   - Produk ialah foto sebenar pengguna. Jangan lukis produk.
   - Mata watak tengok produk, bukan kamera, masa dia pegang atau makan.
   - Produk duduk di tangan watak, bukan terapung.
   - Bentuk, warna dan label produk sama dengan foto sebenar pengguna.
   - Tulisan mesti kontra dengan background. Engine laraskan sendiri dan beritahu kalau ada warna yang ditukar. Tengok gambar juga.
   - Tiada bahan contoh Karipap Mak Teh yang tertinggal: jenama, logo, warna, ayat, gambar.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Pose yang tiada akan guna pose terdekat, jadi enam pose tak wajib.
- Jangan tiru watak kartun terkenal.
- `MUZIK` ialah pilihan. Muzik contoh dibina sendiri. Muzik lain mesti ada izin.
- Tak semua jenis babak perlu diguna. Pilih yang bantu cerita, dan bilangan babak bebas.
- Gambar yang tak jadi (tangan pelik, bentuk berubah): beritahu babak mana dan biar pengguna putuskan nak generate semula atau tukar.
- Perlu internet masa render, untuk font.
