# Arahan untuk Claude

Folder ni ada satu animation: **Freeze Time + Disassemble + Reassemble**. Satu benda bergerak masuk, masa berhenti, benda tu terbuka satu-satu, kamera masuk ke setiap bahagian dengan nombor teknikal, kemudian semua bercantum balik dan masa jalan semula. Satu shot. Tugas kau: buat video yang sama untuk benda pengguna. Bercakap dalam Bahasa Melayu yang mudah.

## Fail
- `PRODUK.md`: borang pengguna. `produk-saya/`: bahan pengguna.
- `enjin/tetapan_jam.py`: contoh benda lain (jam). **Ini acuan untuk hampir semua benda.** Baca semua penerangan dalam dia dulu.
- `enjin/tetapan_jam_tangan.py`: jam yang sama atas tangan orang sebenar (`ADEGAN = "klip"`). Guna cara ni kalau pengguna ada klip orang guna benda dia. Klip contoh tiada dalam folder ni; pautan dia ada dalam fail tu.
- `enjin/jentera_jam.py`: jentera jam automatik sebenar (gear, pelepas, sauh, roda imbang, jambatan, skru, rotor) ikut dokumen rasmi ETA 2824-2. Acuan kalau benda pengguna ada jentera.
- `enjin/tetapan.py`: contoh kapal terbang dengan narrator. `enjin/tetapan_ringkas.py`: kapal yang sama tanpa narrator.
- `enjin/buat.py`: jalankan `semak`, `video`, `ayat` atau `bunyi`.
- Fail lain dalam `enjin/`: enjin. Jangan ubah. Bentuk khas ditulis dalam fail baru `enjin/bentuk_saya.js`.
- `enjin/bahan/`: bunyi dan suara contoh. `buka.mp3` dan `cantum.mp3` boleh diguna untuk benda logam lain.

## Cara kerja
1. Semak Python 3, ffmpeg dan Google Chrome ada. Jalankan `pip install -r requirements.txt`. Kalau ada yang kurang, beritahu pengguna dan minta izin sebelum pasang.
2. Baca `PRODUK.md` dan tengok isi `produk-saya`. Kalau bahan pengguna ada di folder luar, salin masuk ke `produk-saya` dulu. Tanya benda penting yang kosong.
   **Scan bahan dulu.** Prompt pengguna pendek, dan nama fail dia mungkin tak sama dengan senarai dalam `PRODUK.md`. Buka setiap gambar, klip, suara dan teks, kemudian kenal pasti sendiri:
   - Produk, jenama dan warna jenama: dari foto, label, logo dan storyboard.
   - Kegunaan setiap fail, dan babak mana dia masuk. Gambar bahagian dalam dan manual jadi rujukan bentuk.
   - Perkataan besar, nombor dan ayat: dari storyboard dan suara.
   - Gambar yang patut lutsinar tapi masih ada latar: potong sendiri.
   - Ada klip orang guna benda dia: keluarkan beberapa gambar dari klip tu. Kenal pasti benda apa, jenis dan modelnya dari tulisan pada benda tu, kemudian guna cara klip (`tetapan_jam_tangan.py`). Pilih saat beku sendiri.
   - Model tak pasti: beritahu apa yang nampak dan tanya. Kalau pengguna pun tak tahu, cadangkan satu model yang sama jenis dan ada dokumen rasmi, dan beritahu nombor tu dari model mana.
   - Tiada storyboard: cadangkan bahagian, fungsi dan nombor sendiri (langkah 3 hingga 5).
   Tulis senarai padanan tu, kemudian terus buat. Kalau ada yang tak dapat dikenal pasti, tanya semuanya sekali gus dalam satu mesej. Jangan teka.
