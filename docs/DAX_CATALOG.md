# DAX v1 · 38 provinsi

Sumber aktif ada di model.bim. Kartu memakai angka resmi Indonesia saat wilayah tidak difilter. Pilihan ganda tanpa satu observasi sah menghasilkan kosong. Angka persen disimpan dalam skala 0–100. Tidak ada penjumlahan antarsurvei.

## PDRB ADHB

~~~dax
PDRB ADHB = CALCULATE(IF(COUNTROWS('FactPDRB') = 1, MAX('FactPDRB'[value])), KEEPFILTERS('FactPDRB'[indicator_code] = "ADHB"))
~~~

## PDRB ADHB 2024

~~~dax
PDRB ADHB 2024 = CALCULATE(IF(COUNTROWS('FactPDRB') = 1, MAX('FactPDRB'[value])), KEEPFILTERS('FactPDRB'[indicator_code] = "ADHB"), KEEPFILTERS('FactPDRB'[Periode] = "2024"))
~~~

## PDRB ADHB 2025

~~~dax
PDRB ADHB 2025 = CALCULATE(IF(COUNTROWS('FactPDRB') = 1, MAX('FactPDRB'[value])), KEEPFILTERS('FactPDRB'[indicator_code] = "ADHB"), KEEPFILTERS('FactPDRB'[Periode] = "2025"))
~~~

## PDRB ADHK 2010

~~~dax
PDRB ADHK 2010 = CALCULATE(IF(COUNTROWS('FactPDRB') = 1, MAX('FactPDRB'[value])), KEEPFILTERS('FactPDRB'[indicator_code] = "ADHK"))
~~~

## PDRB ADHK 2010 2024

~~~dax
PDRB ADHK 2010 2024 = CALCULATE(IF(COUNTROWS('FactPDRB') = 1, MAX('FactPDRB'[value])), KEEPFILTERS('FactPDRB'[indicator_code] = "ADHK"), KEEPFILTERS('FactPDRB'[Periode] = "2024"))
~~~

## PDRB ADHK 2010 2025

~~~dax
PDRB ADHK 2010 2025 = CALCULATE(IF(COUNTROWS('FactPDRB') = 1, MAX('FactPDRB'[value])), KEEPFILTERS('FactPDRB'[indicator_code] = "ADHK"), KEEPFILTERS('FactPDRB'[Periode] = "2025"))
~~~

## IPM

~~~dax
IPM = CALCULATE(IF(COUNTROWS('FactHDI') = 1, MAX('FactHDI'[value])), KEEPFILTERS('FactHDI'[indicator_code] = "IPM"))
~~~

## IPM 2024

