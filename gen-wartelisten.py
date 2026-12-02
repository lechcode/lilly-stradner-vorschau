#!/usr/bin/env python3
"""
Erzeugt die beiden Wartelisten-Seiten (02.12.2026):
    warteliste-gruppenmentoring.html   (zuerst Gruppenmentoring, Retreat zum Aufklappen)
    warteliste-retreat.html            (zuerst Retreat, Gruppenmentoring zum Aufklappen)

Beide Seiten bestehen aus denselben Bausteinen, nur die Reihenfolge ist
anders. Kopf und Fuß werden aus community.html übernommen, damit alles
gleich aussieht. Die Seiten NICHT von Hand bearbeiten, sondern hier ändern:
    python3 gen-wartelisten.py

Technik: Das Formular schickt an Lillys Google-Skript (gleiche Web-App wie
die Community). Felder im Bereich data-teil="warteliste_retreat" landen im
Reiter „Warteliste Retreat", Felder im Bereich data-teil="warteliste_gruppe"
im Reiter „Warteliste Gruppenmentoring". Name, Nummer, E-Mail und die
Einwilligungen gehen in beide Listen. Der aufklappbare Zusatz wird nur
mitgeschickt, wenn darin etwas angegeben wurde.
"""
import re
from pathlib import Path

W = Path(__file__).parent
vorlage = (W / "community.html").read_text(encoding="utf-8")
ZIEL = re.search(r'data-ziel="([^"]+)"', vorlage).group(1)
VERSION = re.search(r'site\.css\?v=([^"]+)"', vorlage).group(1)
KOPF_ENDE = vorlage.index('<main id="inhalt"')
FUSS_START = vorlage.index('<footer>')
FUSS = vorlage[FUSS_START:]

HERZ = '<svg class="herz-zeichen" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>'

# Community-Abschnitt aus index.html übernehmen (für die Danke-Ansicht), damit er immer gleich ist
_index = (W / "index.html").read_text(encoding="utf-8")
_c = _index[_index.index('<section id="community">'):]
_heute = re.search(r'\n(\s*<p><strong>Heute weiß ich:.*?)\n\s*</div>', _c, re.S).group(1)
_weiter = re.search(r'<div class="community-weiter reveal">\n(.*?)\n    </div>', _c, re.S).group(1)
_heute = _heute.split('\n      </div>')[0]
COMMUNITY = ('      <div class="danke-community">\n'
             '        <p class="plakette">Kostenlos und unverbindlich</p>\n'
             '        <h2>Transformation geschieht nicht allein.</h2>\n'
             + _heute.strip('\n') + '\n' + _weiter + '\n      </div>\n')

PFEIL = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def auswahl(gid, titel, name, werte, mehrere=True, frage=None, zusatz=None):
    """Eine Frage mit Kreisen (eine Antwort) oder Häkchen (mehrere)."""
    typ = "checkbox" if mehrere else "radio"
    rolle = "group" if mehrere else "radiogroup"
    hinweis = zusatz or ("mehrere möglich" if mehrere else "eine Antwort")
    zeilen = "\n".join(
        f'          <label class="haken"><input type="{typ}" name="{name}" value="{w}"><span>{w}</span></label>'
        for w in werte)
    return (f'        <div class="frage" role="{rolle}" aria-labelledby="{gid}" data-frage="{frage or titel}">\n'
            f'          <p class="gruppen-titel" id="{gid}">{titel} <span class="anzahl">{hinweis}</span></p>\n'
            f'{zeilen}\n        </div>\n')


def haken(name, frage, text):
    return (f'        <div class="haken-liste"><label class="haken"><input type="checkbox" name="{name}" value="Ja" '
            f'data-frage="{frage}"><span>{text}</span></label></div>\n')


def textfeld(fid, frage, label, hinweis=None):
    h = f'\n          <p class="feld-hinweis" id="{fid}-hinweis">{hinweis}</p>' if hinweis else ''
    beschr = f' aria-describedby="{fid}-hinweis"' if hinweis else ''
    return (f'        <div class="feld">\n          <label for="{fid}">{label}</label>{h}\n'
            f'          <textarea id="{fid}" name="{fid}"{beschr} data-frage="{frage}"></textarea>\n        </div>\n')


