# Arahan untuk Claude

Folder ni ada satu animation: **Theme Switch + Checklist + Before After**. Satu cerita, enam tema yang boleh ditukar: keynote, berita, poster cetak, cetakan retro, cat air dan game retro. Muka pengguna bercakap, senarai kerja ditanda satu-satu, gambar sebelum bertukar jadi selepas, dan nombor lama diganti nombor baru. Tugas kau: buat video yang sama untuk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh, dan penerangan setiap tetapan. Baca semua penerangan tu dulu.
- `enjin/buat.py`: jalankan `dengar`, `semak` atau `video`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah. `enjin/bahan/gambar-*.jpg`, `mentah.jpg` dan `siap.jpg`: contoh sahaja.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Jangan reka harga, masa, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia bebas. Buka setiap klip, gambar dan teks, kemudian kenal pasti sendiri:
   - Video muka, dan apa yang dia sebut.
   - Sepasang gambar atau klip sebelum dan selepas, dari sudut yang sama.
   - 1 hingga 6 gambar kerja, produk atau rakaman, dan klip cara lama kalau ada.
   - Langkah kerja sebenar, dan nombor sebenar sebelum dan selepas (masa, harga, bilangan).
   - Tema: ikut pilihan pengguna. Kalau dia tak pilih, pilih satu yang kena dengan bisnes dia: keynote untuk teknologi, berita untuk pengumuman dan promosi, poster untuk jualan, cetak untuk makanan dan keluarga, cat untuk kraf, bayi dan perkahwinan, game untuk anak muda.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Video muka belum dipotong? Tawarkan untuk potong dulu: buang bahagian dia berhenti, berfikir, tersangkut dan berulang. Ayat mesti habis, dan senaraikan apa yang dibuang. Kalau video tu dah dipotong oleh pengguna, jangan potong atau ubah suara dia.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Isi `NAMA`, `VIDEO`, `PANJANG` dan `BAHASA`, kemudian jalankan `python enjin/buat.py dengar tetapan_saya`. Kau dapat masa setiap perkataan.
5. Storyboard: ikut storyboard pengguna. Kalau belum ada, tulis sendiri dari ayat yang dia sebut: ayat, babak jenis apa, dan gambar apa yang keluar. Susunan yang elok: hook, masalah cara lama, cara baru, proses, hasil, ajakan.
6. Isi `BABAK` dalam `tetapan_saya.py`. Masa setiap perkataan ikut hasil `dengar`. Babak boleh dibuang, diulang atau ditukar tempat.
7. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Ayat atas skrin hanya apa yang dia sebut, dan betul ejaannya.
   - Muka, mulut dan mata tak tertutup. Dalam babak `senarai`, laraskan `turun` supaya kepala duduk bawah tulisan.
   - Setiap langkah ditanda masa kerja tu disebut atau berlaku.
   - Gambar sebelum dan selepas ialah benda yang sama, dan bahagian penting tak terpotong (`fokus`).
   - Nombor sama dengan fakta pengguna, dan nombor lama serta baru guna unit yang sama.
   - Tiada tulisan yang terlalu kecil. Kalau kecil, pendekkan ayat atau tambah baris baru.
   - Tiada nama customer, nombor telefon atau maklumat peribadi dalam gambar.
   - Tiada bahan contoh yang tertinggal.
8. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna.
9. Kalau dia nak tengok tema lain: tukar `TEMA` dan `NAMA` sahaja, kemudian render semula. Cerita dan masa kekal.

## Ingat
- Satu video satu tema. Jangan campur dua tema dalam satu video.
- Muka dan suara kekal asal. Rakaman 60 fps dirender 60 fps, jangan turunkan ke 30.
- Boleh juga tanpa muka: guna `klip` dalam setiap babak `tajuk` dan `senarai`, dan letak suara narrator dalam `SUARA`.
- `dengar` kali pertama muat turun model, dan font diambil masa render, jadi perlukan internet. Rakaman tak dihantar keluar.
- Render ambil beberapa minit. Jalankan di latar belakang, satu render pada satu masa.
