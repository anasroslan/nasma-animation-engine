# Arahan untuk Claude

Folder ni ada satu animation: **Freeze Time + Disassemble + Reassemble**. Satu benda bergerak masuk, masa berhenti, benda tu terbuka satu-satu, kamera masuk ke setiap bahagian dengan nombor teknikal, kemudian semua bercantum balik dan masa jalan semula. Satu shot. Tugas kau: buat video yang sama untuk benda pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan_jam.py`: contoh benda lain (jam). **Ini acuan untuk hampir semua benda.** Baca semua penerangan dalam dia dulu.
- `enjin/tetapan.py`: contoh kapal terbang dengan narrator. `enjin/tetapan_ringkas.py`: kapal yang sama tanpa narrator.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `bunyi`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah. Bentuk khas ditulis dalam fail baru `enjin/bentuk_saya.js`.
- `enjin/bahan/`: bunyi dan suara contoh. `buka.mp3` dan `cantum.mp3` boleh diguna untuk benda logam lain.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Tanya benda penting yang kosong.
3. Senaraikan bahagian dari atas ke bawah: nama, bentuk, ukuran, warna. Ikut gambar sebenar pengguna. Tanya kalau tak pasti.
4. Cari nombor teknikal dari sumber rasmi (pengeluar, manual, badan pensijilan). Tunjuk nombor dan sumber kepada pengguna. Sumber bercanggah: guna angka paling selamat. Jangan reka nombor.
5. Cadangkan storyboard: bahagian mana diterangkan, ikut turutan apa, nombor apa, dan ayat narrator. Tunggu pengguna setuju.
6. Salin `tetapan_jam.py` jadi `tetapan_saya.py` (kapal terbang: salin `tetapan.py`). Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/buka.mp3`.
   - Satu bahagian boleh ada banyak bentuk dalam `isi`. Lebih teliti bentuk dia, lebih nampak sebenar.
   - Bentuk yang tak ada dalam senarai: tulis `BENTUK.nama = d => geometri three.js` dalam `bentuk_saya.js`.
7. Suara: jalankan `python enjin/buat.py ayat produk-saya/suara.mp3`. `LABEL` dan masa setiap babak ikut ayat tu, dan nombor naik masa ia disebut. Guna `POTONG` untuk letak setiap ayat pada babak dia. Belum ada suara: `SUARA = None`.
8. Bunyi: satu bunyi untuk setiap kejadian. Kalau pengguna belum ada, tulis prompt Inggeris untuk ElevenLabs Sound Effects ikut benda dia:
   `[benda] [apa yang dia buat], [laju atau berapa kali], [dekat atau jauh], realistic recording, no music, no voices`
9. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Benda tu nampak macam benda sebenar masa tertutup, dari atas dan dari tepi.
   - Tiada bahagian yang menembusi bahagian lain masa tertutup.
   - Bahagian yang diterangkan tak terlindung, dan garisan kena pada dia.
   - Nombor tak terkeluar skrin, dan tak menutup bahagian yang diterangkan.
   - Tulisan mesti kontra dengan background. Engine laraskan sendiri dan beritahu kalau ada warna yang ditukar.
   - Tiada tulisan atau nombor contoh yang tertinggal.
10. Tunjuk gambar semak kepada pengguna. Bila dia setuju, jalankan `python enjin/buat.py video tetapan_saya`. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Atas skrin hanya nama bahagian dan nombor. Jangan tulis apa yang orang dah nampak ("sekarang ia terbuka"). Narrator pun sama: fakta teknikal sahaja.
- Tiga hingga enam bahagian yang diterangkan. Paling banyak dua nombor setiap satu.
- Satu shot. Jangan potong. Bingkai akhir mesti sama dengan bingkai pertama.
- Komputer guna kad grafik masa render. Perlu internet untuk font dan three.js.
