# Membuka, memeriksa dan memperbarui laporan

## Membaca laporan

Buka [PBIX](../powerbi/Indonesia_Regional_Intelligence.pbix) di Power BI Desktop. Pilih **Home → Refresh** untuk memuat ulang salinan data yang tertanam. Tidak diperlukan koneksi BPS atau Python. Verifikasi 581 observasi pada halaman Sumber, IPM Indonesia 75,90 dan TPT 4,74% pada Ringkasan. Hapus filter yang masih aktif sebelum membandingkan hasil.

## Membangun ulang dari arsip yang sama

Gunakan salinan proyek di folder lokal dengan jalur pendek dan tutup proyek PBIP sebelum regenerasi. Perintah berikut untuk PowerShell dari folder README. Pengujian memakai Python 3.12.10 dan Power BI Desktop 2.141.1558.0. Tahap instalasi dan unduhan skema pertama memerlukan internet.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-qa.txt
.\.venv\Scripts\python.exe -B -m scripts.pipeline
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -B -m scripts.report
.\.venv\Scripts\python.exe -B scripts/validate/report.py
~~~

1. Pipeline membaca register dari kode, memeriksa hash berkas dan menolak CSV yang berbeda dari rilis yang sudah ada. Lihat logs/runs.jsonl untuk hasil terakhir serta logs/validation_results.csv untuk pemeriksaan yang berhasil dijalankan. Hentikan jika sebuah perintah gagal.
2. Generator menulis ulang model, halaman yang didefinisikan di skrip dan katalog DAX. Simpan penyuntingan manual di salinan terpisah. Jalankan validator dengan --offline sesudah skema tersimpan. Perintah unit test juga memeriksa PBIX yang disertakan.
3. Buka [IRI.pbip](../powerbi/IRI.pbip). Bila diminta, pilih **Apply changes**, lalu **Refresh now**. Tunggu tujuh tabel selesai dimuat. Cek keenam halaman dan daftar uji. Pilih **F12 → Power BI file (*.pbix)** dan simpan versi baru. Python tidak membuat PBIX sendiri.
4. Tutup lalu buka PBIX baru, jalankan Refresh dan ulangi pemeriksaan di [laporan QA](final_qa_report.md). Regenerasi PBIP saja tidak mengubah PBIX.

## Mengadopsi rilis BPS baru

Versi ini memakai sumber yang dikunci. Buka URL di [register](source_registry.csv), unduh ke jalur baru tanpa menyentuh arsip lama, dan rekam waktu, judul, metode serta SHA-256. Untuk perubahan PDF, tautan unduhan dapat kedaluwarsa. Gunakan halaman resmi dan periksa nomor rilis serta kepala tabel.

Bandingkan observasi per kunci dengan versi sebelumnya. Catat revisi, pemekaran, status data, periode dan satuan pada log keputusan. Tinjau parser, register, kontrak, sampel uji, periode, judul visual dan naskah laporan. Gunakan folder keluaran versi baru yang masih kosong. Pertahankan versi lama untuk pemulihan. Jalankan ulang pemeriksaan sebelum mengganti rilis yang dibagikan.
