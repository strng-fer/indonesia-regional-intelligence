"""Generate native Power BI report pages, using PBIR and Power Query import."""
import hashlib
import shutil
from scripts import brand, model, pipeline
from scripts.model import REPORT, dump, FACTS, LABELS, measures

BASE = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/"
OUT = REPORT / "definition"
RESOURCES = REPORT / "StaticResources" / "RegisteredResources"
INK, TEAL, BLUE, GOLD = brand.INK, brand.TEAL, brand.BLUE, brand.GOLD
WHITE, PAPER, LINE, MINT = "#FFFFFF", brand.PAPER, brand.LINE, brand.MINT
THEME = "IRI_Atlas.json"
NOTE, CAUTION = "#EAF4F3", "#FBEFE6"
METRICS = {m["name"]:FACTS[i] for i,m in measures()}
REGION = "DimRegion.Wilayah"
YEAR = "DimYear.Tahun"


def schema(kind, schema_version="1.0.0", **kwargs):
    return {"$schema": BASE + kind + "/" + schema_version + "/schema.json", **kwargs}


def uid(label):
    return hashlib.sha1(label.encode()).hexdigest()[:20]


def literal(value):
    if isinstance(value, str):
        token = "'" + value.replace("'", "''") + "'"
    elif isinstance(value, bool):
        token = str(value).lower()
    else:
        token = str(value) + "D"
    return {"expr":{"Literal":{"Value":token}}}


def color(hexcode):
    return {"solid":{"color":literal(hexcode)}}


def obj(**props):
    return [dict(properties=props)]


def states(**by_state):
    """Formatting per button state (default, hover, pressed, selected)."""
    return [dict(properties=props, selector={"id":state}) for state,props in by_state.items()]


def resource(item):
    return {"expr":{"ResourcePackageItem":{"PackageName":"RegisteredResources","PackageType":1,"ItemName":item}}}


def field(label):
    if label in METRICS:
        table, prop, kind = METRICS[label], label, "Measure"
    else:
        table, prop = label.split(".")
        kind = "Column"
    return {kind:dict(Expression={"SourceRef":{"Entity":table}}, Property=prop)}


def projection(label):
    short = {"Kemiskinan 2025-03":"% Mar", "Kemiskinan 2025-09":"% Sep",
             "Penduduk miskin 2025-03":"Ribu Mar", "Penduduk miskin 2025-09":"Ribu Sep",
             "TPT 2024-02":"Feb 24", "TPT 2024-08":"Agu 24", "TPT 2025-02":"Feb 25",
             "TPT 2025-08":"Agu 25", "TPT 2025-11":"Nov 25"}
    display = short.get(label,label.split(".")[-1].replace("PDRB ADHK 2010 ", "ADHK ").replace("PDRB ADHB ", "ADHB "))
    return dict(field=field(label), queryRef=METRICS[label]+"."+label if label in METRICS else label,
                nativeQueryRef=label.split(".")[-1],displayName=display)


