"""Generate the IRI visual identity: logo, page background, KPI icons and Power BI theme.

All artwork is drawn in code so the report can be rebuilt offline. The archipelago outline is a
decorative silhouette, not a statistical map, and carries no data.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

INK, TEAL, BLUE, GOLD = "#112E42", "#007C75", "#3167A0", "#B85A27"
SUN, MINT, PAPER, LINE = "#E9893F", "#7FD1C7", "#F1F5F6", "#D5E0E3"
GREEN, PLUM = "#5E8C31", "#7A4E8C"
FONTS = Path("C:/Windows/Fonts")

# Rough lon/lat outlines of the main islands, enough to read as Indonesia at small sizes.
ISLANDS = [
    [(95.3,5.6),(97.5,5.2),(100.3,2.3),(104.0,-1.0),(106.0,-3.2),(105.8,-5.8),(104.5,-5.9),
     (102.3,-4.0),(100.3,-1.0),(98.6,1.7),(96.0,3.8)],
    [(105.2,-6.8),(106.5,-6.0),(108.3,-6.2),(110.4,-6.9),(112.6,-6.9),(114.4,-7.7),(114.4,-8.6),
     (111.0,-8.2),(108.0,-7.8),(106.0,-7.4)],
    [(115.1,-8.1),(115.7,-8.4),(115.5,-8.8),(115.0,-8.6)],
    [(116.0,-8.4),(119.0,-8.2),(119.0,-8.8),(116.0,-8.9)],
    [(119.8,-8.4),(123.0,-8.2),(123.0,-8.7),(120.0,-8.9)],
    [(119.0,-9.4),(120.8,-9.6),(120.6,-10.2),(119.2,-9.8)],
    [(123.5,-10.3),(125.2,-8.6),(127.0,-8.4),(125.0,-9.5),(124.0,-10.4)],
    [(109.0,1.8),(109.6,-1.0),(110.2,-2.9),(114.5,-3.5),(116.5,-3.0),(116.0,-1.0),(117.6,0.5),
     (117.9,2.0),(119.0,5.0),(117.0,7.0),(115.5,5.0),(113.0,3.2),(111.0,1.6)],
    [(119.5,-5.6),(120.4,-5.5),(120.5,-2.8),(121.6,-4.8),(122.0,-4.5),(121.2,-2.6),(123.3,-1.0),
     (121.5,-1.0),(121.0,0.5),(124.2,0.4),(125.2,1.5),(124.0,1.0),(120.5,1.3),(119.8,0.0),
     (119.3,-1.5),(118.8,-3.0)],
    [(127.5,1.8),(128.0,2.2),(128.6,1.0),(127.9,0.3),(128.6,-0.5),(127.5,-0.6)],
    [(128.0,-3.2),(130.8,-3.4),(130.5,-3.9),(128.2,-3.6)],
    [(131.0,-1.0),(132.5,-0.4),(134.2,-0.9),(134.5,-2.5),(135.5,-3.3),(137.5,-1.6),(141.0,-2.6),
     (141.0,-9.1),(139.0,-8.1),(138.0,-8.4),(137.6,-5.0),(135.0,-4.4),(133.5,-3.8),(132.0,-2.8),
     (133.0,-2.2),(131.0,-1.5)],
]


def rgba(hexcode, alpha=255):
    h = hexcode.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (alpha,)


def font(size, bold=True):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    try:
        return ImageFont.truetype(str(FONTS / name), size)
    except OSError:
        return ImageFont.load_default()


def gradient(size, start, end, horizontal=True):
    w, h = size
    a, b = rgba(start), rgba(end)
    strip = Image.new("RGBA", (256, 1))
    for i in range(256):
        t = i / 255
        strip.putpixel((i, 0), tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(4)))
    if not horizontal:
        strip = strip.rotate(90, expand=True).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    return strip.resize((w, h), Image.Resampling.BILINEAR)


def archipelago(draw, box, fill):
    """Draw the island outlines scaled into box=(x, y, w, h)."""
    x, y, w, h = box
    scale = min(w / 46.0, h / 17.0)
    ox = x + (w - 46.0 * scale) / 2
    oy = y + (h - 17.0 * scale) / 2
    for island in ISLANDS:
        draw.polygon([(ox + (lon - 95.0) * scale, oy + (7.0 - lat) * scale) for lon, lat in island],
                     fill=fill)


def logo(path, size=512):
    tile = gradient((size, size), TEAL, INK, horizontal=False)
    art = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(art)
    s = size / 512
    d.ellipse((330*s, 64*s, 430*s, 164*s), fill=rgba(SUN))
    for i, alpha in enumerate((90, 60)):
        top = (370 + i * 44) * s
        d.arc((-120*s, top, 640*s, top + 160*s), 200, 340, fill=rgba("#FFFFFF", alpha), width=round(10*s))
    archipelago(d, (40*s, 190*s, 432*s, 170*s), rgba("#FFFFFF"))
    tile.alpha_composite(art)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=size // 5, fill=255)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    img.paste(tile, (0, 0), mask)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(path)


def background(path, scale=2):
    """1280x720 page: paper, 76px header band with archipelago texture, orange rule and footer rule."""
    W, H = 1280 * scale, 720 * scale
    img = Image.new("RGBA", (W, H), rgba(PAPER))
    header = gradient((W, 76 * scale), INK, "#0A5A63")
    art = Image.new("RGBA", header.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(art)
    for i in range(5):
        top = (14 + i * 14) * scale
        hd.arc((560 * scale, top, 1500 * scale, top + 120 * scale), 190, 350,
               fill=rgba("#FFFFFF", 26), width=scale)
    archipelago(hd, (520 * scale, 2 * scale, 760 * scale, 72 * scale), rgba(MINT, 40))
    header.alpha_composite(art)
    img.paste(header, (0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 76 * scale, W, 80 * scale), fill=rgba(SUN))
    d.rectangle((0, 76 * scale, 220 * scale, 80 * scale), fill=rgba(GOLD))
    d.line((24 * scale, 659 * scale, 1256 * scale, 659 * scale), fill=rgba(LINE), width=scale)
    wm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    archipelago(ImageDraw.Draw(wm), (1090 * scale, 664 * scale, 166 * scale, 50 * scale), rgba(TEAL, 45))
    img.alpha_composite(wm)
    img.convert("RGB").save(path, optimize=True)


def icon(path, kind, accent):
    S = 512
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse((0, 0, S - 1, S - 1), fill=rgba(accent, 34))
    c, w = rgba(accent), 26
    if kind == "ipm":  # graduation cap
        d.polygon([(256, 130), (430, 210), (256, 290), (82, 210)], fill=c)
        d.rounded_rectangle((160, 250, 352, 360), radius=40, fill=c)
        d.line((410, 215, 410, 330), fill=c, width=w)
        d.ellipse((392, 320, 428, 356), fill=c)
    elif kind == "poverty":  # house
        d.polygon([(256, 110), (420, 250), (92, 250)], fill=c)
        d.rectangle((140, 240, 372, 400), fill=c)
        d.rounded_rectangle((226, 300, 286, 400), radius=12, fill=rgba("#FFFFFF"))
    elif kind == "people":  # two people
        for cx, r, top in ((200, 54, 120), (322, 46, 150)):
            d.ellipse((cx - r, top, cx + r, top + 2 * r), fill=c)
            d.rounded_rectangle((cx - r - 34, top + 2 * r + 20, cx + r + 34, 400), radius=60, fill=c)
    elif kind == "work":  # briefcase
        d.rounded_rectangle((196, 120, 316, 200), radius=26, outline=c, width=w)
        d.rounded_rectangle((100, 180, 412, 392), radius=36, fill=c)
        d.rectangle((100, 262, 412, 276), fill=rgba("#FFFFFF"))
        d.rounded_rectangle((232, 246, 280, 294), radius=8, fill=c, outline=rgba("#FFFFFF"), width=10)
    elif kind == "data":  # stacked records
        for i in range(3):
            top = 120 + i * 90
            d.rounded_rectangle((120, top, 392, top + 72), radius=28, fill=c)
            d.ellipse((150, top + 24, 174, top + 48), fill=rgba("#FFFFFF"))
    img.resize((128, 128), Image.Resampling.LANCZOS).save(path)


def theme():
    text = lambda size, color=INK, bold=False: dict(fontFace="Segoe UI Semibold" if bold else "Segoe UI",
                                                     fontSize=size, color=color)
    return {
        "name": "IRI Atlas",
        "dataColors": [TEAL, GOLD, BLUE, GREEN, PLUM, "#C9A227", "#4C9AA8", "#8C5A3C"],
        "foreground": INK, "foregroundNeutralSecondary": "#4A6170", "foregroundNeutralTertiary": "#8197A3",
        "background": "#FFFFFF", "backgroundLight": PAPER, "backgroundNeutral": LINE,
        "tableAccent": TEAL, "good": GREEN, "neutral": "#C9A227", "bad": GOLD,
        "maximum": TEAL, "center": "#E7EFEF", "minimum": GOLD, "hyperlink": BLUE,
        "textClasses": {"callout": text(26, TEAL, True), "title": text(13, INK, True),
                        "header": text(12, INK, True), "label": text(10, "#4A6170")},
    }


def build(folder):
    """Write all assets into folder and return {file name: resource type}."""
    folder.mkdir(parents=True, exist_ok=True)
    logo(folder / "iri_logo.png")
    background(folder / "iri_background.png")
    for kind, accent in [("ipm", TEAL), ("poverty", GOLD), ("people", GOLD), ("work", BLUE), ("data", TEAL)]:
        icon(folder / f"icon_{kind}.png", kind, accent)
    (folder / "IRI_Atlas.json").write_text(json.dumps(theme(), indent=2) + "\n", encoding="utf-8")
    items = {p.name: ("CustomTheme" if p.suffix == ".json" else "Image") for p in sorted(folder.iterdir())}
    return items


if __name__ == "__main__":
    print(build(Path(__file__).resolve().parents[1] / "powerbi/brand_preview"))
