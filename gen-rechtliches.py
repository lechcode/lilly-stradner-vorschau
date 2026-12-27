#!/usr/bin/env python3
"""
Erzeugt die sechs Rechtsseiten (DE + EN) und die 404-Seite.

Warum generiert und nicht handgeschrieben: Kopf, Fuss und Struktur sind auf
allen sieben Seiten identisch. Von Hand gepflegt laufen sie garantiert
auseinander — genau das ist im alexander-faubel-Projekt passiert, wo die
Rechtsseiten eine alte Schriftgroesse behielten.

Aufruf:  python3 gen-rechtliches.py
"""
from pathlib import Path

W = Path(__file__).parent

VORSCHAU = "https://lillystradner.de/"

# ── Kopf/Fuss ────────────────────────────────────────────────────────────
def seite(datei, lang, titel, beschreibung, marke, ueberschrift, inhalt,
          heim, geschwister, mitte=False):
    """geschwister: Liste (href, beschriftung) fuer den Fuss."""
    fuss = "\n        ".join(
        f'<a href="{h}">{b}</a>' for h, b in geschwister)
    klasse = ' class="mitte"' if mitte else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>

<!-- ENTFERNEN, sobald Impressum + Datenschutz vollstaendig sind und Lilly freigegeben hat -->
<meta name="robots" content="noindex, follow">

<title>{titel}</title>
<meta name="description" content="{beschreibung}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{beschreibung}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{'de_DE' if lang == 'de' else 'en_GB'}">
<meta property="og:url" content="{VORSCHAU}{datei}">
<meta property="og:image" content="{VORSCHAU}assets/og-{'de' if lang == 'de' else 'en'}-2.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="theme-color" content="#F7F0E6">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23792427'/%3E%3Cpath d='M16 7a9 9 0 1 0 9 9 7 7 0 1 1-7-7' fill='none' stroke='%23F7F0E6' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/legal.css">
</head>
<body>

<a class="skip" href="#inhalt">{'Zum Inhalt springen' if lang == 'de' else 'Skip to content'}</a>

<header class="kopf">
  <a class="wortmarke" href="{heim}">
    <img src="assets/img/siegel-120.webp" width="30" height="31" alt="">
    <b>Lilly Stradner</b>
  </a>
  <a class="zurueck" href="{heim}">{'Zurück' if lang == 'de' else 'Back'}</a>
</header>

<main id="inhalt"{klasse}>
  <div class="buehne">
    <p class="marke">{marke}</p>
    <h1>{ueberschrift}</h1>
{inhalt}
  </div>
</main>

<footer>
  <div class="buehne">
    <div class="fuss-marke">
      <img src="assets/img/siegel-120.webp" width="40" height="41" alt="">
      <span>
        <b>Lilly Stradner</b>
        <i>Spirit of Body and Breath</i>
      </span>
    </div>
    <nav class="fuss-links" aria-label="{'Rechtliches' if lang == 'de' else 'Legal'}">
        {fuss}
    </nav>
  </div>
