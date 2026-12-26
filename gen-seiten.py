#!/usr/bin/env python3
"""
Füllt die gemeinsamen Bausteine in alle deutschen Seiten (26.12.2026).

Die Seiten selbst (index.html, ueber-mich.html, …) sind die Quelle und werden
direkt bearbeitet. Nur was zwischen <!--baustein:name--> und
<!--/baustein:name--> steht, kommt von hier und wird überschrieben:

    kopf           Kopfleiste und Menü
    fuss           Fußbereich
    kennenlernen   die drei Schritte mit Calendly-Knopf
    einladung      die 3 Schritte als Einladung am Seitenende
    einladung-anfrage   Einladung am Seitenende (Nachricht schreiben)
    essen          Aufklappfeld „Essen und Körper“
    unternav       kleines Menü der weiteren Angebote

Nach jeder Änderung hier:   python3 gen-seiten.py
"""
import re
import sys
from pathlib import Path

W = Path(__file__).parent
CALENDLY = "https://calendly.com/lillystradner/check-in-call"
CALL = f'href="{CALENDLY}" target="_blank" rel="noopener" data-calendly'

# Datei → Stelle auf der (noch alten) englischen Seite für den Sprachwechsel
SEITEN = {
    "index.html": "",
    "ueber-mich.html": "#ueber-mich",
    "meine-arbeit.html": "#arbeit",
    "1-zu-1-angebot.html": "#einszueins",
    "weitere-angebote.html": "#begleitung",
    "gruppenmentoring.html": "#gruppen",
    "online-community.html": "#community",
    "offline-und-kooperationen.html": "#offline",
    "kontakt.html": "#kontakt",
    "hilfe.html": "#hilfe",
}

HAUPT = [("ueber-mich", "Über mich"), ("meine-arbeit", "Meine Arbeit"), ("1-zu-1-angebot", "1:1-Begleitung")]
NEBEN = [("weitere-angebote", "Weitere Angebote &amp; Kooperationen"), ("kontakt", "Kontakt")]
UNTER = [("gruppenmentoring", "Gruppenmentoring"), ("online-community", "Online-Community"),
         ("offline-und-kooperationen", "Offline &amp; Kooperationen")]


def link(ziel, text, seite):
    aktiv = ' aria-current="page"' if seite == ziel else ""
    return f'<a href="{ziel}"{aktiv}>{text}</a>'


def kopf(datei):
    s = datei[:-5]
    # Der schwebende Knopf führt zu den 3 Schritten, dort sitzt der Calendly-Knopf
    eigene = s in ("index", "ueber-mich", "meine-arbeit", "1-zu-1-angebot", "kontakt")
    schritte = "#kennenlernen" if eigene else "1-zu-1-angebot#kennenlernen"
    haupt = "\n".join(f"    <li>{link(z, t, s)}</li>" for z, t in HAUPT)
    neben = "\n".join(f'    <li class="neben">{link(z, t, s)}</li>' for z, t in NEBEN)
    return f"""<a class="skip" href="#inhalt">Zum Inhalt springen</a>
<div class="glutlinie" aria-hidden="true"><span></span></div>
<header class="kopf">
  <button class="menue-knopf" id="menue" aria-expanded="false" aria-controls="nav">
    <svg viewBox="0 0 15 11" aria-hidden="true"><line class="b1" x1="0" y1="1" x2="15" y2="1"/><line class="b2" x1="0" y1="5.5" x2="15" y2="5.5"/><line class="b3" x1="0" y1="10" x2="15" y2="10"/></svg>
    <span>Menü</span>
  </button>
  <a class="kopf-marke" href="./">
    <img src="assets/img/siegel-120.webp" width="40" height="41" srcset="assets/img/siegel-120.webp 120w, assets/img/siegel-240.webp 240w" sizes="34px" alt="">
    <span><b>Lilly Stradner</b><i>Spirit of Body and Breath</i></span>
  </a>
  <div class="kopf-rechts">
    <a class="kennenlernen" href="{schritte}">Unverbindlich kennenlernen</a>
    <nav class="sprache" aria-label="Sprache wählen">
      <a href="{'./' if s == 'index' else s}" aria-current="true" hreflang="de">DE</a>
      <a href="en.html{SEITEN[datei]}" hreflang="en">EN</a>
    </nav>
  </div>
</header>
<nav class="nav" id="nav" data-offen="false" aria-label="Hauptmenü">
  <ol>
{haupt}
{neben}
  </ol>
</nav>"""


