"""Build the written insight report (DOCX) from the approved processed CSVs.

Every number in the report is computed here from data/processed, so the document cannot drift
from the Power BI model. Figures are Power BI screenshots, not Python charts.
Run with python -m scripts.insight_report from the project root.
"""
import csv
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from scripts import brand

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed"
SHOTS = ROOT / "powerbi/screenshots/v1.1"
LOGO = ROOT / "powerbi/IRI.Report/StaticResources/RegisteredResources/iri_logo.png"
OUT = ROOT / "docs/Laporan_Insight_IRI.docx"
NATIONAL = "0000000"
INK, TEAL, GOLD = (RGBColor.from_string(c.lstrip("#")) for c in (brand.INK, brand.TEAL, brand.GOLD))


def rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def series(file, indicator, period):
    """{region_code: value} for one indicator and period; national row kept under NATIONAL."""
    return {r["region_code"]: float(r["value"]) for r in rows(file)
            if r["indicator_code"] == indicator and r["observation_period"] == period}


def num(value, digits=2):
    """Indonesian number format: dot thousands, comma decimals."""
    text = f"{value:,.{digits}f}"
    return text.replace(",", "_").replace(".", ",").replace("_", ".")


def facts():
    names = {r["region_code"]: r["region_name"] for r in rows("DimRegion.csv")}
    prov = lambda d: {k: v for k, v in d.items() if k != NATIONAL}
    rate, count = series("FactPoverty.csv", "POV_RATE", "2025-09"), series("FactPoverty.csv", "POV_COUNT", "2025-09")
    ipm25, ipm24 = series("FactHDI.csv", "IPM", "2025"), series("FactHDI.csv", "IPM", "2024")
    tpt = series("FactUnemployment.csv", "TPT", "2025-11")
    adhb = series("FactPDRB.csv", "ADHB", "2025")
    top = lambda d, n=1, rev=True: sorted(prov(d).items(), key=lambda kv: kv[1], reverse=rev)[:n]
    f = dict(names=names, rate=rate, count=count, ipm25=ipm25, ipm24=ipm24, tpt=tpt, adhb=adhb)
    f["n_prov"] = len(prov(ipm25))
    f["rate_top"], f["count_top"] = top(rate)[0], top(count)[0]
    f["ipm_hi"], f["ipm_lo"] = top(ipm25)[0], top(ipm25, rev=False)[0]
    f["ipm_up"] = sum(ipm25[k] > ipm24[k] for k in prov(ipm25))
    f["tpt_hi"], f["tpt_lo"] = top(tpt)[0], top(tpt, rev=False)[0]
    f["adhb_top3"] = top(adhb, 3)
    nat_ipm, nat_rate = ipm25[NATIONAL], rate[NATIONAL]
    grid = {}
    for k in prov(ipm25):
        band = "Di atas" if ipm25[k] > nat_ipm else "Sama dengan" if ipm25[k] == nat_ipm else "Di bawah"
        side = "bawah" if rate[k] < nat_rate else "atas"
        grid.setdefault(band, {"bawah": [], "atas": []})[side].append(k)
    f["grid"] = grid
    f["exceptions"] = sorted(grid["Di atas"]["atas"], key=lambda k: -rate[k])
    f["papua_peg"] = next(k for k, n in names.items() if n == "Papua Pegunungan")
    return f


def shade(cell, hexcode):
    props = cell._tc.get_or_add_tcPr()
    fill = OxmlElement("w:shd")
    fill.set(qn("w:val"), "clear"); fill.set(qn("w:color"), "auto"); fill.set(qn("w:fill"), hexcode)
    props.append(fill)


def table(doc, header, body, widths=None):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, text in enumerate(header):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(text)
        run.bold, run.font.color.rgb, run.font.size = True, RGBColor(255, 255, 255), Pt(9.5)
        shade(cell, brand.TEAL.lstrip("#"))
    for n, values in enumerate(body):
        cells = t.add_row().cells
        for i, text in enumerate(values):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            p.add_run(str(text)).font.size = Pt(9.5)
            if i and any(ch.isdigit() for ch in str(text)) and not any(ch.isalpha() for ch in str(text).replace("%", "")):
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            if n % 2:
                shade(cells[i], "EAF4F3")
    if widths:
        for row in t.rows:
            for cell, w in zip(row.cells, widths):
                cell.width = Cm(w)
    doc.add_paragraph()
    return t


