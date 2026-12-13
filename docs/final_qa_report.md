# QA Power BI Desktop · 13 Desember 2026

**PASS untuk penggunaan lokal sesuai lingkup v1.** Pengujian dilakukan di Power BI Desktop 2.141.1558.0 pada Windows. [Hasil per skenario](qa_test_results.csv) berisi nilai harapan, hasil dan bukti. [Kualitas data](data_quality_report.md) menjelaskan toleransi dan peringatan.

## Pemeriksaan langsung

- Buka proyek, terapkan perubahan, refresh dan simpan sebagai [PBIX](../powerbi/Indonesia_Regional_Intelligence.pbix). Enam tab 16:9 berhasil menampilkan visual. [Ringkasan](../powerbi/screenshots/01-ringkasan.jpeg), [Ekonomi](../powerbi/screenshots/02-ekonomi.jpeg), [Sosial](../powerbi/screenshots/03-sosial.jpeg), [Perbandingan](../powerbi/screenshots/04-perbandingan.jpeg), [Keterkaitan](../powerbi/screenshots/05-keterkaitan.jpeg) dan [Sumber](../powerbi/screenshots/06-sumber.jpeg).
- Klik kanan DKI Jakarta di Perbandingan dan pilih Drill through → Ringkasan. [Profil DKI](../powerbi/screenshots/07-drillthrough-jakarta.jpeg) menunjukkan lima nilai yang cocok dengan fakta.
- Tutup dan buka kembali berkas tersimpan. [Kartu nasional](../powerbi/screenshots/08-reopen.jpeg) tampil tanpa proses Python. Jalankan Home → Refresh. Dialog selesai tanpa pesan kesalahan dan angka tetap sama.
- Pilih [Aceh](../powerbi/screenshots/09-aceh.jpeg), hapus pilihan, lalu pilih [Agustus 2025](../powerbi/screenshots/10-agustus.jpeg) pada Sosial. TPT nasional berubah ke 4,85% tanpa mengubah Susenas. Hapus pilihan untuk mengembalikan lima periode. Periksa [tooltip](../powerbi/screenshots/11-tooltip.jpeg) dan [filter silang Papua Barat](../powerbi/screenshots/12-papua-barat.jpeg). Semua nilai sampel sesuai.
- Ukuran PBIX 140.839 byte. Perpindahan tab dan filter dapat digunakan saat pengujian. Tidak dilakukan pengukuran performa lintas perangkat atau pengujian menyeluruh seluruh kombinasi DAX.

## Bukti otomatis

[43 pemeriksaan](../logs/validation_results.csv), [16 pengujian](../logs/test_results.txt) dan [validasi skema](../logs/schema_results.txt) lulus. Pemeriksaan paket menguji CRC, keberadaan model, identitas halaman dan visual. Pemeriksaan PBIP membandingkan tujuh sumber M terhadap CSV dan memeriksa relasi serta target kolom. Pengujian Desktop diperlukan untuk perilaku interaktif. Lihat [batas penggunaan](known_limitations.md).
