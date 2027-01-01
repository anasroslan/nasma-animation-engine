# Arahan untuk Claude

Folder ni ada satu animation: **3D Timeline + Exploded Layers + Phone Carousel**. Muka pengguna bercakap, rakaman dia jadi timeline 3D yang dipotong dan disusun sendiri, video terpisah jadi lapisan, arahan ditaip dan kerja siap satu-satu, masa lama diganti masa baru, hasil berpusing dalam phone, kemudian produk. Tugas kau: buat video yang sama untuk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh, dan penerangan setiap tetapan. Baca semua penerangan tu dulu.
- `enjin/buat.py`: jalankan `dengar`, `semak` atau `video`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah. `enjin/bahan/`: contoh sahaja, jangan guna dalam video pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Jangan reka harga, masa, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia bebas. Buka setiap klip, gambar dan teks, kemudian kenal pasti sendiri:
   - Video muka, dan apa yang dia sebut. Klip lain yang ada muka dia.
   - Rakaman asal yang belum dipotong, kalau ada: ukur panjang dia untuk `jam`.
   - 2 hingga 5 hasil siap yang menegak, dan di mana hasil tu dipakai.
   - Langkah kerja, dan masa sebenar dulu dan sekarang.
   - Gambar untuk penutup: cover, kotak, poster atau skrin.
   - Warna jenama, dari logo.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Video muka belum dipotong? Ukur dulu panjang asal, panjang lepas buang yang tersasul, dan panjang lepas buang ruang senyap. Tiga nombor tu untuk `jam`. Lepas tu tawarkan untuk potong: buang bahagian dia berhenti, berfikir, tersangkut dan berulang. Ayat mesti habis, dan senaraikan apa yang dibuang. Kalau video tu dah dipotong oleh pengguna, jangan potong atau ubah suara dia.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Isi `NAMA`, `VIDEO`, `PANJANG` dan `BAHASA`, kemudian jalankan `python enjin/buat.py dengar tetapan_saya`. Kau dapat masa setiap perkataan.
5. Storyboard: ikut storyboard pengguna. Kalau belum ada, tulis sendiri dari ayat yang dia sebut: ayat, babak jenis apa, dan apa yang keluar.
6. Isi `BABAK`, `PETAK`, `GRAFIK`, `TINGGI` dan `WARNA` dalam `tetapan_saya.py`. Masa setiap perkataan ikut hasil `dengar`. Babak `potong` perlukan sekurang-kurangnya 8 saat. Babak lain boleh dibuang atau ditukar tempat.
7. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Ayat atas skrin hanya apa yang dia sebut, keluar masa dia disebut, dan betul ejaannya.
   - Muka, mulut dan mata tak tertutup.
   - Bahagian merah tercabut masa dia sebut buang, dan ruang senyap tertutup masa dia sebut potong.
   - `jam`: panjang asal, lepas buang silap dan lepas rapat ikut rakaman sebenar.
   - Masa dulu dan sekarang sama dengan fakta pengguna. Jangan reka.
   - Kerja dalam babak `ejen` memang dibuat, dan ditanda masa kerja tu disebut.
   - Kepala duduk tepat di bawah lengkung dalam babak `masa` (`paras`), dan kepala tak terpotong (`fokus`).
   - Setiap skrin phone kena dengan nama di bawahnya. Gambar produk tak herot.
   - Tiada tulisan yang terlalu kecil. Kalau kecil, pendekkan ayat.
   - Tiada nama customer, nombor telefon atau maklumat peribadi dalam gambar.
   - Tiada bahan contoh yang tertinggal.
8. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna.

## Ingat
- Ayat "100% AI yang edit" hanya kalau memang betul untuk video pengguna.
- Boleh juga tanpa suara muka: `VIDEO = None`, guna `klip` dalam setiap babak muka, dan ayat atas skrin ikut storyboard pengguna. Kalau ada suara narrator, letak dalam `SUARA`.
- Pilih klip yang dia tengah bercakap dan pandang kamera. Setiap babak guna klip berbeza.
- Muka dan suara kekal asal. Rakaman 60 fps dirender 60 fps, jangan turunkan ke 30.
- `dengar` kali pertama muat turun model, dan font diambil masa render, jadi perlukan internet. Rakaman tak dihantar keluar.
- Render ambil beberapa minit. Jalankan di latar belakang, satu render pada satu masa.