3. Senaraikan bahagian dari atas ke bawah: nama, bentuk, ukuran, warna. Ikut gambar sebenar pengguna. Tanya kalau tak pasti.
4. Cari nombor teknikal dari sumber rasmi (pengeluar, manual, badan pensijilan). Tunjuk nombor dan sumber kepada pengguna. Sumber bercanggah: guna angka paling selamat. Jangan reka nombor.
5. Ikut storyboard pengguna. Belum ada: tulis sendiri bahagian mana diterangkan, ikut turutan apa, nombor apa, dan ayat narrator.
6. Salin `tetapan_jam.py` jadi `tetapan_saya.py` (kapal terbang: salin `tetapan.py`). Ubah salinan tu sahaja. Laluan bahan pengguna: `../produk-saya/buka.mp3`.
   - Satu bahagian boleh ada banyak bentuk dalam `isi`. Lebih teliti bentuk dia, lebih nampak sebenar.
   - **Jentera mesti betul.** Benda yang ada gear, motor atau enjin: cari lukisan dan senarai bahagian dalam manual rasmi dulu. Ikut turutan pemasangan, kedudukan paksi, bilangan skru dan batu. Jangan taburkan gear untuk cantik.
     - Gear berkait: jejari ikut jarak dua paksi (`bahagi`), sudut ikut `kait`, laju ikut nisbah gigi, arah berlawanan. Setiap roda ada paksi, setiap paksi ada pemegang di dua hujung, setiap jambatan ada skru.
     - Bentuk jentera: `roda`, `lepas`, `skru`, `pita` (spring), `kontur` dengan `lubang_lain`. Gerakan: `gerak="detak"|"sauh"|"ayun"|"rotor"|"searah"`, `nisbah`, `fasa`, `MESIN`, `MASA["jalan"]`.
     - `pasang=[bahagian, mula, tamat]`: satu bahagian duduk balik di tempat dia sebelum mesin jalan, supaya nampak kuasa mengalir.
     - Zum gambar semak: gigi masuk celah gigi, tiada yang bertindih atau terapung tanpa pemegang.
   - Badan besar yang pegang benda tu (kapal, kereta, tangan) kekal di tempat dia. Bahagian yang dibuka sahaja bergerak ke depan, kemudian balik.
   - Bentuk yang tak ada dalam senarai: tulis `BENTUK.nama = d => geometri three.js` dalam `bentuk_saya.js`.
   - Ada klip orang guna benda tu: salin `tetapan_jam_tangan.py` juga dan isi `KLIP`. Pilih saat beku masa benda tu paling jelas dan tak terlindung. Keluarkan gambar saat tu, zum, dan ukur empat titik pada benda dalam piksel. Lepas `semak`, banding gambar sejurus sebelum dan selepas `beku`: saiz, kedudukan, bentuk dan warna benda 3D mesti sama dengan yang sebenar. Bahagian yang kekal pada orang tu tulis `diam=True`.
   - Jenama orang lain dalam klip: tanda kotak dia dalam `padam`. Tulisan senget: senarai titik `[(x, y), ...]`, jangan kena jarum atau garisan.
   - Pastikan benda dalam klip memang jenis yang diterangkan. Contoh: jam automatik mesti ada tulisan Automatic, bukan jam bateri.
   - Badan luar biar yang sebenar dalam klip (`bayang=0`). 3D cuma bahagian yang terbuka dan dinding dalam. Lagi nampak sebenar.
   - Masa kamera bergerak, latar ialah gambar beku yang tajam (`kabur=0`, `kabur_gerak` kecil), supaya tak kabur.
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
10. Semua dah betul: terus jalankan `python enjin/buat.py video tetapan_saya`. Jangan berhenti untuk minta kebenaran render. Tengok semula video siap (gambar setiap babak, bunyi, panjang), betulkan kalau ada yang tak kena, kemudian beri video tu kepada pengguna. Render ambil masa beberapa minit, jadi jalankan di latar belakang.

## Kemasan kamera (pilihan)
Pengguna minta color grade, chromatic aberration atau nak lagi nampak real: isi `KEMASAN` dalam `tetapan_saya.py`, mula dengan 1 untuk ketiga-tiganya. Jalankan `semak` untuk saat yang sama sebelum dan selepas, dan tunjuk dua gambar tu. Kalau tepi gambar nampak berbayang warna, turunkan `aberration` ke 0.5. Buat paling akhir, lepas semua babak betul.

## Ingat
- Atas skrin: nama bahagian, **fungsi dia** (`fungsi` dalam `LABEL`: apa dia buat dan apa jadi pada bahagian seterusnya), dan nombor. Nama sahaja tak cukup kalau tiada narrator. Beri 4.5 hingga 5 saat setiap bahagian supaya sempat dibaca. Jangan tulis apa yang orang dah nampak ("sekarang ia terbuka"). Narrator pun sama: fakta teknikal sahaja.
- Tiga hingga enam bahagian yang diterangkan. Paling banyak dua nombor setiap satu.
- Satu shot. Jangan potong. Bingkai akhir mesti sama dengan bingkai pertama.
- Komputer guna kad grafik masa render. Perlu internet untuk font dan three.js.
