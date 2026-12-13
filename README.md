# Indonesia Regional Economic & Social Intelligence

**Power BI-first portfolio project | Official BPS statistics | Data Analytics & Business Intelligence**

## Buka laporan v1

Unduh atau buka [Indonesia Regional Intelligence.pbix](powerbi/Indonesia_Regional_Intelligence.pbix) di Power BI Desktop. Data BPS sudah tertanam. Python hanya diperlukan untuk membangun ulang proyek. [Lihat tampilan utama](powerbi/screenshots/v1.1/01-ringkasan.png) dan [hasil QA](docs/final_qa_report.md).

Tampilan v1.1 memakai tema IRI Atlas: logo proyek, header dengan ilustrasi kepulauan, navigasi halaman, kartu KPI berwarna dengan ikon, dan catatan berlatar lembut. Semua aset dibuat oleh `scripts/brand.py` saat `python -m scripts.report` dijalankan. Siluet kepulauan hanya dekorasi, bukan peta data. Untuk memperbarui PBIX, buka `powerbi/IRI.pbip`, terapkan perubahan kueri, refresh, lalu simpan sebagai `.pbix`. Power BI Desktop menolak PBIX yang diedit di luar Desktop. Versi v1.0 tersimpan di `powerbi/archive/`.

Laporan mencakup 581 observasi dari 38 provinsi dan agregat sosial resmi Indonesia. IPM dan PDRB tahunan tersedia untuk 2024 dan 2025. Kemiskinan memakai Maret dan September 2025. TPT mencakup lima periode survei pada 2024–2025. PDRB 2024 sementara, 2025 sangat sementara.

1. Pada **Ringkasan**, pilih satu provinsi di **Wilayah** untuk melihat PDRB dan empat kartu sosial. Hapus pilihan untuk kembali ke angka nasional sosial. Persentase tidak dijumlahkan.
2. Buka **Ekonomi** untuk melihat ADHB dan ADHK 2010 atau **Sosial** untuk memilih periode TPT. Untuk membandingkan beberapa wilayah, gunakan **Perbandingan**. Klik kanan nama provinsi lalu pilih **Drill through → Ringkasan**. Hapus filter drill-through di panel Filters sebelum memilih provinsi lain.
3. Lihat **Keterkaitan** untuk grafik IPM dan kemiskinan serta **Sumber** untuk tautan BPS. Lihat juga [temuan](docs/regional_insights.md), [cakupan](docs/known_limitations.md), [metodologi](docs/methodology_notes.md) dan [prosedur refresh](docs/refresh_handover.md).

Kode sumber laporan berada di [IRI.pbip](powerbi/IRI.pbip). Jalankan perintah berikut dari folder yang memuat README ini dengan Python 3.12 dan dependensi terpasang.

~~~powershell
python -B -m scripts.pipeline
python -B -m unittest discover -s tests -v
python -B -m scripts.report          # PBIP, tema, logo dan aset
python -B -m scripts.insight_report  # docs/Laporan_Insight_IRI.docx
~~~

## Laporan insight

[Laporan_Insight_IRI.pdf](docs/Laporan_Insight_IRI.pdf) (juga tersedia dalam [DOCX](docs/Laporan_Insight_IRI.docx)) merangkum lima temuan antarprovinsi beserta implikasi, rekomendasi analisis lanjutan dan batasannya. Semua angka dihitung ulang dari `data/processed` oleh `scripts/insight_report.py`, dan gambarnya berasal dari dashboard Power BI.

![Ringkasan](powerbi/screenshots/v1.1/01-ringkasan.png)

Bagian berikut menyimpan rencana awal sebagai referensi. [Status saat ini](docs/project_status.md) dan [log keputusan](docs/decision_log.md) menjelaskan cakupan yang terealisasi.

## Product boundary

- **Primary deliverable:** Microsoft Power BI Desktop report (`.pbix`).
- **Primary source:** Badan Pusat Statistik (BPS), including official national and regional BPS websites and official publications.
- **Supporting tools:** Python for repeatable extraction, cleaning, validation, and file preparation; Power Query M for Power BI-side transformation; DAX for analytical measures.
- **Not in scope:** a separate React/Next.js/web dashboard or a standalone application frontend.

## Important data-verification note

The dataset descriptions and candidate periods in this package are a **research starting point, not a guarantee that every observation is downloadable, complete, comparable, or available for every kabupaten/kota**. Before development, Agent 01 must open the original BPS table/publication, inspect or download the underlying observations, and produce the data availability matrix. Do not start dashboard KPI development from search snippets or metadata alone.

The project must preserve differences in reference period, frequency, unit, geographic coverage, and methodology. In particular:

- PDRB atas dasar harga berlaku (ADHB) is nominal output and must not be presented as real economic growth.
- Real economic growth requires a validated ADHK series or an official growth-rate series.
- Poverty, IPM, and TPT have their own observation schedules and historical coverage.
- TPT observations can be associated with different labor-force survey periods (for example, February and August); do not combine them as if they were one annual observation without an explicit rule.
- National percentages must not be calculated as simple unweighted averages of kabupaten/kota percentages.

## Suggested workflow

1. Read `AGENTS.md` and `docs/PRD.md`.
2. Execute Agent 01's research tasks and approve `data_availability_matrix.csv`.
3. Approve the data model and data contracts before ETL implementation.
4. Build raw/staging/processed data with lineage and QA evidence.
5. Import validated tables into Power BI and build the semantic model.
6. Implement and reconcile DAX measures.
7. Build, test, and document the report pages.

## Repository layout

```text
indonesia-regional-intelligence/
├── AGENTS.md
├── README.md
├── docs/
│   ├── PRD.md
│   ├── DATA_SOURCES.md
│   ├── BLUEPRINT.md
│   ├── EXECUTION_PLAN.md
│   ├── DAX_CATALOG.md
│   └── ACCEPTANCE_CHECKLIST.md
├── agents/
│   ├── 00_orchestrator.md
│   ├── 01_bps_data_researcher.md
│   ├── 02_data_engineer.md
│   ├── 03_data_quality_analyst.md
│   ├── 04_data_analyst.md
│   ├── 05_power_bi_developer.md
│   └── 06_qa_documentation.md
├── data/{raw,staging,processed}/
├── scripts/{extract,transform,validate}/
├── powerbi/
├── tests/
└── logs/
```

## Initial release definition

The initial release is complete when the validated datasets, Power BI semantic model, report pages, source traceability, DAX catalog, QA evidence, and refresh instructions are delivered. Six report pages are planned, but a page or indicator must be deferred if its underlying data fails verification.
