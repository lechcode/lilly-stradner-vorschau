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
<meta property="og:image" content="{VORSCHAU}assets/og.jpg">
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

      <h2>Umsetzung der Website</h2>
      <p>Gestaltung und Umsetzung: Schönbach &amp; Storz GbR, Landsberg am Lech.</p>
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

      <h2>Website</h2>
      <p>Design and build: Schönbach &amp; Storz GbR, Landsberg am Lech, Germany.</p>
    </div>"""))

# ── Datenschutz DE ───────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="datenschutz.html", lang="de", heim="index.html", geschwister=FUSS_DE,
    titel="Datenschutz | Lilly Stradner",
    beschreibung="Datenschutzerklärung: Diese Website setzt keine Cookies und kein Tracking ein und verarbeitet nur, was Du selbst über die Formulare schickst.",
    marke="Rechtliches", ueberschrift="Datenschutz",
    inhalt=f"""    <div class="spalte">
      <h2>Kurz gesagt</h2>
      <p>Diese Website setzt <strong>keine Cookies</strong> und bindet <strong>kein Tracking</strong> ein.
        Die Schriften liegen auf demselben Server wie die Seite, beim Besuch entsteht also keine
        Verbindung zu Google oder anderen Anbietern. Verarbeitet wird nur, was Du selbst über eines der
        Formulare schickst. Für das Kontaktformular, die Anmeldung zur Community und die Wartelisten nutze ich Dienste von Google (mehr dazu unten).</p>

      <h2>Verantwortliche</h2>
      <p>Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, E-Mail <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>.</p>

      <h2>Hosting</h2>
      <p>Diese Seite wird bei <strong>GitHub Pages</strong> gehostet (GitHub Inc., 88 Colin P Kelly Jr
        Street, San Francisco, CA 94107, USA). Beim Abruf werden technisch notwendige Server-Logdaten
        verarbeitet: IP-Adresse, Datum und Uhrzeit, aufgerufene Datei, Browser und Betriebssystem.
        Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO — unser berechtigtes Interesse an einer sicher
        und zuverlässig ausgelieferten Website. Für die Übermittlung in die USA stützt sich GitHub auf
        die EU-Standardvertragsklauseln.</p>

      <h2>Kontaktformular</h2>
      <p>Wenn du das Formular nutzt, werden Name, E-Mail-Adresse, Betreff und Nachricht an Lilly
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

      <h2>Besondere Kategorien personenbezogener Daten</h2>
      <p>Bitte schreib uns im Kontaktformular <strong>keine Gesundheitsdaten</strong> — also nichts über
        Diagnosen, Behandlungen oder Ähnliches. Für alles Persönliche ist das vertrauliche Gespräch
        der richtige Ort, nicht das Kontaktformular.</p>
      <p>Bei der Anmeldung zur Community bestätigst Du, dass keiner der gesundheitlichen Hinweise auf Dich
        zutrifft oder dass Du Deine Teilnahme ärztlich abgeklärt hast. Weitere Angaben zu Deiner Gesundheit
        frage ich dort nicht ab. Diese Bestätigung verarbeite ich nur mit Deiner ausdrücklichen Einwilligung
        (Art. 9 Abs. 2 lit. a DSGVO).</p>

      <h2>Deine Rechte</h2>
      <ul>
        <li>Auskunft über die zu dir gespeicherten Daten (Art. 15 DSGVO)</li>
        <li>Berichtigung unrichtiger Daten (Art. 16 DSGVO)</li>
        <li>Löschung (Art. 17 DSGVO)</li>
        <li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
        <li>Datenübertragbarkeit (Art. 20 DSGVO)</li>
        <li>Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21 DSGVO)</li>
      </ul>
      <p>Eine Nachricht an <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a> genügt. Außerdem kannst du dich bei einer
        Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO).</p>

      <h2>Keine automatisierte Entscheidungsfindung</h2>
      <p>Es findet kein Profiling und keine automatisierte Entscheidungsfindung statt.</p>
    </div>"""))

# ── Datenschutz EN ───────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="datenschutz-en.html", lang="en", heim="en.html", geschwister=FUSS_EN,
    titel="Privacy | Lilly Stradner",
    beschreibung="Privacy policy: this site sets no cookies and uses no tracking, and processes only what you send through the forms yourself.",
    marke="Legal", ueberschrift="Privacy",
    inhalt=f"""    <div class="spalte">
      <h2>In short</h2>
      <p>This website sets <strong>no cookies</strong> and uses <strong>no tracking</strong>. The fonts
        are served from the same server as the page, so visiting it makes no connection to Google or any
        other provider. The only data processed is what you send through one of the forms yourself. For
        the contact form, signing up to the community and the waiting lists, I use services provided by Google (see below).</p>

      <h2>Controller</h2>
      <p>Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, Germany, email <a href="mailto:kontakt.lillystradner@gmail.com">kontakt.lillystradner@gmail.com</a>.</p>

      <h2>Hosting</h2>
      <p>This site is hosted on <strong>GitHub Pages</strong> (GitHub Inc., 88 Colin P Kelly Jr Street,
        San Francisco, CA 94107, USA). Technically necessary server logs are processed when the page is
        requested: IP address, date and time, file requested, browser and operating system. The legal
        basis is Art. 6(1)(f) GDPR — our legitimate interest in delivering the site securely and
        reliably. GitHub relies on the EU standard contractual clauses for transfers to the USA.</p>

      <h2>Contact form</h2>
      <p>If you use the form, your name, email address, subject and message are forwarded to Lilly.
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

      <h2>Special categories of personal data</h2>
      <p>Please do <strong>not</strong> send health data through the contact form — no diagnoses,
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
    inhalt=f"""    <div class="offen"><strong>Diese Seite ist ein Gerüst, noch kein fertiges Dokument.</strong>
      Struktur und die Punkte, auf die es ankommt, stehen. Vor der Veröffentlichung sollte eine
      Anwältin oder ein Anwalt darüberschauen — besonders über Widerruf und Haftung. Sobald Lilly
      digitale Inhalte wirklich verkauft, kommt eine Widerrufsbelehrung dazu.</div>
    <div class="spalte">
      <h2>1 · Geltungsbereich</h2>
      <p>Diese Bedingungen gelten für alle Begleitungen, Sessions, Gruppenangebote und digitalen
        Inhalte von Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen.</p>

      <h2>2 · Was diese Arbeit ist — und was nicht</h2>
      <p>Die Begleitung ist eine somatische Prozessbegleitung. Sie ist <strong>keine Heilbehandlung,
        keine Psychotherapie und kein Ersatz für ärztliche oder psychotherapeutische Hilfe</strong>.
        Es wird keine Diagnose gestellt und keine Heilung versprochen.</p>
      <p>Bei akuten psychischen Krisen, akuten Essstörungen oder behandlungsbedürftigen Erkrankungen
        ist ärztliche oder psychotherapeutische Behandlung der richtige Weg. Lilly darf eine
        Begleitung ablehnen oder beenden, wenn sie den Eindruck hat, dass etwas anderes gebraucht wird.</p>

      <h2>3 · Zustandekommen</h2>
      <p>Eine Zusammenarbeit kommt zustande, wenn beide Seiten sie ausdrücklich bestätigen — in der
        Regel nach dem kostenlosen Kennenlerngespräch. Die Darstellung der Angebote auf dieser Website
        ist noch kein bindendes Angebot.</p>

      <h2>4 · Preise und Zahlung</h2>
      <p>{L('Preise, Fälligkeit und Zahlungsweise ergänzen')}</p>

      <h2>5 · Termine und Absagen</h2>
      <p>{L('Absagefrist festlegen — üblich sind 24 oder 48 Stunden')}</p>

      <h2>6 · Digitale Inhalte</h2>
      <p>Aufnahmen und Kurse sind ausschließlich für den persönlichen Gebrauch bestimmt. Sie dürfen
        nicht weitergegeben, öffentlich gezeigt oder vervielfältigt werden.</p>
      <p>{L('Widerrufsbelehrung für digitale Inhalte ergänzen, sobald ein Verkauf stattfindet')}</p>

      <h2>7 · Mitwirkung und Eigenverantwortung</h2>
      <p>Die Teilnahme geschieht in eigener Verantwortung. Bitte gib vorab Bescheid, wenn gesundheitliche
        Gründe gegen intensive Atemarbeit sprechen könnten — dazu zählen unter anderem Schwangerschaft,
        Herz-Kreislauf-Erkrankungen, Epilepsie, Netzhautablösung, schwere psychische Erkrankungen und
        Operationen in jüngerer Zeit. Im Zweifel bitte vorher ärztlich abklären.</p>

      <h2>8 · Vertraulichkeit</h2>
      <p>Alles, was in einer Begleitung besprochen wird, bleibt vertraulich. Das gilt für beide Seiten
        und auch für Gruppenangebote.</p>

      <h2>9 · Haftung</h2>
      <p>Die Haftung für leicht fahrlässige Pflichtverletzungen ist ausgeschlossen, soweit dadurch nicht
        wesentliche Vertragspflichten, Leben, Körper oder Gesundheit betroffen sind.</p>

      <h2>10 · Schlussbestimmungen</h2>
      <p>Es gilt deutsches Recht. Sollte eine Bestimmung unwirksam sein, bleibt der Rest wirksam.</p>
    </div>"""))

