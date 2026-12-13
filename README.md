# Indonesia Regional Intelligence

**Dashboard Power BI ekonomi dan kesejahteraan 38 provinsi Indonesia · Data resmi BPS · 2024–2025**

[![Power BI](https://img.shields.io/badge/Power%20BI-Live%20report-F2C811?logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiNTY0NGQxOGYtMzI1MC00NGZjLWE1YTAtZjc3NTUwN2IwOGIyIiwidCI6IjgyMTE5NTA1LTdmNTYtNGUxZC04NTlhLWJiZWFjODNhNzhhMCIsImMiOjEwfQ%3D%3D)
[![Laporan](https://img.shields.io/badge/Laporan%20insight-PDF-007C75)](docs/Laporan_Insight_IRI.pdf)
[![Sumber](https://img.shields.io/badge/Sumber-BPS-112E42)](#sumber-data)

| | |
|---|---|
| **Power BI live** | [Buka dashboard interaktif](https://app.powerbi.com/view?r=eyJrIjoiNTY0NGQxOGYtMzI1MC00NGZjLWE1YTAtZjc3NTUwN2IwOGIyIiwidCI6IjgyMTE5NTA1LTdmNTYtNGUxZC04NTlhLWJiZWFjODNhNzhhMCIsImMiOjEwfQ%3D%3D) (publik, tanpa login) |
| **File Power BI** | [Indonesia_Regional_Intelligence.pbix](powerbi/Indonesia_Regional_Intelligence.pbix) (data tertanam, buka di Power BI Desktop) |
| **Laporan insight** | [PDF](docs/Laporan_Insight_IRI.pdf) · [DOCX](docs/Laporan_Insight_IRI.docx) |
| **Cakupan** | 38 provinsi + angka nasional · 581 observasi · 9 tabel BPS |

![Halaman Ringkasan](powerbi/screenshots/v1.1/01-ringkasan.png)

## Business problem

Data pembangunan daerah di Indonesia tersebar di banyak tabel dan rilis BPS. PDRB, IPM, kemiskinan dan pengangguran terbit dengan periode, satuan dan format berbeda. Perencana dan analis kebijakan kesulitan menjawab pertanyaan dasar dengan cepat:

1. Provinsi mana yang paling membutuhkan perhatian untuk penanggulangan kemiskinan, dan apakah ukuran persentase dan jumlah memberi jawaban yang sama?
2. Apakah provinsi dengan ekonomi terbesar juga memiliki pasar kerja yang sehat?
3. Seberapa lebar kesenjangan pembangunan manusia antarprovinsi?
4. Provinsi mana yang capaian IPM-nya belum tercermin pada kemiskinan yang rendah?

Kesalahan umum dalam membandingkan data ini juga sering terjadi. Contohnya menyebut kenaikan PDRB nominal sebagai pertumbuhan riil, merata-ratakan persentase provinsi menjadi angka nasional, atau mencampur periode survei TPT yang berbeda.

## Solusi

Satu dashboard Power BI yang menyatukan empat indikator BPS di tingkat provinsi, dengan sumber dan periode yang bisa ditelusuri di setiap halaman.

| Komponen | Isi |
|---|---|
| **Data pipeline (Python)** | Mengambil 8 arsip resmi BPS, menyimpannya tanpa diubah (dengan SHA-256), lalu mengubahnya menjadi tabel fakta dan dimensi. Tidak ada interpolasi. Data kosong tetap kosong. |
| **Kualitas data** | 43 pemeriksaan kualitas, rekonsiliasi ke angka sumber, dan 16 pengujian otomatis. |
| **Model semantik** | Star schema: 4 tabel fakta (PDRB, IPM, kemiskinan, TPT) dengan grain masing-masing, 3 dimensi (wilayah, tahun, sumber), 12 relasi satu arah, 30 measures DAX. |
| **Dashboard (6 halaman)** | Ringkasan, Ekonomi, Sosial, Perbandingan, Keterkaitan, Sumber. Dilengkapi slicer wilayah dan periode, drill-through provinsi, navigasi halaman dan tooltip. |
| **Laporan insight** | Lima temuan dengan implikasi, rekomendasi analisis lanjutan dan batasan. Semua angka dihitung ulang dari data yang sama dengan dashboard. |

Aturan analisis yang dijaga di model:
- ADHB (harga berlaku) dibedakan dari ADHK 2010 (harga konstan). ADHB tidak disebut pertumbuhan riil.
- Angka nasional memakai baris Indonesia terbitan BPS, bukan rata-rata provinsi.
- Persentase penduduk miskin dibedakan dari jumlah penduduk miskin.
- Setiap periode survei TPT berdiri sendiri dan tidak dijumlahkan.

## Insight utama

| # | Temuan | Implikasi |
|---|---|---|
| 1 | **Persentase dan jumlah penduduk miskin menunjuk provinsi berbeda.** Pada September 2025, Papua Tengah memiliki persentase tertinggi (29,45%), sedangkan Jawa Timur memiliki jumlah terbesar (3.804,29 ribu orang). Angka nasional 8,25%. | Penentuan prioritas perlu memakai kedua ukuran. Persentase menunjukkan seberapa parah kemiskinan, sedangkan jumlah menunjukkan besarnya kelompok sasaran. |
| 2 | **Ekonomi terbesar tidak berarti pengangguran rendah.** Tiga PDRB ADHB terbesar 2025 adalah DKI Jakarta, Jawa Timur dan Jawa Barat. TPT November 2025 DKI Jakarta (6,31%) dan Jawa Barat (6,66%) di atas angka nasional 4,74%. | Ukuran ekonomi tidak cukup untuk menilai pasar kerja. Perlu data partisipasi angkatan kerja dan lapangan usaha. |
| 3 | **Kesenjangan IPM masih 30,14 poin.** IPM 2025 berkisar dari 54,91 (Papua Pegunungan) sampai 85,05 (DKI Jakarta), meski IPM seluruh 38 provinsi naik dari 2024. | Kenaikan yang merata belum menutup jarak antarwilayah. Komponen IPM perlu ditelaah. |
| 4 | **Rentang TPT 5,63 poin persentase.** TPT November 2025 terendah di Bali (1,45%) dan tertinggi di Papua (7,08%). | TPT rendah belum tentu berarti pekerjaan layak. Perlu dibaca bersama data setengah pengangguran. |
| 5 | **Tiga provinsi dengan IPM tinggi masih berkemiskinan tinggi.** Dari 14 provinsi dengan IPM di atas nasional (75,90), Aceh (12,22%), DI Yogyakarta (10,08%) dan Jawa Timur (9,30%) memiliki kemiskinan di atas nasional. | Ketiganya layak menjadi fokus telaah lanjutan. |

Semua temuan bersifat deskriptif dan tidak membuktikan hubungan sebab akibat. Rincian lengkap ada di [laporan insight](docs/Laporan_Insight_IRI.pdf) dan [temuan antarprovinsi](docs/regional_insights.md).

## Tampilan dashboard

| Ekonomi | Sosial |
|---|---|
| ![Ekonomi](powerbi/screenshots/v1.1/02-ekonomi.png) | ![Sosial](powerbi/screenshots/v1.1/03-sosial.png) |
| **Perbandingan** | **Keterkaitan** |
| ![Perbandingan](powerbi/screenshots/v1.1/04-perbandingan.png) | ![Keterkaitan](powerbi/screenshots/v1.1/05-keterkaitan.png) |

Cara memakai:
1. Pada **Ringkasan**, pilih satu provinsi di **Wilayah** untuk melihat PDRB dan empat kartu sosial. Hapus pilihan untuk kembali ke angka nasional.
2. **Ekonomi** menampilkan ADHB dan ADHK 2010. **Sosial** menampilkan kemiskinan dan TPT dengan filter periode.
3. Di **Perbandingan**, klik kanan nama provinsi lalu pilih **Drill through → Ringkasan**.
4. **Keterkaitan** menampilkan IPM terhadap kemiskinan. **Sumber** memuat tautan ke setiap tabel BPS.

## Sumber data

Semua data berasal dari Badan Pusat Statistik (BPS), diakses 13 Desember 2026. Arsip asli disimpan di [`data/raw`](data/raw) dan dicatat di [source_registry.csv](docs/source_registry.csv) beserta SHA-256.

| Indikator | Tabel BPS | Periode |
|---|---|---|
| PDRB ADHB | [PDRB Atas Dasar Harga Berlaku Menurut Provinsi](https://www.bps.go.id/id/statistics-table/3/WkdVMWRYVnBkMnBvVEhKSVkyWXhNblZtTjJSbmR6MDkjMw%3D%3D/produk-domestik-regional-bruto-atas-dasar-harga-berlaku-menurut-provinsi--miliar-rupiah---2022.html?year=2025) | 2024 (sementara), 2025 (sangat sementara) |
| PDRB ADHK 2010 | [PDRB Atas Dasar Harga Konstan 2010 Menurut Provinsi](https://www.bps.go.id/id/statistics-table/3/YjJ0WGNERmxhMUV5UkdoeFIwSXJjRUo0ZERGalVUMDkjMw%3D%3D/produk-domestik-regional-bruto-atas-dasar-harga-konstan-2010--menurut-provinsi--2014.html?year=2025) | 2024, 2025 |
| IPM | [Indeks Pembangunan Manusia Menurut Provinsi](https://www.bps.go.id/id/statistics-table/3/V25GaFNHaExaMnhITm1sWmRrUlJZelJzYUc1SGR6MDkjMw%3D%3D/indeks-pembangunan-manusia-menurut-provinsi--2022.html?year=2025) | 2024, 2025 (metode 2014) |
| Kemiskinan | [BRS Profil Kemiskinan, Tabel 7 dan 8](https://www.bps.go.id/id/pressrelease/2026/02/05/2536/profil-kemiskinan.html) | Maret dan September 2025 |
| TPT | [BRS Keadaan Ketenagakerjaan November 2025, Lampiran 2](https://papua.bps.go.id/id/pressrelease/2026/02/06/1426/keadaan-ketenagakerjaan-provinsi-papua-pegunungan--november-2025.html) | Feb dan Agu 2024; Feb, Agu dan Nov 2025 |

Detail metode: [catatan metodologi](docs/methodology_notes.md) · [kamus data](docs/data_dictionary.md) · [katalog DAX](docs/DAX_CATALOG.md) · [laporan kualitas data](docs/data_quality_report.md) · [hasil QA](docs/final_qa_report.md).

## Batasan

- PDRB 2024 berstatus sementara dan 2025 sangat sementara. Belum ada PDB nasional, sektor, triwulan atau pertumbuhan riil.
- Cakupan hanya tingkat provinsi. Kabupaten/kota dan peta ditunda sampai batas wilayah resmi per periode tervalidasi.
- Indikator memiliki periode acuan berbeda: IPM dan PDRB tahunan, kemiskinan semesteran, TPT per survei.
- Data mencakup arsip yang diperiksa pada 13 Desember 2026. Daftar lengkap ada di [known_limitations.md](docs/known_limitations.md).

## Teknologi

Power BI Desktop · Power Query M · DAX · Python 3.12 (requests, BeautifulSoup, pypdf, Pillow, python-docx) · format PBIP/PBIR untuk version control.

## Menjalankan ulang

~~~powershell
pip install -r requirements.txt -r requirements-qa.txt
python -B -m scripts.pipeline            # ekstraksi, transformasi, validasi
python -B -m unittest discover -s tests -v
python -B -m scripts.report              # proyek PBIP, tema, logo dan aset
python -B -m scripts.insight_report      # docs/Laporan_Insight_IRI.docx
~~~

Untuk memperbarui PBIX, buka [IRI.pbip](powerbi/IRI.pbip), klik **Apply changes** dan **Refresh**, lalu **File → Save as → .pbix**. Power BI Desktop menolak PBIX yang diedit di luar Desktop. Versi v1.0 tersimpan di [`powerbi/archive`](powerbi/archive). Prosedur refresh ada di [refresh_handover.md](docs/refresh_handover.md).

## Struktur repositori

```text
├── data/raw/          arsip asli BPS (tidak diubah)
├── data/processed/    tabel fakta dan dimensi siap model
├── scripts/           pipeline, validasi, model, report, brand, insight_report
├── tests/             16 pengujian otomatis
├── powerbi/           PBIX, proyek PBIP, screenshot
├── docs/              laporan insight, PRD, metodologi, QA, keputusan
├── logs/              hasil validasi dan rekonsiliasi
└── agents/            instruksi peran per tahap kerja
```

Rencana awal proyek: [PRD](docs/PRD.md) · [blueprint](docs/BLUEPRINT.md) · [status](docs/project_status.md) · [log keputusan](docs/decision_log.md).

---

Feryadi Yulius · Data dari BPS. Logo dan ilustrasi kepulauan adalah identitas proyek, bukan logo BPS, dan tidak mewakili data.
