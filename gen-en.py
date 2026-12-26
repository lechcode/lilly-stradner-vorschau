#!/usr/bin/env python3
"""
Erzeugt en.html aus index.html.

Warum generiert: So ist strukturelle Gleichwertigkeit der beiden Sprach-
fassungen garantiert (I6). Jede Ersetzung wird hart geprueft — fehlt eine,
bricht das Skript ab, statt eine halb uebersetzte Seite zu schreiben.

Runde 2 (25.09.2026): komplett neu auf Lillys eigene Texte aus dem PDF
„Website Anpassungen". Das Gruppenmentoring (03b) gibt es laut Lilly NUR
auf Deutsch — alles zwischen <!--nur-de--> und <!--/nur-de--> faellt raus.

Nach jeder Aenderung an index.html erneut laufen lassen:
    python3 gen-en.py
"""
import sys
sys.exit("GESPERRT seit 27.12.2026: Die englischen Seiten sind jetzt eigene Dateien (en.html, about-me.html, …).\n"
         "Bitte dort direkt bearbeiten und danach python3 gen-seiten.py laufen lassen.")
import re
import sys
from pathlib import Path

W = Path(__file__).parent
quelle = (W / "index.html").read_text(encoding="utf-8")

# ── Baustein „Lass uns kennenlernen" (02.12.) ────────────────────────────
# Der Kennenlern-Ablauf soll überall exakt gleich aussehen. In index.html
# steht er nur als Platzhalter:
#     <!--baustein:kennenlernen-->  …  <!--/baustein:kennenlernen-->
# Dieses Skript schreibt den Text unten in JEDEN Platzhalter (index.html)
# und übersetzt ihn für en.html. Text ändern? Nur hier, dann gen-en.py laufen lassen.
BAUSTEIN_DE = """      <h3>Lass uns kennenlernen</h3>
      <p>Wenn Du neugierig geworden bist, starten wir ganz entspannt:</p>
      <ol class="schritte">
        <li><span class="schritt-nr" aria-hidden="true">1</span><b>Kurzer Check-in-Call (10 bis 20 Minuten)</b><span>Unverbindlich. Wo stehst Du, wo willst Du hin, und passt es grundsätzlich? Ein kleiner Vibe-Check.</span></li>
        <li><span class="schritt-nr" aria-hidden="true">2</span><b>Kostenlose Kennenlern-Session</b><span>Wenn es sich für uns beide stimmig anfühlt und Du offen für eine längere Begleitung bist, schauen wir in einem zweiten Termin genauer hin. Und Du erlebst meine Arbeit direkt im Körper.</span></li>
        <li><span class="schritt-nr" aria-hidden="true">3</span><b>Gemeinsame Entscheidung</b><span>Danach entscheiden wir gemeinsam, ob wir den Weg zusammen gehen. Ohne Druck.</span></li>
      </ol>
      <p class="schritte-zusatz">Du musst nichts vorbereiten und Dich nicht sofort entscheiden. Du darfst einfach kommen, wie Du bist. Ich rufe Dich per WhatsApp an. Wenn Dir Zoom oder Telegram lieber ist, sag mir einfach Bescheid.</p>
      <p><a class="knopf knopf-call" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Check-in-Call vereinbaren SVG</a></p>""".replace("SVG", '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
BAUSTEIN_EN = """      <h3>Let’s get to know each other</h3>
      <p>If you’re curious, we’ll start in a relaxed way:</p>
      <ol class="schritte">
        <li><span class="schritt-nr" aria-hidden="true">1</span><b>Short check-in call (10 to 20 minutes)</b><span>No strings attached. Where are you in life, where do you want to go, and are we a good fit for that journey? A little vibe check.</span></li>
        <li><span class="schritt-nr" aria-hidden="true">2</span><b>Free introductory session</b><span>If it feels right for both of us and you’re open to a longer journey, we take a closer look at everything in a second call, and you experience my work directly in your body.</span></li>
        <li><span class="schritt-nr" aria-hidden="true">3</span><b>Deciding together</b><span>Afterwards we decide together whether we walk this path together. No pressure at all.</span></li>
      </ol>
      <p class="schritte-zusatz">You don’t need to prepare anything or decide right away. You can just come as you are. I’ll call you on WhatsApp. If you prefer Zoom or Telegram, just let me know.</p>
      <p><a class="knopf knopf-call" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Book a check-in call SVG</a></p>""".replace("SVG", '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
_neu, _n = re.subn(r"(<!--baustein:kennenlernen-->\n).*?([ \t]*<!--/baustein:kennenlernen-->)",
                   lambda m: m.group(1) + BAUSTEIN_DE + "\n" + m.group(2), quelle, flags=re.S)
if _n < 2:
    sys.exit(f"ABBRUCH: erwartet mind. 2 Kennenlern-Bausteine in index.html, gefunden {_n}")
if _neu != quelle:
    (W / "index.html").write_text(_neu, encoding="utf-8")
    quelle = _neu

# ── Feste Links (01.12.) ─────────────────────────────────────────────────
# Alle Knoepfe zum kostenlosen Kennenlern-Call tragen data-calendly und genau
# diesen Link. Neuer Knopf zum Kennenlern-Call? data-calendly + diesen Link
# setzen. Aendert sich der Link, hier UND in index.html aendern.
CALENDLY = "https://calendly.com/lillystradner/check-in-call"
_cal = re.findall(r"<a\b[^>]*\bdata-calendly\b[^>]*>", quelle)
_falsch = [t for t in _cal if f'href="{CALENDLY}"' not in t]
if not _cal or _falsch:
    sys.exit("ABBRUCH: Kennenlern-Knoepfe ohne den Calendly-Link gefunden:\n  " + "\n  ".join(_falsch or ["(keiner mit data-calendly)"]))

# Nur-deutsche Bloecke heraustrennen (inkl. Menuepunkt 03b)
s, n = re.subn(r"<!--nur-de-->.*?<!--/nur-de-->\n?", "", quelle, flags=re.S)
if n < 2:
    sys.exit(f"ABBRUCH: erwartet mind. 2 nur-de-Bloecke, gefunden {n}")

# Nur-englische Bloecke (20.11.): stehen in index.html als HTML-Kommentar
#   <!--nur-en ... nur-en-->  und werden hier sichtbar gemacht.
s, n_en = re.subn(r"[ \t]*<!--nur-en\n(.*?)\n[ \t]*nur-en-->\n?", lambda m: m.group(1) + "\n", s, flags=re.S)

# Kommen mehrfach vor — ueberall ersetzen (mind. einmal muss es sie geben).
ALLE = [
    ('<h2>Von tiefem Selbsthass zu echter Selbstannahme.</h2>', '<h2>From deep self-hatred to true self-acceptance.</h2>'),
    ('alt="Lilly sitzt mit Schmuck und Blumen auf einem roten Tuch, hinter ihr sitzen zwei Frauen mit unkenntlich gemachten Gesichtern."', 'alt="Lilly sitting on a red cloth with jewellery and flowers, two women with blurred faces sitting behind her."'),
    ('alt="Ein steinerner Torbogen, durch den die Sonne scheint."', 'alt="A stone archway with the sun shining through."'),
    ('<h2>Bist Du bereit, durchs Portal zu gehen?</h2>', '<h2>Are you ready to step through the portal?</h2>'),
    ('alt="Ein Tisch mit aufgeklapptem Laptop und ein Stuhl vor einer offenen Balkontür, draußen Felder und Berge."', 'alt="A table with an open laptop and a chair in front of an open balcony door, fields and mountains outside."'),
    ('alt="Lilly sitzt bei Sonnenuntergang im Meer und hält das Gesicht ins Licht."', 'alt="Lilly sitting in the sea at sunset, face turned towards the light."'),
    ('alt="Lilly steht barfuß in einem grünen See zwischen Bäumen."', 'alt="Lilly standing barefoot in a green lake between trees."'),
    ('alt="Lilly steht in einem großen Festivalzelt vor vielen Menschen, die auf Matten liegen."', 'alt="Lilly standing in a large festival tent in front of many people lying on mats."'),
    ('alt="Lilly in einer Yogahaltung in einem hellen Raum vor großen Fenstern."', 'alt="Lilly in a yoga pose in a bright room in front of large windows."'),
    ('alt="Laptop mit einer Online-Gruppensession, viele Teilnehmende in kleinen Kacheln."', 'alt="Laptop showing an online group session with many participants in small tiles."'),
    ('alt="Viele Menschen sitzen auf Matten in einer großen, hellen Halle."', 'alt="Many people sitting on mats in a large, bright hall."'),
    ('alt="Lilly begleitet eine Person, die auf einer Matte liegt, mit ihren Händen."', 'alt="Lilly supporting a person lying on a mat with her hands."'),
    ('alt="Füße im Kreis um eine Mitte aus Kerzen am Boden."', 'alt="Feet in a circle around a centre of candles on the floor."'),
    ('alt="Hände halten Tassen mit Kakao im Kreis, in lila Licht."', 'alt="Hands holding cups of cacao in a circle, in purple light."'),
    ('alt="Ein Altar aus orangen und roten Blüten mit einer Kerze in der Mitte."', 'alt="An altar of orange and red flowers with a candle in the middle."'),
    ('content="Lilly Stradner, traumainformierte somatische Prozessbegleitung. Für eine gesunde, liebevolle Beziehung zu Dir selbst und Deinem Körper. Mit somatischer Arbeit und Breathwork, online und vor Ort. Unverbindlicher Check-in-Call."', 'content="Lilly Stradner, trauma-informed somatic process facilitation. For a healthy, loving relationship with yourself and your body. With somatic work and breathwork, online and in person. Free, no-strings check-in call."'),
    ('<figcaption>Ich, ungefähr bei einer 2</figcaption>', '<figcaption>Me at around a 2</figcaption>'),
    ('<figcaption>Ich heute: meist zwischen einer 9&nbsp;und&nbsp;10</figcaption>', '<figcaption>Me today: mostly between a 9&nbsp;and&nbsp;a&nbsp;10</figcaption>'),
    ('<span>Tippe auf ein Feld, um zu erfahren, worum es darin geht.</span>', '<span>Tap a field to find out what it is about.</span>'),
    ('<span class="mini-vor">Meine Methode:</span>', '<span class="mini-vor">My method:</span>'),
    ('<span>03</span> Online-Angebote</a>', '<span>03</span> Online offers</a>'),
    ('<span>04</span> Offline-Angebote</a>', '<span>04</span> Offline offers</a>'),
    ('<span>06</span> Akuthilfe</a>', '<span>06</span> Immediate help</a>'),
    ('aria-label="Weiter zu Über mich"', 'aria-label="Continue to About me"'),
    ('aria-label="Weiter zu Meine Arbeit"', 'aria-label="Continue to My work"'),
    # „Lass uns kennenlernen“ (20.11.): unter „Meine Arbeit“ und nach der 1:1-Begleitung
    (BAUSTEIN_DE, BAUSTEIN_EN),
    # Kopfleiste/schwebender Knopf: kurz, sonst passt DE/EN rechts nicht mehr (20.11.)
    ('<a class="kennenlernen" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Unverbindlich kennenlernen</a>',
     '<a class="kennenlernen" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Let’s get to know each other</a>'),
    ('aria-label="Kapitel"', 'aria-label="Chapters"'),
]

# (deutsch, englisch) — der Reihe nach angewendet, jede muss vorkommen.
PAARE = [
    ('<h4>Somatische Arbeit</h4>', '<h4>Somatic work</h4>'),
    ('<h4>Warum beides zusammen?</h4>', '<h4>Why both together?</h4>'),
    ('<p><strong>Das verändert mein Leben komplett.</strong> Mit der Kraft des Atems gehe ich noch tiefer, durch generationale Traumata und Schichten, die älter sind als meine eigene Geschichte.</p>',
     '<p><strong>This changes my life completely</strong>, and with the power of the breath I go even deeper through generational trauma and layers that are older than my own story.</p>'),
    ('<p class="einladung">Mehr als alles andere lade ich dazu ein, diese Arbeit einfach mal auszuprobieren, denn sie will <em>erfahren</em> werden, nicht verstanden. Aber für die, die mehr wissen wollen, hier die Essenz:</p>',
     '<p class="einladung">More than anything, I invite you to just give this work a try, because it wants to be <em>experienced</em>, not understood. But for those who want to know more, here is the essence:</p>'),
    ('<p>Heute lernen Dein Körper und Dein Nervensystem nicht über mehr Argumente, sondern <strong>über neue Erfahrungen</strong>. Genau hier setzen wir an. Über Empfindungen, Fühlen, Bewegung, Atem und Stimme schaffen wir <strong>neue Erfahrungen von Sicherheit</strong>, die Dein System nach und nach abspeichert.</p>',
     '<p>Today your body and your nervous system don’t learn through more arguments, but <strong>through new experiences</strong>. That is exactly where we start. Through sensation, feeling, movement, breath and voice we create <strong>new experiences of safety</strong> that your system recognizes, bit by bit.</p>'),
    ('<p>Unsere Atemmuster spiegeln die Prägungen unseres Nervensystems. <b>Wir begrenzen uns, indem wir unseren Atem begrenzen.</b> Darf der Atem wieder frei fließen, kommt auch in Bewegung, was lange festgehalten wurde.</p>',
     '<p>Our breathing patterns mirror the imprints of our nervous system. <b>We limit ourselves by limiting our breath.</b> When the breath is allowed to flow freely again, whatever has been held on to for a long time starts to move as well.</p>'),
    ('<p>In der Atemarbeit beschreibt man, dass sich dabei der Zustand verändert: vom alltäglichen Denken (Beta-Wellen) hin zu tieferen Zuständen (Alpha und Theta), in denen der Zugang zu Gefühlen, Bildern und Erinnerungen leichter wird.</p>',
     '<p>In breathwork, this is described as a shift in state: from everyday thinking (beta waves) into deeper states (alpha and theta), where feelings, images and memories become easier to access.</p>'),
    ('<p>Der Atem ist eine der wenigen Körperfunktionen, die von allein laufen und die wir gleichzeitig bewusst lenken können. <strong>Eine Brücke zwischen Bewusstem und Unbewusstem</strong>, zwischen Körper, Geist und Seele. In vielen Traditionen gilt er als der älteste Lehrer, den es gibt: <em>the Spirit of the Breath</em>.</p>',
     '<p>The breath is one of the few body functions that run on their own and that we can also steer consciously. <strong>A bridge between the conscious and the unconscious</strong>, between body, mind and soul. In many traditions it is seen as the oldest teacher there is: <em>the Spirit of the Breath</em>.</p>'),
    ('<p><strong>Die somatische Arbeit baut das Fundament</strong>, die Sicherheit im Körper. <strong>Der Atem öffnet die Tür</strong> zu dem, was darunter liegt.</p>',
     '<p><strong>Somatic work builds the foundation</strong>, the safety in the body. <strong>The breath opens the door</strong> to what lies underneath.</p>'),
    ('<p class="schluss">Die Intelligenz des Körpers und die Kraft des Atems: <b>Spirit of Body and Breath.</b></p>',
     '<p class="schluss">The intelligence of the body and the power of the breath: <b>Spirit of Body and Breath.</b></p>'),
    ('<p class="hinweis">Diese Form der Atemarbeit passt nicht in jede Lebensphase, zum Beispiel nicht in der Schwangerschaft oder bei bestimmten Herz-Kreislauf-Themen. Mögliche Kontraindikationen klären wir vorher gemeinsam ab.</p>',
     '<p class="hinweis">This form of breathwork doesn’t suit every phase of life, for example not during pregnancy or with certain cardiovascular conditions. We will check possible contraindications together beforehand.</p>'),
    ('<p>Hier atmest Du verbunden, <strong>ohne Pause zwischen Ein- und Ausatmen</strong>: durch die Nase ein, tief in den Bauch, hoch in die Brust und durch den Mund wieder aus. Wie eine Welle, in einem fließenden Kreis.<br>Klingt simpel, ist es auch, zugleich aber äußerst kraftvoll.</p>',
     '<p>It is the technique of breathing in a connected way, <strong>with no pause between inhale and exhale</strong>: in through the nose, deep into the belly, up into the chest and out through the mouth. Like a wave, in a flowing circle.<br>Sounds simple, and it is, but it is also incredibly powerful.</p>'),
    ('<p>Möglich macht das die <b>Neuroplastizität</b>, die Fähigkeit des Nervensystems, sich durch Erfahrung zu verändern. Du kannst es Dir vorstellen, als würden wir Deine Festplatte updaten. Durch Wiederholung, in Deinem Tempo, und mit Strategien für Deinen Alltag. Wir trainieren die Kapazität Deines Nervensystems wie einen Muskel, damit Du halten und integrieren kannst, was Du früher unterdrücken oder verdrängen musstest. So darf Dein Körper Stück für Stück lernen, dass er sicher ist, mit allem, was ist.</p>',
     '<p>This is called <b>neuroplasticity</b>, the nervous system’s ability to adapt through experience. You can picture it as updating your hard drive. Through repetition, at your own pace, and with strategies for your everyday life. We train your nervous system’s capacity like a muscle, to hold and integrate the things you once had to suppress or repress. This way your body can learn, bit by bit, that it is safe, with everything that is.</p>'),
    ('<p class="betont">Das ist kein Fehler, sondern <strong>Körperintelligenz</strong>: Jedes Muster hatte einmal einen guten Grund, Dein Überleben. Dein Körper hält Dich sicher.</p>',
     '<p class="betont">This is not a flaw, it is <strong>your body’s intelligence</strong>: every pattern once had a good reason, your survival. Your body keeps you safe.</p>'),
    ('<p>Genauso prüft Dein Nervensystem ständig, ob Du sicher bist. Man nennt das <b>Neurozeption</b>. Sie läuft schneller, als Du denken kannst, und ist geprägt von allem, was Du erlebt hast, und bewertet nicht objektiv.<br>Daraus entstehen Muster, die wie von einer unbewussten Festplatte abgespielt werden. Darum kannst Du etwas wissen und trotzdem anders handeln oder fühlen. Deine unbewusste Festplatte hat die Führung.</p>',
     '<p>In the same way, your nervous system is constantly scanning whether you are safe or not. This is called <b>neuroception</b>. It runs faster than you can think, it is shaped by everything you have experienced, and it does not judge objectively.<br>This creates patterns that play as if from an unconscious hard drive. That is why you can know something and still act or feel differently. Your subconscious hard drive has the lead.</p>'),
    ('<p>Seitdem gestalte ich mein Leben aus dieser gesunden Beziehung zu mir und meinem Körper heraus und kann manchmal kaum glauben, wie viel Fülle dadurch entsteht.</p>',
     '<p>Since then I have been shaping my life from this healthy relationship with myself and my body, and sometimes I can hardly believe how much abundance it brings.</p>'),
    # ── Kopf ─────────────────────────────────────────────────────────────
    ('<html lang="de">', '<html lang="en">'),
    ('<title>Lilly Stradner | Traumainformierte somatische Prozessbegleitung &amp; Breathwork</title>',
     '<title>Lilly Stradner | Trauma-informed somatic process facilitation &amp; breathwork</title>'),
    ('<meta property="og:locale" content="de_DE">', '<meta property="og:locale" content="en_GB">'),
    ('<meta property="og:url" content="https://lillystradner.de/">',
     '<meta property="og:url" content="https://lillystradner.de/en.html">'),
    ('<link rel="canonical" href="https://lillystradner.de/">',
     '<link rel="canonical" href="https://lillystradner.de/en.html">'),

    ('<a class="skip" href="#inhalt">Zum Inhalt springen</a>',
     '<a class="skip" href="#inhalt">Skip to content</a>'),
    ('    <span>Menü</span>', '    <span>Menu</span>'),
    ('<nav class="sprache" aria-label="Sprache wählen">',
     '<nav class="sprache" aria-label="Choose language">'),
    ('<a href="index.html" aria-current="true" hreflang="de">',
     '<a href="index.html" hreflang="de">'),
    ('<a href="en.html" hreflang="en">',
     '<a href="en.html" aria-current="true" hreflang="en">'),

    # ── Seitenreiter + Menue ─────────────────────────────────────────────
    ('data-titel="Über mich"><span class="sr">Über mich</span>',
     'data-titel="About me"><span class="sr">About me</span>'),
    ('data-titel="Meine Arbeit"><span class="sr">Meine Arbeit</span>',
     'data-titel="My work"><span class="sr">My work</span>'),
    ('data-titel="Online-Angebote"><span class="sr">Online-Angebote</span>',
     'data-titel="Online offers"><span class="sr">Online offers</span>'),
    ('data-titel="Online-Community"><span class="sr">Online-Community</span>',
     'data-titel="Online community"><span class="sr">Online community</span>'),
    ('data-titel="Offline &amp; Kooperationen"><span class="sr">Offline &amp; Kooperationen</span>',
     'data-titel="In person &amp; collaborations"><span class="sr">In person &amp; collaborations</span>'),
    ('data-titel="Kontakt"><span class="sr">Kontakt</span>',
     'data-titel="Contact"><span class="sr">Contact</span>'),
    ('<span>01</span> Über mich und meine Geschichte</a>',
     '<span>01</span> About me and my story</a>'),
    ('<span>02</span> Meine Arbeit</a>', '<span>02</span> My work</a>'),
    ('<span>3a</span> 1:1-Begleitung</a>', '<span>3a</span> 1:1 journey</a>'),
    ('<span>3b</span> Gruppenmentoring</a>', '<span>3b</span> Group journey</a>'),
    ('<span>2a</span> Thema Essen und Körper</a>',
     '<span>2a</span> Food &amp; Body</a>'),
    ('<span>4a</span> Gruppenangebote &amp; Kooperationen</a>', '<span>4a</span> Group offerings &amp; collaborations</a>'),
    ('<span>4b</span> 1:1-Sessions</a>', '<span>4b</span> 1:1 sessions</a>'),
    ('<span>05</span> Kontakt &amp; Check-in-Call</a>', '<span>05</span> Contact &amp; check-in call</a>'),

    # ── Hero ─────────────────────────────────────────────────────────────
    ('alt="Lilly vor zehn Jahren in einer Höhle: weißes Shirt, Haare hochgesteckt, vorsichtiges Lächeln."',
     'alt="Lilly ten years ago in a cave: white T-shirt, hair tied up, a cautious smile."'),
    ('alt="Lilly heute lachend vor einer roten Wand: gemustertes Top, tätowierter Arm, offenes Lächeln."',
     'alt="Lilly today, laughing in front of a red wall: patterned top, tattooed arm, an open smile."'),
    ('<h1>Transformation ist möglich.</h1>', '<h1>Transformation is possible.</h1>'),
    ('<p class="zeile">Traumainformierte somatische Prozessbegleitung &amp; Breathwork</p>',
     '<p class="zeile">Trauma-informed somatic process facilitation &amp; breathwork</p>'),
    ('<p class="kern">Jahrelang habe ich mich und meinen Körper gehasst. Heute weiß ich:<br> <em>Wir waren nie das wirkliche Problem.</em></p>',
     '<p class="kern">For years I hated myself and my body. Today I know:<br> <em>we were never the real problem.</em></p>'),
    ('Online- und später Offline-Räume haben mich genau da rausgeholt. Deshalb ist es heute meine Mission, Dich ebenso <strong>zurück zu Dir</strong> zu begleiten: in eine tiefe, liebevolle Verbindung mit Dir und Deinem Körper, in der Du Dich <strong>sicher fühlst und Dir vertraust</strong>. Denn das ist das Fundament, von dem aus alles andere wachsen kann.',
     'Online and later in-person spaces pulled me right out of that. That’s why today it’s my mission to guide you <strong>back to yourself</strong> as well: into a deep, loving connection with yourself and your body, where you <strong>feel safe and trust yourself</strong>. Because that’s the foundation everything else can grow from.'),

    # ── 01 · Über mich ───────────────────────────────────────────────────
    ('<p class="marke">01 · Über mich und meine Geschichte</p>',
     '<p class="marke">01 · About me and my story</p>'),
    ('<strong>Kurz vorweg:</strong> In diesem Kapitel spreche ich offen über Essstörung, Suizidgedanken und sexuelle Gewalt. Wenn Dir das gerade zu nah geht, springe hier gern direkt zu <a href="#arbeit">meiner Arbeit</a>.',
     '<strong>Before you read on:</strong> in this chapter I speak openly about an eating disorder, suicidal thoughts and sexual violence. If that feels too close right now, feel free to skip straight to <a href="#arbeit">my work</a>.'),
    ('Stell Dir vor, Du wächst in einer augenscheinlich „ganz normalen Familie“ auf.',
     'Imagine growing up in a totally “normal” family.'),
    ('<p>Haus, Garten, Schule, Urlaub.<br>Doch trotzdem <strong>hasst Du Dich selbst abgrundtief</strong>, seitdem Du denken kannst.<br>Du kannst nicht anders, als ständig zu essen, <strong>schämst Dich für Deinen Körper</strong> und verstehst einfach nicht, warum Du so viel schlimmer bist als alle anderen.</p>',
     '<p>House, garden, school, holidays.<br>And yet you have <strong>hated yourself to the core</strong> for as long as you can remember.<br>You cannot help overeating all the time, you are <strong>ashamed of your body</strong> and you simply don’t understand why you are so much worse than everyone else.</p>'),
    ('<p>Trotz einer eigentlich schönen Kindheit hat schon immer „irgendetwas mit mir nicht gestimmt“. Fressanfälle. Mein Gewicht. Die Angst, aufzufallen. Depressive Phasen und Zeiten, in denen ich mir selbst weh tue und nicht mehr leben will. Drogen, emotionale Abhängigkeiten und der Zwang, mich selbst immer weiter zu optimieren.<br>Das alles <strong>unter dem Deckmantel einer Essstörung</strong>, für die ich mich selbst verurteile.</p>',
     '<p>Although I had a lovely childhood, “something was always wrong with me”. Binge eating. My weight. Being different, not fitting in. Depressive phases and times in which I hurt myself and didn’t want to live anymore. Drugs, emotional dependencies and the need to optimize myself.<br>All of it <strong>under the cover of an eating disorder</strong> I judge myself for.</p>'),
    ('<blockquote>„Wenn ich es endlich hinkriegen würde, diszipliniert und dünn zu sein, dann wäre alles gut.“</blockquote>',
     '<blockquote>“If I could finally manage to be disciplined and skinny, everything would be fine.”</blockquote>'),
    ('<p><strong>Eine der größten Lügen</strong>, die uns unsere Gesellschaft erzählt und die auch ich mir lange erzählt habe:<br><span class="rot-satz">Ich habe über 50 kg abgenommen und war trotzdem nicht glücklich.</span></p>',
     '<p><strong>One of the biggest lies</strong> our society tells us. And one I told myself for a long time as well:<br><span class="rot-satz">I lost over 50 kg and still was not happy.</span></p>'),
    ('<p class="markiert">Heute weiß ich: Ob Betäubung, Kontrolle, Rückzug oder Ablenkung, egal, zu welcher Überlebensstrategie wir greifen, es sind <strong>intelligente Mechanismen unseres Systems</strong>, die uns helfen zu überleben.</p>',
     '<p class="markiert">Today I know: dissociation, control, escape or distraction, whichever survival strategy we choose, they are <strong>intelligent mechanisms of our system</strong> that help us survive.</p>'),
    ('alt="Lilly mit grünen Haarspitzen, ein Weinglas und eine Zigarette in der Hand."',
     'alt="Lilly with green-tipped hair, holding a glass of wine and a cigarette."'),
    ('<span>Fressanfälle, Alkohol &amp; Zigaretten</span>', '<span>Binge-eating, alcohol &amp; cigarettes</span>'),
    ('alt="Lilly in Lederjacke, Augen geschlossen, Zunge herausgestreckt, eine Zigarette zwischen den Fingern."',
     'alt="Lilly in a leather jacket, eyes closed, tongue out, a cigarette between her fingers."'),
    ('<span>Drogen &amp; Depression</span>', '<span>Drugs &amp; depression</span>'),
    ('alt="Spiegel-Selfie: Lilly sehr schlank in schwarzem Mantel und Stiefeln."',
     'alt="Mirror selfie: Lilly very thin in a black coat and boots."'),
    ('<span>Hungern, Sport &amp; Karriere</span>', '<span>Starving, sport &amp; career</span>'),
    ('alt="Lilly im Krankenhausbett, mit Zugang an der Hand."',
     'alt="Lilly in a hospital bed with an IV cannula in her hand."'),
    ('<span>Hautstraffung &amp; Selbstoptimierung</span>', '<span>Skin-tightening surgery &amp; self-optimization</span>'),
    ('<p>All das bedeutet nicht, dass mit uns etwas nicht stimmt, sondern dass wir <strong>hinschauen dürfen</strong>, was dahinter eigentlich unsere Aufmerksamkeit braucht.</p>',
     '<p>None of this means something is wrong with us. It means we are <strong>allowed to look</strong> at what’s behind and needs our attention.</p>'),
    ('<p>Das muss ich allerdings erst schmerzhaft lernen.<br><strong>Mein Kartenhaus bricht in sich zusammen</strong>, als mein Papa, die einzig wirklich sichere Person in meinem Leben, viel zu früh aus dem Nichts stirbt. †</p>',
     '<p>I had to learn that the painful way.<br><strong>My house of cards collapses</strong> when my dad, the only person that felt safe to me until then, dies far too early out of nowhere. †</p>'),
    ('<p>Doch gleichzeitig bricht in diesem schlimmsten Schmerz auch etwas auf.<br>Tief unter dieser Trauer beginnt ein Anteil zu rufen: <strong>„Hier steckt noch mehr dahinter.“</strong><br>Zunächst ganz leise, doch ich folge ihm.</p>',
     '<p>And yet, in this worst pain, something also breaks open.<br>Deep beneath the grief, a part of me begins to call: <strong>“There is more to this.”</strong><br>Very quietly at first, but I follow it.</p>'),
    ('<p><strong>Ich beginne, mich selbst kennenzulernen</strong>, zu spüren. Reisen, Coachings, Energiearbeit, eine Yogaausbildung, mein erstes Praktikum im Coaching-Bereich.</p>',
     '<p><strong>I begin to get to know myself</strong>. I begin to feel, to travel, to explore. I do my first coachings, energy work, a yoga teacher training. My first internship with a coaching business.</p>'),
    ('<p>Vieles ändert sich zum Positiven. Schnell sogar.<br>Doch gleichzeitig spüre ich: Irgendetwas sitzt da noch. <strong>Ich nehme mich immer noch nicht ganz an.</strong></p>',
     '<p>A lot changes for the better. Quickly, even.<br>But at the same time I sense: something is still stuck inside me. <strong>I am still not fully accepting myself.</strong></p>'),
    ('<blockquote>„Ich weiß, ich bin gut genug, nur warum fühle ich es nicht?!“</blockquote>',
     '<blockquote>“I know I am worthy, so why do I still not feel good enough?!”</blockquote>'),
    ('<p>Deshalb entscheide ich mich für eine Ausbildung zur traumainformierten Embodiment-Coachin.<br>Und tatsächlich: Nach fünf Wochen täglicher Körperarbeit mit mir selbst offenbart sich mir <strong>das letzte große Puzzleteil</strong>.</p>',
     '<p>I decide to do a trauma-informed embodiment coach training.<br>And indeed: after five weeks of daily bodywork with myself, <strong>the last big piece of the puzzle</strong> reveals itself.</p>'),
    ('<p><strong>Nach über 20 Jahren erinnere ich mich daran, dass ein Mann mich im Alter von fünf Jahren vergewaltigt hat.</strong></p>',
     '<p><strong>After more than 20 years, I remember that a man raped me when I was five years old.</strong></p>'),
    ('<p>Zunächst Schock, Zweifel, Unsicherheit.<br>Und dennoch die tiefe Gewissheit: <strong>Jetzt macht auf einmal alles Sinn.</strong></p>',
     '<p>At first shock, doubt, uncertainty.<br>And yet a deep certainty: <strong>suddenly everything makes sense.</strong></p>'),
    ('<p>Ich nehme mich der Aufgabe an, suche mir erneut Unterstützung, lerne, darüber zu sprechen, mich zu zeigen und zu fühlen, was da ist, ohne wegzulaufen.</p>',
     '<p>I take on the task. I look for support again. I learn to talk about it, to show myself and to feel what is there, without running away.</p>'),
    ('<p>Schritt für Schritt. Und heute weiß ich, auch in schwierigen Zeiten, tief in mir: <strong class="glut-text">Ich darf liebevoll zu mir selbst bleiben.</strong> Ich habe einen tief verankerten Selbstwert und bin dankbar für meinen Körper. Denn seit ich weiß, was mir passiert ist, weiß ich mit jeder Zelle: Alles, was mein Körper getan hat und heute tut, hat einen Grund. Und es ist okay.</p>',
     '<p>Step by step. And today I know, even in difficult times, deep inside: <strong class="glut-text">I am allowed to stay loving towards myself.</strong> I have a deeply rooted sense of self-worth and I am grateful for my body. Because since I know what happened to me, I know with every cell: everything my body has done and does today has a reason. And it’s okay.</p>'),
    ('<p>Außerdem habe ich verstanden, dass mir die Vergewaltigung vor allem eins genommen hat: <strong>echte Verbindung</strong>.<br>Wahrhaftig gesehen und gefühlt zu werden, war für mein System lebensgefährlich geworden. Ich hatte eine Mauer gebaut, um Menschen immer auf sicherem Abstand zu halten. Ich war nie wirklich ich selbst.</p>',
     '<p>I have also understood that the biggest thing the rape took from me was <strong>real connection</strong>.<br>Being truly seen and felt had become life-threatening for my system. I had built this wall to keep people always at a safe distance. I was never really myself.</p>'),
    ('<p>Dieser Kernangst stelle ich mich in meinem Breathwork Teacher Training vor Ort und lerne:</p>',
     '<p>I face this core fear in my in-person breathwork teacher training and learn:</p>'),
    ('<p class="satz-gross">Gesehen werden kann heute sicher sein.</p>',
     '<p class="satz-gross">Being seen and true connection can be safe today.</p>'),
    ('<p>Heute glaube ich fest daran, dass in unseren tiefsten Schmerzen oft auch unsere größten Geschenke liegen. Und dass genau das <strong>der Sinn des Lebens</strong> ist: uns selbst zu erforschen, uns weiterzuentwickeln, die Schichten unserer Prägungen abzulegen und die Essenz unserer Seele auf diesen Planeten zu bringen.</p>\n      <p>Daraus ist meine Mission entstanden: auch Dich zurück in Deine eigene Wahrheit zu begleiten.</p>',
     '<p>Today I truly believe that our deepest pain often holds our greatest gifts. And that this is <strong>the purpose of life</strong>: exploring ourselves, growing, shedding the layers of conditioning and bringing our soul’s essence to this planet.</p>\n      <p>This is where my mission was born: to guide you back into your own truth as well.</p>'),
    ('<p>Du siehst, neben verschiedenen Ausbildungen prägt mich vor allem meine eigene Erfahrung.<br>Und genau darum geht es auch in meiner Arbeit: Vor allem begleite ich Dich und halte <strong>Raum für Deine eigene Selbsterfahrung</strong> und Dein Erforschen.</p>',
     '<p>You see: besides various trainings, what shapes me most is my own experience.<br>And that is exactly what my work is all about: above all, I guide and <strong>hold space for your own self-experience</strong> and exploration.</p>'),
    ('<p><strong>Und damit vorab eins klar ist:</strong> <strong>Du musst nichts Schlimmes erlebt haben, um hier richtig zu sein.</strong> Es reicht, wenn Du mit etwas unzufrieden bist und es verändern willst.</p>',
     '<p><strong>And let’s make one thing clear:</strong> <strong>you don’t have to have been through something terrible.</strong> If you are not happy with yourself or how things are and you want to change it, this work is right for you.</p>'),
    ('<p>„Nicht schlimm genug“ gibt es bei mir nicht, bzw. das schauen wir uns dann liebevoll in der gemeinsamen Arbeit an. Du hast es immer verdient, Dein Leben erfüllt zu leben. ;)</p>',
     '<p>“Not bad enough” does not exist with me, or rather, that is something we will look at lovingly in our work together. You always deserve to live your life fulfilled. ;)</p>'),

    # ── 02 · Meine Arbeit ────────────────────────────────────────────────
    ('<p class="marke">02 · Meine Arbeit</p>', '<p class="marke">02 · My work</p>'),
    ('<li class="l1">Körper &amp; Nervensystem</li>', '<li class="l1">Body &amp; nervous system</li>'),
    ('<li class="l2">Somatische Aufarbeitung</li>', '<li class="l2">Somatic processing</li>'),
    ('<li class="l3">Systembewusstsein</li>', '<li class="l3">Systemic awareness</li>'),
    ('<p class="gross">Genau das ist das Ziel meiner Arbeit.</p>',
     '<p class="gross">That is exactly the goal of my work.</p>'),
    ('<h3>Wie machen wir das?</h3>', '<h3>How do we get there?</h3>'),
    ('<p>Meine Arbeit ist <strong>kein klassisches Coaching, sondern eine Prozessbegleitung</strong>. Das bedeutet, in unseren gemeinsamen Räumen geht es darum, <strong>Referenzerfahrungen für Dein System</strong> zu kreieren, durch die Du lernst, dass heute neue Wege möglich sind.<br>Diese neuen Wege gilt es dann in realistischen Schritten auch im Alltag zu üben und umzusetzen, sodass Du Dir Stück für Stück eine neue Realität schaffen kannst.</p>',
     '<p>My work is <strong>not classic coaching but process facilitation</strong>. In our sessions we create <strong>reference experiences for your system</strong> through which you learn that new ways are possible today.<br>You then practise these new ways in realistic steps in everyday life, so that bit by bit you can create a new reality for yourself.</p>'),
    ('<p class="markiert">Alles darf da sein und gefühlt werden, sodass es sich integrieren kann und seine unterbewusste Macht verliert.</p>',
     '<p class="markiert">Everything is allowed to be there and to be felt, so that it can integrate and lose its unconscious power over us.</p>'),
    ('<p><strong>Du bist genau richtig, wie Du bist</strong>, und von dort aus erforschen wir gemeinsam, was es braucht, um das auch zu fühlen und zu verkörpern. Ich halte Dir den Raum, teile mein Wissen und meine Erfahrung, wir begegnen uns <strong>auf Augenhöhe</strong>.</p>',
     '<p><strong>You are good just the way you are</strong>, and from there we explore together what is needed to feel and embody that. I hold the space for you, share my knowledge and experience, and <strong>we meet as equals</strong>.</p>'),
    ('<p>Ich arbeite <strong>traumainformiert</strong> und gerade im 1:1 sehr individuell. Wir schauen, was Du in Deiner Lebensrealität brauchst.<br>Und damit wir eine Richtung haben, habe ich <strong>meine eigene Methode entwickelt</strong>, „Spirit of Body and Breath“:</p>',
     '<p>I work in a <strong>trauma-informed</strong> way and, especially 1:1, very individually. We look at what you need in the reality of your life.<br>And to give us some sort of direction, <strong>I’ve created my own method</strong> “Spirit of Body and Breath”:</p>'),
    ('aria-label="Modell Spirit of Body and Breath: drei sich überlappende Kreise"',
     'aria-label="Spirit of Body and Breath model: three overlapping circles"'),
    ('<tspan x="140" dy="0">Körper &amp;</tspan><tspan x="140" dy="1.2em">Nervensystem</tspan>',
     '<tspan x="140" dy="-.6em">Body &amp;</tspan><tspan x="140" dy="1.2em">nervous</tspan><tspan x="140" dy="1.2em">system</tspan>'),
    ('<tspan x="460" dy="0">Somatische</tspan><tspan x="460" dy="1.2em">Aufarbeitung</tspan>',
     '<tspan x="460" dy="0">Somatic</tspan><tspan x="460" dy="1.2em">processing</tspan>'),
    ('<tspan x="300" dy="0">System-</tspan><tspan x="300" dy="1.2em">bewusstsein</tspan>',
     '<tspan x="300" dy="0">Systemic</tspan><tspan x="300" dy="1.2em">awareness</tspan>'),
    ('<tspan x="300" dy="0">Frieden mit</tspan><tspan x="300" dy="1.25em">Deiner Geschichte</tspan>',
     '<tspan x="300" dy="0">Peace with</tspan><tspan x="300" dy="1.25em">your story</tspan>'),
    ('<tspan x="200" dy="0">Du in unserer</tspan><tspan x="200" dy="1.25em">heutigen Welt</tspan>',
     '<tspan x="200" dy="0">You in</tspan><tspan x="200" dy="1.25em">today’s world</tspan>'),
    ('<tspan x="400" dy="0">Deine</tspan><tspan x="400" dy="1.25em">Aufgabe hier</tspan>',
     '<tspan x="400" dy="0">Your purpose</tspan><tspan x="400" dy="1.25em">here</tspan>'),
    ('<tspan x="300" dy="0">Sicherheit &amp;</tspan><tspan x="300" dy="1.25em">Selbstwert</tspan>',
     '<tspan x="300" dy="0">Safety &amp;</tspan><tspan x="300" dy="1.25em">self-worth</tspan>'),
    ('<p class="methode-leer">Wähle ein Feld im Modell.</p>', '<p class="methode-leer">Choose a field in the model.</p>'),
    ('<h4>Körper &amp; Nervensystem</h4>', '<h4>Body &amp; nervous system</h4>'),
    ('<p>Das Fundament besteht darin, überhaupt erstmal <strong>wieder eine Verbindung zu Deinem Körper aufzubauen</strong>, und wenn Du einen Zyklus hast, auch zu ihm. Du lernst ihn wieder zu spüren und zuzuhören. Außerdem geht es darum, <strong>Dein Nervensystem zu verstehen</strong>. Du lernst zu erkennen, wo Du mit Deinem Nervensystem gerade stehst, und Dich darin zu navigieren. Dabei geht es nicht darum, immer ruhig zu sein. Regulation heißt, flexibel zu sein und Dir zu geben, was Du gerade wirklich brauchst. Dadurch brauchen wir es mit der Zeit immer weniger, zu ungesunden Mechanismen zu greifen. Wir lernen, unseren Körper anzunehmen, mit all seinen Wegen, uns zu schützen.</p>',
     '<p>The foundation is to <strong>rebuild a connection with your body</strong> in the first place, and if you have a cycle, with your cycle too. You learn to feel it again and to listen to it. It is also about <strong>understanding your nervous system</strong>. You learn to recognise in which states you are and how to navigate them. This is not about always being calm. Regulation means being flexible and giving yourself what you truly need in the moment. Over time, we then need to reach for unhealthy mechanisms less and less. We learn to accept our bodies and all their ways of protecting us.</p>'),
    ('<h4>Frieden mit Deiner Geschichte</h4>', '<h4>Peace with your story</h4>'),
    ('<p>Durch die Rückverbindung zu Deinem Körper und die somatische Aufarbeitung Deiner Geschichte kannst Du ein tiefes Vertrauen aufbauen, dass Du Dich halten und navigieren kannst. <strong>Nichts von dem, was Dir passiert ist, ist Deine Schuld.</strong> Und doch übernimmst Du heute die Verantwortung dafür und lernst daraus. Du würdigst, was Du erlebt hast und welchen Schmerz es Dir bereitet hat, und lässt Dich gleichzeitig nicht mehr davon definieren.</p>',
     '<p>Through reconnecting with your body and somatically processing your story, you can build a deep trust that you can hold and navigate yourself. <strong>None of what happened to you is your fault.</strong> And yet you take responsibility for it now and learn from it. You acknowledge what you’ve experienced and the pain it caused, and at the same time you don’t let it define you anymore.</p>'),
    ('<h4>Somatische Aufarbeitung</h4>', '<h4>Somatic processing</h4>'),
    ('<p>Hier schauen wir uns <strong>Deine Geschichte und Themen</strong> an. Deine Verletzungen und Prägungen aus der Kindheit, Deine heutigen Trigger, Bindungsmuster &amp; Co. Wir lernen, alles zu spüren, zu halten und zu integrieren, sodass es seine unterbewusste Macht verliert. Besonders gern arbeite ich mit somatischer Anteilearbeit, Arbeit mit dem inneren Kind und Schattenarbeit, genauso wie mit dem verbundenen Atem. Dazu gehört die Arbeit mit unterdrückten Emotionen, Energien, Deiner Stimme, Chakren und vielem mehr. Immer entsprechend Deiner Wünsche und Bedürfnisse.</p>',
     '<p>Here we look at <strong>your story and your topics</strong>. Your wounds and imprints from childhood, your triggers today, your belief systems, attachment patterns and so on. We learn to feel, hold and integrate the things that come up, so they lose their unconscious power over us. I especially love working with somatic part-, inner child- and shadow-work just as much as with Conscious Connected Breathwork. That includes working with suppressed emotions, energies, your voice, chakras and much more. Always according to your wishes and needs.</p>'),
    ('<h4>Deine Aufgabe hier</h4>', '<h4>Your purpose here</h4>'),
    ('<p>Durch die somatische Aufarbeitung und das Systembewusstsein kannst Du eine tiefe Verbindung zu Deinem Warum aufbauen. Denn in den Erfahrungen und Schmerzen, die wir als Menschen in unserer heutigen Welt machen, liegen oft auch <strong>Leidenschaft und Potenzial</strong>. Wenn wir anschauen, was uns geprägt hat und was es uns geschenkt hat, finden wir oft zu dem, wer wir wirklich sind und warum wir hier sind.</p>',
     '<p>Through somatic processing and systemic awareness, you can build a deep connection to your why. Because the experiences and pain we go through as humans in today’s world often hold <strong>passion and potential</strong> too. When we look at what shaped us and what it gifted us, we often find our way to who we truly are and why we are here.</p>'),
    ('<h4>Systembewusstsein</h4>', '<h4>Systemic awareness</h4>'),
    ('<p>Wir sind eben nicht einfach nur wir, sondern Wesen, die ihr Leben lang in Systemen geprägt werden. Familiensysteme, Schulsysteme, Arbeitskontexte, gesellschaftliche Systeme wie Kapitalismus, Patriarchat, Neokolonialismus, Klassismus, soziale Normen, Medien, Politik und viele mehr. All diese wirken tagtäglich auf uns und werden das auch weiterhin tun. Wie sehr, sieht man zum Beispiel daran, wie wenig Platz unser Zyklus in einer Welt hat, die von uns erwartet, jeden Tag gleich zu funktionieren. Nur wenn wir lernen, all dies zu erkennen, sind wir dem <strong>nicht mehr machtlos ausgeliefert</strong>.</p>',
     '<p>We are not simply “us” as individuals, we are also beings who have been shaped by many systems we live in from the start of our lives. Family systems, school systems, work contexts, societal systems like capitalism, patriarchy, neocolonialism, classism, social norms, media, politics and many more. All of these affect us every day and will keep doing so. You can see how much, for example, in how little space our cycle has in a world that expects us to function the same way every day. Only when we learn to recognise all of this are we <strong>no longer powerless</strong> in the face of it.</p>'),
    ('<h4>Du in unserer heutigen Welt</h4>', '<h4>You in today’s world</h4>'),
    ('<p>Durch die Rückverbindung zu Deinem Körper und das Systembewusstsein verändert sich, wie Du Dich in unserer heutigen Welt bewegst: Anstatt im Funktionieren und im Überlebensmodus festzustecken, lernst Du, <strong>Dich und Deinen Körper in den Systemen, die Dich prägen, zu halten und zu navigieren</strong>. Wir leben nicht im luftleeren Raum, sondern dürfen lernen, mit der Welt um uns herum umzugehen.</p>',
     '<p>Through reconnecting with your body and systemic awareness, the way you move through today’s world changes: instead of being stuck in functioning and survival mode, you learn to <strong>hold yourself and your body and navigate within the systems that shape you</strong>. We are not just beings in blank space, but beings who need to know how to cope with the world around us.</p>'),
    ('<h4>Sicherheit &amp; Selbstwert</h4>', '<h4>Inner safety &amp; self-worth</h4>'),
    ('<p>Das Ziel: Du in Deiner <strong>unantastbaren Verbindung zu Dir</strong>. Auch wenn nicht immer alles Friede, Freude, Eierkuchen sein wird: Du weißt, Du kannst Dich liebevoll halten und begleiten. Du liebst Dich, fühlst Dich sicher in Dir und baust Dir von hier aus Dein ganz eigenes Leben. Im Frieden mit Dir selbst.</p>',
     '<p>The goal: you, in your <strong>untouchable connection with yourself</strong>. Even if life will not always be sunshine and rainbows: you know you can lovingly hold and navigate yourself. You love yourself, you feel safe in yourself and you build your very own life from this. At peace with yourself.</p>'),
    ('<h2>Vom Verstand in den Körper.<br>In die Verkörperung.</h2>',
     '<h2>From the mind into the body.<br>Into embodiment.</h2>'),
    ('<p>Oft wissen wir schon so viel. Doch <strong>Transformation geschieht, wenn wir lernen, es wirklich im Hier und Jetzt zu leben.</strong><br>Unseren wundervollen Kopf nehmen wir natürlich trotzdem mit, genauso wie alles, was sich jenseits von Worten zeigt, wenn Du dafür offen bist.</p>',
     '<p>We often know so much already. But <strong>the transformation happens when we learn to actually live it in the present moment.</strong><br>Of course we bring along our beautiful mind on the journey as well, just like anything beyond words, if you’re open to it.</p>'),
    ('<summary><b>Für die Nerds</b> Somatische Arbeit &amp; Breathwork erklärt</summary>',
     '<summary><b>For the nerds</b> Somatic work &amp; Conscious Connected Breathwork explained</summary>'),
    # Fuer die Nerds (Lillys Text vom 19.11.) als ein Block
    ('<p><b>Soma</b> kommt aus dem Griechischen und bedeutet Körper. Somatische Arbeit ist <strong>Arbeit mit und über den Körper</strong>. Dein Körper kommuniziert 24/7 mit Dir, und diese Verbindung dürfen wir wieder aufbauen.</p>',
     '<p><b>Soma</b> comes from Greek and means body. Somatic work is <strong>work with and through the body</strong>. Your body communicates with you 24/7, and we can rebuild this connection.</p>'),
    # „Mein Weg“ (Lilly 20.11.)
    ('    <div class="werdegang reveal" id="werdegang">\n      <div class="lese">\n        <h3>Mein Weg</h3>\n        <p class="weg-einleitung">Seit Anfang 2024 begleite ich Menschen und halte Räume. Das hat mich auf meinem Weg zu dieser Arbeit geprägt:</p>\n        <ul class="weg-liste">\n          <li><b>Coachings und Kurse für meine eigene Entwicklung</b><span>Lernen, vor allem über Erfahrung. Denn jeder Weg beginnt bei uns selbst.</span></li>\n          <li><b>Studium Internationale Beziehungen, Hochschule Rhein-Waal</b><span>Ein tiefes Verständnis dafür, wie sehr uns die Systeme prägen, in denen wir leben.</span></li>\n          <li><b>Reisen in andere Länder und Kulturen</b><span>Die Erfahrung, dass Leben auch ganz anders gehen kann, als wir es im Westen gewohnt sind.</span></li>\n          <li><b>Praktikum als Coachin und Beraterin bei Soul Food, Jackie Freitag</b><span>Erste Erfahrungen als Begleitung, selbst begleitet und im Team.</span></li>\n          <li><b>200 Stunden Multi-Style Yoga und Yin Yoga, Bhagsu Yoga Institute, Indien</b><span>Der Beginn meiner tiefen Reise in den Körper.</span></li>\n          <li><b>Reiki Grad 1, 2a und 2b, Bhagsu Yoga Institute, Indien</b><span>Die energetische und spirituelle Ebene.</span></li>\n          <li class="betont"><b>Ausbildung zur traumainformierten Embodiment-Coachin, Soma Akademie (online)</b><span>Ganzheitliche somatische Arbeit, fundiertes Wissen über das Nervensystem und das Halten von Online-Räumen.</span></li>\n          <li class="betont"><b>Conscious Connected Breathwork Facilitator, Evolution of Breath (300 Stunden, vor Ort in Indien)</b><span>Räume, Sessions und Begleitungen vor Ort halten. Die Kraft des Atems.</span></li>\n        </ul>\n        <p class="weg-schluss">Durch all das ist meine Arbeit heute kein typisches Coaching, sondern eine Reise zurück zu Dir.</p>\n      </div>\n    </div>',
     '    <div class="werdegang reveal" id="werdegang">\n      <div class="lese">\n        <h3>My path</h3>\n        <p class="weg-einleitung">Since early 2024 I have been guiding people and holding space. This is what shaped me on the way to my work:</p>\n        <ul class="weg-liste">\n          <li><b>Various coachings and courses for my own growth</b><span>Learning, above all through experience. Because every path starts with ourselves.</span></li>\n          <li><b>Studies in International Relations, Rhine-Waal University of Applied Sciences</b><span>A deep understanding of how much we are shaped by the systems we live in.</span></li>\n          <li><b>Travelling to other countries and cultures</b><span>Experiencing that life can work completely differently from what we are used to in our part of the world.</span></li>\n          <li><b>Internship as a coach and consultant at Soul Food, Jackie Freitag</b><span>First experiences of coaching others, being coached myself and working in a team.</span></li>\n          <li><b>200 hours of Multi-Style Yoga and Yin Yoga, Bhagsu Yoga Institute, India</b><span>The start of my deep journey into the body.</span></li>\n          <li><b>Reiki levels 1, 2a and 2b, Bhagsu Yoga Institute, India</b><span>The energetic and spiritual level.</span></li>\n          <li class="betont"><b>Training as a <strong>trauma-informed</strong> embodiment coach, Soma Akademie (online)</b><span>Holistic somatic work, solid knowledge of the nervous system and holding online spaces.</span></li>\n          <li class="betont"><b>Conscious Connected Breathwork Facilitator, Evolution of Breath (300 hours, in person in India)</b><span>Holding spaces, sessions and journeys in person. The power of the breath.</span></li>\n        </ul>\n        <p class="weg-schluss">Through all of this, my work today isn’t typical coaching, but a journey back to yourself.</p>\n      </div>\n    </div>'),
    # Link unter „Lass uns kennenlernen“ in „Meine Arbeit“

    # ── 03 · Online-Begleitungen ─────────────────────────────────────────
    ('<p class="marke">03 · Online-Angebote</p>', '<p class="marke">03 · Online offers</p>'),
    ('<p class="marke">03a · 1:1&#8209;Prozessbegleitung</p>', '<p class="marke">03a · 1:1 somatic process journey</p>'),
    ('alt="Laptop mit laufender Online-Session, daneben eine brennende Kerze."',
     'alt="Laptop with an online session running, a lit candle beside it."'),

    # ── 04 · Community ───────────────────────────────────────────────────
    ('<p class="marke">03c · Online-Community</p>', '<p class="marke">03c · Online community</p>'),

    # ── 04 · Offline: steht seit 20.11. getrennt auf Deutsch (nur-de) und Englisch (nur-en) in index.html

    # ── Hilfe ────────────────────────────────────────────────────────────

    # ── Kontakt ──────────────────────────────────────────────────────────
    ('<p class="marke">05 · Kontakt &amp; Check-in-Call</p>',
     '<p class="marke">05 · Contact &amp; check-in call</p>'),
    ('<p class="lese reveal kontakt-einleitung">Für Anfragen zu <strong>Offline-Sessions</strong>, <strong>Kooperationen</strong> und alle anderen <strong>Fragen</strong> kannst Du mir hier direkt eine Nachricht schicken.</p>',
     '<p class="lese reveal kontakt-einleitung">For <strong>in-person sessions</strong>, <strong>collaborations</strong> or any other <strong>questions</strong>, you can send me a message right here.</p>'),
    ('<label for="name">Wie heißt Du?</label>', '<label for="name">What is your name?</label>'),
    ('<label for="email">Deine E-Mail-Adresse</label>', '<label for="email">Your email address</label>'),
    ('<label for="thema">Worum geht es?</label>', '<label for="thema">What is it about?</label>'),
    ('placeholder="Offline-Session, Kooperation, sonstige Frage …"', 'placeholder="In-person session, collaboration, other question …"'),
    ('<label for="nachricht">Magst Du kurz sagen, was Dich herführt? <span class="freiwillig">freiwillig</span></label>',
     '<label for="nachricht">Would you like to say briefly what brings you here? <span class="freiwillig">optional</span></label>'),
    ('placeholder="Ein Satz reicht. Oder lass es leer, wir sprechen ja."',
     'placeholder="One sentence is enough. Or leave it empty, we’ll talk anyway."'),
    ('        Bitte leer lassen <input type="text" name="botcheck" tabindex="-1" autocomplete="off">',
     '        Please leave empty <input type="text" name="botcheck" tabindex="-1" autocomplete="off">'),
    ('        Abschicken', '        Send'),
    ('Lieber direkt per E-Mail? <a href="mailto:kontakt.lillystradner@gmail.com">', 'Prefer email? <a href="mailto:kontakt.lillystradner@gmail.com">'),
    ('Du interessierst Dich für eine <strong>langfristige Begleitung</strong>? Dann buch Dir hier gern einen ersten <strong>Check-in-Call</strong>.',
     'Interested in a <strong>longer journey</strong> together? Then feel free to book a first <strong>check-in call</strong> here.'),

    # ── Fuss ─────────────────────────────────────────────────────────────
    ('<nav class="fuss-links" aria-label="Rechtliches">', '<nav class="fuss-links" aria-label="Legal">'),
    ("""        <a href="impressum.html">Impressum</a>
        <a href="agb.html">AGB</a>
        <a href="datenschutz.html">Datenschutz</a>
        <a href="en.html">English version</a>""",
     """        <a href="impressum-en.html">Legal notice</a>
        <a href="agb-en.html">Terms</a>
        <a href="datenschutz-en.html">Privacy</a>
        <a href="index.html">Deutsche Fassung</a>"""),
    ("""    <p class="handschrift">Handgebaut in Landsberg am Lech. Keine Cookies, keine Tracker,
      Schriften liegen auf diesem Server.</p>""",
     """    <p class="handschrift">Handmade in Landsberg am Lech, Germany. No cookies, no trackers,
      fonts served from this server.</p>"""),
]

fehlend = []
for de, en in ALLE:
    if de not in s:
        fehlend.append(de[:80])
    s = s.replace(de, en)
for de, en in PAARE:
    if de not in s:
        fehlend.append(de[:80])
        continue
    s = s.replace(de, en, 1)

if fehlend:
    print("ABBRUCH — diese Vorlagen wurden in index.html nicht gefunden:\n", file=sys.stderr)
    for f in fehlend:
        print("  ·", f.replace("\n", " ⏎ "), file=sys.stderr)
    sys.exit(1)

(W / "en.html").write_text(s, encoding="utf-8")

# Gegenprobe: sichtbarer Text darf keine deutschen Restwoerter mehr enthalten.
sichtbar = re.sub(r"<!--.*?-->", "", s, flags=re.S)
sichtbar = re.sub(r"<(script|style)\b.*?</\1>", "", sichtbar, flags=re.S)
sichtbar = re.sub(r"<[^>]+>", " ", sichtbar)
VERDAECHTIG = ["ich ", "und ", "nicht ", "über ", "für ", "mich", "dich ",
               "Körper", "Arbeit", "Menschen", "wir ", "dass "]
treffer = sorted({w for w in VERDAECHTIG if w in sichtbar})
print(f"en.html geschrieben · {len(s)} Zeichen · {len(PAARE) + len(ALLE)} Ersetzungen")
if treffer:
    print("⚠ moeglicher deutscher Resttext:", treffer)
    for w in treffer:
        i = sichtbar.find(w)
        print("   …", " ".join(sichtbar[max(0, i-60):i+40].split()))
else:
    print("✓ kein deutscher Resttext im sichtbaren Bereich")
