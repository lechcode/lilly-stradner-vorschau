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
    ende           Wegweiser am Seitenende (alle Seiten außer Start und Übersicht)
    sessions       Liste aller Gruppen-Sessions (Gruppen-Sessions, Kooperationen)
    ethik          Aufklappfeld „Meine Ethik“ (Gruppen-Sessions, Kooperationen)
    unterwegs      wo Lilly gerade ist (Gruppen, 1:1 vor Ort, Kooperationen)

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
    "gruppen-sessions.html": "#gruppenangebote",
    "1-zu-1-vor-ort.html": "#offline-1zu1",
    "retreat.html": "#retreat",
    "kooperationen.html": "#offline",
    "kontakt.html": "#kontakt",
    "hilfe.html": "#hilfe",
}

HAUPT = [("ueber-mich", "Über mich"), ("meine-arbeit", "Meine Arbeit"), ("1-zu-1-angebot", "1:1-Begleitung")]
NEBEN = [("weitere-angebote", "Weitere Angebote &amp; Kooperationen"), ("kontakt", "Kontakt")]
# Jedes weitere Angebot hat eine eigene Seite (Lilly 27.12.2026)
ANGEBOTE = ("gruppenmentoring", "online-community", "gruppen-sessions", "1-zu-1-vor-ort", "retreat", "kooperationen")


def link(ziel, text, seite):
    aktiv = ' aria-current="page"' if seite == ziel else ""
    return f'<a href="{ziel}"{aktiv}>{text}</a>'


def kopf(datei):
    s = datei[:-5]
    # Der schwebende Knopf führt zu den 3 Schritten, dort sitzt der Calendly-Knopf
    eigene = s in ("index", "ueber-mich", "meine-arbeit", "1-zu-1-angebot", "kontakt")
    schritte = "#kennenlernen" if eigene else "1-zu-1-angebot#kennenlernen"
    # Der Kennenlern-Knopf gehört nur zur langen 1:1-Begleitung, nicht zu den weiteren Angeboten (Lilly 27.12.2026)
    schwebt = "" if s == "weitere-angebote" or s in ANGEBOTE else \
        f'<a class="kennenlernen" href="{schritte}">Unverbindlich kennenlernen</a>\n    '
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
    {schwebt}<nav class="sprache" aria-label="Sprache wählen">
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

# Steht nur hier und damit überall gleich: direkt unter dem Weg zum Call (Lilly 26.12.2026)
THERAPIE = """<div class="hinweis klein">
      <p>Ich bin <strong>keine Therapeutin und keine Ärztin</strong>. Ich biete keine ärztliche oder therapeutische Behandlung an, sondern somatische Prozessbegleitung.</p>
      <p>Falls Du Dir nicht sicher bist, ob meine Arbeit das Richtige für Dich ist, oder Du offene Fragen hast, klären wir das in Ruhe im persönlichen Gespräch.</p>
    </div>"""

EINLADUNG = f"""<section class="einladung links" id="kennenlernen">
  <div class="lese">
    <h2>Lass uns kennenlernen</h2>
    {KENNENLERNEN}
    <p class="klein">Du hast erst mal eine konkrete Frage?<br><a href="kontakt#nachricht-schreiben">Schreib mir eine Nachricht</a>.</p>
    {THERAPIE}
  </div>
</section>"""

EINLADUNG_ANFRAGE = """<section class="einladung">
  <div class="lese reveal">
    <h2>Kontakt</h2>
    <p>Du hast Interesse,<br>eine Anfrage oder eine&nbsp;Idee?<br>Schreib mir einfach über das&nbsp;Formular.</p>
    <p><a class="knopf" href="kontakt#nachricht-schreiben">Nachricht schreiben</a></p>
  </div>
</section>"""

# Wegweiser am Seitenende: von jeder Seite überall hin (Lilly 27.12.2026).
# Auf den Angebotsseiten „Zurück zu den Angeboten“, sonst „Weitere Angebote“. Die eigene Seite fehlt.
def ende(s):
    ziele = [("weitere-angebote", "Zurück zu den Angeboten" if s in ANGEBOTE else "Weitere Angebote"),
             ("1-zu-1-angebot", "1:1-Begleitung"), ("meine-arbeit", "Meine Arbeit"), ("ueber-mich", "Über mich")]
    links = "\n".join(f'      <a href="{z}">← {n}</a>' for z, n in ziele if z != s)
    return f"""<section class="einladung">
  <div class="lese">
    <nav class="wege" aria-label="Weiter auf der Website">
{links}
    </nav>
  </div>
</section>"""