</footer>
</body>
</html>
"""


OFFEN_DE = ('<div class="offen"><strong>An dieser Seite arbeiten wir noch.</strong> '
            'Die rot markierten Stellen füllen wir, sobald Lilly uns ihre Angaben '
            'geschickt hat. Vor der Veröffentlichung muss hier alles vollständig sein.</div>')
OFFEN_EN = ('<div class="offen"><strong>This page is still being completed.</strong> '
            'The highlighted fields will be filled in once Lilly has sent us her details. '
            'Everything here must be complete before the site goes live.</div>')

L = lambda t: f'<span class="luecke">{t}</span>'

FUSS_DE = [("index.html", "Startseite"), ("impressum.html", "Impressum"),
           ("agb.html", "AGB"), ("datenschutz.html", "Datenschutz"),
           ("en.html", "English")]
FUSS_EN = [("en.html", "Home"), ("impressum-en.html", "Legal notice"),
           ("agb-en.html", "Terms"), ("datenschutz-en.html", "Privacy"),
           ("index.html", "Deutsch")]

SEITEN = []

# ── Impressum DE ─────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="impressum.html", lang="de", heim="index.html", geschwister=FUSS_DE,
    titel="Impressum | Lilly Stradner",
    beschreibung="Impressum und Anbieterkennzeichnung nach § 5 DDG für die Website von Lilly Stradner.",
    marke="Rechtliches", ueberschrift="Impressum",
    inhalt=f"""    <div class="spalte">
      <h2>Angaben gemäß § 5 DDG</h2>
      <p>
        Lilly Stradner<br>
        c/o Impressumservice Dein-Impressum<br>
        Stettiner Str. 41<br>
        35410 Hungen<br>
        Deutschland
      </p>

      <h2>Kontakt</h2>
      <p>
        E-Mail: <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>
      </p>

      <h2>Umsatzsteuer</h2>
      <p>Gemäß § 19 UStG wird keine Umsatzsteuer berechnet (Kleinunternehmerregelung).</p>

      <h2>Verantwortlich für den Inhalt</h2>
      <p>Lilly Stradner, Anschrift wie oben.</p>

      <h2>Berufsbezeichnung</h2>
      <p>Lilly Stradner arbeitet als somatische Prozessbegleiterin und Breathwork-Facilitatorin.
        Diese Tätigkeit ist <strong>keine Heilkunde</strong> im Sinne des Heilpraktikergesetzes und
        <strong>keine Psychotherapie</strong>. Die Begleitung ersetzt weder eine ärztliche noch eine
        psychotherapeutische Behandlung.</p>

      <h2>Streitbeilegung</h2>
      <p>Wir sind nicht bereit und nicht verpflichtet, an einem Streitbeilegungsverfahren vor einer
        Verbraucherschlichtungsstelle teilzunehmen (§ 36 VSBG).</p>

      <h2>Bildnachweis</h2>
      <p>Alle Fotografien stammen aus dem privaten Bestand von Lilly Stradner.</p>
    </div>"""))

# ── Impressum EN ─────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="impressum-en.html", lang="en", heim="en.html", geschwister=FUSS_EN,
    titel="Legal notice | Lilly Stradner",
    beschreibung="Legal notice and provider identification under section 5 DDG for Lilly Stradner's website.",
    marke="Legal", ueberschrift="Legal notice",
    inhalt=f"""    <div class="spalte">
      <h2>Information under section 5 DDG</h2>
      <p>
        Lilly Stradner<br>
        c/o Impressumservice Dein-Impressum<br>
        Stettiner Str. 41<br>
        35410 Hungen<br>
        Germany
      </p>

      <h2>Contact</h2>
      <p>
        Email: <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>
      </p>

      <h2>VAT</h2>
      <p>No VAT is charged in accordance with section 19 of the German VAT Act (small-business regulation).</p>

      <h2>Responsible for the content</h2>
      <p>Lilly Stradner, address as above.</p>

      <h2>Professional description</h2>
      <p>Lilly Stradner works as a somatic process facilitator and breathwork facilitator. This work
        is <strong>not medical treatment</strong> under the German Heilpraktikergesetz and
        <strong>not psychotherapy</strong>. It replaces neither medical nor psychotherapeutic care.</p>

      <h2>Dispute resolution</h2>
      <p>We are neither willing nor obliged to take part in dispute resolution proceedings before a
        consumer arbitration board (section 36 VSBG).</p>

      <h2>Image credits</h2>
      <p>All photographs come from Lilly Stradner's private collection.</p>
    </div>"""))

# ── Datenschutz DE ───────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="datenschutz.html", lang="de", heim="index.html", geschwister=FUSS_DE,
    titel="Datenschutz | Lilly Stradner",
    beschreibung="Datenschutzerklärung: Welche Daten diese Website verarbeitet und wofür. Ohne Cookies und ohne Profile.",
    marke="Rechtliches", ueberschrift="Datenschutz",
    inhalt=f"""    <div class="spalte">
      <h2>Kurz gesagt</h2>
      <p>Diese Website setzt <strong>keine Cookies</strong> und erstellt <strong>keine Profile</strong> von Dir.
        Die Schriften liegen auf demselben Server wie die Seite, beim Besuch entsteht also keine
        Verbindung zu Google oder anderen Anbietern. Einzige Ausnahme sind meine Link-Seiten für Instagram, dort zähle ich
        anonym mit, welche Links angetippt werden. Verarbeitet wird nur, was Du selbst über eines der
        Formulare schickst oder mir in einer Zusammenarbeit anvertraust. Für das Kontaktformular, die Anmeldung zur Community
        und die Wartelisten nutze ich Dienste von Google, für Termine Calendly und für Gespräche WhatsApp, Zoom oder
        Telegram (mehr dazu unten).</p>

      <h2>Verantwortliche</h2>
      <p>Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, E-Mail <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>.</p>

      <h2>Hosting</h2>
      <p>Diese Seite wird bei <strong>GitHub Pages</strong> gehostet (GitHub Inc., 88 Colin P Kelly Jr
        Street, San Francisco, CA 94107, USA). Beim Abruf werden technisch notwendige Server-Logdaten
        verarbeitet: IP-Adresse, Datum und Uhrzeit, aufgerufene Datei, Browser und Betriebssystem.
        Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO, mein berechtigtes Interesse an einer sicher
        und zuverlässig ausgelieferten Website. Für die Übermittlung in die USA stützt sich GitHub auf
        die EU-Standardvertragsklauseln.</p>

      <h2>Link-Seiten für Instagram</h2>
      <p>Auf <a href="alle-links">lillystradner.de/alle-links</a> und <a href="all-links">lillystradner.de/all-links</a> zähle ich, wie oft die Seite geöffnet und welcher Link
        angetippt wird. Gespeichert werden nur Zahlen pro Tag, <strong>keine Angaben zu Dir</strong>. Es werden keine Cookies
        gesetzt und nichts auf Deinem Gerät gespeichert.</p>
      <p>Das Zählen läuft über ein Google-Skript in meinem Google-Konto. Dabei wird Deine IP-Adresse technisch bedingt an Google
        übertragen (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland, eine Übermittlung in die USA
        ist nicht ausgeschlossen). Ich selbst sehe sie nicht. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO, mein
        berechtigtes Interesse zu verstehen, welche Inhalte gefragt sind. Du kannst dem jederzeit widersprechen.</p>

      <h2>Kontaktformular</h2>
      <p>Wenn Du das Formular nutzt, werden Name, E-Mail-Adresse, Betreff und Nachricht an mich
        weitergeleitet. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn es um
        die Anbahnung einer Zusammenarbeit geht, sonst Art. 6 Abs. 1 lit. f DSGVO.</p>
      <p>Die Angaben werden über ein Google-Skript (Google Apps Script) in eine Google-Tabelle in meinem
        Google-Konto geschrieben, und ich bekomme eine Kopie per E-Mail (Gmail). Anbieter ist die Google
        Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Eine Übermittlung an die Google LLC
        in die USA ist dabei nicht ausgeschlossen. Google ist nach dem EU-US Data Privacy Framework
        zertifiziert.</p>
      <p>Deine Nachricht wird gelöscht, sobald sie erledigt ist und keine gesetzlichen
        Aufbewahrungsfristen entgegenstehen.</p>

      <h2>Anmeldung zur Community</h2>
      <p>Wenn Du Dich über das Formular auf <a href="community.html">lillystradner.de/community.html</a>
        für meine WhatsApp-Community anmeldest, verarbeite ich Deinen Namen, Deine WhatsApp-Nummer, Deine
        Bestätigungen (zum Beispiel, dass Du die gesundheitlichen Hinweise gelesen hast), Deine freiwilligen
        Wünsche für die Sessions und Deine E-Mail-Adresse.</p>
      <p>Ich nutze diese Angaben, um Dich in die Community aufzunehmen, Deine Bestätigungen als Nachweis
        aufzubewahren und die Sessions nach Euren Wünschen zu planen. Deine E-Mail-Adresse brauche ich, um Dich
        auch dann erreichen zu können, wenn es mit der WhatsApp-Nummer nicht klappt. Über zukünftige Angebote
        informiere ich Dich per E-Mail nur, wenn Du dem extra zugestimmt hast.</p>
      <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Teilnahme an der Community). Für die Bestätigung
        zu den gesundheitlichen Hinweisen ist es Deine ausdrückliche Einwilligung nach Art. 9 Abs. 2 lit. a
        DSGVO, für E-Mails über Angebote Deine Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO. Einwilligungen
        kannst Du jederzeit für die Zukunft widerrufen.</p>
      <p>Die Angaben werden über ein Google-Skript (Google Apps Script) in eine Google-Tabelle in meinem
        Google-Konto geschrieben, und ich bekomme eine Kopie per E-Mail (Gmail). Anbieter ist die Google
        Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Eine Übermittlung an die Google LLC
        in die USA ist dabei nicht ausgeschlossen. Google ist nach dem EU-US Data Privacy Framework
        zertifiziert.</p>
      <p>Die Community läuft über WhatsApp (WhatsApp Ireland Limited, Merrion Road, Dublin 4, D04 X2K5,
        Irland). In der Gruppe ist Deine Nummer für die anderen Mitglieder sichtbar. Dafür gelten zusätzlich
        die Datenschutzbestimmungen von WhatsApp.</p>
      <p>Ich speichere Deine Angaben, solange Du Mitglied der Community bist. Wenn Du austrittst oder mich
        darum bittest, lösche ich sie, soweit keine gesetzlichen Aufbewahrungspflichten entgegenstehen. Eine
        Nachricht an <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> genügt.</p>

      <h2>Wartelisten (Gruppenmentoring, Retreat und englische Angebote)</h2>
      <p>Wenn Du Dich über <a href="warteliste-gruppenmentoring.html">lillystradner.de/warteliste-gruppenmentoring.html</a>,
        <a href="warteliste-retreat.html">lillystradner.de/warteliste-retreat.html</a> oder
        <a href="english-offers.html">lillystradner.de/english-offers.html</a> auf eine Warteliste
        setzt, verarbeite ich Deinen Namen, Deine WhatsApp-Nummer, Deine E-Mail-Adresse, Deine Einwilligungen,
        Deine Interessen und Deine freiwilligen Angaben (zum Beispiel Wunschzeiten, Zimmer, Region, Budget,
        auf der englischen Seite freiwillig Dein Geschlecht, und was Du mir über Dich erzählst).</p>
      <p>Ich nutze diese Angaben, um Dich per E-Mail oder WhatsApp über Neuigkeiten zum jeweiligen Angebot zu
        informieren und es nach Euren Wünschen zu planen. Über meine anderen Angebote informiere ich Dich nur,
        wenn Du dem extra zugestimmt hast. Rechtsgrundlage ist Deine Einwilligung nach Art. 6 Abs. 1 lit. a
        DSGVO, die Du jederzeit für die Zukunft widerrufen kannst.</p>
      <p>Die Angaben werden wie bei der Community-Anmeldung über ein Google-Skript in eine Google-Tabelle in
        meinem Google-Konto geschrieben, und ich bekomme eine Kopie per E-Mail (Gmail). Anbieter ist die Google
        Ireland Limited (Adresse siehe oben), eine Übermittlung in die USA ist nicht ausgeschlossen.</p>
      <p>Ich speichere Deine Angaben, bis das Angebot stattgefunden hat oder Du Dich austrägst. Eine Nachricht an
        <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> genügt.</p>

      <h2>Terminbuchung über Calendly</h2>
      <p>Die Knöpfe für den Check-in-Call führen zu <strong>Calendly</strong> (Calendly, LLC, USA). Erst wenn Du
        darauf tippst, wird eine Verbindung zu Calendly aufgebaut. Calendly verarbeitet dann technische Daten wie
        Deine IP-Adresse und kann eigene Cookies setzen. Wenn Du einen Termin buchst, kommen Deine Angaben aus
        der Buchung dazu, zum Beispiel Name, E-Mail-Adresse, Telefonnummer und Termin.</p>
      <p>Ich nutze diese Angaben, um den Termin mit Dir zu planen und durchzuführen. Rechtsgrundlage ist
        Art. 6 Abs. 1 lit. b DSGVO. Calendly ist nach dem EU-US Data Privacy Framework zertifiziert. Mehr dazu steht in den
        <a href="https://calendly.com/legal/privacy-notice" target="_blank" rel="noopener">Datenschutzhinweisen von Calendly</a>.
        Wenn Du Calendly nicht nutzen möchtest, schreib mir einfach eine E-Mail.</p>

      <h2>Gespräche und Sessions über WhatsApp, Zoom und Telegram</h2>
      <p>Der Check-in-Call läuft als WhatsApp-Anruf oder auf Wunsch über Zoom oder Telegram. Online-Sessions
        finden über Zoom statt. Dabei verarbeitet der jeweilige Anbieter die Daten, die für das Gespräch nötig sind,
        zum Beispiel Name, Telefonnummer oder E-Mail-Adresse, IP-Adresse, Zeitpunkt und Dauer sowie Bild und Ton.</p>
      <ul>
        <li><strong>WhatsApp:</strong> WhatsApp Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Irland
          (<a href="https://www.whatsapp.com/legal/privacy-policy-eea" target="_blank" rel="noopener">Datenschutz</a>)</li>
        <li><strong>Zoom:</strong> Zoom Communications, Inc., 55 Almaden Blvd, San Jose, CA 95113, USA, zertifiziert
          nach dem EU-US Data Privacy Framework
          (<a href="https://www.zoom.com/en/trust/privacy/privacy-statement/" target="_blank" rel="noopener">Datenschutz</a>)</li>
        <li><strong>Telegram:</strong> nur, wenn Du es Dir wünschst
          (<a href="https://telegram.org/privacy" target="_blank" rel="noopener">Datenschutz</a>)</li>
      </ul>
      <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO. Daten können dabei auch außerhalb der EU verarbeitet
        werden.
        Wird eine Session aufgezeichnet, ist die Rechtsgrundlage Deine Einwilligung (Art. 6 Abs. 1 lit. a und
        Art. 9 Abs. 2 lit. a DSGVO), die Du jederzeit für die Zukunft widerrufen kannst.</p>

      <h2>Wenn wir zusammenarbeiten</h2>
      <p>In einer Begleitung oder Session verarbeite ich Deine Kontaktdaten, unsere Vereinbarung, Termine,
        Zahlungen und das, was Du mir erzählst oder schreibst, auch in der WhatsApp-Begleitung. Rechtsgrundlage ist
        unser Vertrag (Art. 6 Abs. 1 lit. b DSGVO), für Rechnungen und Zahlungen auch meine gesetzlichen Pflichten
        (Art. 6 Abs. 1 lit. c DSGVO).</p>
      <p>Dabei kann es auch um Deine Gesundheit oder andere sehr persönliche Themen gehen. Solche Angaben sind
        freiwillig, und ich verarbeite sie nur mit Deiner ausdrücklichen Einwilligung (Art. 9 Abs. 2 lit. a
        DSGVO). Ich gebe sie nicht weiter.</p>
      <p>Ich lösche diese Daten, wenn ich sie für unsere Zusammenarbeit nicht mehr brauche. Rechnungen und
        Zahlungsbelege muss ich so lange aufbewahren, wie es das Gesetz vorschreibt.</p>

      <h2>Links zu Instagram und WhatsApp</h2>
      <p>Auf dieser Website stehen einfache Links zu meinen Profilen und zur Community. Daten gehen erst dann an
        den jeweiligen Anbieter, wenn Du darauf tippst. Dort gelten dessen Datenschutzbestimmungen.</p>

      <h2>Besondere Kategorien personenbezogener Daten</h2>
      <p>Bitte schreib mir im Kontaktformular <strong>keine Gesundheitsdaten</strong>, also nichts über
        Diagnosen, Behandlungen oder Ähnliches. Für alles Persönliche ist das vertrauliche Gespräch
        der richtige Ort, nicht das Kontaktformular.</p>
      <p>Bei der Anmeldung zur Community bestätigst Du, dass keiner der gesundheitlichen Hinweise auf Dich
        zutrifft oder dass Du Deine Teilnahme ärztlich abgeklärt hast. Weitere Angaben zu Deiner Gesundheit
        frage ich dort nicht ab. Diese Bestätigung verarbeite ich nur mit Deiner ausdrücklichen Einwilligung
        (Art. 9 Abs. 2 lit. a DSGVO).</p>

      <h2>Deine Rechte</h2>
      <ul>
        <li>Auskunft über die zu Dir gespeicherten Daten (Art. 15 DSGVO)</li>
        <li>Berichtigung unrichtiger Daten (Art. 16 DSGVO)</li>
        <li>Löschung (Art. 17 DSGVO)</li>
        <li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
        <li>Datenübertragbarkeit (Art. 20 DSGVO)</li>
        <li>Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21 DSGVO)</li>
      </ul>
      <p>Eine Nachricht an <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> genügt. Außerdem kannst Du Dich bei einer
        Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO).</p>

      <h2>Keine automatisierte Entscheidungsfindung</h2>
      <p>Es findet kein Profiling und keine automatisierte Entscheidungsfindung statt.</p>
    </div>"""))

# ── Datenschutz EN ───────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="datenschutz-en.html", lang="en", heim="en.html", geschwister=FUSS_EN,
    titel="Privacy | Lilly Stradner",
    beschreibung="Privacy policy: which data this website processes and why. No cookies, no profiles.",
    marke="Legal", ueberschrift="Privacy",
    inhalt=f"""    <div class="spalte">
      <h2>In short</h2>
      <p>This website sets <strong>no cookies</strong> and creates <strong>no profiles</strong> of you. The fonts
        are served from the same server as the page, so visiting it makes no connection to Google or any
        other provider. The only exception is my link pages for Instagram, where I anonymously count which links are tapped.
        The only data processed is what you send through one of the forms yourself or share with me when we
        work together. I use services provided by Google for the contact form, the community sign-up and the waiting
        lists, Calendly for appointments, and WhatsApp, Zoom or Telegram for calls (see below).</p>

      <h2>Controller</h2>
      <p>Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, Germany, email <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>.</p>

      <h2>Hosting</h2>
      <p>This site is hosted on <strong>GitHub Pages</strong> (GitHub Inc., 88 Colin P Kelly Jr Street,
        San Francisco, CA 94107, USA). Technically necessary server logs are processed when the page is
        requested: IP address, date and time, file requested, browser and operating system. The legal
        basis is Art. 6(1)(f) GDPR, my legitimate interest in delivering the site securely and
        reliably. GitHub relies on the EU standard contractual clauses for transfers to the USA.</p>

      <h2>Link pages for Instagram</h2>
      <p>On <a href="alle-links">lillystradner.de/alle-links</a> and <a href="all-links">lillystradner.de/all-links</a> I count how often the page is opened and which link is tapped.
        Only numbers per day are stored, <strong>no information about you</strong>. No cookies are set and nothing is stored
        on your device.</p>
      <p>The counting runs through a Google script in my Google account. For technical reasons, your IP address is
        transmitted to Google (Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Ireland; a transfer to the
        USA cannot be ruled out). I don't see it myself. The legal basis is Art. 6(1)(f) GDPR, my legitimate interest in
        understanding which content is in demand. You can object to this at any time.</p>

      <h2>Contact form</h2>
      <p>If you use the form, your name, email address, subject and message are forwarded to me.
        The legal basis is Art. 6(1)(b) GDPR where the message concerns starting to work
        together, otherwise Art. 6(1)(f) GDPR.</p>
      <p>The information is written into a Google Sheet in my Google account by a Google script (Google
        Apps Script), and I receive a copy by email (Gmail). The provider is Google Ireland Limited, Gordon
        House, Barrow Street, Dublin 4, Ireland. A transfer to Google LLC in the USA cannot be ruled out.
        Google is certified under the EU-US Data Privacy Framework.</p>
      <p>Your message is deleted once it has been dealt with, unless retention periods require
        otherwise.</p>

      <h2>Signing up to the community</h2>
      <p>If you sign up to my WhatsApp community using the form at
        <a href="community.html">lillystradner.de/community.html</a>, I process your name, your WhatsApp
        number, your confirmations (for example that you have read the health notes), your optional wishes
        for the sessions and your email address.</p>
      <p>I use this information to add you to the community, to keep your confirmations as a record and to
        plan the sessions around your wishes. I need your email address so I can still reach you if something
        doesn't work with your WhatsApp number. I only email you about future offers if you have separately
        agreed to this.</p>
      <p>The legal basis is Art. 6(1)(b) GDPR (taking part in the community). For the confirmation about
        the health notes it is your explicit consent under Art. 9(2)(a) GDPR, and for emails about offers
        your consent under Art. 6(1)(a) GDPR. You can withdraw your consent at any time with effect for the
        future.</p>
      <p>The information is written into a Google Sheet in my Google account by a Google script (Google
        Apps Script), and I receive a copy by email (Gmail). The provider is Google Ireland Limited, Gordon
        House, Barrow Street, Dublin 4, Ireland. A transfer to Google LLC in the USA cannot be ruled out.
        Google is certified under the EU-US Data Privacy Framework.</p>
      <p>The community runs on WhatsApp (WhatsApp Ireland Limited, Merrion Road, Dublin 4, D04 X2K5,
        Ireland). In the group, your number is visible to the other members. WhatsApp's own privacy policy
        also applies.</p>
      <p>I keep your information for as long as you are a member of the community. If you leave or ask me
        to, I delete it unless legal retention obligations require otherwise. An email to
        <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> is enough.</p>

      <h2>Waiting lists (group journey, retreat and English offers)</h2>
      <p>If you put yourself on a waiting list at
        <a href="warteliste-gruppenmentoring.html">lillystradner.de/warteliste-gruppenmentoring.html</a>,
        <a href="warteliste-retreat.html">lillystradner.de/warteliste-retreat.html</a> or
        <a href="english-offers.html">lillystradner.de/english-offers.html</a>, I process your name,
        your WhatsApp number, your email address, your consents, your interests and the optional information
        you give (for example preferred times, room, region, budget, on the English page optionally your
        gender, and what you tell me about yourself).</p>
      <p>I use this information to let you know about news on the respective offer by email or WhatsApp and to
        plan it around your wishes. I only tell you about my other offers if you have separately agreed to
        this. The legal basis is your consent under Art. 6(1)(a) GDPR, which you can withdraw at any time
        with effect for the future.</p>
      <p>As with the community sign-up, the information is written into a Google Sheet in my Google account
        via a Google script, and I receive a copy by email (Gmail). The provider is Google Ireland Limited
        (address above); a transfer to the USA cannot be ruled out.</p>
      <p>I keep your information until the offer has taken place or you take yourself off the list. An email
        to <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> is enough.</p>

      <h2>Booking a call through Calendly</h2>
      <p>The buttons for the check-in call lead to <strong>Calendly</strong> (Calendly, LLC, USA). A connection to
        Calendly is only made once you tap one of them. Calendly then processes technical data such as your IP
        address and may set its own cookies. If you book a call, the details from your booking are added, for example
        your name, email address, phone number and appointment.</p>
      <p>I use this information to plan and hold the call with you. The legal basis is Art. 6(1)(b) GDPR. Calendly
        is certified under the EU-US Data Privacy Framework. You can read more in
        <a href="https://calendly.com/legal/privacy-notice" target="_blank" rel="noopener">Calendly's privacy notice</a>.
        If you'd rather not use Calendly, just send me an email.</p>

      <h2>Calls and sessions on WhatsApp, Zoom and Telegram</h2>
      <p>The check-in call is a WhatsApp call or, if you prefer, on Zoom or Telegram. Online sessions take place on
        Zoom. The provider processes the data needed for the call, for example your name, phone number or email
        address, IP address, time and duration as well as picture and sound.</p>
      <ul>
        <li><strong>WhatsApp:</strong> WhatsApp Ireland Limited, Merrion Road, Dublin 4, D04 X2K5, Ireland
          (<a href="https://www.whatsapp.com/legal/privacy-policy-eea" target="_blank" rel="noopener">privacy policy</a>)</li>
        <li><strong>Zoom:</strong> Zoom Communications, Inc., 55 Almaden Blvd, San Jose, CA 95113, USA, certified
          under the EU-US Data Privacy Framework
          (<a href="https://www.zoom.com/en/trust/privacy/privacy-statement/" target="_blank" rel="noopener">privacy statement</a>)</li>
        <li><strong>Telegram:</strong> only if you would like to use it
          (<a href="https://telegram.org/privacy" target="_blank" rel="noopener">privacy policy</a>)</li>
      </ul>
      <p>The legal basis is Art. 6(1)(b) GDPR. Data may also be processed outside the EU.
        If a session is recorded, the legal basis is your consent (Art. 6(1)(a) and Art. 9(2)(a) GDPR), which you
        can withdraw at any time with effect for the future.</p>

      <h2>When we work together</h2>
      <p>In a journey or session, I process your contact details, our agreement, appointments, payments and what you
        tell or write to me, including on WhatsApp between sessions. The legal basis is our contract
        (Art. 6(1)(b) GDPR) and, for invoices and payments, also my legal obligations (Art. 6(1)(c) GDPR).</p>
      <p>This can include your health or other very personal topics. Sharing them is up to you, and I only process
        this information with your explicit consent (Art. 9(2)(a) GDPR). I don't pass it on.</p>
      <p>I delete this data once I no longer need it for our work together. I have to keep invoices and payment
        records for as long as the law requires.</p>

      <h2>Links to Instagram and WhatsApp</h2>
      <p>This website contains simple links to my profiles and the community. Data only goes to the respective
        provider once you tap them. Their own privacy policies apply there.</p>

      <h2>Special categories of personal data</h2>
      <p>Please do <strong>not</strong> send health data through the contact form: no diagnoses,
        treatments or similar. A confidential conversation is the right place for anything personal, not a
        contact form.</p>
      <p>When signing up to the community, you confirm that none of the health notes apply to you or that
        you have cleared your participation with a doctor. I do not ask for any further health information
        there. I process this confirmation only with your explicit consent (Art. 9(2)(a) GDPR).</p>

      <h2>Your rights</h2>
      <ul>
        <li>Access to the data stored about you (Art. 15 GDPR)</li>
        <li>Rectification of inaccurate data (Art. 16 GDPR)</li>
        <li>Erasure (Art. 17 GDPR)</li>
        <li>Restriction of processing (Art. 18 GDPR)</li>
        <li>Data portability (Art. 20 GDPR)</li>
        <li>Objection to processing based on legitimate interests (Art. 21 GDPR)</li>
      </ul>
      <p>An email to <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> is enough. You may also lodge a complaint with a data
        protection supervisory authority (Art. 77 GDPR).</p>

      <h2>No automated decision-making</h2>
      <p>There is no profiling and no automated decision-making.</p>
    </div>"""))

# ── AGB DE ───────────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="agb.html", lang="de", heim="index.html", geschwister=FUSS_DE,
    titel="AGB | Lilly Stradner",
    beschreibung="Allgemeine Geschäftsbedingungen für die Begleitungen und Angebote von Lilly Stradner.",
    marke="Rechtliches", ueberschrift="Allgemeine Geschäftsbedingungen",
    inhalt=f"""    <div class="spalte">
      <p style="margin-top:1rem">Stand: Dezember 2026</p>

      <h2>1 · Geltungsbereich</h2>
      <p>Diese Bedingungen gelten für alle Begleitungen, Sessions, Gruppenangebote und Aufnahmen von mir,
        Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, E-Mail <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>.
        Vereinbaren wir schriftlich etwas anderes, zum Beispiel per E-Mail oder WhatsApp, gilt das.</p>

      <h2>2 · Was meine Arbeit ist und was nicht</h2>
      <p>Ich biete traumainformierte somatische Prozessbegleitung an. Das ist <strong>keine Heilbehandlung,
        keine Psychotherapie und kein Ersatz für ärztliche oder psychotherapeutische Hilfe</strong>.
        Ich stelle keine Diagnosen und verspreche kein bestimmtes Ergebnis.</p>
      <p>Bei akuten psychischen Krisen, akuten Essstörungen oder behandlungsbedürftigen Erkrankungen ist
        ärztliche oder psychotherapeutische Behandlung der richtige Weg. Habe ich den Eindruck, dass Du etwas
        anderes brauchst, darf ich eine Begleitung ablehnen oder beenden. Schon bezahlte Sessions, die
        dann nicht mehr stattfinden, bekommst Du erstattet.</p>

      <h2>3 · Wie wir zusammenkommen</h2>
      <p>Die Angebote auf dieser Website sind eine Einladung, noch kein bindendes Angebot. Der Check-in-Call und
        die Kennenlern-Session sind kostenlos und verpflichten Dich zu nichts.</p>
      <p>Ein Vertrag entsteht erst, wenn wir Inhalt, Dauer und Preis besprochen haben, ich Dir alles
        schriftlich geschickt habe und Du ausdrücklich zugesagt hast.</p>

      <h2>4 · Preise und Zahlung</h2>
      <ul>
        <li><strong>1:1 Begleitung, 1:1 Sessions vor Ort, Gruppenmentoring, Retreat und Kooperationen:</strong>
          Der Preis hängt von Umfang und Dauer ab. Wir besprechen ihn persönlich, und Du bekommst ihn vor
          Deiner Zusage schriftlich.</li>
        <li><strong>Online Community:</strong> Die Mitgliedschaft und Deine erste Community Session sind kostenlos.
          Jede weitere Session kostet zwischen 11 und 33 €. Den Betrag wählst Du selbst, so wie es für Dich
          gerade passt.</li>
      </ul>
      <p>Bezahlt wird <strong>vor Beginn</strong>. Bei der 1:1 Begleitung können wir in Absprache Raten
        vereinbaren. Nach § 19 UStG berechne ich keine Umsatzsteuer (Kleinunternehmerregelung).</p>

      <h2>5 · Termine verschieben und absagen</h2>
      <h3>1:1 Begleitung und 1:1 Sessions</h3>
      <ul>
        <li>Du kannst Termine <strong>bis 48 Stunden vorher</strong> verschieben, insgesamt höchstens
          <strong>zweimal</strong> pro Begleitung.</li>
        <li>Sagst Du später ab oder kommst Du nicht, gilt die Session als genommen.</li>
        <li>Verschobene Termine holen wir spätestens <strong>2 Wochen nach dem vereinbarten Ende</strong> der
          Begleitung nach. Danach verfallen sie.</li>
        <li>Bei Krankheit, einem Todesfall oder höherer Gewalt gelten diese Grenzen nicht. Gib mir
          Bescheid, sobald Du kannst, dann finden wir gemeinsam eine Lösung.</li>
      </ul>
      <h3>Community Sessions</h3>
      <ul>
        <li>Du kannst <strong>bis 24 Stunden vorher</strong> kostenlos absagen und bekommst Dein Geld zurück.
          Danach ist das leider nicht mehr möglich.</li>
        <li>Eine Session findet <strong>ab 4 Teilnehmerinnen</strong> statt. Sind es weniger, kann ich sie am Tag
          vorher absagen, und Du bekommst Dein Geld zurück.</li>
      </ul>
      <h3>Gruppenmentoring und Retreat</h3>
      <p>Hier bekommst Du die Bedingungen für Absagen schriftlich, bevor Du buchst.</p>
      <h3>Wenn ich absagen muss</h3>
      <p>Dann bekommst Du einen Ersatztermin. Passt er für Dich nicht, bekommst Du Dein Geld für
        diese Session zurück. Von mir abgesagte Termine verfallen nicht.</p>

      <h2 id="widerruf">6 · Widerrufsrecht</h2>
      <p>Schließen wir als Verbraucherin oder Verbraucher und Anbieterin einen Vertrag aus der Ferne, zum Beispiel
        im Call, per E-Mail oder WhatsApp, kannst Du ihn 14 Tage lang widerrufen. Hatten wir in dieser Zeit auf
        Deinen Wunsch schon Sessions, bezahlst Du nur diese, anteilig vom Gesamtpreis. Für die folgende
        Belehrung gibt es einen gesetzlichen Mustertext, deshalb steht dort „Sie“.</p>
      <h3>Widerrufsbelehrung</h3>
      <p><strong>Widerrufsrecht</strong></p>
      <p>Sie haben das Recht, binnen vierzehn Tagen ohne Angabe von Gründen diesen Vertrag zu widerrufen. Die
        Widerrufsfrist beträgt vierzehn Tage ab dem Tag des Vertragsabschlusses.</p>
      <p>Um Ihr Widerrufsrecht auszuüben, müssen Sie uns (Lilly Stradner, c/o Impressumservice Dein-Impressum,
        Stettiner Str. 41, 35410 Hungen, E-Mail <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>) mittels einer eindeutigen Erklärung (z. B. ein mit der
        Post versandter Brief oder eine E-Mail) über Ihren Entschluss, diesen Vertrag zu widerrufen, informieren.
        Sie können dafür das beigefügte Muster-Widerrufsformular verwenden, das jedoch nicht vorgeschrieben ist.</p>
      <p>Zur Wahrung der Widerrufsfrist reicht es aus, dass Sie die Mitteilung über die Ausübung des
        Widerrufsrechts vor Ablauf der Widerrufsfrist absenden.</p>
      <p><strong>Folgen des Widerrufs</strong></p>
      <p>Wenn Sie diesen Vertrag widerrufen, haben wir Ihnen alle Zahlungen, die wir von Ihnen erhalten haben,
        einschließlich der Lieferkosten (mit Ausnahme der zusätzlichen Kosten, die sich daraus ergeben, dass Sie
        eine andere Art der Lieferung als die von uns angebotene, günstigste Standardlieferung gewählt haben),
        unverzüglich und spätestens binnen vierzehn Tagen ab dem Tag zurückzuzahlen, an dem die Mitteilung über
        Ihren Widerruf dieses Vertrags bei uns eingegangen ist. Für diese Rückzahlung verwenden wir dasselbe
        Zahlungsmittel, das Sie bei der ursprünglichen Transaktion eingesetzt haben, es sei denn, mit Ihnen wurde
        ausdrücklich etwas anderes vereinbart; in keinem Fall werden Ihnen wegen dieser Rückzahlung Entgelte
        berechnet.</p>
      <p>Haben Sie verlangt, dass die Dienstleistungen während der Widerrufsfrist beginnen soll, so haben Sie uns
        einen angemessenen Betrag zu zahlen, der dem Anteil der bis zu dem Zeitpunkt, zu dem Sie uns von der
        Ausübung des Widerrufsrechts hinsichtlich dieses Vertrags unterrichten, bereits erbrachten
        Dienstleistungen im Vergleich zum Gesamtumfang der im Vertrag vorgesehenen Dienstleistungen entspricht.</p>
      <h3>Wann das Widerrufsrecht endet</h3>
      <p>Das Widerrufsrecht erlischt vorzeitig, wenn die Leistung vollständig erbracht ist, Du vorher
        ausdrücklich zugestimmt hast, dass ich vor Ablauf der Widerrufsfrist beginne, und Du bestätigt
        hast, dass Du davon weißt.</p>
      <h3>Muster-Widerrufsformular</h3>
      <p>(Wenn Sie den Vertrag widerrufen wollen, dann füllen Sie bitte dieses Formular aus und senden Sie es
        zurück.)</p>
      <ul>
        <li>An Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen,
          E-Mail <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>:</li>
        <li>Hiermit widerrufe(n) ich/wir (*) den von mir/uns (*) abgeschlossenen Vertrag über den Kauf der
          folgenden Waren (*)/die Erbringung der folgenden Dienstleistung (*)</li>
        <li>Bestellt am (*)/erhalten am (*)</li>
        <li>Name des/der Verbraucher(s)</li>
        <li>Anschrift des/der Verbraucher(s)</li>
        <li>Unterschrift des/der Verbraucher(s) (nur bei Mitteilung auf Papier)</li>
        <li>Datum</li>
      </ul>
      <p>(*) Unzutreffendes streichen.</p>

      <h2>7 · Aufnahmen und Materialien</h2>
      <p>Aufnahmen, Audiotrainings und Workbooks sind nur für Dich persönlich. Bitte gib sie nicht weiter,
        veröffentliche und vervielfältige sie nicht.</p>

      <h2>8 · Deine Verantwortung und Deine Gesundheit</h2>
      <p>Du nimmst in eigener Verantwortung teil und kannst jederzeit eine Pause machen oder aufhören. Bitte sag
        mir vorher Bescheid, wenn gesundheitliche Gründe gegen intensive Atemarbeit sprechen könnten. Dazu zählen
        unter anderem Schwangerschaft, Herz-Kreislauf-Erkrankungen, Epilepsie, Netzhautablösung, schwere
        psychische Erkrankungen und Operationen in jüngerer Zeit. Klär im Zweifel bitte vorher ärztlich ab, ob
        Du teilnehmen kannst.</p>

      <h2>9 · Vertraulichkeit</h2>
      <p>Was Du mir in einer Begleitung erzählst, bleibt bei mir. In Gruppen gilt für alle: Was andere
        teilen, bleibt in der Gruppe. Gesetzliche Pflichten und Situationen, in denen jemand ernsthaft in Gefahr
        ist, sind davon ausgenommen.</p>

      <h2>10 · Vorzeitiges Ende</h2>
      <p>Eine Begleitung endet mit der vereinbarten Zeit, Du musst sie nicht kündigen. Gesetzliche
        Kündigungsrechte bleiben für uns beide bestehen.</p>

      <h2>11 · Haftung</h2>
      <p>Bei Vorsatz und grober Fahrlässigkeit sowie bei Schäden an Leben, Körper oder Gesundheit hafte ich
        unbeschränkt. Bei leichter Fahrlässigkeit hafte ich sonst nur, wenn ich eine wesentliche Vertragspflicht
        verletze, und dann nur für den Schaden, der bei einem solchen Vertrag typisch und vorhersehbar ist.
        Wesentlich sind Pflichten, auf deren Einhaltung Du vertrauen darfst, weil der Vertrag ohne sie nicht
        sinnvoll durchgeführt werden kann. Eine zwingende gesetzliche Haftung bleibt bestehen.</p>

      <h2>12 · Zum Schluss</h2>
      <p>Es gilt deutsches Recht. Wohnst Du in einem anderen Land, behältst Du den Schutz, den Dir die zwingenden
        Verbraucherregeln dort geben. Sollte eine Bestimmung unwirksam sein, bleibt der Rest wirksam.</p>
    </div>"""))

# ── AGB EN ───────────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="agb-en.html", lang="en", heim="en.html", geschwister=FUSS_EN,
    titel="Terms | Lilly Stradner",
    beschreibung="Terms and conditions for Lilly Stradner's sessions, group offerings and digital content.",
    marke="Legal", ueberschrift="Terms and conditions",
    inhalt=f"""    <div class="spalte">
      <p style="margin-top:1rem">As of December 2026. This is a translation. If the two versions differ, the
        <a href="agb.html">German version</a> applies.</p>

      <h2>1 · Scope</h2>
      <p>These terms apply to all journeys, sessions, group offers and recordings provided by me, Lilly Stradner,
        c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, Germany, email <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>.
        If we agree on something else in writing, for example by email or WhatsApp, that applies.</p>

      <h2>2 · What my work is and what it is not</h2>
      <p>I offer trauma-informed somatic process facilitation. This is <strong>not medical treatment, not
        psychotherapy and no substitute for medical or psychotherapeutic care</strong>. I don't make diagnoses
        and I don't promise a particular result.</p>
      <p>In acute psychological crises, acute eating disorders or conditions that need treatment, medical or
        psychotherapeutic care is the right path. If I feel you need something else, I may decline or end our
        work together. You get a refund for any sessions you have paid for that no longer take place.</p>

      <h2>3 · How we come together</h2>
      <p>The offers on this website are an invitation, not yet a binding offer. The check-in call and the
        first session to get to know each other come at no cost, no strings attached.</p>
      <p>A contract only begins once we have talked through content, duration and price, I have sent you
        everything in writing and you have explicitly said yes.</p>

      <h2>4 · Prices and payment</h2>
      <ul>
        <li><strong>1:1 journey, 1:1 sessions offline, group journey, retreat and collaborations:</strong>
          The price depends on scope and duration. We talk about it personally, and you get it in writing
          before you say yes.</li>
        <li><strong>Online community (in German):</strong> Membership and your first community session come at
          no cost. Every further session is between €11 and €33. You choose the amount that works for you
          right now.</li>
      </ul>
      <p>Payment is due <strong>before we start</strong>. For the 1:1 journey we can agree on instalments. No VAT
        is charged in accordance with section 19 of the German VAT Act (small-business regulation).</p>

      <h2>5 · Rescheduling and cancelling</h2>
      <h3>1:1 journey and 1:1 sessions</h3>
      <ul>
        <li>You can reschedule <strong>up to 48 hours before</strong> a session, no more than <strong>twice</strong>
          in total per journey.</li>
        <li>If you cancel later than that or don't show up, the session counts as taken.</li>
        <li>We make up for rescheduled sessions no later than <strong>2 weeks after the agreed end</strong> of the
          journey. After that they expire.</li>
        <li>These limits don't apply in case of illness, a death or force majeure. Let me know as soon as you
          can and we'll find a solution together.</li>
      </ul>
      <h3>Community sessions</h3>
      <ul>
        <li>You can cancel at no cost <strong>up to 24 hours before</strong> and get your money back. After that,
          a refund is no longer possible.</li>
        <li>A session takes place with <strong>4 or more participants</strong>. If there are fewer, I may cancel it
          the day before and you get your money back.</li>
      </ul>
      <h3>Group journey and retreat</h3>
      <p>You receive the cancellation terms in writing before you book.</p>
      <h3>If I have to cancel</h3>
      <p>You get a new date. If it doesn't work for you, you get your money back for that session.
        Sessions I cancel don't expire.</p>

      <h2 id="withdrawal">6 · Right of withdrawal</h2>
      <p>If you enter into a contract with me as a consumer from a distance, for example in a call, by email or
        on WhatsApp, you can withdraw from it for 14 days. If we already had sessions in that time at your
        request, you only pay for those, as a share of the total price.</p>
      <h3>Instructions on withdrawal</h3>
      <p><strong>Right of withdrawal</strong></p>
      <p>You have the right to withdraw from this contract within 14 days without giving any reason. The
        withdrawal period will expire after 14 days from the day of the conclusion of the contract.</p>
      <p>To exercise the right of withdrawal, you must inform me (Lilly Stradner, c/o Impressumservice
        Dein-Impressum, Stettiner Str. 41, 35410 Hungen, Germany, email <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>) of your decision to withdraw from
        this contract by an unequivocal statement (e.g. a letter sent by post or an email). You may use the model
        withdrawal form below, but it is not obligatory.</p>
      <p>To meet the withdrawal deadline, it is sufficient for you to send your communication concerning your
        exercise of the right of withdrawal before the withdrawal period has expired.</p>
      <p><strong>Effects of withdrawal</strong></p>
      <p>If you withdraw from this contract, I will reimburse all payments received from you, including the costs
        of delivery (with the exception of the supplementary costs resulting from your choice of a type of
        delivery other than the least expensive type of standard delivery offered), without undue delay and in any
        event not later than 14 days from the day on which I am informed about your decision to withdraw from this
        contract. I will carry out this reimbursement using the same means of payment as you used for the initial
        transaction, unless you have expressly agreed otherwise; in any event, you will not incur any fees as a
        result of this reimbursement.</p>
      <p>If you requested to begin the performance of services during the withdrawal period, you shall pay me an
        amount which is in proportion to what has been provided until you have communicated your withdrawal from
        this contract, in comparison with the full coverage of the contract.</p>
      <h3>When the right of withdrawal ends</h3>
      <p>The right of withdrawal ends early once the service has been fully provided, if you had expressly agreed
        beforehand that I start before the withdrawal period is over and confirmed that you know
        about this.</p>
      <h3>Model withdrawal form</h3>
      <p>(Complete and return this form only if you wish to withdraw from the contract.)</p>
      <ul>
        <li>To Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, Germany,
          email <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>:</li>
        <li>I/We (*) hereby give notice that I/We (*) withdraw from my/our (*) contract of sale of the following
          goods (*)/for the provision of the following service (*)</li>
        <li>Ordered on (*)/received on (*)</li>
        <li>Name of consumer(s)</li>
        <li>Address of consumer(s)</li>
        <li>Signature of consumer(s) (only if this form is notified on paper)</li>
        <li>Date</li>
      </ul>
      <p>(*) Delete as appropriate.</p>

      <h2>7 · Recordings and materials</h2>
      <p>Recordings, audio trainings and workbooks are for you personally. Please don't pass them on, publish or
        copy them.</p>

      <h2>8 · Your responsibility and your health</h2>
      <p>You take part at your own responsibility and can pause or stop at any time. Please tell me beforehand if
        there may be health reasons against intensive breathwork. These include pregnancy, cardiovascular
        conditions, epilepsy, retinal detachment, severe psychiatric conditions and recent surgery. When in doubt,
        please check with a doctor first.</p>

      <h2>9 · Confidentiality</h2>
      <p>What you share with me in our work together stays with me. In groups, this goes for everyone: what
        others share stays in the group. Legal obligations and situations in which someone is in serious danger
        are exempt from this.</p>

      <h2>10 · Ending early</h2>
      <p>A journey ends after the agreed time, you don't need to cancel it. Statutory rights to terminate remain
        in place for both of us.</p>

      <h2>11 · Liability</h2>
      <p>I am fully liable for intent and gross negligence and for harm to life, body or health. In
        cases of slight negligence, I am otherwise only liable if I breach an essential contractual obligation, and
        then only for damage that is typical and foreseeable for this kind of contract. Essential obligations are
        those you may rely on because the contract could not be properly carried out without them. Mandatory
        statutory liability remains unaffected.</p>

      <h2>12 · Final provisions</h2>
      <p>German law applies. If you live in another country, you keep the protection given to you by the mandatory
        consumer rules there. Should any provision be invalid, the rest stays in force.</p>
    </div>"""))

# ── 404 ──────────────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="404.html", lang="de", heim="index.html", geschwister=FUSS_DE, mitte=True,
    titel="Seite nicht gefunden | Lilly Stradner",
    beschreibung="Diese Seite gibt es nicht (mehr). Zurück zur Startseite von Lilly Stradner.",
    marke="Fehler 404", ueberschrift="Hier ist nichts.",
    inhalt="""    <div class="spalte" style="margin-inline:auto">
      <p>Die Seite, die Du suchst, gibt es nicht oder nicht mehr.
        Vielleicht ein Tippfehler in der Adresse?</p>
      <p><a class="zurueck" href="index.html">Zur Startseite</a></p>
    </div>"""))


for s in SEITEN:
    (W / s["datei"]).write_text(seite(**s), encoding="utf-8")
    print(f"  {s['datei']}")

print(f"\n{len(SEITEN)} Seiten erzeugt.")
