#!/usr/bin/env python3
"""
Füllt die gemeinsamen Bausteine in alle Seiten, Deutsch und Englisch (27.12.2026).

Die Seiten selbst (index.html, ueber-mich.html, … und en.html, about-me.html, …) sind die Quelle und werden
direkt bearbeitet. Nur was zwischen <!--baustein:name--> und
<!--/baustein:name--> steht, kommt von hier und wird überschrieben:

    kopf           Kopfleiste und Menü
    fuss           Fußbereich
    kennenlernen   die drei Schritte mit Calendly-Knopf
    einladung      die 3 Schritte als Einladung am Seitenende
    einladung-anfrage   Einladung am Seitenende (Nachricht schreiben)
    essen          Aufklappfeld „Essen und Körper“
    ende           Wegweiser am Seitenende (alle Seiten außer Start und Übersicht)
    sessions       Liste aller Gruppen&nbsp;Sessions (Gruppen&nbsp;Sessions, Kooperationen)
    ethik          Aufklappfeld „Meine Ethik“ (Gruppen&nbsp;Sessions, Kooperationen)
    unterwegs      wo Lilly gerade ist (Gruppen, 1:1 vor Ort, Kooperationen)

Nach jeder Änderung hier:   python3 gen-seiten.py
"""
import re
import sys
from pathlib import Path

W = Path(__file__).parent
CALENDLY = "https://calendly.com/lillystradner/check-in-call"
CALL = f'href="{CALENDLY}" target="_blank" rel="noopener" data-calendly'

# Deutsche Seite → englische Seite für den Sprachwechsel
SEITEN = {
    "index.html": "en.html",
    "ueber-mich.html": "about-me",
    "meine-arbeit.html": "my-work",
    "1-zu-1-angebot.html": "1-1-journey",
    "weitere-angebote.html": "more-offers",
    # Diese drei gibt es nur auf Deutsch, Englisch hat dafür eine Interessenliste
    "gruppenmentoring.html": "more-offers",
    "online-community.html": "more-offers",
    "retreat.html": "more-offers",
    "gruppen-sessions.html": "group-sessions",
    "1-zu-1-vor-ort.html": "1-1-in-person",
    "kooperationen.html": "collaborations",
    "kontakt.html": "contact",
    "hilfe.html": "help",
}
# Englische Seite → deutsche Seite
SEITEN_EN = {
    "en.html": "./",
    "about-me.html": "ueber-mich",
    "my-work.html": "meine-arbeit",
    "1-1-journey.html": "1-zu-1-angebot",
    "more-offers.html": "weitere-angebote",
    "group-sessions.html": "gruppen-sessions",
    "1-1-in-person.html": "1-zu-1-vor-ort",
    "collaborations.html": "kooperationen",
    "contact.html": "kontakt",
    "help.html": "hilfe",
}

HAUPT = [("ueber-mich", "Über mich"), ("meine-arbeit", "Meine Arbeit"), ("1-zu-1-angebot", "1:1&nbsp;Begleitung")]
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
    # Der Kennenlern-Knopf gehört nur zur langen 1:1&nbsp;Begleitung, nicht zu den weiteren Angeboten (Lilly 27.12.2026)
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
      <a href="{SEITEN[datei]}" hreflang="en">EN</a>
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
    <p class="klein">Eine 1:1&nbsp;Begleitung ist Dir gerade noch zu&nbsp;viel?<br>Dann komm gern erst mal kostenlos zu einer Test&#8209;Session in meine <a href="online-community">Online&nbsp;Community</a>.</p>
    {THERAPIE}
  </div>
</section>"""

EINLADUNG_ANFRAGE = """<section class="einladung">
  <div class="lese reveal">
    <h2>Kontakt</h2>
    <p>Du hast Interesse, <br class="nur-handy">eine Anfrage oder eine&nbsp;Idee?<br>Schreib mir einfach über das&nbsp;Formular.</p>
    <p><a class="knopf" href="kontakt#nachricht-schreiben">Nachricht schreiben</a></p>
  </div>
