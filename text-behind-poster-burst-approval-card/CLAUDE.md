# Arahan untuk Claude

Folder ni ada satu animation: **Text Behind + Poster Burst + Approval Card**. Muka pengguna bercakap dengan perkataan besar di belakang kepala, satu arahan ditaip, poster keluar dari laptop, AI jumpa satu yang tak lengkap dan tanya dulu, pengguna pilih, poster siap dan masuk jadual. Tugas kau: buat video yang sama untuk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh, dan penerangan setiap tetapan. Baca semua penerangan tu dulu.
- `enjin/buat.py`: jalankan `dengar`, `semak` atau `video`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah. `enjin/bahan/`: contoh sahaja, jangan guna dalam video pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Jangan reka harga, masa, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia bebas. Buka setiap klip, gambar dan teks, kemudian kenal pasti sendiri:
   - Video muka, dan apa yang dia sebut.
   - 3 hingga 5 poster siap atau foto, dan satu yang tak lengkap. Apa yang tak lengkap tu (tiada headline, harga, tarikh, logo)?
   - Poster siap: tengok kawasan tulisan dia (`kawasan`). Foto sahaja: ayat poster mesti dari fakta pengguna.
   - Warna jenama, dari logo atau poster. Foto pengguna pegang laptop, kalau ada.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Video muka belum dipotong? Tawarkan untuk potong dulu: buang bahagian dia berhenti, berfikir, tersangkut dan berulang. Ayat mesti habis, dan senaraikan apa yang dibuang. Kalau video tu dah dipotong oleh pengguna, jangan potong atau ubah suara dia.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Isi `NAMA`, `VIDEO`, `PANJANG` dan `BAHASA`, kemudian jalankan `python enjin/buat.py dengar tetapan_saya`. Kau dapat masa setiap perkataan.
5. Storyboard: ikut storyboard pengguna. Kalau belum ada, tulis sendiri dari ayat yang dia sebut: ayat, babak jenis apa, dan apa yang keluar.
6. Isi `POSTER`, `SOALAN`, `PILIHAN`, `WARNA` dan `BABAK` dalam `tetapan_saya.py`. Masa setiap perkataan ikut hasil `dengar`. Babak boleh dibuang, diulang atau ditukar tempat.
7. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Ayat atas skrin hanya apa yang dia sebut, keluar masa dia disebut, dan betul ejaannya.
   - Muka, mulut dan mata tak tertutup.
   - Perkataan besar di belakang kepala masih boleh dibaca, dan tepi rambut, topi atau tudung kemas.
   - Kad soalan duduk bawah muka. Soalan tu kena dengan poster yang tak lengkap.
   - Poster yang bertanda merah memang yang tak lengkap, dan kotak `kurang` duduk di tempat yang kosong.
   - Poster selepas dibetulkan ialah poster yang sama, dah lengkap.
   - Hari dan masa dalam jadual ikut fakta pengguna.
   - `serpihan` kena dengan produk: salji untuk benda sejuk, kertas untuk promosi, None kalau tak sesuai.
   - Tiada tulisan yang terlalu kecil. Kalau kecil, pendekkan ayat.
   - Tiada nama customer, nombor telefon atau maklumat peribadi dalam gambar.
   - Tiada bahan contoh yang tertinggal.
8. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna.

## Ingat
- Nama AI ditulis ikut yang pengguna memang guna. Jangan kata AI buat benda yang dia tak buat.
- Komen dalam telefon ialah lakonan. Jangan letak nama orang sebenar.
- Muka dan suara kekal asal. Rakaman 60 fps dirender 60 fps, jangan turunkan ke 30.
- `dengar` kali pertama muat turun model, dan font diambil masa render, jadi perlukan internet. Rakaman tak dihantar keluar.
- Render ambil beberapa minit. Jalankan di latar belakang, satu render pada satu masa.