UNTERWEGS = """<p>Im Sommer bin ich meist in <strong>Deutschland</strong> (Raum Köln, Bielefeld, Berlin) und an verschiedenen Orten in <strong>Europa</strong>, im Winter in Asien, vor allem in <strong>Indien</strong>. Wo ich gerade bin, siehst Du auf meinem englischen Instagram <a href="https://www.instagram.com/thewitchylilly/" target="_blank" rel="noopener">@thewitchylilly</a>.</p>"""

# Steht auf zwei Seiten, wird nur hier gepflegt (Lilly 27.12.2026)
SESSIONS = """<ul class="falten-liste">
          <li><details class="falte"><summary><span class="format-name"><span class="signature">Signature</span>Spirit of Body and Breath Session</span><span class="format-dauer">~2 bis 2,5 Std.</span></summary><div class="inhalt"><p>Mein Herzstück. Eine tiefe Reise aus somatischer Arbeit und Atem, um Dir selbst tiefer zu begegnen und in Verbindung mit der Gruppe zu&nbsp;kommen.</p><p>Über verschiedene Übungen tauchen wir in den Körper ein und erforschen, was gesehen werden will. Kein Richtig, kein Falsch, nur die Erlaubnis zu fühlen, zu erfahren, auszudrücken und zu&nbsp;sein.</p><p>In der Atemreise geben wir uns dem verbundenen Atem hin. Mit Atemhalten, Tönen und Berührung (wenn Du das willst) kannst Du tief mit Dir selbst in Kontakt&nbsp;kommen.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name"><span class="signature">Signature</span>Female Rage Session<span class="format-hinweis">Inhaltshinweis: sexuelle Gewalt</span></span><span class="format-dauer">~1 bis 2 Std.</span></summary><div class="inhalt"><p>Es sprechen alle über Female Empowerment und das Patriarchat. Aber was bedeutet es, Deine Wut, unsere kollektive Wut über dieses System der Unterdrückung, wirklich in Deinem Körper&nbsp;zuzulassen?</p><p>Es bedeutet Kraft, Expansion und neu freigesetzte Energie für alles, was Du tun und sein willst. Es bedeutet, jahrtausendealte, generationale Muster zu durchbrechen.</p><p>Dadurch, dass mich als Kind ein Mann vergewaltigt hat, weiß ich, was es bedeutet, als Frau im Patriarchat wütend zu sein. Und genauso weiß ich, wie es ist, 20 Jahre lang von dieser Wut abgeschnitten zu sein, beängstigende Wutausbrüche zu haben und vor allem gelähmt zu sein von Schuld, Scham und Selbsthass. Der Zugang zu meiner eigenen und zu unserer kollektiven Wut war vermutlich der größte Durchbruch auf meinem&nbsp;Weg.</p><p>Dieser Prozess kann intensiv sein. Genau dafür ist dieser Raum gedacht: ein sicherer Rahmen, um unter Schwestern mit dieser Wut und allem, was dazugehört, in Kontakt zu kommen und einen gesunden Zugang zu ihr zu&nbsp;entwickeln.</p><p class="klein">Offen für alle Frauen und&nbsp;FLINTA*.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Somatische Sessions</span><span class="format-dauer">~1 bis 1,5 Std.</span></summary><div class="inhalt"><p>Schattenarbeit, Anteilearbeit, Arbeit mit dem inneren Kind und&nbsp;mehr.</p><p>Hier geben wir dem Raum, was wir sonst oft weghaben wollen. Nicht nur im Kopf, sondern mit dem ganzen Körper: fühlen, bewegen, erleben. Die Einladung, alles da sein zu lassen und neue Referenzerfahrungen für unser System zu&nbsp;machen.</p><p>Mögliche Themen: Schatten, Anteile, inneres Kind, bestimmte Emotionen, Systeme und vieles&nbsp;mehr.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Verbundene Atemreisen</span><span class="format-dauer">~1,5 Std.</span></summary><div class="inhalt"><p>Conscious Connected&nbsp;Breathwork.</p><p>Nach der nötigen Theorie geht es direkt in die verbundene Atemreise. Mit Atemhalten, Tönen und Berührung (wenn Du das möchtest) kannst Du tief mit Dir selbst in Kontakt kommen. Alles darf da&nbsp;sein.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Workshops: Nervensystem, innere Sicherheit und Selbstwert</span><span class="format-dauer">~1 bis 1,5 Std.</span></summary><div class="inhalt"><p>Nervensystemregulation ist in aller Munde. Aber was bedeutet es eigentlich, reguliert zu sein? Nicht, immer ruhig zu sein. Sondern flexibel zu sein und der Situation angemessen zu&nbsp;reagieren.</p><p>Wie wir das erkennen, uns selbst begleiten und mehr Kapazität aufbauen, darum geht es in diesem Workshop. Verstehen und direkt im Körper erfahren. Denn ein chronisch dysreguliertes Nervensystem ist oft genau das, was uns von innerer Sicherheit und einem unantastbaren Selbstwert&nbsp;abhält.</p><p>Und ja … es gibt auch ein paar „Regulationswerkzeuge“.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Somatisches Yin Yoga</span><span class="format-dauer">~1,5 Std.</span></summary><div class="inhalt"><p>Das perfekte Gegenstück zu den eher aktivierenden somatischen und Atem-Sessions. Yin Yoga ist eine Praxis der Hingabe, des Loslassens und der Ruhe: Sitzende und liegende Asanas werden mehrere Minuten gehalten, und jede Anspannung darf gehen. Klingt entspannt, ist aber manchmal gar nicht so&nbsp;leicht.</p><p>Ich verbinde das mit Übungen zur Körperwahrnehmung und, je nach Thema, mit einer angeleiteten Meditation, um noch tiefer in den Körper einzutauchen.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Frauenkreise</span><span class="format-dauer">~1 bis 2 Std.</span></summary><div class="inhalt"><p>Räume nur für Frauen können so unglaublich nährend sein. Ich liebe es, wenn wir als Frauen zusammenkommen, uns sehen, halten und zelebrieren. Das ist pure&nbsp;Magie.</p><p>Ich halte Frauenkreise zu ganz unterschiedlichen Themen und mit verschiedensten Übungen. Ein Raum, in dem jede genau so sein darf, wie sie in diesem Moment ist. Ohne Verurteilung, ohne Performance, ohne&nbsp;Konkurrenz.</p><p class="klein">Offen für alle Frauen und&nbsp;FLINTA*.</p></div></details></li>
        </ul>"""