# ── Fragen Gruppenmentoring ──────────────────────────────────────────────
GRUPPE_FRAGEN = (
    auswahl("g-start", "Wann würdest Du am liebsten starten?", "g-start",
            ["Anfang des Jahres / Frühjahr", "Herbst / Ende des Jahres"], frage="Bevorzugter Start")
    + auswahl("g-zeit", "Welche Zeiten passen Dir für die Live-Sessions?", "g-zeit",
              ["Unter der Woche vormittags", "Unter der Woche nachmittags", "Unter der Woche abends",
               "Am Wochenende vormittags", "Am Wochenende nachmittags", "Am Wochenende abends",
               "Ich bin flexibel", "Weiß ich noch nicht, kommt drauf an"],
              frage="Passende Zeiten", zusatz="mehrere möglich, deutsche Zeit")
    + '        <div class="frage" role="group" aria-labelledby="g-upgrade-titel">\n'
      '          <p class="gruppen-titel" id="g-upgrade-titel">Und noch eine Frage: Wie wäre es mit einem 1:1-Upgrade? <span class="anzahl">zum Anklicken</span></p>\n'
      '          <label class="haken"><input type="checkbox" name="g-upgrade" value="Ja" data-frage="Interesse 1:1-Upgrade">'
      '<span>Ich hätte grundsätzlich Interesse an einem 1:1-Upgrade.</span></label>\n        </div>\n'
)

# ── Fragen Retreat ───────────────────────────────────────────────────────
RETREAT_FRAGEN = (
    auswahl("r-zeit", "Wann würde es Dir am besten passen?", "r-zeit",
              ["Frühling", "Sommer", "Herbst", "Weiß ich noch nicht, mir ist alles recht"], frage="Bevorzugte Jahreszeit")
    + auswahl("r-laenge", "Welche Länge wäre ideal für Dich?", "r-laenge",
              ["2 Nächte, 3 Tage", "3 Nächte, 4 Tage", "4 Nächte, 5 Tage", "Weiß ich noch nicht"], frage="Bevorzugte Länge")
    + auswahl("r-zimmer", "Wie möchtest Du am liebsten wohnen?", "r-zimmer",
              ["Einzelzimmer", "Doppelzimmer", "Mehrbettzimmer (Dorm)"], frage="Zimmer",
              zusatz="mehrere möglich, wirkt sich auf den Preis aus")
    + auswahl("r-region", "Aus welcher Ecke kommst Du?", "r-region",
              ["Norddeutschland", "Mitteldeutschland", "Westdeutschland", "Ostdeutschland",
               "Süddeutschland", "Österreich / Schweiz"], mehrere=False, frage="Region")
    + auswahl("r-budget", "Wie viel bist Du bereit, in diese Erfahrung zu investieren?", "r-budget",
              ["500 bis 750 €", "750 bis 1.000 €", "1.000 bis 1.250 €", "über 1.250 €"],
              mehrere=False, frage="Budget")
    + textfeld("r-mitteilen", "Sonst noch etwas zum Retreat", "Möchtest Du mir sonst noch etwas zum Retreat mitteilen?")
    + haken("r-indien", "Interesse Retreat Indien",
            'Ich interessiere mich perspektivisch für ein Retreat in Indien. <span class="anzahl">(wird noch ein bisschen dauern)</span>')
)


def aufklapp(teil, ueber, titel, inhalt, hinweis=None):
    h = f'<span class="aufklapp-hinweis">{hinweis}</span>' if hinweis else ''
    return (f'      <details class="aufklapp-block" data-teil="{teil}">\n'
            f'        <summary><span><span class="freiwillig">{ueber}</span>{titel}{h}</span>'
            f'<span class="format-pfeil" aria-hidden="true"></span></summary>\n'
            f'      <fieldset class="block">\n        <legend class="sr">{titel}</legend>\n'
            f'{inhalt}      </fieldset>\n      </details>\n\n')


