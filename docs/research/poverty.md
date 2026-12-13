# Kemiskinan per provinsi, Susenas 2025

**VERIFIED** untuk persentase dan jumlah penduduk miskin pada dua periode di 38 provinsi dan Indonesia. Cakupan ini terbatas pada kolom total perkotaan dan perdesaan.

## Sumber dan bukti

- Badan Pusat Statistik, [Persentase Penduduk Miskin September 2025 turun menjadi 8,25 persen.](https://www.bps.go.id/id/pressrelease/2026/02/05/2536/profil-kemiskinan.html), rilis 5 Februari 2026.
- [PDF asli](../../data/raw/poverty/BPS_BRS_2536_2025-09.pdf) berjudul *Profil Kemiskinan di Indonesia September 2025*, BRS No. 19/02/Th. XXIX. Diunduh melalui tombol **Unduh Berita Resmi Statistik** pada `2026-12-13T10:22:29.984667+07:00`. Tautan unduhan dapat berubah.
- Ukuran 2.757.859 byte. SHA-256 `a058a43eaea42ab0cafd4c4d0ef8a97d869209fbc30c7397c02eb7bbba96e6f0`. Unduhan kedua memberikan hash yang sama. Revisi di luar kedua unduhan ini belum diperiksa.

| Indikator | Judul resmi tabel | Satuan | Kolom | Hasil |
|---|---|---|---|---|
| SRC-POV-COUNT | Tabel 7 Jumlah Penduduk Miskin Menurut Provinsi, Maret 2025 dan September 2025 | ribu orang | Hal. 10, (6) dan (7) | VERIFIED, 78 nilai |
| SRC-POV-RATE | Tabel 8 Persentase Penduduk Miskin Menurut Provinsi, Maret 2025 dan September 2025 | persen, skala 0–100 | Hal. 11, (6) dan (7) | VERIFIED, 78 nilai |

## Definisi dan batas penggunaan

Halaman 9 menjelaskan pendekatan kebutuhan dasar. Penduduk miskin memiliki rata-rata pengeluaran bulanan per kapita di bawah Garis Kemiskinan. BPS menetapkan garis tersebut untuk perkotaan dan perdesaan secara terpisah, dengan komponen makanan setara 2.100 kkal per kapita per hari dan kebutuhan dasar nonmakanan. Sumber kedua tabel adalah Susenas.

Periode resmi semesteran adalah **Maret 2025** dan **September 2025**. Pencacahan Susenas Maret 2025 berlangsung pada Februari karena Ramadan. Pertahankan label resmi Maret. Kedua tabel mencakup daftar provinsi yang sama. Nomor 1–38 menunjukkan urutan baris, bukan kode BPS. Hubungkan nama ke referensi wilayah yang telah divalidasi. Indonesia merupakan agregat resmi tersendiri.

Satu observasi per wilayah dan periode memuat kedua indikator. Gunakan nilai resmi Indonesia untuk kartu nasional. Hindari merata-ratakan persentase lokal atau menjumlahkan jumlah penduduk lintas periode. Tanda pisah di kolom perdesaan DKI Jakarta tidak mengubah nilai total. Data kabupaten/kota, tahun lain dan kesinambungan lintas perubahan batas wilayah belum diverifikasi dari sumber ini.

## Contoh rekonsiliasi

| Baris kedua tabel | Maret, ribu orang | September, ribu orang | Maret, % | September, % |
|---|---:|---:|---:|---:|
| 1. Aceh | 704,69 | 703,33 | 12,33 | 12,22 |
| 12. Jawa Barat | 3.654,74 | 3.550,71 | 7,02 | 6,78 |
| 38. Papua Pegunungan | 337,32 | 308,19 | 30,03 | 27,21 |
| Indonesia | 23.854,56 | 23.359,71 | 8,47 | 8,25 |

- **PASS** — Kedua tabel berisi 39 wilayah × 2 periode tanpa nilai total kosong. Seluruh 156 nilai hasil pypdf cocok dengan pembacaan terpisah lewat `pdftotext -layout` pada halaman 10–11, dicocokkan berdasarkan nama wilayah dan periode.
- **WARNING** — Jumlah 38 angka provinsi mencapai 23.854,57 ribu pada Maret dan 23.359,70 ribu pada September. Selisih terhadap angka resmi masing-masing +0,01 dan −0,01 ribu, konsisten dengan pembulatan. Tidak dilakukan penyesuaian angka.

## Reproduksi

Dari akar proyek, jalankan `python scripts/extract/poverty/source.py` untuk membaca salinan lokal. Opsi `--fetch` memeriksa unduhan baru atau memulihkan berkas yang hilang jika hash cocok. Perbedaan hash menghentikan proses untuk tinjauan revisi. Versi yang diuji adalah Python 3.12.10 dan pypdf 6.21.1, ditambah requests 2.34.2 serta beautifulsoup4 4.12.3 untuk pengunduhan.

Fungsi [observations()](../../scripts/extract/poverty/source.py) membaca dua kolom terakhir dari enam kolom angka per baris. Titik ribuan dihapus dan koma desimal dikonversi sebelum pembacaan sebagai Decimal. Keluaran mencakup `region_name`, `observation_period` (YYYY-MM), `poor_population` (ribu orang), dan `poverty_rate` (persen). Pemrosesan gagal jika nilai total hilang atau format tidak cocok, sehingga tidak pernah mengisi nol sebagai pengganti.
