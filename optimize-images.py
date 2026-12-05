#!/usr/bin/env python3
"""
Bildaufbereitung · lilly-stradner
Muster übernommen von websites/Kunden/evelyn-weidner/optimize-images.py

Quelle : material/ (Originale, gitignoriert — nie deployt)
Ziel   : assets/img/<motiv>-<breite>.webp + <motiv>-<breite>.jpg

HEIC-Vorstufe (macOS-Bordmittel, einmalig, liegt in material/konvertiert/):
    for f in *.HEIC; do sips -s format jpeg -s formatOptions 95 "$f" \
        --out "konvertiert/${f%.HEIC}.jpg"; done

Freisteller (rembg, u2net_human_seg) liegen als PNG mit Alpha in material/freisteller/.

Aufruf:  python3 optimize-images.py
         python3 optimize-images.py --nur-buecher   (nur die Menue-Buecher)
         python3 optimize-images.py --nur-sessions  (nur die Session-Fotos)
"""
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance

WURZEL = Path(__file__).parent
MATERIAL = WURZEL / "material"
KONV = MATERIAL / "konvertiert"
RUNDE2 = MATERIAL / "runde2"              # Fotos aus Lillys Änderungsrunde 25.09.
FREI = MATERIAL / "freisteller"
ZIEL = WURZEL / "assets" / "img"
ZIEL.mkdir(parents=True, exist_ok=True)

# ── Palette (Design-Brief) ────────────────────────────────────────────────
NACHT = (0x14, 0x10, 0x0C)

# ── Aufträge ──────────────────────────────────────────────────────────────
# name: (quelle, breiten, seitenverhaeltnis|None, saettigung, waerme)
#   seitenverhaeltnis = (w, h) → mittiger Beschnitt; None = Originalformat
#   saettigung 1.0 = unveraendert · waerme 0.0 = unveraendert
#
# Lilly hat den Farbeingriff ausdruecklich erlaubt:
#   „wenn ein Bild vielleicht nicht so die Farben hat, kannst du ja auch die
#    Farben ein bisschen anpassen, dass das irgendwie mit reinpasst."
# Bewusst zurueckhaltend dosiert — das Vorher-Bild wird NICHT dramatisiert.
AUFTRAEGE = {
    # Hero-Diptychon — gleiche Kadrierung, damit die Haltung den Unterschied macht
    # Runde 2 (25.09.): Lilly hat beide Bilder neu gewaehlt (0232 Hoehle, 0835 See).
    "frueher":     ("IMG_0232.jpg",  [440, 880],  (4, 5), 0.85, 0.04),
    "heute":       ("IMG_0835.PNG",  [440, 880],  (4, 5), 1.00, 0.04),

    # Runde 2: Bilderreihe in „Über mich" — vier Phasen, alle im selben
    # Format 4:5, damit sie auch am Handy in EINER Zeile stehen.
    # Farben unangetastet: das sind Lillys Erinnerungsfotos, keine Stimmungsbilder.
    "reihe-1":     ("IMG_0207.jpg",  [200, 400],  (4, 5), 1.00, 0.0),
    "reihe-2":     ("IMG_0182.jpg",  [200, 400],  (4, 5), 1.00, 0.0),
    "reihe-3":     ("IMG_0171.jpg",  [200, 400],  (4, 5), 1.00, 0.0),
    "reihe-4":     ("IMG_0153.jpg",  [200, 400],  (4, 5), 1.00, 0.0),

    # Kapitelbilder
    "atem":        ("IMG_4744.PNG",  [580, 1160], (4, 5), 0.94, 0.06),
    "raum":        ("IMG_4757.PNG",  [580, 1160], (3, 2), 0.90, 0.05),
    "umarmung":    ("IMG_4066.PNG",  [580, 1160], (4, 5), 0.96, 0.05),
    "online":      ("IMG_4005.jpg",  [580, 1160], (3, 2), 0.92, 0.05),
    "offline":     ("IMG_4724.jpg",  [580, 1160], (3, 2), 0.90, 0.05),

    # Atmosphaere-Flaechen (liegen sehr dunkel unter Text — W23)
    # Diese beiden liegen HINTER Text. Gleichmaessig abdunkeln macht sie
    # unsichtbar (gemessen: nur noch ein einziger Farbton). Stattdessen
    # werden unten in `deckel()` gezielt die LICHTER gekappt — die Textur
    # bleibt, die hellen Kerzenpunkte koennen den Text nicht mehr fressen.
    "altar-glut":  ("IMG_4749.PNG",  [420, 900, 1600], (16, 10), 0.80, 0.12),
    "altar-nacht": ("IMG_3814.jpg",  [420, 900, 1600], (16, 10), 0.76, 0.10),
}