def seite(datei, titel, beschreibung, h1, gruss, haupt, einwilligung, zusatz_teil, zusatz_titel,
          zusatz_hinweis, haupt_fragen, zusatz_fragen, haupt_aufklapp, zurueck):
    kopf = vorlage[:KOPF_ENDE]
    kopf = re.sub(r"<title>.*?</title>", f"<title>{titel} | Lilly Stradner</title>", kopf)
    kopf = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + beschreibung, kopf)
    kopf = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + beschreibung, kopf)
    kopf = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>" + titel + " · Lilly Stradner", kopf)
    kopf = kopf.replace("https://lillystradner.de/community.html", f"https://lillystradner.de/{datei}")
    kopf = re.sub(r"<!-- Community-Anmeldung \(01\.12\.\).*?-->",
                  "<!-- Warteliste (02.12.). Diese Seite wird von gen-wartelisten.py erzeugt.\n"
                  "     Nicht von Hand bearbeiten. -->", kopf, flags=re.S)
    kopf = kopf.replace('href="index.html#community">Startseite', f'href="index.html#{zurueck}">Startseite')
    assert f"<title>{titel}" in kopf and f"lillystradner.de/{datei}" in kopf

    html = kopf + f'''<main id="inhalt" class="formular-seite">
  <div class="formular-buehne">

    <!-- data-formular = Hauptliste. Der Zusatz-Bereich (data-teil) geht in die andere Liste. -->
    <form class="anmeldung" id="anmeldung" data-formular="{haupt}" data-ziel="{ZIEL}" novalidate>
      <h1>{h1} {HERZ}</h1>
      <p class="anmeldung-gruss">{gruss}</p>
      <p class="pflicht-hinweis">Felder mit <span aria-hidden="true">*</span><span class="sr">Stern</span> sind Pflicht.</p>

      <fieldset class="block">
        <legend>Über Dich</legend>
        <div class="feld">
          <label for="name">Vor- und Nachname <span class="stern" aria-hidden="true">*</span></label>
          <input id="name" name="name" type="text" autocomplete="name" required data-frage="Vor- und Nachname">
        </div>
        <div class="feld">
          <label for="whatsapp">WhatsApp-Nummer mit Ländervorwahl (z. B. +49) <span class="stern" aria-hidden="true">*</span></label>
          <input id="whatsapp" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+49 …" data-frage="WhatsApp-Nummer" data-pruefung="telefon">
        </div>
        <div class="feld">
          <label for="email">E-Mail-Adresse <span class="stern" aria-hidden="true">*</span></label>
          <input id="email" name="email" type="email" autocomplete="email" required data-frage="E-Mail-Adresse" data-pruefung="email">
        </div>
      </fieldset>

      <fieldset class="block">
        <legend>Einverständnis</legend>
        <div class="haken-liste" data-bestaetigungen>
          <label class="haken"><input type="checkbox" name="einwilligung" value="Ja" required data-kurz="Einverstanden mit Infos"><span>{einwilligung} <span class="stern" aria-hidden="true">*</span></span></label>
        </div>
        <div class="haken-liste">
          <label class="haken"><input type="checkbox" name="andere-angebote" value="Ja" data-frage="Infos zu anderen Angeboten"><span>Ich möchte zusätzlich über Deine anderen Angebote informiert werden. (Optional, jederzeit widerrufbar.)</span></label>
        </div>
        <p class="feld-hinweis">Mehr dazu, was mit Deinen Angaben passiert, liest Du in der <a href="datenschutz.html" target="_blank" rel="noopener">Datenschutzerklärung</a>.</p>
      </fieldset>

      <fieldset class="block">
        <legend>Wo stehst Du gerade? <span class="freiwillig">optional</span></legend>
{textfeld("stand", "Wo stehst Du", "Erzähl mir gerne ganz grob, wo Du stehst", "Hast Du schon mal mit mir gearbeitet oder Erfahrung mit somatischer Arbeit und Breathwork? Ein paar Sätze reichen, musst Du aber nicht.")}      </fieldset>

{aufklapp(haupt, "Optional", haupt_aufklapp, haupt_fragen)}{aufklapp(zusatz_teil, "Zusätzlich", zusatz_titel, zusatz_fragen, zusatz_hinweis)}      <label class="honig" aria-hidden="true">
        Bitte leer lassen <input type="text" name="botcheck" tabindex="-1" autocomplete="off">
      </label>

      <p class="meldung formular-meldung" role="alert" aria-live="assertive"></p>
      <button class="knopf" type="submit" data-text="Absenden">
        Auf die Warteliste
        {HERZ}
      </button>
    </form>

    <section class="danke" id="danke" data-danke-fuer="anmeldung" hidden tabindex="-1" aria-labelledby="danke-titel">
      <h1 id="danke-titel">Juhuuu, ich freu mich! {HERZ}</h1>
      <p class="danke-gross">Voll cool, dass Du dabei bist. Ich melde mich bei Dir, sobald es so weit ist.</p>
      <p>Bis dahin schau Dir doch super gerne meine Online-Community an:</p>
{COMMUNITY}      <p class="danke-gruss">xx love, Lilly</p>
    </section>

  </div>
</main>

''' + FUSS.replace("assets/formular.js?v=", "assets/formular.js?v=")
    (W / datei).write_text(html, encoding="utf-8")
    print("geschrieben:", datei)


