# TPT menurut provinsi, Februari 2024 hingga November 2025

**VERIFIED untuk 38 provinsi dan Indonesia, semua jenis kelamin digabung, lima periode Sakernas.** Tabel ini tidak mencakup kabupaten/kota atau rincian jenis kelamin per provinsi. Untuk kedua rincian tersebut, status masih **BLOCKED** pada tahap pengunduhan.

## Bukti sumber

| Atribut | Hasil pemeriksaan |
|---|---|
| Penerbit | Badan Pusat Statistik Provinsi Papua |
| Judul PDF | Keadaan Ketenagakerjaan Papua Pegunungan November 2025 |
| Nomor dan tanggal terbit | Berita Resmi Statistik No. 56/02/94/Th. XXIX, 6 Februari 2026 |
| Lokasi tabel | Lampiran 2 Tingkat Pengangguran Terbuka Menurut Provinsi (persen), Februari 2024-November 2025, halaman cetak dan PDF 14 |
| Halaman rilis | [Keadaan Ketenagakerjaan Provinsi Papua Pegunungan, November 2025](https://papua.bps.go.id/id/pressrelease/2026/02/06/1426/keadaan-ketenagakerjaan-provinsi-papua-pegunungan--november-2025.html) |
| Sumber observasi yang diperiksa | [PDF resmi BPS, halaman 14](https://webapi.bps.go.id/download.php?f=AQABV5s8QkWxON5RjAEHR5WUXYz6jUIQUdtfd8LGBC9BwXvyRyvIUssFHSBpdQ8jgQb5qRnUFn9WPu1Ni6HMAmayblzO5QaN0Qi7kvLZ8UpYiyZnF1rrYSiQMHb2ZhhPnSsRR-Ut1momS__N1Swt0cuHucMhkDC0AynkqqKTtq-T51_MbmKBbcFGj-UW7OkpI09_vrFNykPEzsxX6r7YNuqxXWEnfEzAvKyypmvgSm6Uryg8sOc9vQx7FH2hna1aUiYjYfSSyJ10rSeudlRqcj2cUrZXFExF3qrzJUf0#page=14) |
| Salinan lokal | [bps-brs-202511.pdf](../../data/raw/tpt/bps-brs-202511.pdf), 3.146.666 byte |
| Waktu unduh | 2026-12-13T10:22:39.629136+07:00 |
| SHA-256 | `8af97b3b74e2578a558b00046f9c48e51ccd46b655deaf4d20da24de32a617db` |
| Satuan | Persen, dua angka desimal, skala 0 sampai 100 |
| Kunci sumber | Nama wilayah × bulan dan tahun survei. Tidak tersedia kode wilayah dalam Lampiran 2. |
| Sumber survei | BPS, Survei Angkatan Kerja Nasional (Sakernas), Februari 2024 hingga November 2025 |

Judul publikasi menyebut Papua Pegunungan. Lampiran 2 sendiri memuat semua provinsi dan baris nasional. Identitas rilis mengacu pada sampul PDF. Tautan halaman rilis berfungsi sebagai petunjuk pencarian karena alat penelusuran tidak dapat membuka halaman itu secara langsung. File PDF dari domain resmi BPS dapat diunduh dua kali dengan hasil SHA-256 identik.

## Pemeriksaan angka

Kolom (1) berisi wilayah. Kolom (2) sampai (6) berturut-turut berisi lima hasil survei di bawah. Setiap kolom memiliki 38 nilai provinsi dan satu nilai nasional, tanpa sel kosong atau penanda estimasi berkualitas rendah. Ada 190 nilai provinsi dan 5 nilai nasional. Seluruh 195 pasangan wilayah dan periode unik.

| Baris | Februari 2024 | Agustus 2024 | Februari 2025 | Agustus 2025 | November 2025 |
|---|---:|---:|---:|---:|---:|
| Aceh | 5,56 | 5,75 | 5,50 | 5,64 | 5,60 |
| Lampung | 4,12 | 4,19 | 4,07 | 4,21 | 4,14 |
| Papua Pegunungan | 1,18 | 1,32 | 1,68 | 1,68 | 1,55 |
| Indonesia | 4,82 | 4,91 | 4,76 | 4,85 | 4,74 |

Angka Papua Pegunungan untuk November 2025 cocok dengan sampul PDF. Dua pembaca teks independen, `pypdf` dan `pdftotext -layout -f 14 -l 14`, menghasilkan pasangan wilayah, bulan dan nilai yang sama untuk seluruh sel. Hasil ini memeriksa ekstraksi dari satu sumber. Tidak dilakukan validasi silang dengan rilis lain.

## Aturan penggunaan

- [Metadata indikator BPS 72154](https://sirusa.web.bps.go.id/metadata/indikator/72154) mendefinisikan TPT sebagai 100 kali jumlah penganggur dibagi jumlah angkatan kerja. Ambil seri Indonesia langsung dari baris nasional, tanpa merata-ratakan atau menjumlahkan persentase provinsi.
- Gunakan periode survei `2024-02`, `2024-08`, `2025-02`, `2025-08`, dan `2025-11`. Jeda antarsurvei berubah. Jangan mengisi bulan lain atau menyimpulkan kelengkapan untuk seluruh sejarah Sakernas. Perbandingan tahunan hanya dapat dilakukan untuk Februari dan Agustus pada rentang ini.
- Pertahankan persen dalam skala sumber. Contohnya angka 4,74 menunjukkan 4,74 persen. Bagi 100 sekali jika menggunakan format persentase bawaan Power BI.
- Gunakan nama lengkap dari PDF untuk pencocokan wilayah, termasuk `D.I. Yogyakarta`, `DKI Jakarta`, dan `Kepulauan Bangka Belitung`. Cocokkan dengan daftar kode BPS tervalidasi sesuai periode. Jangan menggunakan nomor urut sebagai kode. Pisahkan Indonesia dari provinsi pada saat agregasi.
- Catatan tabel menyebut pembulatan. Tanda pisah dan N.A. berarti data tidak tersedia atau estimasi tidak layak ditampilkan. Bila muncul pada edisi berikutnya, pertahankan sebagai null. Tanda bintang menandai kesalahan baku relatif 25–50 persen dan memerlukan peringatan. Ketiga penanda tidak ditemukan pada sel angka edisi ini.
- Lampiran tidak mencantumkan versi bobot atau riwayat revisi per observasi. Simpan rilis ini sebagai satu versi. Tinjau perubahan angka dan metodologi sebelum menggabungkan edisi berbeda.

## Reproduksi

Dari direktori proyek, gunakan Python 3.12.10 dengan `pypdf==6.21.1`. Jalankan `python -B scripts/extract/tpt/source.py` untuk memeriksa data luring. Jika PDF belum ada, gunakan `python -B scripts/extract/tpt/source.py --download`. Unduhan hanya memulihkan versi yang cocok dengan sidik jari di atas. Bila tautan tidak berlaku lagi, peroleh berkas melalui rilis BPS, bandingkan sidik jari, dan simpan versi yang berbeda secara terpisah untuk peninjauan.

Fungsi [rows](../../scripts/extract/tpt/source.py) memeriksa SHA-256, identitas lampiran dan urutan periode. Fungsi membaca lima angka paling kanan dari setiap baris, mempertahankan nama wilayah, lalu mengubah koma desimal menjadi titik untuk `Decimal`. Hasilnya berupa daftar `(nama_wilayah, YYYY-MM, nilai_persen)`. Proses berhenti jika isi PDF berubah, wilayah terulang, jumlah wilayah keliru, atau nilai keluar dari rentang.

## Batas akses

Akses langsung ke [tabel provinsi](https://www.bps.go.id/id/statistics-table/2/NTQzIzI%3D/tingkat-pengangguran-terbuka-menurut-provinsi?year=2025), [tabel TPT dan TPAK](https://www.bps.go.id/id/statistics-table/3/V2pOVWJWcHJURGg0U2pONFJYaExhVXB0TUhacVFUMDkjMw%3D%3D/tingkat-pengangguran-terbuka--tpt--dan-tingkat-partisipasi-angkatan-kerja--tpak--menurut-provinsi--2023.html) dan [tabel jenis kelamin per kabupaten/kota](https://www.bps.go.id/id/statistics-table/2/MjgyNCMy/tingkat-pengangguran-terbuka-menurut-jenis-kelamin-dan-kabupaten-kota-.html) melalui Python menghasilkan HTTP 403 pada 13 Desember 2026. Ketiganya tidak digunakan untuk mengisi observasi. Akses ke PDF BPS berhasil.

