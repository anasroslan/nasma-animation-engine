# Arahan untuk Claude

Folder ni ada satu animation: **Split Screen + Wipe Slider + Fabric Text**. Skrin jadi dua, garisan ditolak ke tepi, dan tulisan dicetak atas kain ikut kedut kain. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Tudung Satin Melur, dan penerangan setiap tetapan.
- `enjin/buat.py`: jalankan `semak`, `video` atau `ayat`.
- `enjin/scan.py`: kenal benda yang lalu atas kain (contoh: seterika), tangan, kawasan kain dan gerakan kain.
- `enjin/kain.py`: lipatan kain, warna kain dan tulisan atas kain.
- `enjin/animation.py`, `tulis.py`, `render.py`, `bunyi.py`, `suara.py`, `perlahan.py`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh Melur. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna (klip, foto, suara, logo, storyboard) ada di folder luar, salin masuk ke `produk-saya` dulu. Jangan reka harga, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Mana satu sebelah kiri (yang bermasalah) dan mana satu sebelah kanan (produk pengguna).
   - Babak mana setiap fail masuk, dan bahagian klip yang elok.
   - Tulisan, nombor dan ayat: dari storyboard dan suara.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut. Dua sebelah skrin mesti ada sebab: dua orang, dua hari, atau sebelum dan selepas.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/kiri.mp4`.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. Babak dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Pilih jenis setiap babak ikut cerita:
   - `belah`: dua foto atau klip. `garisan` tentukan garisan tu bergerak ke mana dan bila. `kira` untuk nombor yang naik atau turun.
   - `cetak`: tulisan atas kain. Kalau klip ada benda yang lalu atas kain, isi `benda` dan `kain`: titik (x, y) pada gambar pertama klip, dikira dalam bingkai 1080 x 1920. Engine ikut benda tu, dan kain jadi licin di laluan dia. Kalau foto sahaja, guna `laluan`.
   - `jam`, `klip`, `jalur` dan `penutup`: rujuk penerangan dalam `tetapan.py`.
   - `kedut` hanya untuk kain. Produk lain (cat, servis cuci, ubah suai) tak perlu.
7. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dan betulkan sendiri dulu:
   - Kiri dan kanan mesti sudut dan jarak yang sama. Kalau lain sangat, beritahu pengguna.
   - Tulisan atas kain boleh dibaca, tak tertutup oleh label, tangan atau garisan. Alihkan guna `letak` dan `saiz`.
   - Huruf tak duduk atas tangan atau benda. Kalau scan tersilap, alihkan titik `benda` atau `kain`.
   - Tulisan mesti kontra dengan background. Engine tukar warna sendiri dan tulis apa yang ditukar. Tengok gambar juga.
   - Label kiri dan kanan tak menutup produk. Alihkan guna `label_y`.
   - Kain contoh yang dibina guna code tak tertinggal. Iklan mesti guna foto atau klip kain sebenar pengguna.
   - Tiada bahan contoh Melur yang tertinggal: jenama, logo, warna, kapsyen, suara.
   - Kedut dan beza dua sebelah mesti jujur, ikut produk sebenar. Jangan tambah `kedut` pada kain pesaing yang bernama.
8. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna.

## Ingat
- Bilangan babak bebas.
- Klip untuk `benda` dan `kain`: phone diam, kain satu warna, cahaya dari tepi supaya lipatan nampak.
- Scan kali pertama perlukan internet untuk muat turun model. Lepas tu ia disimpan. Klip 3 saat ambil lebih kurang 2 minit, sekali sahaja. Jalankan di background, jangan ulang kalau nampak lama. Scan jalan dalam komputer pengguna, klip tak dihantar keluar.
- Klip pendek diperlahankan sendiri ikut panjang babak.
- Perlu internet masa buat tulisan, untuk font.