</section>"""

# Wegweiser am Seitenende: von jeder Seite überall hin (Lilly 27.12.2026).
# Auf den Angebotsseiten „Zurück zu den Angeboten“, sonst „Weitere Angebote“. Die eigene Seite fehlt.
def wege(s, ziele):
    """Pfeile (Lilly 27.12.): zurück zeigt ←, weiter zeigt →. Der Weg ist Über mich, Meine Arbeit, 1:1 Begleitung, Weitere Angebote.
    Auf Angebotsseiten und beim Kontakt geht alles zurück, nur „Weitere Angebote“ geht vom Kontakt aus weiter."""
    namen = [z for z, _ in ziele]                    # steht von hinten nach vorn: Angebote zuerst, Über mich zuletzt
    ort = namen.index(s) if s in namen else 0.5
    if s in ANGEBOTE + ANGEBOTE_EN:
        return "\n".join(f'      <a href="{z}">← {n}</a>' for z, n in ziele)
    zurueck = [f'      <a href="{z}">← {n}</a>' for i, (z, n) in enumerate(ziele) if i > ort]
    weiter = [f'      <a href="{z}">{n} →</a>' for i, (z, n) in reversed(list(enumerate(ziele))) if i < ort]
    return "\n".join(zurueck + weiter)


def ende(s):
    ziele = [("weitere-angebote", "Zurück zu den Angeboten" if s in ANGEBOTE else "Weitere Angebote"),
             ("1-zu-1-angebot", "1:1&nbsp;Begleitung"), ("meine-arbeit", "Meine Arbeit"), ("ueber-mich", "Über mich")]
    links = wege(s, ziele)
    return f"""<section class="einladung">
  <div class="lese">
    <nav class="wege" aria-label="Weiter auf der Website">
{links}
    </nav>
  </div>