seite(
    datei="warteliste-gruppenmentoring.html",
    titel="Warteliste Gruppenmentoring",
    beschreibung="Warteliste für „Verkörpert Unperfekt“, das Gruppenmentoring von Lilly Stradner: 13 Wochen somatische Arbeit und Breathwork in einer kleinen Gruppe.",
    h1="Warteliste Gruppenmentoring",
    gruss="<strong>Juhuuuu!</strong> Ich freu mich, dass Du Interesse an meinem Gruppenmentoring <strong>„Verkörpert Unperfekt“</strong> hast. Wann die nächste Runde startet, steht noch nicht fest. Sobald ich mit der Planung beginne, melde ich mich zuerst bei Dir, und Du kannst mitentscheiden, wann wir starten und zu welchen Zeiten die Live-Sessions stattfinden. Die Warteliste ist natürlich ganz unverbindlich.",
    haupt="warteliste_gruppe",
    einwilligung="Ich bin einverstanden, per E-Mail oder WhatsApp über Neuigkeiten zum Gruppenmentoring „Verkörpert Unperfekt“ informiert zu werden. Wenn ich unten auch Angaben zum Retreat mache, gilt das auch fürs Retreat. (Jederzeit widerrufbar.)",
    haupt_aufklapp="Gib mir gerne ein paar weitere Infos. Dann kann ich die nächste Runde besser für Dich planen.",
    haupt_fragen=GRUPPE_FRAGEN,
    zusatz_teil="warteliste_retreat",
    zusatz_titel="Ich interessiere mich außerdem für ein Offline-Retreat",
    zusatz_hinweis="Sobald Du hier etwas angibst, stehst Du auch auf der Retreat-Warteliste.",
    zusatz_fragen=RETREAT_FRAGEN,
    zurueck="gruppen",
)

seite(
    datei="warteliste-retreat.html",
    titel="Warteliste Retreat",
    beschreibung="Warteliste für das erste deutschsprachige Retreat von Lilly Stradner: somatische Arbeit und Breathwork, gemeinsam vor Ort.",
    h1="Warteliste Retreat",
    gruss="<strong>Juhuuuu!</strong> Ich freu mich, dass Du Interesse an einem Retreat hast. Ich plane gerade mein erstes deutschsprachiges Retreat in Deutschland. Wann, wo und wie genau, steht noch nicht fest. Sobald es konkreter wird, melde ich mich zuerst bei Dir, und Du kannst bei Zeit, Ort und Rahmen mitentscheiden. Die Warteliste ist natürlich ganz unverbindlich.",
    haupt="warteliste_retreat",
    einwilligung="Ich bin einverstanden, per E-Mail oder WhatsApp über Neuigkeiten zum Retreat informiert zu werden. Wenn ich unten auch Angaben zum Gruppenmentoring mache, gilt das auch fürs Gruppenmentoring „Verkörpert Unperfekt“. (Jederzeit widerrufbar.)",
    haupt_aufklapp="Gib mir gerne ein paar weitere Infos. Dann kann ich das Retreat besser für Dich planen.",
    haupt_fragen=RETREAT_FRAGEN,
    zusatz_teil="warteliste_gruppe",
    zusatz_titel="Ich interessiere mich außerdem für das Gruppenmentoring „Verkörpert Unperfekt“",
    zusatz_hinweis="Sobald Du hier etwas angibst, stehst Du auch auf der Warteliste fürs Gruppenmentoring.",
    zusatz_fragen=GRUPPE_FRAGEN,
    zurueck="retreat",
)