# Bilder mit Alpha (Freisteller + Siegel) — kein JPEG-Fallback, kein Beschnitt
ALPHA = {
    "siegel":     ("IMG_4719.PNG",   [120, 240, 480]),
    "lilly-frei": ("lilly-frei.png", [420, 840]),
}


# Buecherstapel fuer den Menue-Hintergrund (Lillys Foto, 19.11.)
# Obere und untere Haelfte, waagerecht. Beschnitt in Anteilen des Originals
# (links, oben, rechts, unten), damit er unabhaengig von der Aufloesung ist.
#   grau → wird im Menue per CSS mit dem Bordeaux multipliziert
#   rot  → dieselbe Mischung fest ins Bild gerechnet (Ersatz ohne mix-blend-mode)
BUECHER_QUELLE = "buecher-stapel.jpg"
BUECHER = {
    "buecher-oben":  (0.099, 0.277, 0.877, 0.549),
    "buecher-unten": (0.099, 0.544, 0.877, 0.760),
}
BUECHER_BREITEN = [1000]

# Retusche (Lilly 19.11.: „die russische Schrift soll weg"). Kaesten in Anteilen
# des jeweiligen Streifens (links, oben, rechts, unten). „v" fuellt von oben nach
# unten auf, „h" von links nach rechts (fuer senkrechte Schrift).
BUECHER_RETUSCHE = {
    "buecher-oben": [
        ((0.083, 0.211, 0.496, 0.269), "v"),   # «ВОЛШЕБНАЯ АЗИЯ» БЛОКНОТ
        ((0.681, 0.196, 0.788, 0.246), "v"),   # АНТЕЙКУ
        ((0.893, 0.157, 0.921, 0.246), "h"),   # МИФ (senkrecht)
    ],
}
BUECHER_DECKKRAFT = 0.5                    # muss zu site.css (.nav::before) passen


def retuschieren(im: Image.Image, kaesten) -> Image.Image:
    """Schrift auf glattem Buchruecken uebermalen: zwischen den sauberen Kanten
    des Kastens verlaufen lassen, weichzeichnen gegen Streifen, dann leichtes
    Rauschen gegen den Plastik-Look."""
    import random
    from PIL import ImageFilter
    im = im.copy(); px = im.load(); b, h = im.size
    zufall = random.Random(7)
    for (l, o, r, u), richtung in kaesten:
        x0, y0, x1, y1 = int(l * b), int(o * h), int(r * b), int(u * h)
        def mittel(pkte):
            n = len(pkte); return tuple(sum(p[i] for p in pkte) / n for i in range(3))
        if richtung == "v":
            for x in range(x0, x1):
                a = mittel([px[x, y0 - k] for k in range(1, 4)])
                z = mittel([px[x, y1 + k] for k in range(1, 4)])
                for y in range(y0, y1):
                    t = (y - y0) / max(1, y1 - y0); n = 0
                    px[x, y] = tuple(int(a[i] + (z[i] - a[i]) * t + n) for i in range(3))
        else:
            for y in range(y0, y1):
                a = mittel([px[x0 - k, y] for k in range(1, 4)])
                z = mittel([px[x1 + k, y] for k in range(1, 4)])
                for x in range(x0, x1):
                    t = (x - x0) / max(1, x1 - x0); n = 0
                    px[x, y] = tuple(int(a[i] + (z[i] - a[i]) * t + n) for i in range(3))
        flaeche = im.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(5))
        im.paste(flaeche, (x0, y0)); px = im.load()
        for x in range(x0, x1):
            for y in range(y0, y1):
                n = zufall.gauss(0, 2.5)
                px[x, y] = tuple(int(v + n) for v in px[x, y])
    return im