~~~dax
IPM 2024 = CALCULATE(IF(COUNTROWS('FactHDI') = 1, MAX('FactHDI'[value])), KEEPFILTERS('FactHDI'[indicator_code] = "IPM"), KEEPFILTERS('FactHDI'[Periode] = "2024"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## IPM 2025

~~~dax
IPM 2025 = CALCULATE(IF(COUNTROWS('FactHDI') = 1, MAX('FactHDI'[value])), KEEPFILTERS('FactHDI'[indicator_code] = "IPM"), KEEPFILTERS('FactHDI'[Periode] = "2025"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## Kartu IPM 2025

~~~dax
Kartu IPM 2025 = CALCULATE(IF(COUNTROWS('FactHDI') = 1, MAX('FactHDI'[value])), KEEPFILTERS('FactHDI'[indicator_code] = "IPM"), KEEPFILTERS('FactHDI'[Periode] = "2025"), KEEPFILTERS('DimRegion'[region_code] =
            IF(ISCROSSFILTERED('DimRegion'[region_code]),
               SELECTEDVALUE('DimRegion'[region_code]), "0000000")))
~~~

## Kemiskinan

~~~dax
Kemiskinan = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_RATE"))
~~~

## Kemiskinan 2025-03

~~~dax
Kemiskinan 2025-03 = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_RATE"), KEEPFILTERS('FactPoverty'[Periode] = "2025-03"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## Kemiskinan 2025-09

~~~dax
Kemiskinan 2025-09 = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_RATE"), KEEPFILTERS('FactPoverty'[Periode] = "2025-09"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## Kartu Kemiskinan 2025-09

~~~dax
Kartu Kemiskinan 2025-09 = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_RATE"), KEEPFILTERS('FactPoverty'[Periode] = "2025-09"), KEEPFILTERS('DimRegion'[region_code] =
            IF(ISCROSSFILTERED('DimRegion'[region_code]),
               SELECTEDVALUE('DimRegion'[region_code]), "0000000")))
~~~

## Penduduk miskin

~~~dax
Penduduk miskin = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_COUNT"))
~~~

## Penduduk miskin 2025-03

~~~dax
Penduduk miskin 2025-03 = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_COUNT"), KEEPFILTERS('FactPoverty'[Periode] = "2025-03"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## Penduduk miskin 2025-09

~~~dax
Penduduk miskin 2025-09 = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_COUNT"), KEEPFILTERS('FactPoverty'[Periode] = "2025-09"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## Kartu Penduduk miskin 2025-09

~~~dax
Kartu Penduduk miskin 2025-09 = CALCULATE(IF(COUNTROWS('FactPoverty') = 1, MAX('FactPoverty'[value])), KEEPFILTERS('FactPoverty'[indicator_code] = "POV_COUNT"), KEEPFILTERS('FactPoverty'[Periode] = "2025-09"), KEEPFILTERS('DimRegion'[region_code] =
            IF(ISCROSSFILTERED('DimRegion'[region_code]),
               SELECTEDVALUE('DimRegion'[region_code]), "0000000")))
~~~

## TPT

~~~dax
TPT = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"))
~~~

## TPT 2024-02

~~~dax
TPT 2024-02 = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"), KEEPFILTERS('FactUnemployment'[Periode] = "2024-02"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## TPT 2024-08

~~~dax
TPT 2024-08 = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"), KEEPFILTERS('FactUnemployment'[Periode] = "2024-08"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## TPT 2025-02

~~~dax
TPT 2025-02 = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"), KEEPFILTERS('FactUnemployment'[Periode] = "2025-02"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## TPT 2025-08

~~~dax
TPT 2025-08 = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"), KEEPFILTERS('FactUnemployment'[Periode] = "2025-08"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## TPT 2025-11

~~~dax
TPT 2025-11 = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"), KEEPFILTERS('FactUnemployment'[Periode] = "2025-11"), KEEPFILTERS('DimRegion'[Tingkat] = "Province"))
~~~

## Kartu TPT 2025-11

~~~dax
Kartu TPT 2025-11 = CALCULATE(IF(COUNTROWS('FactUnemployment') = 1, MAX('FactUnemployment'[value])), KEEPFILTERS('FactUnemployment'[indicator_code] = "TPT"), KEEPFILTERS('FactUnemployment'[Periode] = "2025-11"), KEEPFILTERS('DimRegion'[region_code] =
            IF(ISCROSSFILTERED('DimRegion'[region_code]),
               SELECTEDVALUE('DimRegion'[region_code]), "0000000")))
~~~

## Peringkat

~~~dax
Peringkat = IF(NOT ISBLANK([PDRB ADHB 2025]),
        RANKX(FILTER(ALLSELECTED('DimRegion'[Wilayah]), NOT ISBLANK([PDRB ADHB 2025])),
        [PDRB ADHB 2025], , DESC, DENSE))
~~~

## Jumlah provinsi

~~~dax
Jumlah provinsi = COUNTROWS(FILTER(
        VALUES('DimRegion'[region_code]), NOT ISBLANK([IPM 2025]) &&
        NOT ISBLANK([Kemiskinan 2025-09])))
~~~

## Observasi

~~~dax
Observasi = COUNTROWS('FactHDI') + COUNTROWS('FactPDRB') + COUNTROWS('FactPoverty') + COUNTROWS('FactUnemployment')
~~~

## TPT survei

~~~dax
TPT survei = IF(
        ISCROSSFILTERED('DimRegion'[region_code]), [TPT],
        CALCULATE([TPT], 'DimRegion'[region_code] = "0000000"))
~~~

## Profil ekonomi

~~~dax
Profil ekonomi = IF(
        ISBLANK([PDRB ADHB 2025]), "38 provinsi   /   Pilih satu provinsi untuk melihat PDRB ADHB 2025",
        SELECTEDVALUE('DimRegion'[Wilayah]) & "    /    PDRB ADHB 2025    Rp " &
        FORMAT([PDRB ADHB 2025], "#,0.00") & " miliar **")
~~~
