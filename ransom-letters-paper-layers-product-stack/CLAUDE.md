# Arahan untuk Claude

Folder ni ada satu animation: **Ransom Letters + Paper Layers + Product Stack**. Setiap huruf digunting dari majalah yang berlainan. Kertas koyak naik berlapis, jadi latar setiap babak. Produk jatuh satu demi satu sampai bertimbun. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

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
   - Tahun dan fakta: dari storyboard atau borang. Kalau tiada tahun, tanya. Jangan agak.
   - Gambar mana untuk babak mana: ikut cerita, benda paling awal dulu.
   - Warna kertas: dari logo atau label produk, satu warna berlainan setiap babak.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Kalau belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/produk.png`.
   Gambar yang masih ada latar kosong: `python enjin/buat.py potong produk-saya/produk.jpg`, kemudian tengok tepi potongan tu dalam saiz penuh.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. `mula`, `tumpu` dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Cerita sampai: mula, masalah, apa yang berubah, sekarang. Orang yang tengok kali pertama mesti faham.
   - Setiap benda masuk masa dia disebut: `masuk` dan `keluar` ikut suara.
   - Huruf dan ayat boleh dibaca penuh sebelum babak bertukar.
   - Tepi potongan gambar kemas, tiada sisa latar.
   - Gambar tak menutup huruf di atas atau kertas nota di bawah. Laraskan `lebar` dan `naik`.
   - `wap=True` hanya untuk minuman atau makanan panas.
   - Tahun dan fakta sama macam yang pengguna bagi.
   - Tulisan mesti kontra dengan background. Engine laraskan sendiri dan beritahu kalau ada warna yang ditukar. Tengok gambar juga.
   - Tiada bahan contoh Kopi Mak yang tertinggal: jenama, logo, warna, ayat, gambar.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Gerakan patah-patah memang disengajakan, sebab dia ikut gaya stop motion. Nak licin sikit, naikkan `RENTAK`.
- Ada dua gambar sahaja pun boleh: gambar yang sama boleh masuk dua babak.
- `bebas` ialah babak paling fleksibel: letak apa-apa gambar, nota dan tangan dalam `benda`. `koyak` dan `pudar` sesuai untuk babak masalah dan babak patah balik.
- Jenis babak boleh diulang dan bilangan babak bebas.
- Perlu internet masa render, untuk font.