INSTA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6"/></svg>'
FUSS = f"""<footer>
  <div class="buehne">
    <div class="fuss-marke">
      <img src="assets/img/siegel-120.webp" width="46" height="47" alt="" loading="lazy">
      <span><b>Lilly Stradner</b><i>Spirit of Body and Breath</i></span>
    </div>
    <div class="sozial">
      <a href="https://www.instagram.com/echt.lilly/" target="_blank" rel="noopener">{INSTA} @echt.lilly (Deutsch)</a>
      <a href="https://www.instagram.com/thewitchylilly/" target="_blank" rel="noopener">{INSTA} @thewitchylilly (Englisch)</a>
    </div>
    <nav class="fuss-links" aria-label="Rechtliches">
      <a href="impressum.html">Impressum</a>
      <a href="agb.html">AGB</a>
      <a href="datenschutz.html">Datenschutz</a>
      <a href="hilfe">Hilfe</a>
      <a href="en.html">English version</a>
    </nav>
    <p class="handschrift">Handgebaut in Landsberg am Lech. Keine Cookies, keine Tracker, Schriften liegen auf diesem Server.</p>
  </div>
</footer>"""

KENNENLERNEN = f"""<p>Wenn Du neugierig geworden bist, starten wir ganz entspannt:</p>
      <ol class="schritte">
        <li><span class="schritt-nr" aria-hidden="true">1</span><h3>Kurzer Check-in-Call (10 bis 20 Minuten)</h3><p>Kostenlos und unverbindlich. Wir schauen, wo Du stehst, wo Du hinwillst und ob die Rahmenbedingungen grundsätzlich passen. Ein kleiner Vibe-Check.</p></li>
        <li><span class="schritt-nr" aria-hidden="true">2</span><h3>Kennenlern-Session (ca. 1 Stunde)</h3><p>Auch kostenlos und unverbindlich. Wenn es sich für uns beide stimmig anfühlt und Du offen für eine längere Begleitung bist, schauen wir in einem zweiten Termin genauer hin. Du kannst in Ruhe alle Deine Fragen stellen und erlebst meine Arbeit direkt im Körper.</p></li>
        <li><span class="schritt-nr" aria-hidden="true">3</span><h3>Gemeinsame Entscheidung</h3><p>Danach entscheiden wir gemeinsam, ob wir den Weg zusammen gehen. Ohne Druck.</p></li>
      </ol>
      <p class="klein kursiv">Du musst nichts vorbereiten und Dich nicht sofort entscheiden. Du darfst einfach kommen, wie Du bist. Ich rufe Dich per WhatsApp an. Wenn Dir Zoom oder Telegram lieber ist, sag mir einfach Bescheid.</p>
      <p><a class="knopf" {CALL}>Check-in-Call vereinbaren</a></p>"""

EINLADUNG = f"""<section class="einladung links" id="kennenlernen">
  <div class="lese">
    <h2>Lass uns kennenlernen</h2>
    {KENNENLERNEN}
    <p class="klein">Du hast erst mal eine konkrete Frage? <a href="kontakt#nachricht-schreiben">Schreib mir eine Nachricht</a>.</p>
  </div>
</section>"""

EINLADUNG_ANFRAGE = """<section class="einladung">
  <div class="lese reveal">
    <h2>Wenn Dich das hier angesprochen hat, melde Dich gern bei&nbsp;mir.</h2>
    <p>Du hast eine Frage oder eine Idee? Schreib mir einfach.</p>
    <p><a class="knopf" href="kontakt#nachricht-schreiben">Nachricht schreiben</a></p>
    <p>Mehr über <a href="meine-arbeit">meine Arbeit</a> und <a href="ueber-mich">über mich</a>.</p>
  </div>
</section>"""

