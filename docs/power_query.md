# Model dan Power Query M

[Model TMSL](../powerbi/IRI.SemanticModel/model.bim) berisi tujuh partisi impor. M lengkap tersedia dalam partitions → source → expression. [Generator model](../scripts/model.py) menanam CSV UTF-8 yang sudah lewat validasi sebagai BinaryEncoding.Base64. Power Query mendekode data, membaca CSV, mengangkat header, menetapkan tipe angka en-US untuk desimal titik dan menampilkan label Indonesia. Kode wilayah tetap teks.

~~~mermaid
flowchart LR
  DimRegion --> FactHDI & FactPoverty & FactPDRB & FactUnemployment
  DimYear --> FactHDI & FactPoverty & FactPDRB & FactUnemployment
  DimSource --> FactHDI & FactPoverty & FactPDRB & FactUnemployment
~~~

Dua belas relasi satu ke banyak menyalurkan filter hanya dari dimensi ke fakta melalui region_code, Tahun dan Sumber. Periode survei berlaku di fakta terkait. [Kontrak](data_dictionary.md) memuat grain. [DAX](DAX_CATALOG.md) memuat rumus yang dihasilkan dalam model. Refresh di Desktop memuat arsip tertanam tanpa jaringan. Perubahan versi data membutuhkan regenerasi proyek dan penyimpanan PBIX baru.
