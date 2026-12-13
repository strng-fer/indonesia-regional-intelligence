# Kontrak data v1

Satu baris fakta mewakili satu estimasi BPS. Setiap fakta memiliki kunci wilayah, periode dan indikator. Penanda tambahan dalam tabel berikut adalah bagian dari kunci. Sumber dan waktu unduh merupakan atribut pelacakan, sehingga revisi tidak menghasilkan kunci aktif kedua.

| Tabel | indicator_code | Tambahan kunci | Periode | Satuan |
|---|---|---|---|---|
| FactPDRB | ADHB, ADHK | price_basis = ADHB atau ADHK 2010, sector = TOTAL | YYYY | miliar rupiah |
| FactHDI | IPM | methodology = Metode 2014 | YYYY | indeks 0–100 |
| FactPoverty | POV_RATE, POV_COUNT | tipe sudah ada di indicator_code | YYYY-MM | persen 0–100 atau ribu orang |
| FactUnemployment | TPT | gender = TOTAL | YYYY-MM | persen 0–100 |

- region_code berupa teks tujuh digit, merujuk DimRegion. Kode 0000000 khusus Indonesia. Nama, level dan rentang bukti ada di dimensi. Nama PDF dicocokkan langsung dengan nama BPS kecuali D.I. Yogyakarta → DI Yogyakarta. Rentang bukti bukan tanggal hukum perubahan batas.
- observation_period berupa teks dengan frekuensi asli. year adalah empat digit pertamanya sebagai bilangan bulat, merujuk DimYear. Survei tidak disamakan dengan data setahun. Hanya perbandingan tahun yang berlabel masing-masing periode yang diizinkan.
- value berupa desimal titik dengan dua digit pecahan. Sel kosong berarti null. Nilai nol sah. unit, revision dan source_id berupa teks. DimSource menyimpan judul, URL, waktu unduh, lokasi bukti, satuan dan metode. CSV UTF-8 dengan header dan pemisah koma.
- Filter satu arah dari dimensi ke masing-masing fakta. Tidak ada relasi antarfakta. Tabel pemetaan wilayah dan audit cakupan tersedia sebagai CSV terpisah. Tidak ada penjumlahan lintas periode, tingkat wilayah, jenis harga atau indikator. Jumlah nasional hanya dari angka resmi.