ESSEN = """<details class="falte" id="essen">
        <summary>Wenn Du ein Thema mit dem Essen und Deinem Körper hast</summary>
        <div class="inhalt">
          <p>Das Wichtigste zuerst: Wenn Du mit Deinem Körper und Deinem Essverhalten kämpfst, ist das <strong>niemals Deine Schuld</strong>. Du bist nicht schwach. Und mit Dir ist nichts falsch!</p>
          <p>Ob Du Dich beim Essen einschränkst, mehr isst, als Dir guttut, oder erbrichst: <strong>Das Essen und Dein Körper sind nie das eigentliche Problem.</strong> Sie sind Ausdruck von etwas, das darunter liegt. Genau das dürfen wir uns anschauen und transformieren.</p>
          <p>Und genau das machen wir auch in meiner 1:1-Begleitung, mit meiner Methode Spirit of Body and Breath.</p>
          <p>Gleichzeitig sage ich Dir auch ganz klar: Das Essen „loswerden“ oder möglichst schnell abnehmen <strong>ist nicht das Ziel meiner Arbeit</strong>.</p>
          <p>Ich glaube fest daran, dass Du mit dieser Arbeit an den Punkt kommen kannst, an dem Du Essen und Deinen Körper als Strategie nicht mehr brauchst. Es kann aber auch sein, dass Dein Leben gerade noch so viel von Dir verlangt, dass Du sie (teilweise) noch brauchst. Nicht immer können wir das voll und ganz selbst beeinflussen. Das ist kein Versagen. <strong>Das ist Dein Nervensystem, das Dich schützt.</strong></p>
          <p>Und ja: Der Wunsch, Gewicht loszulassen und in einem gesunden Körper zu leben, darf absolut ein Ziel sein. Gleichzeitig dürfen auf einem nachhaltigen Weg manchmal vorher noch andere Prozesse passieren. <strong>Es darf dauern.</strong></p>
          <p><strong>Meine Devise: Annahme vor Abnahme.</strong></p>
          <p>Ich weiß, wie unmöglich das klingen mag. Doch genau darum geht es: <strong>Dein Wert hängt nicht an Deinem Gewicht.</strong> Er ist unantastbar.</p>
          <p>Wenn wir verstehen, warum unser Körper das Gewicht trägt, können wir aufhören, gegen ihn zu kämpfen. Und wir können aus dem Spiel aussteigen, das uns das System eintrichtert: dass wir überhaupt irgendwelchen Idealen entsprechen müssen. Dann darf <strong>Veränderung aus Liebe</strong> entstehen statt aus Hass.</p>
          <p>Ziel meiner Arbeit ist es immer, <strong>einen liebevollen Umgang mit Dir selbst</strong> zu entwickeln. Es geht darum zu lernen, Dich aus einer gesunden Absicht heraus Stück für Stück zu Deinen Zielen zu navigieren.</p>
          <p>Wenn Du gerade mitten in einer akuten Essstörung steckst, ist ärztliche oder therapeutische Begleitung der erste wichtige Schritt. Meine Arbeit ersetzt keine Therapie und keinen Arztbesuch, kann aber gut zusätzlich oder im Anschluss funktionieren. Sprich mich im Check-in-Call gern darauf an, dann schauen wir gemeinsam darauf.</p>
          <p>{schluss}</p>
        </div>
      </details>"""


def bausteine(datei):
    s = datei[:-5]
    schluss = ('Wenn dieser Ansatz für Dich stimmig klingt, <a href="#kennenlernen">lass uns kennenlernen</a>!'
               if s == "1-zu-1-angebot" else
               'Wenn dieser Ansatz für Dich stimmig klingt, schau Dir meine <a href="1-zu-1-angebot">1:1-Begleitung</a> an und lass uns kennenlernen!')
    unter = "\n".join("  " + link(z, t, s) for z, t in UNTER)
    return {
        "kopf": kopf(datei), "fuss": FUSS, "kennenlernen": KENNENLERNEN,
        "einladung": EINLADUNG, "einladung-anfrage": EINLADUNG_ANFRAGE,
        "essen": ESSEN.replace("{schluss}", schluss),
        "unternav": f'<nav class="unternav" aria-label="Weitere Angebote">\n{unter}\n</nav>',
    }


# Lange Wörter bekommen im Fließtext eine unsichtbare Trennstelle (|), damit sie nicht
# ganz in die nächste Zeile rutschen (Lilly 26.12.2026). Neues langes Wort: hier ergänzen.
SILBEN = """
Abhängig|keiten Ankündi|gungs|kanal Anteile|arbeit Arbeits|kontexte Aufar|beitung Aufmerk|samkeit
Austausch|runden Beglei|tungen Bindungs|muster Bundes|weites Einver|ständnis Einzel|session Empfin|dungen
Energie|arbeit Entschei|dung Erinne|rungen Ess|störungen Ess|verhalten Familien|systeme Frauen|kreise
Fress|anfälle Funktio|nieren Ganzheit|liche Gemein|schaft Gemütlich|keit Gesell|schaft Gleich|zeitig
Gruppen|größe Gruppen|mentoring Hilfs|angebote Inhalts|hinweis Kapita|lismus Kennen|lernen
Kleider|schrank Kontra|indikationen Koopera|tionen Körper|arbeit Körper|funktionen Körper|intelligenz
Körper|wahrnehmung Lebens|realität Leiden|schaft Neokolo|nialismus Nerven|system Nervensystem|regulation
Nerven|systems Neuro|plastizität Neuro|zeption Prozess|begleitung Psycho|therapie Rahmen|bedingungen
Referenz|erfahrungen Regulations|werkzeuge Rück|verbindung Schatten|arbeit Schul|systeme Schwanger|schaft
Schwestern|schaft Selbst|annahme Selbst|erfahrung Spenden|basis Suizid|gedanken System|bewusstsein
Teilneh|menden Telefon|seelsorge Transfor|mation Trauma|informierte Unsicher|heit Unter|drückung
Unter|stützung Verant|wortung Vergewal|tigung Verkör|perung Verlet|zungen Verur|teilung Weiter|führende
Wieder|holung Wut|ausbrüche Yoga|ausbildung Zusammen|hänge Zyklus|arbeit aufge|zeichnet ausführ|liche
ausge|liefert auspro|bieren auszu|drücken auszu|probieren beein|flussen beängs|tigende durch|brechen
dysregu|liertes einge|schränkt einzu|tauchen energe|tische entschei|dest entspre|chend festge|halten
festzu|stecken freige|setzte funktio|nieren genera|tionale gesell|schaftliche gleich|zeitig
grund|sätzlich hinzu|schauen intelli|gente interes|sierst irgend|welchen jahrtausende|alte kennen|lernen
kennen|zulernen kommu|niziert lang|fristige lebens|gefährlich nach|haltigen persön|lichen psychia|trische
realis|tischen thera|peutische transfor|mieren trauma|informiert trauma|informierten unantast|baren
unter|bewusste unter|drücken unter|drückten unterschied|lichen unver|bindlich verge|waltigt
verletz|lichen verschie|dene verschie|denen verschie|densten vertrau|liche weiter|zuentwickeln
wieder|erkennst wunder|vollen zeremo|niellen zusammen|kommen Überlebens|modus
""".split()
TRENNEN = {w.replace("|", ""): w.replace("|", "&shy;") for w in SILBEN}
TRENN_MUSTER = re.compile(r"(?<![\w-])(?<!&shy;)(" + "|".join(sorted(TRENNEN, key=len, reverse=True)) + r")(?!\w)(?!&shy;)")


