# Arahan untuk Claude

Folder ni ada satu animation: **Glass Cards + Chat + Live Map**. Kad kaca tunjuk maklumat atas foto. Phone naik di belakang orang. Titik bergerak atas peta sebenar. Tugas kau: buat video yang sama untuk produk pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh Dingin, dan penerangan setiap tetapan.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `peta`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh Dingin. Untuk rujukan sahaja, jangan guna dalam iklan pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong. Jangan reka harga, kelebihan, testimoni, ukuran atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Kegunaan setiap fail, dan babak mana dia masuk. Isi kad kaca, nama dalam chat dan dua tempat atas peta ada dalam storyboard.
   - Perkataan besar, nombor dan ayat: dari storyboard dan suara.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Kalau storyboard dah ada, ikut storyboard tu. Fail bernombor ikut nombor babak. Kalau storyboard belum ada, tulis sendiri ikut susunan babak contoh dan fakta dalam bahan pengguna: apa yang berlaku setiap babak dan ayat yang disebut.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/1.mp4`.
5. Kalau ada suara, jalankan `python enjin/buat.py ayat produk-saya/suara.wav`. Babak, kad, label dan kapsyen mesti ikut masa ayat tu. Kalau belum ada suara, guna `SUARA = None`.
   Kalau ada babak peta: cari koordinat kawasan mula dan sampai, kemudian `python enjin/buat.py peta "3.0733,101.5185" "3.0850,101.5400" ../produk-saya/peta.json`. Jarak paling elok 1 hingga 6 km. Laluan dikira atas jalan sebenar.
6. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Kad tak tertutup muka dan tak bertindih antara satu sama lain.
   - Nama dalam chat ialah nama orang, contohnya "Hakim Servis Aircond". Ayat mesej macam orang biasa berbalas mesej.
   - Phone nampak di belakang orang. Guna `hadapan="auto"`. Kalau kerusi atau meja patut di depan phone, tambah `hadapan_titik`. Tepi rambut mesti kemas.
   - Angka logik: jam bergerak ke depan, suhu dan baki masuk akal.
   - Tulisan mesti kontra dengan background. Kalau keluar KURANG, betulkan sebelum tunjuk. Tengok gambar juga, jangan percaya nombor sahaja.
   - Tiada bahan contoh Dingin yang tertinggal: jenama, logo, warna, kapsyen, gambar.
   - Ekspresi orang kena dengan cerita. Klip yang ada bahagian pelik, guna `potong=(dari, ke)`.
7. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Ingat
- Tak semua kad perlu diguna. Pilih yang bantu cerita. Tiada chat atau tiada peta pun boleh.
- Tulisan "© OpenStreetMap" dalam babak peta wajib kekal. Itu syarat lesen data jalan.
- Jangan guna alamat rumah atau nombor telefon pelanggan sebenar.
- Foto pegun dah cukup, sebab kad yang bergerak. Video pun boleh.
- Kalau gerakan dalam klip pengguna sendiri pelik (tangan, pintu, benda berubah bentuk), jangan cuba baiki guna code. Beritahu babak mana dan biar dia putuskan: potong, atau generate semula babak tu.
- Bilangan babak bebas, ikut cerita.
- Scan kali pertama perlukan internet untuk muat turun model. Scan jalan dalam komputer pengguna, gambar tak dihantar keluar.
- Perlu internet masa render, untuk font.
