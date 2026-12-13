# Pekerjaan modular

| ID | Pemilik | Masukan dan dependensi | Keluaran dan penerimaan | Status |
|---|---|---|---|---|
| R1–4 | Orkestrator dan tiga agen riset paralel | Tabel resmi, PDF dan PRD | Empat modul parser, delapan arsip terpakai dan sembilan ID terverifikasi | PASS |
| C1 | Orkestrator | R1–4 | Kamus, log keputusan, kontrak dan batas versi | PASS |
| E1 | Rekayasa data | C1 | Empat fakta dan tiga dimensi yang dapat dibuat ulang | PASS |
| Q1 | QA independen | E1 | Validasi setiap kunci, 60 nilai sampel dan pengujian negatif | PASS |
| A1 | Analisis | Q1 | Katalog indikator, temuan dan aturan agregasi | PASS |
| B1 | Pengembangan Power BI | A1 | Model, 30 ukuran, 6 halaman dan PBIX | PASS |
| Q2 | QA laporan | B1 | Validasi skema, filter, drill-through, refresh dan pembukaan ulang | PASS |
| D1 | Dokumentasi | Q2 | Bukti QA, keterbatasan dan panduan | PASS |
| R5 | Riset lanjutan | Sumber tambahan | Validasi kabupaten/kota, peta, sektor dan periode triwulanan | BLOCKED |