class Page:
    def __init__(self, number, label, heading, note):
        self.name = uid(label)
        self.folder = OUT / "pages" / self.name
        self.n = 0
        background = obj(color=color(PAPER), transparency=literal(0), image={"image":dict(
            name=literal("iri_background.png"), url=resource("iri_background.png"), scaling=literal("Fit"))})
        page = schema("page", name=self.name,displayName=label,displayOption="FitToPage",
                      width=1280,height=720,objects={"background":background})
        if number == 1:
            ident = uid("wilayah")
            page["filterConfig"] = dict(filters=[dict(name=ident,field=field(REGION),
                type="Categorical",howCreated="Drillthrough")])
            page["pageBinding"] = dict(name=uid("profile"),type="Drillthrough",acceptsFilterContext="None",
                parameters=[dict(name=uid("area"),boundFilter=ident,fieldExpr=field(REGION),asAggregation=False)])
        if number in (2,4,5):
            condition = {"In":{"Expressions":[{"Column":{"Expression":{"SourceRef":{"Source":"r"}},
                "Property":"Tingkat"}}],"Values":[[literal("Province")["expr"]]]}}
            page["filterConfig"] = dict(filters=[dict(name=uid(label+"province"),field=field("DimRegion.Tingkat"),
                type="Categorical",howCreated="User",filter={"Version":2,"From":[{"Name":"r","Entity":"DimRegion",
                "Type":0}],"Where":[{"Condition":condition}]})])
        dump(self.folder / "page.json", page)
        self.image((20,10,56,56),"iri_logo.png")
        self.text((84,0,580,44), heading, 20, WHITE, None)
        self.text((84,28,580,30), f"{number:02}  ·  INDONESIA REGIONAL INTELLIGENCE  ·  DATA BPS", 9, MINT, None)
        self.navigator((664,18,596,40))
        self.text((24,664,1050,46), "Sumber BPS   ·   " + note, 11, "#4A6170", None, bold=False)

    def put(self, rect, kind, title="", roles=None, objects=None, bg=WHITE, sort=None, band=None):
        x,y,w,h = rect
        self.n += 1
        name = uid(self.name + str(self.n))
        if bg is None:
            container = dict(background=obj(show=literal(False)), border=obj(show=literal(False)),
                             dropShadow=obj(show=literal(False)))
        else:
            container = dict(background=obj(show=literal(True), color=color(bg),transparency=literal(0)),
                border=obj(show=literal(True), color=color(LINE), radius=literal(10), width=literal(1)),
                dropShadow=obj(show=literal(True), preset=literal("Custom"), position=literal("Outer"),
                    color=color(INK), transparency=literal(88), shadowBlur=literal(10),
                    shadowDistance=literal(2), angle=literal(90), shadowSpread=literal(0)))
        if title:
            container["title"] = obj(show=literal(True),text=literal(title),fontSize=literal(13),
                                     fontColor=color(WHITE if band else INK),bold=literal(True),
                                     **({"background":color(band)} if band else {}))
        visual = dict(visualType=kind,visualContainerObjects=container,drillFilterOtherVisuals=True)
        if roles:
            query = dict(queryState={k:dict(projections=[projection(f) for f in fields])
                                     for k,fields in roles.items()})
            if kind != "tableEx" or self.name == uid("Perbandingan"):
                for role in query["queryState"].values():
                    for item in role["projections"]:
                        item.pop("displayName")
            if sort:
                query["sortDefinition"] = {"sort":[{"field":field(sort[0]),"direction":sort[1]}]}
            visual["query"] = query
        if objects:
            visual["objects"] = objects
        position = dict(x=x,y=y,z=self.n*1000,width=w,height=h,tabOrder=self.n*1000)
        dump(self.folder / "visuals" / name / "visual.json",
             schema("visualContainer","1.3.0",name=name,position=position,visual=visual))

    def text(self,rect,text,size,fg=INK,bg=WHITE,bold=True):
        style = dict(fontFamily="Segoe UI",fontSize=f"{size}pt",color=fg,
                     fontWeight="bold" if bold else "normal")
        paragraphs = [dict(textRuns=[dict(value=line,textStyle=style)]) for line in text.split("\n")]
        self.put(rect,"textbox",objects={"general":obj(paragraphs=paragraphs)},bg=bg)

    def image(self,rect,item):
        self.put(rect,"image",objects={"general":obj(imageUrl=resource(item)),
                                       "imageScaling":obj(imageScalingType=literal("Fit"))},bg=None)

    def navigator(self,rect):
        font = dict(fontColor=color(WHITE), fontSize=literal(10), bold=literal(True),
                    fontFamily=literal("Segoe UI"))
        self.put(rect,"pageNavigator",objects={
            "fill":states(default=dict(show=literal(True), fillColor=color(WHITE), transparency=literal(88)),
                          hover=dict(fillColor=color(TEAL), transparency=literal(20)),
                          selected=dict(fillColor=color(brand.SUN), transparency=literal(0))),
            "text":states(default=font, selected=dict(fontColor=color(INK), bold=literal(True))),
            "outline":states(default=dict(show=literal(False), roundEdge=literal(14)))},bg=None)

    def card(self,rect,title,metric,accent=TEAL,icon=None):
        fmt = dict(labels=obj(color=color(accent),fontSize=literal(28),labelDisplayUnits=literal(1)),
                   categoryLabels=obj(show=literal(False)))
        self.put(rect,"card",title,{"Values":[metric]},fmt,band=accent)
        if icon:
            x,y,w,h = rect
            self.image((x+w-58,y+h-62,46,46),icon)

    def slicer(self,rect,col=REGION):
        self.put(rect,"slicer",roles={"Values":[col]},objects={
            "data":obj(mode=literal("Dropdown")), "selection":obj(singleSelect=literal(False)),
            "header":obj(fontColor=color(TEAL), bold=literal(True), textSize=literal(10)),
            "items":obj(fontColor=color(INK), textSize=literal(11))})

    def bars(self,rect,title,metric,accent=TEAL):
        self.put(rect,"clusteredBarChart",title,{"Category":[REGION],"Y":[metric]},
                 {"dataPoint":obj(defaultColor=color(accent)), "labels":obj(show=literal(True),labelDisplayUnits=literal(1),
                  color=color(INK)),
                  "categoryAxis":obj(showAxisTitle=literal(False)), "valueAxis":obj(showAxisTitle=literal(False),
                  gridlineColor=color(LINE))},
                 sort=(metric,"Descending"))

    def table(self,rect,title,fields,sort=None):
        self.put(rect,"tableEx",title,{"Values":fields},
                 {"total":obj(totals=literal(False)), "grid":obj(rowPadding=literal(4),
                  gridHorizontalColor=color(LINE)),
                  "columnHeaders":obj(fontColor=color(WHITE),backColor=color(TEAL),fontSize=literal(11)),
                  "values":obj(fontSize=literal(11),urlIcon=literal(True),fontColorPrimary=color(INK),
                               backColorPrimary=color(WHITE),backColorSecondary=color("#EAF4F3"))},sort=sort)