# ── AGB EN ───────────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="agb-en.html", lang="en", heim="en.html", geschwister=FUSS_EN,
    titel="Terms | Lilly Stradner",
    beschreibung="Terms and conditions for Lilly Stradner's sessions, group offerings and digital content.",
    marke="Legal", ueberschrift="Terms and conditions",
    inhalt=f"""    <div class="offen"><strong>This page is a framework, not a finished document.</strong>
      The structure and the points that matter are in place. A lawyer should review it before the site
      goes live — particularly the cancellation and liability sections. A right-of-withdrawal notice
      will be added once Lilly actually sells digital content.</div>
    <div class="spalte">
      <h2>1 · Scope</h2>
      <p>These terms apply to all sessions, group offerings and digital content provided by
        Lilly Stradner, c/o Impressumservice Dein-Impressum, Stettiner Str. 41, 35410 Hungen, Germany.</p>

      <h2>2 · What this work is — and what it is not</h2>
      <p>This is somatic process facilitation. It is <strong>not medical treatment, not psychotherapy
        and no substitute for medical or psychotherapeutic care</strong>. No diagnosis is made and no
        cure is promised.</p>
      <p>In acute psychological crises, acute eating disorders or conditions requiring treatment,
        medical or psychotherapeutic care is the right path. Lilly may decline or end a collaboration
        if she feels something else is needed.</p>

      <h2>3 · Formation of contract</h2>
      <p>A collaboration begins once both sides confirm it explicitly, usually after the free
        introductory call. The presentation of offerings on this website is not yet a binding offer.</p>

      <h2>4 · Prices and payment</h2>
      <p>{L('add prices, due dates and payment methods')}</p>

      <h2>5 · Appointments and cancellations</h2>
      <p>{L('set a cancellation window — 24 or 48 hours is common')}</p>

      <h2>6 · Digital content</h2>
      <p>Recordings and courses are for personal use only. They may not be shared, shown publicly or
        reproduced.</p>
      <p>{L('add the right-of-withdrawal notice for digital content once sales begin')}</p>

      <h2>7 · Your own responsibility</h2>
      <p>Participation is at your own responsibility. Please tell Lilly in advance if there may be
        health reasons against intensive breathwork — these include pregnancy, cardiovascular
        conditions, epilepsy, retinal detachment, severe psychiatric conditions and recent surgery.
        When in doubt, please check with a doctor first.</p>

      <h2>8 · Confidentiality</h2>
      <p>Everything discussed stays confidential. This applies to both sides and to group settings.</p>

      <h2>9 · Liability</h2>
      <p>Liability for slightly negligent breaches of duty is excluded, unless material contractual
        obligations, life, body or health are affected.</p>

      <h2>10 · Final provisions</h2>
      <p>German law applies. Should any provision be invalid, the remainder stays in force.</p>
    </div>"""))

# ── 404 ──────────────────────────────────────────────────────────────────
SEITEN.append(dict(
    datei="404.html", lang="de", heim="index.html", geschwister=FUSS_DE, mitte=True,
    titel="Seite nicht gefunden | Lilly Stradner",
    beschreibung="Diese Seite gibt es nicht (mehr). Zurück zur Startseite von Lilly Stradner.",
    marke="Fehler 404", ueberschrift="Hier ist nichts.",
    inhalt="""    <div class="spalte" style="margin-inline:auto">
      <p>Die Seite, die du suchst, gibt es nicht — oder nicht mehr.
        Vielleicht ein Tippfehler in der Adresse?</p>
      <p><a class="zurueck" href="index.html">Zur Startseite</a></p>
    </div>"""))


for s in SEITEN:
    (W / s["datei"]).write_text(seite(**s), encoding="utf-8")
    print(f"  {s['datei']}")

print(f"\n{len(SEITEN)} Seiten erzeugt.")