</section>"""


UNTERWEGS = """<p>Im Sommer bin ich meist in <strong>Deutschland</strong> (Raum Köln, Bielefeld, Berlin) und an verschiedenen Orten in <strong>Europa</strong>, im Winter in Asien, vor allem in <strong>Indien</strong>, aber auch offen für andere&nbsp;Orte. Wo ich gerade bin, siehst Du auf meinem englischen Instagram <a href="https://www.instagram.com/thewitchylilly/" target="_blank" rel="noopener">@thewitchylilly</a>.</p>"""

# Steht auf zwei Seiten, wird nur hier gepflegt (Lilly 27.12.2026)
SESSIONS = """<ul class="falten-liste">
          <li><details class="falte"><summary><span class="format-name"><span class="signature">Signature</span>Spirit of Body and Breath Session</span><span class="format-dauer">~2 bis 2,5 Std.</span></summary><div class="inhalt"><p>Mein Herzstück. Eine tiefe Reise aus somatischer Arbeit und Atem, um Dir selbst tiefer zu begegnen und in Verbindung mit der Gruppe zu&nbsp;kommen.</p><p>Über verschiedene Übungen tauchen wir in den Körper ein, erforschen, was gesehen werden will, und freunden uns mit unseren Anteilen und Schatten an. Kein Richtig, kein Falsch, nur die Erlaubnis zu fühlen, zu erfahren, auszudrücken und zu&nbsp;sein.</p><p>In der Atemreise geben wir uns dem verbundenen Atem hin. Mit Atemhalten, Tönen, Musik und Berührung (wenn Du das willst) kannst Du tief mit Dir selbst in Kontakt&nbsp;kommen.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name"><span class="signature">Signature</span>Female Rage Session<span class="format-hinweis">Inhaltshinweis: sexuelle Gewalt</span></span><span class="format-dauer">~1 bis 2 Std.</span></summary><div class="inhalt"><p>Es sprechen alle über Female Empowerment und das Patriarchat. Aber was bedeutet es, Deine Wut, unsere kollektive Wut über dieses System der Unterdrückung, wirklich in Deinem Körper&nbsp;zuzulassen?</p><p>Es bedeutet Kraft, Expansion und neu freigesetzte Energie für alles, was Du tun und sein willst. Es bedeutet, jahrtausendealte, generationale Muster zu durchbrechen.</p><p>Dadurch, dass mich als Kind ein Mann vergewaltigt hat, weiß ich, was es bedeutet, als Frau im Patriarchat wütend zu sein. Und genauso weiß ich, wie es ist, 20 Jahre lang von dieser Wut abgeschnitten zu sein und gleichzeitig beängstigende Wutausbrüche zu haben und vor allem gelähmt zu sein von Schuld, Scham und Selbsthass. Mir den Zugang zu dieser Wut zu erlauben, über das, was mir passiert ist, und über das System, in dem so etwas überhaupt möglich ist, war vermutlich der größte Durchbruch auf meinem eigenen Weg. Und die kollektive Wut darunter ist einfach nur&nbsp;wow.</p><p>In diesen Sessions hat beides Platz: die eher wissenschaftliche Seite, also was es mit uns macht, Wut zu unterdrücken, in unserem eigenen Körper und kollektiv seit Jahrtausenden. Und die spirituelle: Ich arbeite gern mit der Energie von Kali, der hinduistischen Göttin der Zerstörung und&nbsp;Transformation.</p><p>Dieser Prozess kann intensiv sein. Genau dafür ist dieser Raum gedacht: ein sicherer Rahmen, um unter Schwestern mit dieser Wut und allem, was dazugehört, in Kontakt zu kommen und einen gesunden Zugang zu ihr zu&nbsp;entwickeln.</p><p class="klein">Offen für alle Frauen und&nbsp;FLINTA*.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Somatische Sessions</span><span class="format-dauer">~1 bis 1,5 Std.</span></summary><div class="inhalt"><p>Hier geben wir dem Raum, was wir sonst oft weghaben wollen. Nicht nur im Kopf, sondern mit dem ganzen Körper: fühlen, bewegen, erleben. Die Einladung, alles da sein zu lassen und neue Referenzerfahrungen für unser System zu&nbsp;machen.</p><p>Mögliche Themen: Schattenarbeit, Anteilearbeit, Arbeit mit dem inneren Kind, bestimmte Emotionen, Prozesse, Systeme, Chakren, die Stimme und vieles&nbsp;mehr.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Verbundene Atemreisen</span><span class="format-dauer">~1,5 Std.</span></summary><div class="inhalt"><p>Conscious Connected&nbsp;Breathwork.</p><p>Nach der nötigen Theorie geht es direkt in die verbundene Atemreise. Mit Atemhalten, Tönen, Musik und Berührung (wenn Du das möchtest) kannst Du tief mit Dir selbst in Kontakt kommen. Alles darf da&nbsp;sein.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Workshops: Nervensystem, innere Sicherheit und Selbstwert</span><span class="format-dauer">~1 bis 1,5 Std.</span></summary><div class="inhalt"><p>Nervensystemregulation ist in aller Munde. Aber was bedeutet es eigentlich, reguliert zu sein? Nicht, immer ruhig zu sein. Sondern flexibel zu sein und der Situation angemessen zu&nbsp;reagieren.</p><p>Wie wir das erkennen, uns selbst begleiten und mehr Kapazität aufbauen, darum geht es in diesem Workshop. Verstehen und direkt im Körper erfahren. Denn ein chronisch dysreguliertes Nervensystem ist oft genau das, was uns von innerer Sicherheit und einem unantastbaren Selbstwert&nbsp;abhält.</p><p>Und ja … es gibt auch ein paar „Regulationswerkzeuge“.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Somatisches Yin Yoga</span><span class="format-dauer">~1,5 Std.</span></summary><div class="inhalt"><p>Das perfekte Gegenstück zu den eher aktivierenden somatischen und Atem-Sessions. Yin Yoga ist eine Praxis der Hingabe, des Loslassens und der Ruhe: Sitzende und liegende Asanas werden mehrere Minuten gehalten, und jede Anspannung darf gehen. Klingt entspannt, ist aber manchmal gar nicht so&nbsp;leicht.</p><p>Ich verbinde das oft mit Übungen zur Körperwahrnehmung und, je nach Thema, mit einer angeleiteten Meditation, um noch tiefer in den Körper einzutauchen.</p></div></details></li>
          <li><details class="falte"><summary><span class="format-name">Frauenkreise</span><span class="format-dauer">~1 bis 2 Std.</span></summary><div class="inhalt"><p>Räume nur für Frauen können so unglaublich nährend sein. Ich liebe es, wenn wir als Schwestern zusammenkommen, uns sehen, halten und zelebrieren. Das ist pure&nbsp;Magie.</p><p>Ich halte Frauenkreise zu ganz unterschiedlichen Themen und mit verschiedensten Übungen. Ein Raum, in dem jede genau so sein darf, wie sie in diesem Moment ist. Ohne Verurteilung, ohne Performance, ohne&nbsp;Konkurrenz.</p><p class="klein">Offen für alle Frauen und&nbsp;FLINTA*.</p></div></details></li>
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
            <li>Ich filme niemals ohne vorherige Ankündigung, und niemals in Nahaufnahme von intimen und verletzlichen&nbsp;Momenten.</li>
          </ul>
        </div></details>"""

ESSEN = """<details class="falte" id="essen">
        <summary>Wenn Du ein Thema mit dem Essen und Deinem Körper&nbsp;hast</summary>
        <div class="inhalt">
          <p>Das Wichtigste zuerst: Wenn Du mit Deinem Körper und Deinem Essverhalten kämpfst, ist das <strong>niemals Deine Schuld</strong>. Du bist nicht schwach und mit Dir ist nichts falsch.</p>
          <p>Ob Du Dich beim Essen einschränkst, mehr isst, als Dir guttut, oder erbrichst: <strong>Das Essen und Dein Körper sind nie das eigentliche Problem.</strong> Sie sind Ausdruck von etwas, das darunter liegt. Genau das dürfen wir uns anschauen und transformieren.</p>
          <p>Und genau das machen wir auch in meiner 1:1&nbsp;Begleitung, mit meiner Methode Spirit of Body and Breath.</p>
          <p>Gleichzeitig sage ich Dir auch ganz klar: Das Essen „loswerden“ oder möglichst schnell abnehmen <strong>ist nicht das Hauptziel meiner Arbeit</strong>.</p>
          <p>Ich glaube fest daran, dass Du mit dieser Arbeit an den Punkt kommen kannst, an dem Du Essen und Deinen Körper als Strategie nicht mehr brauchst. Es kann aber auch sein, dass Dein Leben gerade noch so viel von Dir verlangt, dass Du sie (teilweise) noch brauchen wirst. Nicht immer können wir das voll und ganz selbst beeinflussen. Das ist kein Versagen. <strong>Das ist Dein Nervensystem, das Dich schützt.</strong></p>
          <p>Und ja: Der Wunsch, Gewicht loszulassen und in einem gesunden Körper zu leben, darf absolut ein Ziel sein. Gleichzeitig dürfen auf einem nachhaltigen Weg manchmal vorher noch andere Prozesse passieren.<br><strong>Es&nbsp;darf&nbsp;dauern.</strong></p>
          <p><strong>Meine Devise: Echte Annahme geschieht jenseits von&nbsp;Abnahme.</strong></p>
          <p>Ich weiß, wie unmöglich das klingen mag. Doch genau darum geht es: <strong>Dein Wert hängt nicht an Deinem Gewicht.</strong> Er ist unantastbar.</p>
          <p>Wenn wir verstehen, warum unser Körper das Gewicht trägt, können wir aufhören, gegen ihn zu kämpfen. Und wir können aus dem Spiel aussteigen, das uns das System eintrichtert: dass wir überhaupt irgendwelchen Idealen entsprechen müssen. Dann darf <strong>Veränderung aus Liebe</strong> entstehen statt aus Hass.</p>
          <p>Ziel meiner Arbeit ist es immer, <strong>einen liebevollen Umgang mit Dir selbst</strong> zu entwickeln. Es geht darum zu lernen, Dich aus einer gesunden Absicht heraus Stück für Stück zu Deinen Zielen zu navigieren.</p>
        </div>
      </details>"""


# ══════════ ENGLISCH ══════════
HAUPT_EN = [("about-me", "About me"), ("my-work", "My work"), ("1-1-journey", "1:1&nbsp;journey")]
NEBEN_EN = [("more-offers", "More offers &amp; collaborations"), ("contact", "Contact")]
ANGEBOTE_EN = ("group-sessions", "1-1-in-person", "collaborations")


def kopf_en(datei):
    s = datei[:-5]
    eigene = s in ("en", "about-me", "my-work", "1-1-journey", "contact")
    schritte = "#kennenlernen" if eigene else "1-1-journey#kennenlernen"
    schwebt = "" if s == "more-offers" or s in ANGEBOTE_EN else \
        f'<a class="kennenlernen" href="{schritte}">Get to know me</a>\n    '
    haupt = "\n".join(f"    <li>{link(z, t, s)}</li>" for z, t in HAUPT_EN)
    neben = "\n".join(f'    <li class="neben">{link(z, t, s)}</li>' for z, t in NEBEN_EN)
    return f"""<a class="skip" href="#inhalt">Skip to content</a>
