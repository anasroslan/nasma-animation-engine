# Arahan untuk Claude

Folder ni ada satu animation: **Blueprint Draw + X-Ray Callout**. Garisan melukis produk atas kertas pelan, lukisan jadi produk sebenar, kemudian bahagian dalam nampak dengan label. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Galas, dan penerangan setiap tetapan.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `potong`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh Galas. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong. Jangan reka harga, kelebihan, testimoni, ukuran atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Kegunaan setiap fail, dan babak mana dia masuk. Kenal pasti setiap barang dalam foto barang. Ukuran produk dan barang: baca dari storyboard atau tanya.
   - Perkataan besar, nombor dan ayat: dari storyboard dan suara.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Fail bernombor ikut nombor babak. Kalau storyboard belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/1.mp4`.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. Babak, kad, label dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
   Potong gambar: `python enjin/buat.py potong ../produk-saya/produk.jpg` jadi `produk.png`, dan `python enjin/buat.py potong ../produk-saya/barang.jpg` jadi `barang-1.png`, `barang-2.png`, ikut turutan kiri ke kanan, atas ke bawah. Buka setiap satu dan pastikan tepi kemas.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Barang dalam produk duduk di tempat yang betul dan tak terkeluar dari garisan. Mula dengan susunan automatik, kemudian tetapkan `dalam=(x, y, pusing)` ikut tempat sebenar barang tu.
   - Saiz barang dan produk guna cm sebenar. Kalau barang memang tak muat, beritahu pengguna. Jangan kecilkan barang supaya nampak muat.
   - Garisan putih dalam klip kena tepat pada benda. Tengok gambar yang beku, tulis 12 hingga 18 titik `bentuk` ikut tepi benda tu.
   - Label tunjuk bahagian yang betul dan tak bertindih.
   - Tulisan mesti kontra dengan background. Kalau keluar KURANG, betulkan sebelum tunjuk. Tengok gambar juga, jangan percaya nombor sahaja.
   - Tiada bahan contoh Galas yang tertinggal: jenama, logo, warna, kapsyen, gambar.
   - Ekspresi orang kena dengan cerita. Klip yang ada bahagian pelik, guna `potong=(dari, ke)`.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Produk yang tak simpan barang (kasut, kerusi, botol): `BARANG = []` dan `SUMBER = []`, buang babak `barang`. Label dalam babak `isi` tunjuk bahagian produk tu.
- Babak `pelan`, `siap` dan `penutup` wajib. Klip orang boleh banyak atau sedikit.
- Garisan pelan dikira dari foto produk. Foto mesti dari depan, tajam, latar kosong.
- Kalau gerakan dalam klip pengguna sendiri pelik (tangan, pintu, benda berubah bentuk), jangan cuba baiki guna code. Beritahu babak mana dan biar dia putuskan: potong, atau generate semula babak tu.
- Bilangan babak bebas, ikut cerita.
- Scan kali pertama perlukan internet untuk muat turun model. Scan jalan dalam komputer pengguna, gambar tak dihantar keluar.
- Perlu internet masa render, untuk font.
