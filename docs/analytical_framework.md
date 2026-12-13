# Kerangka analisis provinsi

Pertanyaan utama laporan ini adalah bagaimana kondisi ekonomi dan sosial berbeda di 38 provinsi. Gunakan [kontrak data v1](data_dictionary.md) dan [keputusan cakupan](decision_log.md) untuk menentukan angka yang boleh dibandingkan.

## Pertanyaan dan aturan perbandingan

| Pertanyaan | Ukuran dan periode | Cara membaca |
|---|---|---|
| Provinsi mana yang memiliki nilai produksi terbesar? | PDRB ADHB tahunan 2024 atau 2025, miliar rupiah | Urutkan berdasarkan satu tahun dan satu basis harga. Tampilkan ADHK 2010 secara terpisah. Angka 2024 sementara dan 2025 sangat sementara. |
| Apakah urutan provinsi berubah ketika ukuran kemiskinan diganti? | Persentase penduduk miskin dan jumlah dalam ribu orang, Maret atau September 2025 | Buat dua urutan pada bulan yang sama. Persentase mengukur proporsi, sedangkan jumlah memberi gambaran banyaknya penduduk terdampak. |
| Seberapa besar perbedaan IPM antarprovinsi? | IPM 2024 atau 2025, Metode 2014 | Selisih tertinggi dan terendah dinyatakan dalam poin indeks. Periksa provinsi yang sama di kedua tahun sebelum membandingkan perubahan. |
| Di mana TPT paling tinggi dalam satu survei? | Sakernas Februari dan Agustus 2024–2025, serta November 2025 | Gunakan persen dari angkatan kerja. Selisih dua tingkat dinyatakan dalam poin persentase. Perbandingan tahunan hanya untuk bulan survei yang sama. |
| Bagaimana kemiskinan berbeda menurut IPM? | IPM tahunan 2025 dan kemiskinan September 2025 | Satu titik per provinsi. Gunakan metode di bawah. |
| Bagaimana TPT di provinsi dengan PDRB besar? | PDRB ADHB 2025 dan TPT November 2025 | Tampilkan profil provinsi terpilih dengan dua label periode. Perbedaan jumlah penduduk dan komposisi angkatan kerja membatasi perbandingan. |

## Cara mereproduksi analisis

1. Pilih satu indikator, periode, basis harga atau metode yang sesuai. Periksa bahwa setiap kode provinsi memiliki tepat satu nilai. Keluarkan kode Indonesia `0000000` dari peringkat dan jumlah provinsi. Nilai Indonesia hanya dipakai sebagai pembanding resmi jika tersedia.
2. Urutkan angka asli sebelum pembulatan tampilan. Jika beberapa provinsi berbagi nilai tertinggi atau terendah, tampilkan semuanya. Nilai kosong dikeluarkan dari perbandingan dan dicatat pada cakupan. Angka nol tetap dihitung.
3. Untuk analisis lintas indikator, pilih tahun dan bulan survei secara eksplisit. Hitung tiap ukuran melalui dimensi wilayah yang sama. Sertakan provinsi yang memiliki kedua nilai. Cantumkan jumlah pasangan, tahun, bulan survei, dan provinsi yang dikeluarkan. Setiap pasangan menunjukkan dua pengamatan dalam tahun yang sama dengan panjang periode berbeda.
4. Untuk IPM dan kemiskinan, bandingkan tiap nilai dengan angka Indonesia pada periode masing-masing. Pisahkan nilai di bawah, sama dengan, dan di atas acuan menurut presisi publikasi. Setiap provinsi dihitung satu kali, sehingga hasilnya menggambarkan sebaran provinsi. Hindari penafsiran sebagai proporsi penduduk Indonesia atau pengaruh sebab-akibat.
5. Periksa kembali [temuan](regional_insights.md) setelah pembaruan sumber. Tampilkan [narasi](dashboard_narratives.md) hanya ketika cakupan serta periode cocok dengan konteks visual.

## Pertanyaan yang belum dapat dijawab

Komposisi sektor dan pertumbuhan riil menunggu seri dan pengujian yang disetujui. Untuk menilai perbaikan serentak di empat indikator dibutuhkan pembanding kemiskinan pada bulan yang sama di tahun lain dan definisi perbaikan ekonomi yang disetujui. Dua survei kemiskinan tahun 2025 belum mencukupi. Perbedaan angka survei di sini bersifat deskriptif. Belum ada uji signifikansi.