<div class="glutlinie" aria-hidden="true"><span></span></div>
<header class="kopf">
  <button class="menue-knopf" id="menue" aria-expanded="false" aria-controls="nav">
    <svg viewBox="0 0 15 11" aria-hidden="true"><line class="b1" x1="0" y1="1" x2="15" y2="1"/><line class="b2" x1="0" y1="5.5" x2="15" y2="5.5"/><line class="b3" x1="0" y1="10" x2="15" y2="10"/></svg>
    <span>Menu</span>
  </button>
  <a class="kopf-marke" href="en.html">
    <img src="assets/img/siegel-120.webp" width="40" height="41" srcset="assets/img/siegel-120.webp 120w, assets/img/siegel-240.webp 240w" sizes="34px" alt="">
    <span><b>Lilly Stradner</b><i>Spirit of Body and Breath</i></span>
  </a>
  <div class="kopf-rechts">
    {schwebt}<nav class="sprache" aria-label="Choose language">
      <a href="{SEITEN_EN[datei]}" hreflang="de">DE</a>
      <a href="{'en.html' if s == 'en' else s}" aria-current="true" hreflang="en">EN</a>
    </nav>
  </div>
</header>
<nav class="nav" id="nav" data-offen="false" aria-label="Main menu">
  <ol>
{haupt}
{neben}
  </ol>