ETHIK = """<details class="falte"><summary><span class="format-name">Meine Ethik</span></summary><div class="inhalt">
          <ul class="punkte">
            <li>Alle meine Sessions sind traumainformiert&nbsp;gehalten.</li>
            <li>Wir kommen zu Beginn immer erst gemeinsam an und bauen eine Verbindung zu unseren Ressourcen&nbsp;auf.</li>
            <li>Du kannst jederzeit aussteigen und auf Deinen Körper&nbsp;hören.</li>
            <li>Vor Atemreisen und intensiven somatischen Sessions kläre ich mögliche Kontraindikationen&nbsp;ab.</li>
            <li>Alles darf da sein, alles ist eine Einladung. Alles kann, nichts&nbsp;muss.</li>
            <li>Manchmal ist die Erfahrung, die wir gerade brauchen, dass gar nichts passiert. Und das ist genauso wertvoll wie ein intensiver&nbsp;Release.</li>
            <li>Ab einer bestimmten Gruppengröße hält eine geeignete Person den Raum&nbsp;mit.</li>
            <li>Zum Ende ist immer Zeit für Integration und, je nach Rahmen, für ein optionales&nbsp;Sharing.</li>
            <li>Nach den Sessions bin ich bei Bedarf weiter für die Teilnehmenden da, vor Ort oder&nbsp;online.</li>
            <li>Ich filme niemals ohne Absprache und Zustimmung, und niemals in Nahaufnahme von intimen und verletzlichen&nbsp;Momenten.</li>
          </ul>
        </div></details>"""

