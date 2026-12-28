# Arahan untuk Claude

Folder ni ada satu animation: **Plan Rise + Build-Up + Roof Lift**. Plan atas kertas jadi tapak, rumah naik ikut turutan kerja sebenar, bumbung terangkat supaya nampak dalam, kemudian senja dan logo. Satu shot. Tugas kau: buat video yang sama untuk rumah pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh rumah tiga bilik dengan narrator. **Semua penerangan setiap tetapan ada dalam ni. Baca dulu.**
- `enjin/tetapan_ringkas.py`: contoh kedua. Rumah segi empat, satu bumbung besar, tanpa narrator.
- `enjin/buat.py`: jalankan `plan`, `rumah`, `semak`, `video` atau `ayat`. Tiga yang pertama periksa rumah sendiri dan tulis apa yang perlu dibetulkan.
- Fail lain dalam `enjin/`: enjin. Jangan ubah.
- `enjin/bahan/narrator.mp3`: suara contoh. Untuk rujukan sahaja, jangan guna dalam video pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, PDF, suara dan teks, kemudian kenal pasti sendiri:
   - Plan: dinding, pintu, tingkap, nama bilik, anjung dan ukuran. Tukar semua jadi meter. Jangan suruh pengguna taip ukuran satu-satu.
   - Gambar mana sudut depan, belakang, kiri dan kanan. Ambil bentuk bumbung, warna, jenis tingkap, tiang anjung dan panel hiasan dari situ.
   - Nama bisnes, logo, nombor dan ayat: dari borang, logo, storyboard dan suara.
   - **Plan tak ada, atau gambar tak cukup sudut: minta dulu.** Bentuk bumbung tak boleh diteka dari satu gambar. Plan tanpa ukuran: minta satu ukuran sahaja, contohnya lebar rumah, kemudian kira yang lain ikut nisbah.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/logo.png`.
4. Plan dulu: isi `BLOK`, `DINDING`, `BILIK`, `PERABOT`, `SKALA_PLAN = 1`, kemudian `python enjin/buat.py plan tetapan_saya`. Banding dengan plan pengguna: susunan bilik, pintu buka ke mana, tingkap, dan jumlah ukuran.
   - Dinding depan dua bahagian yang segaris mesti guna nombor z yang sama.
   - Setiap bilik mesti ada pintu. Pintu jangan terbuka ke atas perabot. Pintu belakang masuk ke dapur, melainkan plan tunjuk lain.
5. Rumah siap: isi `BUMBUNG`, `ANJUNG`, `PANEL`, `WARNA`, `LANTAI_LUAR`, `POKOK`, kemudian `python enjin/buat.py rumah tetapan_saya`. Banding setiap sudut dengan gambar sebenar dan betulkan sendiri dulu, sampai keluar "Semakan rumah: lulus". Jangan tunjuk rumah yang belum lulus, dan jangan suruh pengguna yang cari silap:
   - Kadar tinggi dinding dengan bumbung. Rumah nampak rendah? Naikkan `TINGGI` atau `CERUN`.
   - Setiap bahagian rumah ada bumbung. Tiada lubang, tiada dinding tembus genting.
   - Bilangan dan kedudukan tingkap di setiap sisi.
   Rumah dah sama dari setiap sudut dan semakan dah lulus: teruskan ke video.
6. Senaraikan bahagian yang orang rumah selalu tanya tapi senang tertinggal: longkang, tangki septik, tangki air, paip, wayar, penebat haba. Semua dah ada dalam contoh, jadi kekalkan. Buang dari `LABEL` hanya kalau bahan pengguna tunjuk rumah dia memang tiada.
7. Nombor dalam `LABEL` (dalam lubang, saiz tapak, tebal lantai, saiz paip, cerun) mesti ikut lukisan jurutera atau borang pengguna. Tak tahu nombor dia: tulis fungsi sahaja, jangan reka. Animation ni untuk penerangan, bukan pengganti lukisan jurutera.
8. Storyboard dan narrator: ikut storyboard pengguna. Belum ada: tulis sendiri ayat untuk setiap babak ikut turutan dalam `MASA`. Sebut fakta sahaja; apa yang orang dah nampak tak perlu disebut. Ayat narrator tak ditulis atas skrin.
   - Suara dah ada: `python enjin/buat.py ayat produk-saya/suara.mp3`, isi `AYAT`, kemudian laraskan `MASA` supaya setiap benda muncul masa dia disebut.
   - Belum ada: `SUARA = None`.
9. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dalam saiz penuh dan betulkan sendiri dulu:
   - Hujung garisan kena pada benda yang disebut. Tersasar: guna `TITIK`.
   - Rumah tak terkeluar bingkai. Tersasar: guna `KAMERA`, nombor titik ditulis oleh `semak`.
   - Nama bilik duduk dalam bilik yang betul, dan logo nampak atas langit senja. Logo gelap: buat versi putih.
   - Tiada tulisan, nombor atau suara contoh yang tertinggal.
10. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya` di latar belakang. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa 20 hingga 40 minit ikut kad grafik. Terhenti separuh jalan: jalankan arahan yang sama, ia sambung.

## Kemasan kamera
`KEMASAN` dalam `tetapan_saya.py`: color grade, warna pecah nipis di tepi (chromatic aberration) dan butiran filem. Dah dihidupkan. Tepi gambar nampak berbayang warna: turunkan `aberration` ke 0.5. Pengguna tak nak: letak 0.

## Ingat
- Rumah setingkat dengan bumbung dua cerun sahaja. Bumbung limas, bumbung rata dan rumah dua tingkat belum ada: beritahu pengguna terus terang.
- Rumah paling besar 16 x 16 meter, termasuk anjung.
- Paip, tapak tiang, wayar dan longkang dikira sendiri dari plan. `TITIK_AIR` tentukan di mana paip naik.
- Guna design rumah pengguna sendiri, atau yang dia ada izin tunjuk.
- Komputer guna kad grafik masa render. Perlu internet untuk font dan three.js.
