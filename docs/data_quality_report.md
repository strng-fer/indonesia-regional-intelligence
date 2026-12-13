# Pemeriksaan kualitas v1

**PASS untuk 581 observasi dalam cakupan.** Seluruh 43 pemeriksaan ETL lulus. Hasil tidak menjamin ketersediaan tahun atau tingkat wilayah lain.

| Indikator | Periode × wilayah | Observasi |
|---|---|---:|
| PDRB | 2 tahun × 2 basis × 38 provinsi | 152 |
| IPM | 2 tahun × 39 wilayah | 78 |
| Kemiskinan | 2 survei × 2 indikator × 39 wilayah | 156 |
| TPT | 5 survei × 39 wilayah | 195 |

- [Hasil validasi](../logs/validation_results.csv), [kunci ganda](../logs/duplicate_report.csv), [sel hilang](../logs/missing_data_report.csv) dan [cek sumber](../logs/reconciliation_report.csv). Laporan berisi header saja berarti tidak ada kasus pada pemeriksaan yang lulus.
- [Uji independen](../tests/test_reconciliation.py) memeriksa seluruh kunci dan 60 nilai yang disalin dari sumber. [Uji negatif](../tests/test_quality.py) memeriksa masukan rusak dan penghentian publikasi.
- **WARNING** Kemiskinan nasional berbeda 0,01 ribu orang dari penjumlahan provinsi pada setiap survei. Toleransi maksimum pembulatan adalah 39 × 0,005 ribu. Gunakan total resmi.
- **WARNING** Kejanggalan metadata PDRB disetujui untuk tampilan level provinsi dengan catatan di [log keputusan](decision_log.md). Jangan menggunakan angka ini sebagai nilai final.
- **BLOCKED** Penilaian riwayat revisi antarrilis, deret triwulanan, sektor dan kabupaten/kota memerlukan arsip tambahan. Pemeriksaan hash mendeteksi perubahan berkas, tanpa membuktikan riwayat revisi sebelumnya.