def buecher():
    """Graustufen- und Rot-Fassung der beiden Buecherstreifen."""
    from PIL import ImageChops
    im = ImageOps.exif_transpose(Image.open(quelle(BUECHER_QUELLE))).convert("RGB")
    b, h = im.size
    rot = Image.new("RGB", (1, 1), (0x8B, 0x0F, 0x1E))     # --bordeaux
    for name, (l, o, r, u) in BUECHER.items():
        teil = im.crop((int(l * b), int(o * h), int(r * b), int(u * h)))
        teil = retuschieren(teil, BUECHER_RETUSCHE.get(name, []))
        teil.save(MATERIAL / f"{name}-original.jpg", quality=90)
        grau = ImageOps.autocontrast(ImageOps.grayscale(teil), cutoff=1).convert("RGB")
        schreiben(grau, f"{name}-grau", BUECHER_BREITEN, guete=(70, 74))
        flaeche = rot.resize(grau.size)
        gemischt = Image.blend(flaeche, ImageChops.multiply(flaeche, grau), BUECHER_DECKKRAFT)
        schreiben(gemischt, f"{name}-rot", BUECHER_BREITEN, guete=(70, 74))


def quelle(name: str) -> Path:
    """material/ zuerst, dann konvertiert/, dann freisteller/."""
    for ordner in (RUNDE2, MATERIAL, KONV, FREI):
        p = ordner / name
        if p.exists():
            return p
    raise FileNotFoundError(name)


def beschneiden(im: Image.Image, verhaeltnis) -> Image.Image:
    """Mittiger Beschnitt; bei Portraits etwas nach oben versetzt (Gesicht)."""
    if verhaeltnis is None:
        return im
    zw, zh = verhaeltnis
    ziel = zw / zh
    b, h = im.size
    if b / h > ziel:                       # zu breit → seitlich beschneiden
        neu_b = int(h * ziel)
        links = (b - neu_b) // 2
        return im.crop((links, 0, links + neu_b, h))
    neu_h = int(b / ziel)                  # zu hoch → oben bevorzugen
    oben = int((h - neu_h) * 0.28) if ziel < 1 else (h - neu_h) // 2
    return im.crop((0, oben, b, oben + neu_h))


def deckel(im: Image.Image, max_hell: int = 118) -> Image.Image:
    """Lichter kappen, Mitten und Tiefen lassen.

    Fuer Flaechen, die hinter Text liegen. Gleichmaessiges Abdunkeln nimmt
    die Textur mit; hier bleibt sie erhalten, nur die hellsten Stellen
    werden auf `max_hell` gestaucht.
    """
    kurve = [min(v, int(max_hell * (v / 255) ** 0.55)) for v in range(256)]
    return im.point(kurve * len(im.getbands()))


def toenen(im: Image.Image, saettigung: float, waerme: float) -> Image.Image:
    """Saettigung anpassen und leicht Richtung Nachtbraun stimmen."""
    if saettigung != 1.0:
        im = ImageEnhance.Color(im).enhance(saettigung)
    if waerme > 0:
        schleier = Image.new("RGB", im.size, NACHT)
        im = Image.blend(im, schleier, waerme)
    return im


def bordeaux(im: Image.Image) -> Image.Image:
    """Runde 2: Lilly will das Wachssiegel im selben Rot wie Knoepfe und Top.

    Das Foto-Siegel war fast schwarzrot (Median #390406). Helligkeit bleibt
    als Relief erhalten, der Farbton wird auf --glut #792427 gelegt.
    """
    alpha = im.getchannel("A")
    grau = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    # Das Siegel ist ueberwiegend dunkel — Mitten anheben, sonst landet der
    # Median wieder bei Schwarzrot statt bei Bordeaux.
    grau = grau.point([int(255 * (v / 255) ** 0.5) for v in range(256)])
    farbig = ImageOps.colorize(grau, black="#1C0607", mid="#792427",
                               white="#E2A9AC", midpoint=85)
    farbig.putalpha(alpha)
    return farbig


def schreiben(im: Image.Image, name: str, breiten, mit_jpeg=True, guete=(80, 82)):
    """guete = (webp, jpeg). Das QA-Gate meldet ab 250 KB GELB, ab 500 KB ROT."""
    q_webp, q_jpeg = guete
    ob = im.width
    for w in breiten:
        if w > ob:                          # nie hochskalieren
            w = ob
        h = round(im.height * w / im.width)
        k = im.resize((w, h), Image.LANCZOS)
        k.save(ZIEL / f"{name}-{w}.webp", quality=q_webp, method=6)
        if mit_jpeg:
            k.convert("RGB").save(ZIEL / f"{name}-{w}.jpg",
                                  quality=q_jpeg, optimize=True, progressive=True)
        kb = (ZIEL / f"{name}-{w}.webp").stat().st_size / 1024
        print(f"  {name}-{w}  {w}x{h}  {kb:.0f} KB")


