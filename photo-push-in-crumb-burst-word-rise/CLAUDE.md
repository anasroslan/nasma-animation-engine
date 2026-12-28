# Arahan untuk Claude

Folder ni ada satu animation: **Photo Push-In + Crumb Burst + Word Rise**. Kamera masuk perlahan ke dalam foto, tepat pada produk. Serpihan produk terpelanting masa dibuka atau dihentak. Ayat naik satu perkataan demi satu, ikut suara. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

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
   - Kegunaan setiap fail, dan babak mana dia masuk. Cari pasangan foto dari sudut yang sama: tertutup dan dibuka, penuh dan kosong. Warna serpihan ikut produk.
   - Perkataan besar, nombor dan ayat: dari storyboard dan suara.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/produk.png`.
   Gambar yang masih ada latar kosong: `python enjin/buat.py potong produk-saya/produk.jpg`, kemudian tengok tepi potongan tu dalam saiz penuh.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. `mula`, `tumpu` dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Benda penting (tulisan atas resit, cip, isi produk) cukup besar untuk dibaca di phone.
   - Kamera berhenti tepat pada produk, bukan di tepi.
   - Dua foto dalam babak `buka` dan `habis` sejajar, tak melompat.
   - Serpihan hanya untuk produk yang memang ada serpihan.
   - Bentuk, warna dan label produk sama dengan foto sebenar pengguna.
   - Tulisan mesti kontra dengan background. Engine laraskan sendiri dan beritahu kalau ada warna yang ditukar. Tengok gambar juga.
   - Tiada bahan contoh Karipap Mak Teh yang tertinggal: jenama, logo, warna, ayat, gambar.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Foto terang dan tajam. Foto kecil akan nampak kabur bila kamera masuk dekat.
- Tak semua jenis babak perlu diguna. Pilih yang bantu cerita, dan bilangan babak bebas.
- Gambar yang tak jadi (tangan pelik, bentuk berubah): beritahu babak mana dan biar pengguna putuskan nak generate semula atau tukar.
- Perlu internet masa render, untuk font.
