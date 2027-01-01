# Arahan untuk Claude

Folder ni ada satu animation: **Light Leak + Phone Zoom**, untuk video muka pengguna sendiri. Hook bertukar ke isi video dengan cahaya api, kemudian kamera zoom dan luruskan skrin phone yang dipegang dalam rakaman sampai boleh dibaca. Tugas kau: buat video yang sama guna rakaman pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan.py`: contoh, dan penerangan setiap tetapan.
- `enjin/buat.py`: jalankan `dengar`, `semak` atau `video`.
- `enjin/animation.py`, `cahaya.py`, `dekat.py`, `tulis.py`, `dengar.py`, `suara.py`: enjin. Jangan ubah.
- `enjin/bahan/`: bahan contoh. Jangan guna dalam video pengguna.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Jangan reka harga, kelebihan, testimoni atau fakta.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia bebas. Buka setiap klip, gambar dan teks, kemudian kenal pasti sendiri:
   - Mana satu video muka, dan saat dia tunjuk skrin phone. Catat apa yang penting pada skrin tu.
   - Ayat mana paling kuat untuk hook, kalau pengguna belum pilih.
   - Bukti yang ada: rakaman skrin, gambar produk, nombor, mesej customer. Tengok klip panjang ikut saat dan catat bahagian yang elok.
   - Jenama, warna dan ajakan, dari logo, page atau storyboard.
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Video muka belum dipotong? Tawarkan untuk potong dulu: buang bahagian dia berhenti, berfikir, tersangkut dan berulang. Ayat mesti habis, dan senaraikan apa yang dibuang. Hook: salin satu ayat dia yang paling menarik ke depan video, kemudian isi video mula dari awal. Kalau video tu dah dipotong oleh pengguna, jangan buang, potong atau ubah suara dia.
4. Salin `enjin/tetapan.py` jadi `enjin/tetapan_saya.py`. Ubah salinan tu sahaja. Isi `NAMA`, `VIDEO` dan `BAHASA`, kemudian jalankan `python enjin/buat.py dengar tetapan_saya`. Kau dapat masa setiap perkataan, cadangan kapsyen dan saat potongan.
5. Storyboard: ikut storyboard pengguna. Kalau belum ada, tulis sendiri dari ayat yang dia sebut: ayat, dan bukti apa yang keluar masa ayat tu disebut. Ujian: kalau suara ditutup, orang masih faham ayat tu?
6. Isi `tetapan_saya.py`:
   - `CAHAYA`: saat hook habis, panjang 0.4 hingga 0.5 saat. Sekali sahaja dalam satu video.
   - `BUKTI`: guna `dekat` untuk setiap kali phone ditunjuk. Isi `acuan` dari satu gambar yang skrin dia jelas. Seluruh skrin phone elok nampak, dan benda paling penting duduk di atas kapsyen. Jangan tambah panel untuk benda yang dah ada pada skrin tu. `mesej` untuk mesej customer. `split` dan `penuh` hanya kalau pengguna minta. `mula` dan `tamat` duduk tepat pada potongan video.
   - `KOMEN`: isi kalau hook dia menjawab komen orang, dan screenshot komen tu ada dalam `produk-saya`. Guna komen sebenar sahaja, jangan reka ayat atau nama akaun. Kotak tu ada sepanjang hook dan ikut turun dengan muka masa split. Nama dan gambar orang tu nampak, jadi beritahu pengguna dan tawarkan untuk kaburkan.
   - `JALUR`: biarkan `"latar"`. Belakang label atas panel ialah latar asal rakaman yang sama macam sebelum split, cuma lut sinar.
   - `dari` dan `ke`: kawasan yang ditunjuk. Isi yang penting mesti besar dan boleh dibaca. Teks jangan terpotong di tepi.
   - `MUKA_ATAS`: ambil satu gambar dari video dan ukur paras atas kepala.
   - `KAPSYEN`: tulis sendiri ikut cadangan `dengar`, 1 hingga 3 perkataan. Betulkan perkataan yang tersalah dengar.
   - `TINGGI`: 1920 untuk Story dan Reels, 1350 untuk feed Instagram (4:5), 1620 untuk feed Facebook (2:3). Kalau pengguna minta lebih daripada satu, render sekali setiap saiz dengan fail tetapan sendiri. Untuk 1350 dan 1620, isi `MUKA_Y` dan pastikan ia berubah tepat pada bingkai potongan video.
   - `LEMBUT`: 1 atau 2 kalau suara bingit. Nada suara jangan diubah.
7. Jalankan `python enjin/buat.py semak tetapan_saya`. Tengok gambar semak dan betulkan sendiri dulu:
   - Hook terus bercakap dari saat pertama, dan cahaya api duduk tepat pada potongan antara hook dan isi.
   - Skrin phone tegak, tak bergegar, dan tulisan penting boleh dibaca. Kapsyen tak menutup tulisan tu.
   - Kapsyen hanya apa yang dia sebut. Jangan tambah tajuk atau ayat sendiri.
   - Bukti ialah rakaman atau gambar sebenar. Jangan bina skrin tiruan, jangan taip semula mesej.
   - Tiada gambar yang keluar kurang setengah saat, dan muka tak berkelip antara dua bukti.
   - Masa panel turun, latar di belakang label sama dengan latar sebelum split dan tak melompat. Kotak komen duduk antara panel dengan kepala, tak bertindih.
   - Muka, mulut dan mata tak tertutup oleh panel, label atau kapsyen.
   - Tiada nama customer, nombor telefon, email atau nombor akaun. Tiada benda peribadi dalam rakaman skrin.
   - Kamera dalam panel bergerak perlahan. Satu benda pada satu masa.
   - Muka penuh tak terlalu lama tanpa bukti. Butang ajakan keluar masa ajakan tu disebut, bukan awal.
   - Tulisan kontra dengan latar. Garisan kuning duduk tepat bawah perkataan.
   - Tiada bahan contoh yang tertinggal.
8. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (setiap sambungan, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna.

## Ingat
- Muka dan suara kekal asal. Jangan guna efek yang ubah muka.
- Rakaman 60 fps dirender 60 fps, supaya pergerakan muka tak nampak tersekat. Engine kenal sendiri. Jangan turunkan ke 30, termasuk masa kecilkan fail.
- Tak perlu logo di hujung. Muka pengguna tu sendiri dah jadi pengenalan.
- `dengar` kali pertama muat turun model, jadi perlukan internet. Semua jalan dalam komputer pengguna, rakaman tak dihantar keluar.
- Video 40 saat ambil beberapa minit untuk render. Jalankan di background, satu render pada satu masa.