def main():
    print("Fotos:")
    for name, (datei, breiten, verh, sat, warm) in AUFTRAEGE.items():
        im = Image.open(quelle(datei))
        im = ImageOps.exif_transpose(im).convert("RGB")
        im = toenen(beschneiden(im, verh), sat, warm)
        # Atmosphaere-Flaechen liegen sehr dunkel hinter Text — dort faellt
        # staerkere Kompression nicht auf und haelt uns unter der 250-KB-Marke.
        if name.startswith("altar-"):
            im = deckel(im)                 # Lichter kappen, Textur behalten
            # Sehr niedrige Guete ist hier unsichtbar: die Flaeche liegt bei
            # 62 % Deckkraft hinter einem Verlauf. Dafuer laedt sie nicht mehr
            # gegen das Hero-Bild an (LCP).
            guete = (42, 48)
        elif name == "heute":
            guete = (70, 72)                # Seeufer-Laub ist teuer — sonst > 250 KB
        else:
            guete = (74, 78)
        schreiben(im, name, breiten, guete=guete)

    print("Mit Transparenz:")
    for name, (datei, breiten) in ALPHA.items():
        im = Image.open(quelle(datei))
        im = ImageOps.exif_transpose(im).convert("RGBA")
        im = im.crop(im.getchannel("A").getbbox())    # leeren Rand abschneiden
        if name == "siegel":
            im = bordeaux(im)
        schreiben(im, name, breiten, mit_jpeg=False)

    gesamt = sum(p.stat().st_size for p in ZIEL.iterdir())
    print(f"\n{len(list(ZIEL.iterdir()))} Dateien · {gesamt/1024:.0f} KB gesamt")


# ── 04.12. (Lilly): Session-Fotos aus material/fotos-website/ ────────────
# Handy-Screenshots haben schwarze Balken oben/unten, die werden abgeschnitten.
# name: (datei, breiten, verhaeltnis|None, mitte_y)
#   verhaeltnis None = ganzes Foto (Hintergrund hinter den Stimmen, object-fit:cover)
SESSIONS_ORDNER = MATERIAL / "fotos-website"
SESSIONS = {
    "session-saal":    ("IMG_3106.PNG", [700, 1320], (2, 1), 0.50),   # 04a großes Bild
    "session-saal-hoch":("IMG_3106.PNG", [700, 1320], None, 0.5),      # Stimmen Startseite (05.12.)
    "session-pavillon":("IMG_3094.PNG", [700, 1320], None, 0.5),      # Stimmen Breathwork
    "session-lichter": ("IMG_2746.PNG", [700, 1320], None, 0.5),      # Stimmen 1:1 vor Ort
    "session-matten":  ("IMG_2640.jpg", [700, 1320], None, 0.5),      # Stimmen Female Rage
    "session-zelt":    ("IMG_3077.jpg", [700, 1320], None, 0.5),      # Laufband 04a
    "session-berge":   ("IMG_3088.PNG", [700, 1320], None, 0.5),      # Stimmen Retreat
    "session-natur":   ("IMG_4219.PNG", [700, 1320], None, 0.5),      # Laufband Community
}


def sessions():
    print("Session-Fotos:")
    for name, (datei, breiten, verh, mitte) in SESSIONS.items():
        im = ImageOps.exif_transpose(Image.open(SESSIONS_ORDNER / datei)).convert("RGB")
        im = im.crop(im.convert("L").point(lambda v: 255 if v > 22 else 0).getbbox())
        if verh:
            b, h = im.size
            nh = int(b * verh[1] / verh[0])
            oben = int(min(max(mitte * h - nh / 2, 0), h - nh))
            im = im.crop((0, oben, b, oben + nh))
        # Hintergründe liegen unter Grün, da fällt stärkere Kompression nicht auf
        schreiben(im, name, breiten, guete=(72, 76) if verh else (58, 60))


if __name__ == "__main__":
    import sys
    if "--nur-buecher" in sys.argv:        # python3 optimize-images.py --nur-buecher
        buecher()
    elif "--nur-sessions" in sys.argv:     # python3 optimize-images.py --nur-sessions
        sessions()
    else:
        main()
        print("Buecher:")
        buecher()
        sessions()