</nav>"""


FUSS_EN = f"""<footer>
  <div class="buehne">
    <div class="fuss-marke">
      <img src="assets/img/siegel-120.webp" width="46" height="47" alt="" loading="lazy">
      <span><b>Lilly Stradner</b><i>Spirit of Body and Breath</i></span>
    </div>
    <div class="sozial">
      <a href="https://www.instagram.com/thewitchylilly/" target="_blank" rel="noopener">{INSTA} @thewitchylilly (English)</a>
      <a href="https://www.instagram.com/echt.lilly/" target="_blank" rel="noopener">{INSTA} @echt.lilly (German)</a>
    </div>
    <nav class="fuss-links" aria-label="Legal">
      <a href="impressum-en.html">Legal notice</a>
      <a href="agb-en.html">Terms</a>
      <a href="datenschutz-en.html">Privacy</a>
      <a href="help">Help</a>
      <a href="./">Deutsche Fassung</a>
    </nav>
  </div>
</footer>"""

KENNENLERNEN_EN = f"""<p>If you’ve become curious, we’ll start in a relaxed way:</p>
      <ol class="schritte">
        <li><span class="schritt-nr" aria-hidden="true">1</span><h3>Short check-in call (10 to 20 minutes)</h3><p>No cost and no strings attached. We look at where you are, where you want to go and whether the overall conditions are a good fit for both of us. A little vibe check.</p></li>
        <li><span class="schritt-nr" aria-hidden="true">2</span><h3>Intro session (about 1 hour)</h3><p>Also no cost, no strings attached. If it feels right for both of us and you’re open to a longer journey, we take a closer look in a second call. You can ask all your questions in your own time and experience my work directly in your body.</p></li>
        <li><span class="schritt-nr" aria-hidden="true">3</span><h3>Deciding together</h3><p>Afterwards we decide together whether we want to walk this path. No pressure.</p></li>
      </ol>
      <p class="klein kursiv">You don’t need to prepare anything or decide right away. You can just come as you are. I’ll call you on WhatsApp. If you prefer Zoom or Telegram, just let me know.</p>
      <p><a class="knopf" {CALL}>Book a check-in call</a></p>"""

THERAPIE_EN = """<div class="hinweis klein">
      <p>I’m <strong>not a therapist and not a doctor</strong>. I don’t offer medical or therapeutic treatment, but somatic process facilitation.</p>
      <p>If you’re not sure whether my work is right for you, or if you have open questions, we’ll talk about it in the check-in call.</p>
    </div>"""

EINLADUNG_EN = f"""<section class="einladung links" id="kennenlernen">
  <div class="lese">
    <h2>Let’s get to know each other</h2>
    {KENNENLERNEN_EN}
    <p class="klein">You have a specific question first?<br><a href="contact#nachricht-schreiben">Send me a message</a>.</p>
    <p class="klein">A 1:1&nbsp;journey feels like too much right&nbsp;now?<br>I’m collecting names for online group offers in English. <a href="english-offers.html">Put yours on the&nbsp;list</a>, no strings&nbsp;attached.</p>
    {THERAPIE_EN}
  </div>
