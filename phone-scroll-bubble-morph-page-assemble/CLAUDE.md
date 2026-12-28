# Arahan untuk Claude

Folder ni ada satu animation: **3D Phone Scroll + Bubble Morph + Page Assemble**. Page sebenar keluar dari phone dan discroll. Soalan pelanggan bertukar jadi bahagian page, sampai page siap. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Cili Kering Mak Teh, dan penerangan setiap tetapan.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `tangkap`.
- `enjin/tangkap.py`: tangkap page penuh pada lebar phone. `enjin/skrin.py`: cari skrin phone dalam foto.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh Mak Teh. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Jangan reka harga, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Kegunaan setiap fail, dan babak mana dia masuk. Foto mana yang ada phone berskrin kosong.
   - Page yang nak discroll: link, fail `.html` atau screenshot panjang.
   - Soalan pelanggan, jawapan, nombor dan ayat: dari storyboard dan suara. Suara mana milik watak mana.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/1.jpg`.
5. Tangkap setiap page: `python enjin/buat.py tangkap "https://alamat-page" ../produk-saya/page-1.jpg`. Fail `.html` pun boleh. Tengok hasilnya: kalau ada popup, gambar kosong atau maklumat peribadi, betulkan dulu. Kalau page tu sekat tangkapan, minta pengguna bagi screenshot panjang.
6. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav` untuk setiap fail. Dua watak: isi `SUARA` sebagai senarai (mula, fail, dari, hingga), dan tambah 1 di hujung kapsyen watak kedua. Babak dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
7. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Skrin duduk tepat dalam phone. Mula dengan `skrin="auto"`. Kalau tersasar, contohnya phone yang senget, tulis empat bucu skrin tu sendiri.
   - Page dalam phone berhenti di bahagian yang elok dibaca, bukan separuh gambar. Laraskan `henti`.
   - Soalan yang ditanya dalam chat sama dengan soalan yang bertukar jadi bahagian page.
   - Jam dalam chat bergerak ke depan, dan ayat mesej macam orang biasa berbalas mesej.
   - Kapsyen tak tutup benda penting. Kapsyen panjang dipecah dua.
   - Tulisan mesti kontra dengan background. Kalau keluar KURANG, betulkan sebelum tunjuk. Tengok gambar juga.
   - Tiada bahan contoh Mak Teh yang tertinggal: jenama, warna, kapsyen, page, suara.
8. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Bilangan babak bebas. Tak perlu semua jenis: `page` dan `bina` sahaja pun dah cukup untuk video pendek.
- Tiada foto phone? Buang `skrin`. Senarai chat keluar dalam phone sendiri.
- Guna page pengguna sendiri, atau page yang dia ada izin tunjuk.
- Jangan guna nama, nombor telefon atau chat pelanggan sebenar.
- Foto pegun dah cukup, sebab phone yang bergerak. Klip pun boleh.
- Perlu internet masa render, untuk font.