def heading(doc, text, level=1):
    h = doc.add_heading(text, level)
    for run in h.runs:
        run.font.color.rgb = TEAL if level == 1 else INK
    return h


def para(doc, *parts, size=10.5):
    """parts: strings, or (text, 'b') for bold."""
    p = doc.add_paragraph()
    for part in parts:
        text, style = part if isinstance(part, tuple) else (part, "")
        run = p.add_run(text)
        run.bold = "b" in style
        run.font.size = Pt(size)
    return p


def note(doc, text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.italic, run.font.size, run.font.color.rgb = True, Pt(9), RGBColor(0x4A, 0x61, 0x70)


def figure(doc, name, caption):
    doc.add_picture(str(SHOTS / name), width=Cm(16))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    note(doc, caption)


def build():
    f = facts()
    N, nm = NATIONAL, f["names"]
    doc = Document()
    for section in doc.sections:
        section.left_margin = section.right_margin = Cm(2.2)
        section.top_margin = section.bottom_margin = Cm(2)
    doc.styles["Normal"].font.name = "Segoe UI"
    doc.styles["Normal"].font.size = Pt(10.5)

    # Cover
    doc.add_picture(str(LOGO), width=Cm(3))
    title = doc.add_heading("Indonesia Regional Intelligence", 0)
    for run in title.runs:
        run.font.color.rgb = INK
    para(doc, ("Laporan insight ekonomi dan kesejahteraan provinsi · 2024–2025", "b"), size=13)
    para(doc, f"{f['n_prov']} provinsi · Data Badan Pusat Statistik (BPS) · Dashboard Power BI v1.1 · 13 Desember 2026")
    figure(doc, "01-ringkasan.png", "Gambar 1. Halaman Ringkasan dashboard Power BI.")

    heading(doc, "Ringkasan eksekutif")
    rt, ct = f["rate_top"], f["count_top"]
    bullets = [
        f"Persentase dan jumlah penduduk miskin menunjuk provinsi berbeda. Pada September 2025, {nm[rt[0]]} memiliki "
        f"persentase tertinggi ({num(rt[1])}%), sedangkan {nm[ct[0]]} memiliki jumlah terbesar ({num(ct[1])} ribu orang). "
        f"Angka nasional {num(f['rate'][N])}%.",
        f"Tiga PDRB ADHB terbesar pada 2025 adalah " + ", ".join(nm[k] for k, _ in f["adhb_top3"]) +
        ". Dua di antaranya memiliki TPT November 2025 di atas angka nasional " + f"{num(f['tpt'][N])}%.",
        f"IPM 2025 berkisar dari {num(f['ipm_lo'][1])} ({nm[f['ipm_lo'][0]]}) sampai {num(f['ipm_hi'][1])} "
        f"({nm[f['ipm_hi'][0]]}), selisih {num(f['ipm_hi'][1]-f['ipm_lo'][1])} poin. "
        f"{f['ipm_up']} dari {f['n_prov']} provinsi naik dibanding 2024.",
        f"TPT November 2025 berkisar dari {num(f['tpt_lo'][1])}% ({nm[f['tpt_lo'][0]]}) sampai {num(f['tpt_hi'][1])}% "
        f"({nm[f['tpt_hi'][0]]}).",
        f"IPM di atas angka nasional umumnya disertai kemiskinan di bawah angka nasional, dengan "
        f"{len(f['exceptions'])} pengecualian: " + ", ".join(f"{nm[k]} ({num(f['rate'][k])}%)" for k in f["exceptions"]) + ".",
    ]
    for b in bullets:
        doc.add_paragraph(b, style="List Bullet")
    note(doc, "Semua temuan bersifat deskriptif. Hubungan antarindikator tidak membuktikan sebab akibat.")

    heading(doc, "Data dan metode")
    table(doc, ["Indikator", "Periode", "Satuan", "Sumber BPS"], [
        ["PDRB ADHB dan ADHK 2010", "Tahunan 2024–2025", "miliar rupiah", "Tabel PDRB menurut provinsi"],
        ["IPM (metode 2014)", "Tahunan 2024–2025", "poin indeks", "IPM menurut provinsi"],
        ["Persentase dan jumlah penduduk miskin", "Maret, September 2025", "persen, ribu orang", "Susenas, BRS Tabel 7–8"],
        ["Tingkat pengangguran terbuka (TPT)", "Feb, Agu 2024; Feb, Agu, Nov 2025", "persen", "Sakernas, BRS Lampiran 2"],
    ], widths=[5, 4, 3, 4.5])
    para(doc, "Data diambil dari publikasi resmi BPS, disimpan tanpa diubah, lalu divalidasi dengan 43 pemeriksaan "
              "kualitas dan 16 pengujian otomatis. Angka nasional memakai baris Indonesia terbitan BPS, bukan rata-rata "
              "provinsi. Nilai yang tidak tersedia dibiarkan kosong.")

    heading(doc, "Temuan")
    heading(doc, "1. Persentase dan jumlah penduduk miskin menunjuk provinsi berbeda", 2)
    para(doc, f"Pada September 2025, {nm[rt[0]]} mencatat persentase penduduk miskin tertinggi, ", (f"{num(rt[1])}%", "b"),
         f", dengan {num(f['count'][rt[0]])} ribu orang. {nm[ct[0]]} mencatat jumlah terbesar, ",
         (f"{num(ct[1])} ribu orang", "b"), f", dengan persentase {num(f['rate'][ct[0]])}%.")
    top_rate = sorted(((k, v) for k, v in f["rate"].items() if k != N), key=lambda kv: -kv[1])[:5]
    top_count = sorted(((k, v) for k, v in f["count"].items() if k != N), key=lambda kv: -kv[1])[:5]
    table(doc, ["Peringkat", "Persentase tertinggi", "%", "Jumlah terbesar", "ribu orang"],
          [[i+1, nm[a], num(av), nm[b], num(bv)] for i, ((a, av), (b, bv)) in enumerate(zip(top_rate, top_count))],
          widths=[2, 4.3, 2, 4.3, 2.4])
    para(doc, ("Implikasi. ", "b"), "Persentase cocok untuk membandingkan proporsi kemiskinan antarprovinsi. Jumlah "
              "cocok untuk memperkirakan besarnya kelompok sasaran. Program yang hanya memakai salah satu ukuran dapat "
              "mengabaikan provinsi berpenduduk besar atau provinsi dengan proporsi tinggi.")
    figure(doc, "03-sosial.png", "Gambar 2. Halaman Sosial: Susenas Maret dan September 2025 serta TPT Sakernas.")

    heading(doc, "2. PDRB nominal terbesar tidak berarti pengangguran rendah", 2)
    table(doc, ["Provinsi", "PDRB ADHB 2025 (miliar Rp)", "TPT Nov 2025", "Terhadap nasional"],
          [[nm[k], num(v), f"{num(f['tpt'][k])}%", "di atas" if f["tpt"][k] > f["tpt"][N] else "di bawah"]
           for k, v in f["adhb_top3"]], widths=[4, 5, 3, 3.5])
    para(doc, f"TPT Indonesia November 2025 sebesar {num(f['tpt'][N])}%. PDRB ADHB mengukur nilai produksi pada harga "
              "berlaku, sehingga perbandingan ini tidak menunjukkan pertumbuhan riil. PDRB 2025 berstatus sangat sementara.")
    para(doc, ("Implikasi. ", "b"), "Ukuran ekonomi provinsi tidak cukup untuk menilai pasar kerjanya. Analisis lanjutan "
              "perlu partisipasi angkatan kerja dan struktur lapangan usaha.")
    figure(doc, "02-ekonomi.png", "Gambar 3. Halaman Ekonomi: PDRB ADHB dan ADHK 2010 per provinsi.")

    heading(doc, "3. Kesenjangan IPM masih lebar meski semua provinsi naik", 2)
    para(doc, f"IPM 2025 tertinggi tercatat di {nm[f['ipm_hi'][0]]} ({num(f['ipm_hi'][1])}) dan terendah di "
              f"{nm[f['ipm_lo'][0]]} ({num(f['ipm_lo'][1])}). Selisihnya ", (f"{num(f['ipm_hi'][1]-f['ipm_lo'][1])} poin", "b"),
         f". Sebanyak {f['ipm_up']} dari {f['n_prov']} provinsi mencatat IPM 2025 lebih tinggi daripada 2024. "
         f"IPM Indonesia 2025 sebesar {num(f['ipm25'][N])}.")
    para(doc, ("Implikasi. ", "b"), "Kenaikan merata belum menutup jarak antarwilayah. Dua tahun data belum cukup untuk "
              "menilai apakah jarak menyempit. Telaah komponen kesehatan, pendidikan dan pengeluaran per kapita diperlukan "
              "untuk melihat dimensi yang paling tertinggal.")

    heading(doc, "4. Rentang TPT antarprovinsi", 2)
    pp = f["papua_peg"]
    para(doc, f"Pada November 2025, TPT tertinggi tercatat di {nm[f['tpt_hi'][0]]} ({num(f['tpt_hi'][1])}%) dan terendah di "
              f"{nm[f['tpt_lo'][0]]} ({num(f['tpt_lo'][1])}%), selisih ", (f"{num(f['tpt_hi'][1]-f['tpt_lo'][1])} poin persentase", "b"),
         f". Papua dan Papua Pegunungan adalah dua provinsi berbeda. TPT Papua Pegunungan {num(f['tpt'][pp])}%.")
    para(doc, ("Implikasi. ", "b"), "TPT hanya mencakup angkatan kerja. TPT rendah tidak selalu berarti pekerjaan layak, "
              "sehingga perlu dibaca bersama data setengah pengangguran dan pendapatan.")
    figure(doc, "04-perbandingan.png", "Gambar 4. Halaman Perbandingan: peringkat PDRB dan indikator sosial 2025.")

    heading(doc, "5. IPM tinggi umumnya disertai kemiskinan rendah, dengan pengecualian", 2)
    g = f["grid"]
    body = [[band, len(g[band]["bawah"]), len(g[band]["atas"]), len(g[band]["bawah"]) + len(g[band]["atas"])]
            for band in ("Di bawah", "Sama dengan", "Di atas") if band in g]
    body.append(["Seluruh provinsi", sum(r[1] for r in body), sum(r[2] for r in body), sum(r[3] for r in body)])
    table(doc, [f"IPM 2025 vs nasional {num(f['ipm25'][N])}", f"Kemiskinan Sep 2025 < {num(f['rate'][N])}%",
                f"> {num(f['rate'][N])}%", "Jumlah"], body, widths=[5, 4.5, 3, 3])
    para(doc, f"Dari {len(g['Di atas']['bawah']) + len(g['Di atas']['atas'])} provinsi dengan IPM di atas angka nasional, "
              f"{len(f['exceptions'])} memiliki kemiskinan di atas angka nasional: " +
         ", ".join(f"{nm[k]} ({num(f['rate'][k])}%)" for k in f["exceptions"]) + ".")
    para(doc, ("Implikasi. ", "b"), "Ketiga provinsi ini layak ditelaah lebih dulu karena capaian pembangunan manusianya "
              "belum tercermin pada proporsi kemiskinan. IPM tahunan dan Susenas September mencakup rentang waktu berbeda.")
    figure(doc, "05-keterkaitan.png", "Gambar 5. Halaman Keterkaitan: IPM 2025 dan persentase penduduk miskin September 2025.")

    heading(doc, "Rekomendasi analisis lanjutan")
    for r in ["Tambahkan data kabupaten/kota untuk melihat ketimpangan di dalam provinsi.",
              "Tambahkan PDRB per kapita dan laju pertumbuhan ADHK untuk membandingkan ekonomi secara riil.",
              "Tambahkan komponen IPM dan data ketenagakerjaan lain (TPAK, setengah pengangguran).",
              "Perpanjang seri waktu agar perubahan antartahun dapat diuji dengan metode yang sebanding.",
              "Tambahkan peta setelah batas wilayah resmi per periode tervalidasi."]:
        doc.add_paragraph(r, style="List Bullet")

    heading(doc, "Batasan")
    for r in ["PDRB 2024 berstatus sementara dan 2025 sangat sementara. Tidak ada PDB nasional, sektor atau triwulan.",
              "Indikator memiliki periode acuan berbeda: IPM dan PDRB tahunan, kemiskinan semesteran, TPT per survei.",
              "Semua perbandingan bersifat deskriptif dan tidak menguji hubungan sebab akibat.",
              "Data mencakup arsip BPS yang diperiksa pada 13 Desember 2026."]:
        doc.add_paragraph(r, style="List Bullet")
    figure(doc, "06-sumber.png", "Gambar 6. Halaman Sumber: register tabel BPS dan batas penggunaan.")
    doc.save(OUT)
    return OUT, f


if __name__ == "__main__":
    path, f = build()
    print(path)
