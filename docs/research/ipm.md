# Bukti IPM tahunan tingkat provinsi

**VERIFIED** untuk 38 provinsi dan agregat resmi Indonesia pada 2024 dan 2025. Terdapat 78 observasi, 78 kunci wilayah-tahun unik, dan tidak ada nilai kosong. Nama dan kode seluruh wilayah konsisten pada dua tahun yang diperiksa.

## Sumber dan arsip

Badan Pusat Statistik, tabel statistik seri Berita Resmi Statistik Indeks Pembangunan Manusia. Kedua tabel versi 1 bertanggal 12 Februari 2026. Tahun dalam parameter `year`, judul dan `tahun_data` menentukan tahun observasi. Akhiran URL `--2022.html` merupakan bagian alamat tetap.

| Tabel resmi | Diambil (UTC) | Arsip HTML asli |
|---|---|---|
| [Indeks Pembangunan Manusia Menurut Provinsi, 2024](https://www.bps.go.id/id/statistics-table/3/V25GaFNHaExaMnhITm1sWmRrUlJZelJzYUc1SGR6MDkjMw%3D%3D/indeks-pembangunan-manusia-menurut-provinsi--2022.html?year=2024) | 2026-12-13T03:22:40.813068Z | [IPM 2024](../../data/raw/ipm/ipm_provinsi_2024_20261213T032240Z.html) |
| [Indeks Pembangunan Manusia Menurut Provinsi, 2025](https://www.bps.go.id/id/statistics-table/3/V25GaFNHaExaMnhITm1sWmRrUlJZelJzYUc1SGR6MDkjMw%3D%3D/indeks-pembangunan-manusia-menurut-provinsi--2022.html?year=2025) | 2026-12-13T03:22:39.599038Z | [IPM 2025](../../data/raw/ipm/ipm_provinsi_2025_20261213T032239Z.html) |

Hash SHA-256 tersimpan di [register sumber](../source_registry.csv). BPS menamai indikator ini **Indeks Pembangunan Manusia (Metode 2014)**. Indeks tahunan ini merangkum dimensi kesehatan, pengetahuan dan taraf hidup, dalam poin indeks skala 0–100 dengan dua desimal. Gunakan nilai Indonesia yang diterbitkan langsung. Hindari penjumlahan atau rata-rata nilai provinsi untuk memperoleh IPM nasional.

## Pemeriksaan silang

| Nomor baris data | Kode wilayah asli | Wilayah | 2024 | 2025 |
|---|---|---|---:|---:|
| 1 | `1100000` | Aceh | 75,36 | 76,23 |
| 11 | `3100000` | DKI Jakarta | 84,15 | 85,05 |
| 38 | `9700000` | Papua Pegunungan | 54,43 | 54,91 |
| 39 | `0000000` | Indonesia | 75,02 | 75,90 |

Baris dimulai dari 1 dalam larik `data[1].data` pada respons tabel yang tertanam di HTML. Gunakan `kode_wilayah` sebagai teks 7 digit dan `label` untuk nama. Kode provinsi di tabel ini berupa dua digit diikuti lima nol. Angka terdapat pada `variables.ryzlnabojl.value_raw`. Pembaca mencocokkan kunci variabel dengan metadata `kolom`, mengubah tanda desimal menjadi titik dan mempertahankan nilai kosong sebagai null. Kolom `value_code` kosong untuk kedua periode. Tidak ada riwayat revisi pada `change_log` kedua arsip. Hal ini tidak menjamin seri historis bebas revisi.

## Reproduksi dan batasan

[Modul sumber](../../scripts/extract/ipm/source.py) diuji pada CPython 3.12.10. Fungsi `read_rows(path)` cukup memakai pustaka standar untuk membaca HTML luring. Pengunduhan memerlukan Requests 2.34.2 pada pengujian ini. Dari akar proyek, `python scripts/extract/ipm/source.py 2024 2025` membuat arsip baru bertanda waktu UTC, tanpa menimpa berkas lama. Dalam uji unduh ulang kedua tabel, seluruh nilai, kode dan nama identik. Hash halaman dinamis dapat berubah saat HTML disajikan ulang. Bandingkan observasi dan metadata sebelum menerima arsip baru.

- Saat [tahun 2023](https://www.bps.go.id/id/statistics-table/3/V25GaFNHaExaMnhITm1sWmRrUlJZelJzYUc1SGR6MDkjMw%3D%3D/indeks-pembangunan-manusia-menurut-provinsi--2022.html?year=2023) ditinjau, Papua Barat Daya, Papua Selatan, Papua Tengah dan Papua Pegunungan tidak memiliki nilai pada tabel ini. Hasil peninjauan tersebut tidak masuk ke data analitis dan belum diarsipkan untuk digunakan sebagai sumber.
- Tabel provinsi yang diarsipkan mencantumkan tahun hingga 2025. [Tabel BPS dengan UHH Long Form SP2020](https://www.bps.go.id/id/statistics-table/2/MjIwNSMy/-metode-baru--indeks-pembangunan-manusia--umur-harapan-hidup-hasil-long-form-sp2020-.html) merupakan kandidat berbeda. Saat diperiksa, responsnya memuat tahun 2026 walau parameter tahun yang diminta 2025. Verifikasi ulang konsep, periode dan kode sebelum perluasan.
- Arsip ini tidak memberikan angka kabupaten/kota atau riwayat perubahan batas. Penetapan kode hanya berlaku pada periode yang telah diperiksa.