# ── Englisch: Future English Offers (02.12.) ─────────────────────────────
# Eine Seite für alle englischen Interessentinnen. Alles landet im Reiter
# „English Leads". Jedes Interesse ist eine eigene Spalte (filterbar).
# Vorauswahl über die Adresse: english-offers.html?auswahl=i-retreat
def seite_en():
    datei = "english-offers.html"
    en = (W / "en.html").read_text(encoding="utf-8")
    fuss = en[en.index("<footer>"):en.index("</footer>") + len("</footer>")]
    fuss += f'\n\n<script src="assets/formular.js?v={VERSION}" defer></script>\n</body>\n</html>\n'
    kopf = vorlage[:KOPF_ENDE]
    kopf = kopf.replace('<html lang="de">', '<html lang="en">')
    kopf = re.sub(r"<title>.*?</title>", "<title>Future English Offers | Lilly Stradner</title>", kopf)
    beschr = "Interested in working with Lilly Stradner in English? Online community, group mentoring and retreats: let me know what speaks to you."
    kopf = re.sub(r'(<meta name="description" content=")[^"]*', r"\g<1>" + beschr, kopf)
    kopf = re.sub(r'(<meta property="og:description" content=")[^"]*', r"\g<1>" + beschr, kopf)
    kopf = re.sub(r'(<meta property="og:title" content=")[^"]*', r"\g<1>Future English Offers · Lilly Stradner", kopf)
    kopf = kopf.replace('content="de_DE"', 'content="en_GB"')
    kopf = kopf.replace("https://lillystradner.de/community.html", f"https://lillystradner.de/{datei}")
    kopf = re.sub(r"<!-- Community-Anmeldung \(01\.12\.\).*?-->",
                  "<!-- English leads (02.12.). Diese Seite wird von gen-wartelisten.py erzeugt.\n"
                  "     Nicht von Hand bearbeiten. -->", kopf, flags=re.S)
    kopf = kopf.replace("Zum Inhalt springen", "Skip to content")
    kopf = kopf.replace('href="index.html">', 'href="en.html">', 1)
    kopf = kopf.replace('href="index.html#community">Startseite', 'href="en.html">Home')
    assert "Future English Offers |" in kopf and 'lang="en"' in kopf and ">Home<" in kopf

    def hk(name, frage, text, extra=""):
        return (f'          <label class="haken"><input type="checkbox" name="{name}" value="Yes" '
                f'data-frage="{frage}"><span>{text}</span></label>{extra}\n')

    interessen = (hk("i-community", "Online community & sessions", 'Online community with regular online sessions <span class="anzahl">(somatics, breathwork and more)</span>')
                  + hk("i-gruppe", "Group mentoring", 'Online group mentoring <span class="anzahl">(13 weeks)</span>')
                  + hk("i-retreat", "Retreat in English", "Offline retreat hosted in English"))
    html = kopf + f'''<main id="inhalt" class="formular-seite">
  <div class="formular-buehne">

    <form class="anmeldung" id="anmeldung" data-formular="english_leads" data-ziel="{ZIEL}" novalidate>
      <h1>Future English Offers {HERZ}</h1>
      <p class="anmeldung-gruss"><strong>Yaaay!</strong> I’m so happy you’re interested in my work. Let me know what speaks to you, and as soon as I open up English offers, I’ll get back to you first. No strings attached.</p>
      <p class="pflicht-hinweis">Fields marked with <span aria-hidden="true">*</span><span class="sr">a star</span> are required.</p>

      <fieldset class="block">
        <legend>About you</legend>
        <div class="feld">
          <label for="name">Name <span class="stern" aria-hidden="true">*</span></label>
          <input id="name" name="name" type="text" autocomplete="name" required data-frage="Name">
        </div>
        <div class="feld">
          <label for="whatsapp">WhatsApp number with country code (e.g. +44) <span class="stern" aria-hidden="true">*</span></label>
          <p class="feld-hinweis" id="whatsapp-hinweis">Please don’t forget the country code, otherwise I can’t reach you.</p>
          <input id="whatsapp" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+44 …" aria-describedby="whatsapp-hinweis" data-frage="WhatsApp number" data-pruefung="telefon">
        </div>
        <div class="feld">
          <label for="email">Email address <span class="stern" aria-hidden="true">*</span></label>
          <input id="email" name="email" type="email" autocomplete="email" required data-frage="Email" data-pruefung="email">
        </div>
      </fieldset>

      <fieldset class="block">
        <legend>What are you interested in?</legend>
        <p class="feld-hinweis">Tick as many as you like.</p>
        <div class="haken-liste">
{interessen}        </div>
        <div class="frage unter-frage" role="group" aria-labelledby="f-region" data-frage="Retreat region">
          <p class="gruppen-titel" id="f-region">If you’re interested in a retreat: where would you love it to be? <span class="anzahl">optional, both possible</span></p>
          <label class="haken"><input type="checkbox" name="region" value="Europe"><span>Europe</span></label>
          <label class="haken"><input type="checkbox" name="region" value="India"><span>India</span></label>
        </div>
      </fieldset>

      <fieldset class="block">
        <legend>A little more about you <span class="freiwillig">optional</span></legend>
        <div class="frage" role="radiogroup" aria-labelledby="f-gender" data-frage="Gender">
          <p class="gruppen-titel" id="f-gender">How do you identify? <span class="anzahl">one answer</span></p>
          <label class="haken"><input type="radio" name="gender" value="Woman"><span>Woman</span></label>
          <label class="haken"><input type="radio" name="gender" value="Man"><span>Man</span></label>
          <label class="haken"><input type="radio" name="gender" value="Non-binary / beyond gender roles"><span>Non-binary / beyond gender roles</span></label>
          <label class="haken"><input type="radio" name="gender" value="Prefer not to say"><span>Prefer not to say</span></label>
        </div>
        <div class="feld">
          <label for="stand">Feel free to tell me roughly where you’re at</label>
          <p class="feld-hinweis" id="stand-hinweis">Have you worked with me before, or do you have experience with somatic work and breathwork? A few sentences are plenty, but no pressure.</p>
          <textarea id="stand" name="stand" aria-describedby="stand-hinweis" data-frage="Where are you at"></textarea>
        </div>
      </fieldset>

      <fieldset class="block">
        <legend>Your consent</legend>
        <div class="haken-liste" data-bestaetigungen>
          <label class="haken"><input type="checkbox" name="einwilligung" value="Yes" required data-kurz="Agreed to hear about English offers"><span>I agree to hear from you by email or WhatsApp about the English offers I’m interested in. (You can withdraw this at any time.) <span class="stern" aria-hidden="true">*</span></span></label>
        </div>
        <p class="feld-hinweis">You can read more about what happens with your details in the <a href="datenschutz-en.html" target="_blank" rel="noopener">privacy policy</a>.</p>
      </fieldset>

      <label class="honig" aria-hidden="true">
        Please leave empty <input type="text" name="botcheck" tabindex="-1" autocomplete="off">
      </label>

      <p class="meldung formular-meldung" role="alert" aria-live="assertive"></p>
      <button class="knopf" type="submit">
        Keep me posted
        {HERZ}
      </button>
    </form>

    <section class="danke" id="danke" data-danke-fuer="anmeldung" hidden tabindex="-1" aria-labelledby="danke-titel">
      <h1 id="danke-titel">Yaaay, thank you! {HERZ}</h1>
      <p class="danke-gross">I’m so happy you’re here. As soon as I open up English offers, I’ll get back to you.</p>
      <p>Until then, come and say hi on Instagram: <a href="https://www.instagram.com/thewitchylilly/" target="_blank" rel="noopener">@thewitchylilly</a></p>
      <p class="danke-gruss">xx love, Lilly</p>
    </section>

  </div>
</main>

''' + fuss
    (W / datei).write_text(html, encoding="utf-8")
    print("geschrieben:", datei)


seite_en()