def pages():
    p = Page(1,"Ringkasan","Indonesia   ·   Ekonomi dan kesejahteraan",
             "Kartu untuk Indonesia atau satu wilayah. Grafik khusus provinsi. ** PDRB sangat sementara.")
    p.put((24,92,893,66),"card",roles={"Values":["Profil ekonomi"]},objects={
        "labels":obj(color=color(INK),fontSize=literal(15)), "categoryLabels":obj(show=literal(False))})
    p.slicer((929,92,327,66))
    for n,(title,metric,accent,icon) in enumerate([
        ("IPM   ·   2025","IPM 2025",TEAL,"icon_ipm.png"),
        ("Kemiskinan   ·   Sep 2025","Kemiskinan 2025-09",GOLD,"icon_poverty.png"),
        ("Miskin   ·   ribu orang   ·   Sep 2025","Penduduk miskin 2025-09",GOLD,"icon_people.png"),
        ("TPT   ·   Nov 2025","TPT 2025-11",BLUE,"icon_work.png")]):
        p.card((24+311*n,174,299,116),title,"Kartu "+metric,accent,icon)
    p.bars((24,306,610,345),"IPM tertinggi   /   2025","IPM 2025")
    p.bars((646,306,610,345),"Kemiskinan tertinggi   /   September 2025","Kemiskinan 2025-09",GOLD)
    yield p

    p = Page(2,"Ekonomi","Produk domestik regional bruto",
             "ADHB dan ADHK tahunan dalam miliar rupiah. Angka 2024 sementara, 2025 sangat sementara. Tanpa PDB nasional.")
    p.slicer((24,90,316,69))
    p.text((356,90,900,69),"ADHB memakai harga berlaku. ADHK memakai harga konstan 2010.\nDua kolom tahun menunjukkan nilai output tahunan. Angka ini bukan laju pertumbuhan.",13,bold=False,bg=NOTE)
    p.table((24,177,693,474),"Output per provinsi  /  miliar rupiah",[REGION,"PDRB ADHB 2024","PDRB ADHB 2025",
            "PDRB ADHK 2010 2024","PDRB ADHK 2010 2025"], ("PDRB ADHB 2025","Descending"))
    p.bars((732,177,524,474),"PDRB ADHB 2025   /   miliar rupiah","PDRB ADHB 2025",BLUE)
    yield p

    p = Page(3,"Sosial","Kemiskinan dan pasar kerja",
             "Susenas tabel 7–8 dan Sakernas lampiran 2. Tahun pada judul berlaku untuk semua bulan dalam tabel terkait.")
    p.slicer((24,91,305,68))
    p.text((345,91,911,68),"Jumlah penduduk miskin dalam ribu orang. Kemiskinan dan TPT dalam persen.\nSetiap kolom survei berdiri sendiri. Nilai antarsurvei tidak dijumlahkan.",13,bold=False,bg=NOTE)
    p.table((24,175,613,265),"Susenas   /   Maret dan September 2025",[REGION,"Kemiskinan 2025-03","Kemiskinan 2025-09","Penduduk miskin 2025-03","Penduduk miskin 2025-09"],("Kemiskinan 2025-09","Descending"))
    p.table((653,175,603,265),"TPT   /   Sakernas 2024–2025",[REGION]+["TPT "+d for d in model.PERIODS["TPT"]],("TPT 2025-11","Descending"))
    p.put((24,454,955,197),"lineChart","TPT   /   Indonesia atau satu wilayah terpilih",
          {"Category":["FactUnemployment.Periode"], "Y":["TPT survei"]},
          {"labels":obj(show=literal(True)), "categoryAxis":obj(showAxisTitle=literal(False)),
           "valueAxis":obj(showAxisTitle=literal(False))},sort=("FactUnemployment.Periode","Ascending"))
    p.slicer((995,454,261,83),"FactUnemployment.Periode")
    p.text((995,549,261,102),"Filter periode hanya berlaku untuk TPT. Jarak bulan antarsurvei berbeda.",12,bold=False,bg=NOTE)
    yield p

    p = Page(4,"Perbandingan","Perbandingan provinsi   ·   2025",
             "Peringkat berdasarkan PDRB ADHB sangat sementara di antara provinsi terpilih. Klik judul kolom untuk mengurutkan.")
    p.slicer((24,90,345,68))
    p.text((386,90,870,68),"PDRB dalam miliar rupiah. IPM dalam poin. Kemiskinan dan TPT dalam persen.\nPilih beberapa provinsi untuk membatasi pembanding.",13,bold=False,bg=NOTE)
    p.table((24,173,863,478),"Peringkat dan indikator wilayah",[REGION,"Peringkat","PDRB ADHB 2025","IPM 2024",
         "IPM 2025","Kemiskinan 2025-09","TPT 2025-11"],("PDRB ADHB 2025","Descending"))
    p.bars((903,173,353,478),"TPT   /   November 2025","TPT 2025-11",BLUE)
    yield p

    p = Page(5,"Keterkaitan","IPM dan kemiskinan   ·   2025",
             "Setiap titik mewakili satu provinsi. Perbedaan periode membatasi interpretasi. Hubungan ini tidak membuktikan sebab akibat.")
    p.put((24,94,858,557),"scatterChart","IPM tahunan dan persentase penduduk miskin September",
          {"Category":[REGION],"X":["IPM 2025"],"Y":["Kemiskinan 2025-09"]},
          {"dataPoint":obj(defaultColor=color(TEAL))})
    p.slicer((900,94,356,72))
    p.card((900,180,356,112),"Provinsi dengan kedua indikator","Jumlah provinsi")
    p.text((900,308,356,343),"Cara membaca\n\nKe kanan, nilai IPM lebih tinggi. Ke atas, kemiskinan lebih tinggi.\n\nArahkan kursor ke titik untuk melihat provinsi.\n\nIPM mencakup setahun. Kemiskinan mengacu pada Susenas September.",14,bold=False,bg=NOTE)
    yield p

    p = Page(6,"Sumber","Cakupan dan sumber BPS",
             "Arsip 13 Desember 2026. Detail periode, kode wilayah, SHA-256 dan hasil pemeriksaan tersedia dalam paket proyek.")
    p.card((24,94,261,123),"Observasi dalam model","Observasi",icon="icon_data.png")
    p.text((301,94,955,123),"9 tabel   /   8 arsip resmi   /   38 provinsi\n\nIPM dan PDRB 2024–2025. Kemiskinan Maret dan September 2025. TPT Februari dan Agustus 2024 serta Februari, Agustus dan November 2025.",14,bold=False,bg=NOTE)
    p.table((24,235,1232,307),"Register sumber   /   tautan BPS",["DimSource.Sumber","DimSource.URL BPS","DimSource.Tabel resmi","DimSource.Satuan"])
    p.text((24,559,1232,92),"Batas penggunaan\nPDRB 2024 sementara dan 2025 sangat sementara. Angka nasional sosial mengikuti publikasi BPS. Kabupaten/kota, sektor dan triwulan berada di luar cakupan. Data yang tidak tersedia dibiarkan kosong.",13,bold=False,bg=CAUTION)
    yield p


def build():
    pipeline.run()
    model.build()
    # Page and visual folder names are positional hashes; clear them so removed visuals cannot linger.
    for folder in (OUT / "pages", RESOURCES):
        shutil.rmtree(folder, ignore_errors=True)
    items = brand.build(RESOURCES)
    dump(OUT / "version.json",schema("versionMetadata",version="2.0.0"))
    dump(OUT / "report.json",schema("report",layoutOptimization="None",
        themeCollection=dict(customTheme=dict(name=THEME,reportVersionAtImport="5.61",type="RegisteredResources")),
        resourcePackages=[dict(name="RegisteredResources",type="RegisteredResources",
            items=[dict(name=n,path=n,type=t) for n,t in items.items()])]))
    order = [page.name for page in pages()]
    dump(OUT / "pages/pages.json",schema("pagesMetadata",pageOrder=order,activePageName=order[0]))
    print("Power BI project:",model.BI / "IRI.pbip")


if __name__ == "__main__":
    build()