ESSEN = """<details class="falte" id="essen">
        <summary>Wenn Du ein Thema mit dem Essen und Deinem Körper&nbsp;hast</summary>
        <div class="inhalt">
          <p>Das Wichtigste zuerst: Wenn Du mit Deinem Körper und Deinem Essverhalten kämpfst, ist das <strong>niemals Deine Schuld</strong>. Du bist nicht schwach und mit Dir ist nichts falsch.</p>
          <p>Ob Du Dich beim Essen einschränkst, mehr isst, als Dir guttut, oder erbrichst: <strong>Das Essen und Dein Körper sind nie das eigentliche Problem.</strong> Sie sind Ausdruck von etwas, das darunter liegt. Genau das dürfen wir uns anschauen und transformieren.</p>
          <p>Und genau das machen wir auch in meiner 1:1-Begleitung, mit meiner Methode Spirit of Body and Breath.</p>
          <p>Gleichzeitig sage ich Dir auch ganz klar: Das Essen „loswerden“ oder möglichst schnell abnehmen <strong>ist nicht das Ziel meiner Arbeit</strong>.</p>
          <p>Ich glaube fest daran, dass Du mit dieser Arbeit an den Punkt kommen kannst, an dem Du Essen und Deinen Körper als Strategie nicht mehr brauchst. Es kann aber auch sein, dass Dein Leben gerade noch so viel von Dir verlangt, dass Du sie (teilweise) noch brauchen wirst. Nicht immer können wir das voll und ganz selbst beeinflussen. Das ist kein Versagen. <strong>Das ist Dein Nervensystem, das Dich schützt.</strong></p>
          <p>Und ja: Der Wunsch, Gewicht loszulassen und in einem gesunden Körper zu leben, darf absolut ein Ziel sein. Gleichzeitig dürfen auf einem nachhaltigen Weg manchmal vorher noch andere Prozesse passieren.<br><strong>Es&nbsp;darf&nbsp;dauern.</strong></p>
          <p><strong>Meine Devise: Annahme vor Abnahme.</strong></p>
          <p>Ich weiß, wie unmöglich das klingen mag. Doch genau darum geht es: <strong>Dein Wert hängt nicht an Deinem Gewicht.</strong> Er ist unantastbar.</p>
          <p>Wenn wir verstehen, warum unser Körper das Gewicht trägt, können wir aufhören, gegen ihn zu kämpfen. Und wir können aus dem Spiel aussteigen, das uns das System eintrichtert: dass wir überhaupt irgendwelchen Idealen entsprechen müssen. Dann darf <strong>Veränderung aus Liebe</strong> entstehen statt aus Hass.</p>
          <p>Ziel meiner Arbeit ist es immer, <strong>einen liebevollen Umgang mit Dir selbst</strong> zu entwickeln. Es geht darum zu lernen, Dich aus einer gesunden Absicht heraus Stück für Stück zu Deinen Zielen zu navigieren.</p>
        </div>
      </details>"""


def bausteine(datei):
    s = datei[:-5]
    # Bei den Gruppen-Sessions steht davor „Online: …“, darum hier „Offline: …“ (Lilly 27.12.2026)
    unterwegs = UNTERWEGS.replace("<p>", "<p><strong>Offline:</strong> ", 1) if s == "gruppen-sessions" else UNTERWEGS
    return {
        "kopf": kopf(datei), "fuss": FUSS, "kennenlernen": KENNENLERNEN + "\n    " + THERAPIE,
        "einladung": EINLADUNG, "einladung-anfrage": EINLADUNG_ANFRAGE,
        "essen": ESSEN,
        "ende": ende(s), "unterwegs": unterwegs, "sessions": SESSIONS, "ethik": ETHIK,
    }


# Lange Wörter bekommen im Fließtext eine unsichtbare Trennstelle (|), damit sie nicht
# ganz in die nächste Zeile rutschen (Lilly 26.12.2026). Neues langes Wort: hier ergänzen.
SILBEN = """
Abhängig|keiten Ankündi|gungs|kanal Glaubens|sätze Unterbe|wusstem zielorien|tiertes Anteile|arbeit Arbeits|kontexte Aufar|beitung Aufmerk|samkeit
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
        if re.search(r'class="[^"]*(unterzeile|satz-gross)', m[1]) or 'class="kachel"' in m[2]:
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
