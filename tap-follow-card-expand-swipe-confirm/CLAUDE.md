# Arahan untuk Claude

Folder ni ada satu animation: **Tap Follow + Card Expand + Swipe Confirm**. Kamera ikut jari, sampai ke butang sebelum ditekan. Kad kecil yang ditekan membesar jadi halaman penuh. Butang diseret, skrin terus bertukar jadi berjaya. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Kopi Mak, dan penerangan setiap tetapan. Baca semua penerangan tu dulu.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `potong`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh Kopi Mak. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong. Jangan reka harga, kelebihan, testimoni, stok atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Screenshot app: ambil warna, nama menu, pilihan, ayat butang dan langkah sebenar dari situ.
   - Gambar setiap pilihan dalam senarai, dan gambar hasil untuk penutup.
   - Harga dan masa siap: dari storyboard, borang atau screenshot. Kalau tiada, tanya.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/produk.png`.
   Gambar yang masih ada latar kosong: `python enjin/buat.py potong produk-saya/produk.jpg`, kemudian tengok tepi potongan tu dalam saiz penuh.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. `mula`, `tumpu` dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Cerita sampai: masalah sebelum guna app, cara guna, kemudian hasil dia. Orang yang tengok kali pertama mesti faham.
   - Masa dan nombor masuk akal: jam dalam `giliran`, `tunggu` dan `meja` ikut turutan, dan bilangan orang sama dengan beza nombor giliran.
   - Langkah dalam video sama dengan langkah sebenar app. Jangan tunjuk fungsi yang tak wujud.
   - Jari tepat atas butang, pilihan dan tombol seret masa ditekan.
   - Nama dan harga tak terpotong.
   - Masa siap dalam `SIAP` ialah masa yang betul. Kalau tiada masa, guna `dari=0`.
   - Tulisan mesti kontra dengan background. Engine laraskan sendiri dan beritahu kalau ada warna yang ditukar. Tengok gambar juga.
   - Tiada bahan contoh Kopi Mak yang tertinggal: jenama, logo, warna, ayat, gambar.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Kalau app tiada pilihan saiz, guna `PILIHAN = []`.
- Skrin ni dibina semula ikut app pengguna, bukan rakaman. Beritahu pengguna perkara tu.
- Turutan babak phone tetap. `giliran`, `tunggu` dan `meja` boleh dibuang kalau cerita tak perlukan.
- Perlu internet masa render, untuk font.