</section>"""

EINLADUNG_ANFRAGE_EN = """<section class="einladung">
  <div class="lese reveal">
    <h2>Contact</h2>
    <p>You’re interested, have a request or an&nbsp;idea?<br>Just write to me through the&nbsp;form.</p>
    <p><a class="knopf" href="contact#nachricht-schreiben">Send a message</a></p>
  </div>
</section>"""


def ende_en(s):
    ziele = [("more-offers", "Back to all offers" if s in ANGEBOTE_EN else "More offers"),
             ("1-1-journey", "1:1&nbsp;journey"), ("my-work", "My work"), ("about-me", "About me")]
    links = wege(s, ziele)
    return f"""<section class="einladung">
  <div class="lese">
    <nav class="wege" aria-label="More on this website">
{links}
    </nav>
  </div>
</section>"""


UNTERWEGS_EN = """<p>In the summers I’m mostly in <strong>Germany</strong> (around Cologne, Bielefeld and Berlin) and in different places across <strong>Europe</strong>. In the winters I’m mostly in Asia, above all in <strong>India</strong>, but also open to other places. You can see where I am right now on my Instagram <a href="https://www.instagram.com/thewitchylilly/" target="_blank" rel="noopener">@thewitchylilly</a>.</p>"""


def session_en(name, dauer, *absaetze, signature=False, hinweis="", offen=False):
    sig = '<span class="signature">Signature</span>' if signature else ""
    hin = f'<span class="format-hinweis">{hinweis}</span>' if hinweis else ""
    text = "".join(f"<p>{a}</p>" for a in absaetze)
    if offen:
        text += '<p class="klein">Open to all women and gender-diverse&nbsp;folks.</p>'
    return (f'          <li><details class="falte"><summary><span class="format-name">{sig}{name}{hin}</span>'
            f'<span class="format-dauer">{dauer}</span></summary><div class="inhalt">{text}</div></details></li>')


SESSIONS_EN = '<ul class="falten-liste">\n' + "\n".join([
    session_en("Spirit of Body and Breath Session", "~2 to 2.5 hrs",
        "The heart of my work: a deep journey of somatic work and conscious connected breathwork, designed to meet yourself more deeply and come into connection with the&nbsp;group.",
        "Through different exercises we dive into the body, explore what wants to be seen and become friends with our parts and shadows. No right, no wrong, just the permission to feel, experience, express and&nbsp;be.",
        "In the breathwork journey we surrender to the connected breath. With breath holds, sounds, music and touch (if you want it), you can come into deep contact with&nbsp;yourself.", signature=True),
    session_en("Female Rage Session", "~1 to 2 hrs",
        "Everyone is talking about female empowerment and the patriarchy these days. But what does it actually mean to truly allow your rage, our collective rage towards this system of oppression, in our&nbsp;bodies?",
        "It means power, expansion and newly released energy for everything you want to do and be. It means breaking generational patterns that are thousands of years&nbsp;old.",
        "Having been raped by a man as a child, I know what it means to be an angry woman in patriarchy. And I also know what it’s like to be cut off from that rage for 20 years. At the same time having scary outbursts and, above all, being paralysed by guilt, shame and self-hatred. Allowing myself to access that rage, about what happened to me and about the system in which this is even possible, was probably the biggest breakthrough of my own path. And the collective rage underneath is just&nbsp;wow.",
        "There’s room for both in these sessions: the more scientific side, meaning what suppressing rage does to us, in our own bodies and collectively for thousands of years. And the spiritual side: I love working with the energy of Kali, the Hindu goddess of destruction and&nbsp;transformation.",
        "This process can be intense. That’s exactly what this space is for: a safe container to connect with this rage and everything that comes with it, among sisters, and to build a healthy relationship with&nbsp;it.",
        signature=True, hinweis="Content note: sexual violence", offen=True),
    session_en("Somatic Sessions", "~1 to 1.5 hrs",
        "Here we give space to what we usually want to push away. Not just in our heads, but with our whole body: feeling, moving, experiencing. An invitation to let everything be there and to create new reference experiences for our&nbsp;system.",
        "Possible topics: shadow work, part work, inner child work, specific emotions, processes, systems, chakras, the voice and much&nbsp;more."),
    session_en("Breathwork Journeys", "~1.5 hrs",
        "Conscious Connected&nbsp;Breathwork.",
        "After the theory we need, we go straight into the connected breath journey. With breath holds, sounds, music and touch (if you like), you can come into deep contact with yourself. Everything is allowed to be&nbsp;there."),
    session_en("Workshops: nervous system, inner safety and self-worth", "~1 to 1.5 hrs",
        "Everyone is talking about nervous system regulation these days. But what does it actually mean to be regulated? It does not mean being calm all the time. It means being flexible and responding in a way that fits the&nbsp;situation.",
        "How we recognise this, support ourselves and build more capacity is what these workshops are about. Understanding it and experiencing it directly in the body. Because a chronically dysregulated nervous system is often exactly what keeps us from inner safety and an untouchable sense of&nbsp;self-worth.",
        "And yes … there are a few “regulation tools”&nbsp;too."),
    session_en("Somatic Yin Yoga", "~1.5 hrs",
        "The perfect counterpart to the more activating somatic and breath sessions. Yin Yoga is a practice of surrender, letting go and stillness: seated and lying asanas are held for several minutes, and every bit of tension is invited to let go. Sounds relaxing, but sometimes it’s not that easy at&nbsp;all.",
        "I often combine it with body awareness exercises and, depending on the topic, a guided meditation to dive even deeper into the&nbsp;body."),
    session_en("Women’s Circles", "~1 to 2 hrs",
        "Spaces just for women can be so incredibly nourishing. I love it when we come together as sisters, see each other, hold each other and celebrate each other. It’s pure&nbsp;magic.",
        "I hold women’s circles on all kinds of topics and with all kinds of practices. A space where everyone can be exactly who she is in this moment. No judgement, no performance, no&nbsp;competition.", offen=True),
]) + "\n        </ul>"

ETHIK_EN = """<details class="falte"><summary><span class="format-name">My ethics</span></summary><div class="inhalt">
          <ul class="punkte">
            <li>All my sessions are held in a trauma-informed&nbsp;way.</li>
            <li>We always begin by arriving together and connecting with our&nbsp;resources.</li>
            <li>You can step out at any time and listen to your&nbsp;body.</li>
            <li>Before breath journeys and intense somatic sessions, I check for possible&nbsp;contraindications.</li>
            <li>Everything is allowed to be there, everything is an invitation. All can be, nothing is a must. No&nbsp;pushing.</li>
            <li>Sometimes the experience we need right now is that nothing happens at all. And that’s just as valuable as an intense&nbsp;release.</li>
            <li>From a certain group size, we find a suitable person to hold the space&nbsp;together.</li>
            <li>At the end there’s always time for integration and, depending on the setting, optional&nbsp;sharings.</li>
            <li>After the sessions I’m available for participants if needed, in person or&nbsp;online.</li>
            <li>I never film without prior notice, and I never film close-ups during intimate and vulnerable&nbsp;moments.</li>
          </ul>
        </div></details>"""

ESSEN_EN = """<details class="falte" id="essen">
        <summary>If you struggle with eating and your&nbsp;body</summary>
        <div class="inhalt">
          <p>First things first: if you’re struggling with your body and your eating, it is <strong>never your fault</strong>. You are not weak, and there is nothing wrong with you.</p>
          <p>Whether you restrict yourself, eat more than feels good for you, or make yourself throw up: <strong>food and your body are never the real problem.</strong> They are an expression of something underneath. And that’s exactly what we’re allowed to look at and transform.</p>
          <p>This is also exactly what we do in my 1:1&nbsp;journey, with my method Spirit of Body and Breath.</p>
          <p>At the same time, let me be really clear: “getting rid of” eating habits or losing weight as fast as possible <strong>is not the primary goal of my work</strong>.</p>
          <p>I truly believe this work can bring you to a point where you no longer need food and your body as a strategy. But it may also be that life is still asking so much of you right now that you (partly) still need it. We can’t always fully control that. This is not failure. <strong>This is your nervous system protecting you.</strong></p>
          <p>And yes: the wish to release weight and live in a healthy body can absolutely be a goal. At the same time, on a holistic path, other processes sometimes need to happen first.<br><strong>It’s allowed to take&nbsp;time.</strong></p>
          <p><strong>My motto: true acceptance is separate from weight&nbsp;loss.</strong></p>
          <p>I know how impossible that might sound. But that’s exactly the point: <strong>your worth doesn’t depend on your weight.</strong> It is untouchable.</p>
          <p>When we understand why our body carries the weight, we can stop fighting against it. And we can step out of the game the system drills us into in the first place: that we have to chase any ideals at all. Then <strong>change can come from love</strong> instead of hate.</p>
          <p>The goal of my work is always to develop <strong>a loving relationship with yourself</strong>. It’s about learning to navigate towards your goals step by step, from a healthy intention.</p>
        </div>
      </details>"""


def bausteine_en(datei):
    s = datei[:-5]
    unterwegs = UNTERWEGS_EN.replace("<p>", "<p><strong>Offline:</strong> ", 1) if s == "group-sessions" else UNTERWEGS_EN
    return {
        "kopf": kopf_en(datei), "fuss": FUSS_EN, "kennenlernen": KENNENLERNEN_EN + "\n    " + THERAPIE_EN,
        "einladung": EINLADUNG_EN, "einladung-anfrage": EINLADUNG_ANFRAGE_EN, "essen": ESSEN_EN,
        "ende": ende_en(s), "unterwegs": unterwegs, "sessions": SESSIONS_EN, "ethik": ETHIK_EN,
    }


def bausteine(datei):
    if datei in SEITEN_EN:
        return bausteine_en(datei)
    s = datei[:-5]
    # Bei den Gruppen&nbsp;Sessions steht davor „Online: …“, darum hier „Offline: …“ (Lilly 27.12.2026)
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
# Dasselbe für sehr lange englische Wörter (bewusst wenige, sonst wirkt es zerhackt)
SILBEN += "contra|indications neuro|plasticity neocolo|nialism psycho|therapy".split()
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
    for datei in [*SEITEN, *SEITEN_EN]:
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
    print(f"{len(SEITEN) + len(SEITEN_EN)} Seiten aktualisiert.")


if __name__ == "__main__":
    main()