def trennen(text):
    """Trennstellen nur im Inhalt von <p> und <li>, nie in Überschriften, Attributen oder Knöpfen."""
    kopf, main_auf, rest = text.partition("<main")
    inhalt, main_zu, fuss = rest.partition("</main>")

    def absatz(m):
        if re.search(r'class="[^"]*(unterzeile|beruf|satz-gross)', m[1]) or 'class="kachel"' in m[2]:
            return m[0]
        stuecke = re.split(r"(<h3.*?</h3>|<summary.*?</summary>|<[^>]+>)", m[2], flags=re.S)
        return m[1] + "".join(t if t.startswith("<") else TRENN_MUSTER.sub(lambda w: TRENNEN[w[1]], t)
                              for t in stuecke) + m[3]
    inhalt = re.sub(r"(<(?:p|li)\b[^>]*>)(.*?)(</(?:p|li)>)", absatz, inhalt, flags=re.S)
    return kopf + main_auf + inhalt + main_zu + fuss


def main():
    fehler = []
    for datei in SEITEN:
        pfad = W / datei
        text = pfad.read_text(encoding="utf-8")
        teile = bausteine(datei)
        offen = re.findall(r"<!--baustein:([\w-]+)-->", text)
        for name in offen:
            if name not in teile:
                fehler.append(f"{datei}: unbekannter Baustein {name}")
                continue
            text, n = re.subn(rf"(<!--baustein:{name}-->).*?(<!--/baustein:{name}-->)",
                              lambda m: m[1] + "\n" + teile[name] + "\n" + m[2], text, flags=re.S)
            if not n:
                fehler.append(f"{datei}: Baustein {name} wird nicht geschlossen")
        for muss in ("kopf", "fuss"):
            if muss not in offen:
                fehler.append(f"{datei}: Baustein {muss} fehlt")
        for a in re.findall(r"<a [^>]*data-calendly[^>]*>", text):
            if f'href="{CALENDLY}"' not in a:
                fehler.append(f"{datei}: Calendly-Knopf mit falschem Link: {a}")
        # Kein kurzes Wort allein in der letzten Zeile
        text = re.sub(r" ([^\s<>&]{1,11})(</(?:strong|b)>)?([.!?:]*)(<br>|</p>|</li>)", r"&nbsp;\1\2\3\4", text)
        text = trennen(text)
        # Interne Links und Sprungmarken prüfen
        for ziel in re.findall(r'href="([^"#:?]*)(?:\?[^"#]*)?(?:#[^"]*)?"', text):
            if not ziel or ziel == "./" or ziel.startswith("//"):
                continue
            if not (W / ziel).exists() and not (W / (ziel + ".html")).exists():
                fehler.append(f"{datei}: Link ins Leere: {ziel}")
        pfad.write_text(text, encoding="utf-8")
    if fehler:
        sys.exit("ABBRUCH, bitte prüfen:\n  " + "\n  ".join(sorted(set(fehler))))
    print(f"{len(SEITEN)} Seiten aktualisiert.")


if __name__ == "__main__":
    main()
