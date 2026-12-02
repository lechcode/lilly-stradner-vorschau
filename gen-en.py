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
      <p><a class="knopf knopf-call" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Check-in-Call vereinbaren SVG</a></p>""".replace("SVG", '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
BAUSTEIN_EN = """      <h3>Let’s get to know each other</h3>
      <p>If you’re curious, we’ll start in a relaxed way:</p>
      <ol class="schritte">
        <li><span class="schritt-nr" aria-hidden="true">1</span><b>Short check-in call (10 to 20 minutes)</b><span>No strings attached. Where are you in life, where do you want to go, and are we a good fit for that journey? A little vibe check.</span></li>
        <li><span class="schritt-nr" aria-hidden="true">2</span><b>Free introductory session</b><span>If it feels right for both of us and you’re open to a longer journey, we take a closer look at everything in a second call, and you experience my work directly in your body.</span></li>
        <li><span class="schritt-nr" aria-hidden="true">3</span><b>Deciding together</b><span>Afterwards we decide together whether we walk this path together. No pressure at all.</span></li>
      </ol>
      <p><a class="knopf knopf-call" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Book a check-in call SVG</a></p>""".replace("SVG", '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
_neu, _n = re.subn(r"(<!--baustein:kennenlernen-->\n).*?([ \t]*<!--/baustein:kennenlernen-->)",
                   lambda m: m.group(1) + BAUSTEIN_DE + "\n" + m.group(2), quelle, flags=re.S)
if _n < 3:
    sys.exit(f"ABBRUCH: erwartet mind. 3 Kennenlern-Bausteine in index.html, gefunden {_n}")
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
    # „Lass uns kennenlernen“ (20.11.): unter „Meine Arbeit“ und nach der 1:1-Begleitung
    (BAUSTEIN_DE, BAUSTEIN_EN),
    # Kopfleiste/schwebender Knopf: kurz, sonst passt DE/EN rechts nicht mehr (20.11.)
    ('<a class="kennenlernen" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Unverbindlich kennenlernen</a>',
     '<a class="kennenlernen" href="https://calendly.com/lillystradner/check-in-call" target="_blank" rel="noopener" data-calendly>Get to know me</a>'),
    ('aria-label="Kapitel"', 'aria-label="Chapters"'),
]

# (deutsch, englisch) — der Reihe nach angewendet, jede muss vorkommen.
PAARE = [
    # ── Kopf ─────────────────────────────────────────────────────────────
    ('<html lang="de">', '<html lang="en">'),
    ('<title>Somatische Prozessbegleitung &amp; Atemarbeit | Lilly Stradner</title>',
     '<title>Somatic process facilitation &amp; breathwork | Lilly Stradner</title>'),
    ('content="Lilly Stradner begleitet Menschen hin zu einer liebevollen Beziehung zu sich selbst und ihrem Körper — mit somatischer Arbeit, Nervensystemarbeit und Atemarbeit. Unverbindlicher Kennenlerncall."',
     'content="Lilly Stradner accompanies people towards a loving relationship with themselves and their body — through somatic work, nervous system work and breathwork. Free, no-strings introductory call."'),
    ('<meta property="og:description" content="Somatische Prozessbegleitung &amp; Atemarbeit. Transformation ist möglich.">',
     '<meta property="og:description" content="Somatic process facilitation &amp; breathwork. Transformation is possible.">'),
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
    ('data-titel="Online-Begleitungen"><span class="sr">Online-Begleitungen</span>',
     'data-titel="Online journeys"><span class="sr">Online journeys</span>'),
    ('data-titel="Online-Community"><span class="sr">Online-Community</span>',
     'data-titel="Online community"><span class="sr">Online community</span>'),
    ('data-titel="Offline &amp; Kooperationen"><span class="sr">Offline &amp; Kooperationen</span>',
     'data-titel="In person &amp; collaborations"><span class="sr">In person &amp; collaborations</span>'),
    ('data-titel="Kontakt"><span class="sr">Kontakt</span>',
     'data-titel="Contact"><span class="sr">Contact</span>'),
    ('<span>01</span> Über mich</a>', '<span>01</span> About me</a>'),
    ('<span>02</span> Meine Arbeit</a>', '<span>02</span> My work</a>'),
    ('<span>3a</span> 1:1-Begleitung</a>', '<span>3a</span> 1:1 journey</a>'),
    ('<span>3c</span> Gruppenmentoring</a>', '<span>3c</span> Group journey</a>'),
    ('<span>4a</span> Gruppenangebote &amp; Kooperationen</a>', '<span>4a</span> Group offerings &amp; collaborations</a>'),
    ('<span>4b</span> 1:1-Sessions</a>', '<span>4b</span> 1:1 sessions</a>'),
    ('<span>→</span> Kontakt &amp; Kennenlerncall</a>',
     '<span>→</span> Contact &amp; introductory call</a>'),

    # ── Hero ─────────────────────────────────────────────────────────────
    ('alt="Lilly vor zehn Jahren in einer Höhle: weißes Shirt, Haare hochgesteckt, vorsichtiges Lächeln."',
     'alt="Lilly ten years ago in a cave: white T-shirt, hair tied up, a cautious smile."'),
    ('alt="Lilly heute lachend vor einer roten Wand: gemustertes Top, tätowierter Arm, offenes Lächeln."',
     'alt="Lilly today, laughing in front of a red wall: patterned top, tattooed arm, an open smile."'),
    ('<h1>Transformation ist möglich.</h1>', '<h1>Transformation is possible.</h1>'),
    ('Und die Grundlage dafür:<br> eine gesunde Beziehung zu Dir selbst.',
     'And the foundation for it:<br> a healthy relationship with yourself.'),
    ('<p class="zeile">Somatische Prozessbegleitung &amp; Atemarbeit</p>',
     '<p class="zeile">Somatic process facilitation &amp; breathwork</p>'),
    ('<p class="kern">Jahrelang habe ich mich und meinen Körper gehasst. Heute weiß ich:<br> <em>Wir waren nie das wirkliche Problem!</em></p>',
     '<p class="kern">For years I hated myself and my body. Today I know:<br> <em>we were never the real problem!</em></p>'),
    ('Genau deshalb begleite ich Menschen hin zu einer liebevollen Beziehung zu sich selbst und ihrem Körper ~ damit von hier aus alles andere wachsen kann.',
     'That is exactly why today I guide people towards a loving relationship with themselves and their body ~ so that everything else can grow from there.'),
    ('        Erfahre mehr über mich und meine Arbeit\n', '        Learn more about me and my work\n'),

    # ── 01 · Über mich ───────────────────────────────────────────────────
    ('<p class="marke">01 — Über mich</p>', '<p class="marke">01 — About me</p>'),
    ('<strong>Kurz vorweg:</strong> In diesem Kapitel spreche ich offen über Essstörung, Suizidgedanken und sexuelle Gewalt. Wenn Dir das gerade zu nah geht, springe hier gern direkt zu <a href="#arbeit">meiner Arbeit</a>.',
     '<strong>Before you read on:</strong> in this chapter I speak openly about an eating disorder, suicidal thoughts and sexual violence. If that feels too close right now, feel free to skip straight to <a href="#arbeit">my work</a>.'),
    ('Stell Dir vor, Du wächst in einer augenscheinlich „ganz normalen Familie“ auf.',
     'Imagine growing up in a totally “normal” family.'),
    ('<p>Haus, Garten, Schule, Urlaub.<br>Doch trotzdem hasst Du Dich selbst abgrundtief, seitdem Du denken kannst.<br>Du kannst nicht anders, als ständig zu essen, schämst Dich für Deinen Körper und verstehst einfach nicht, warum Du so viel schlimmer bist als alle anderen.</p>',
     '<p>House, garden, school, holidays.<br>And yet you have hated yourself to the core for as long as you can remember.<br>You cannot help overeating all the time, you are ashamed of your body and you simply don’t understand why you are so much worse than everyone else.</p>'),
    ('<p>Trotz einer eigentlich schönen Kindheit hat schon immer „irgendetwas mit mir nicht gestimmt“. Fressanfälle. Mein Gewicht. Die Angst, aufzufallen. Depressive Phasen und Zeiten, in denen ich mir selbst weh tue und nicht mehr leben will. Drogen, emotionale Abhängigkeiten und der Zwang, mich selbst immer weiter zu optimieren.<br>Das alles unter dem Deckmantel einer Essstörung, für die ich mich selbst verurteile.</p>',
     '<p>Although I had a lovely childhood, “something was always wrong with me”. Binge eating. My weight. Being different, not fitting in. Depressive phases and times in which I hurt myself and didn’t want to live anymore. Drugs, emotional dependencies and the need to optimize myself.<br>All of it under the cover of an eating disorder I judge myself for.</p>'),
    ('<blockquote>„Wenn ich es endlich hinkriegen würde, diszipliniert und dünn zu sein, dann wäre alles gut.“</blockquote>',
     '<blockquote>“If I could finally manage to be disciplined and skinny, everything would be fine.”</blockquote>'),
    ('<p>Eine der größten Lügen, die uns unsere Gesellschaft erzählt und auch ich mir lange erzählt habe.<br><span class="beiseite">(Ich habe über 50 kg abgenommen und war trotzdem nicht glücklich. ;) )</span></p>',
     '<p>One of the biggest lies our society tells us. And one I told myself for a long time as well.<br><span class="beiseite">(I lost over 50 kg and still was not happy. ;) )</span></p>'),
    ('<p class="markiert">Heute weiß ich: Ob Betäubung, Kontrolle, Rückzug oder Ablenkung: Egal zu welcher Überlebensstrategie wir greifen, es sind intelligente Mechanismen von unserem System, die uns helfen, mit Dingen klarzukommen.</p>',
     '<p class="markiert">Today I know: dissociation, control, escape or distraction, whichever survival strategy we choose, they are intelligent mechanisms of our system that help us cope.</p>'),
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
    ('<figcaption>Egal welche Schutzstrategie: Am Ende ist es immer unser System, das einen Weg findet zu überleben.</figcaption>',
     '<figcaption>Whatever the coping mechanism: in the end it is always our system finding a way to survive.</figcaption>'),
    ('<p>All das bedeutet nicht, dass mit uns etwas nicht stimmt, sondern dass wir hinschauen dürfen, was dahinter eigentlich unsere Aufmerksamkeit braucht.</p>',
     '<p>None of this means something is wrong with us. It means we are allowed to look at what’s behind and needs our attention.</p>'),
    ('<p>Das musste ich allerdings erst schmerzhaft lernen.<br>Mein Kartenhaus bricht in sich zusammen, als mein Papa, die einzig wirklich sichere Person in meinem Leben, viel zu früh aus dem Nichts stirbt. †</p>',
     '<p>I had to learn that the painful way.<br>My house of cards collapses when my dad, the only person that felt safe to me until then, dies far too early out of nowhere. †</p>'),
    ('<p>Doch gleichzeitig bricht in diesem schlimmsten Schmerz auch etwas auf.<br>Tief unter dieser Trauer beginnt ein Anteil zu rufen: „Hier steckt noch mehr dahinter.“<br>Zunächst ganz leise, doch ich folge ihm.</p>',
     '<p>And yet, in this worst pain, something also breaks open.<br>Deep beneath the grief, a part of me begins to call: “There is more to this.”<br>Very quietly at first, but I follow it.</p>'),
    ('<p>Ich beginne, mich selbst kennenzulernen, zu spüren. Reise. Coachings, Energiearbeit, eine Yogaausbildung. Mein erstes Praktikum im Coaching-Bereich.</p>',
     '<p>I begin to get to know myself. I begin to feel, to travel, to explore. I do my first coachings, energy work, a yoga teacher training. My first internship with a coaching business.</p>'),
    ('<p>Vieles ändert sich zum Positiven. Schnell sogar.<br>Doch gleichzeitig spüre ich: Irgendetwas sitzt da noch. Ich nehme mich immer noch nicht ganz an.</p>',
     '<p>A lot changes for the better. Quickly, even.<br>But at the same time I sense: something is still stuck inside me. I am still not fully accepting myself.</p>'),
    ('<blockquote>„Ich weiß, ich bin gut genug, nur warum fühle ich es nicht?!“</blockquote>',
     '<blockquote>“I know I am worthy, so why do I still not feel good enough?!”</blockquote>'),
    ('<p>Deshalb entscheide ich mich für eine Ausbildung zur traumainformierten Embodiment-Coachin. Ich lerne alles über somatische Arbeit, das Nervensystem und darüber, Raum für andere und mich selbst zu halten.<br>Und tatsächlich: Nach fünf Wochen täglicher somatischer Arbeit mit mir selbst offenbart sich mir das letzte große Puzzleteil.</p>',
     '<p>I decide to do a trauma-informed embodiment coach training, learning all about somatic work, the nervous system and how to hold space for others and myself.<br>And indeed: after five weeks of daily self-experience in somatic work, the last big piece of the puzzle reveals itself.</p>'),
    ('<p>Nach über 20 Jahren erinnere ich mich daran, dass ein Mann mich im Alter von fünf Jahren vergewaltigt hat.</p>',
     '<p>After more than 20 years, I remember that a man raped me when I was five years old.</p>'),
    ('<p>Zunächst Schock, Zweifel, Unsicherheit.<br>Und dennoch die tiefe Gewissheit: Jetzt macht auf einmal alles Sinn.</p>',
     '<p>At first shock, doubt, uncertainty.<br>And yet a deep certainty: suddenly everything makes sense.</p>'),
    ('<p>Ich nehme mich der vermutlich lebenslangen Aufgabe an, dies aufzuarbeiten. Suche mir erneut Unterstützung. Lerne, darüber zu sprechen. Mich zu zeigen. Zu fühlen, was da ist, ohne wegzulaufen.</p>',
     '<p>I take on what is probably the lifelong task of working through this. I look for support again. I learn to talk about it. To show myself. To feel everything that there is.</p>'),
    ('<p>Mit Erfolg. Heute habe ich selbst in schwierigen Zeiten tief verinnerlicht, <strong class="glut-text">dass ich liebevoll zu mir selbst bleiben darf.</strong></p>\n      <p>Mein Leben aus dieser gesunden Beziehung zu mir und meinem Körper heraus zu gestalten, fühlt sich komplett anders an.</p>',
     '<p>With success. Today, even in difficult times, I have deeply taken in <strong class="glut-text">that I am allowed to stay loving towards myself.</strong></p><p>Growing my life from this healthy relationship to myself and my body will be completely different.</p>'),
    ('<p>Und mit dieser liebevollen Beziehung zu mir selbst verstehe ich, dass mir die Vergewaltigung vor allem eins genommen hat: echte Verbindung zu anderen Menschen.<br>Wahrhaftig gesehen und gefühlt zu werden, war für mein System lebensgefährlich geworden. Ich hatte eine Mauer gebaut, um Menschen immer auf sicherem Abstand zu halten.</p>',
     '<p>Within this process I understand that the biggest thing the rape took from me was real connection with other people.<br>Being truly seen and felt had become life-threatening for my system. I had built this wall to keep people always at a safe distance.</p>'),
    ('<p>Dieser Kernangst stelle ich mich in meinem Breathwork Teacher Training vor Ort und lerne:</p>',
     '<p>I face this core fear in my in-person breathwork teacher training and learn:</p>'),
    ('<p class="satz-gross">Gesehen werden kann heute sicher sein.</p>',
     '<p class="satz-gross">Being seen and true connection can be safe today.</p>'),
    ('<p>Das verändert mein Leben komplett. Mit der Kraft des Atems gehe ich noch tiefer, durch generationales Trauma und Schichten, die älter sind als meine eigene Geschichte.</p>\n      <p>Heute glaube ich fest daran, dass genau das der Sinn des Lebens ist: uns selbst zu erforschen, die Schichten unserer Prägungen abzulegen und die Essenz unserer Seele auf diesen Planeten zu bringen.</p>',
     '<p>This changes my life completely, and with the power of the breath I go even deeper through generational trauma and layers that are older than my own story.</p><p>Today I am a firm believer that this exploration of oneself, shedding the layers of conditioning and bringing our soul’s essence to this planet is the purpose of life.</p>'),
    ('<p>Du siehst, neben verschiedenen Ausbildungen prägt mich vor allem meine eigene Erfahrung.<br>Und genau darum geht es auch in meiner Arbeit: Vor allem begleite ich Dich und halte Raum für Deine eigene Selbsterfahrung und Dein Erforschen.</p>',
     '<p>You see: besides various trainings, what shapes me most is my own experience.<br>And that is exactly what my work is all about: above all, I guide and hold space for your own self-experience and exploration.</p>'),
    ('<span>Lies hier weiter, um mehr über meine Arbeit zu erfahren.</span>',
     '<span>Read on here to learn more about my work.</span>'),
    ('<p><strong>Und damit vorab eins klar ist:</strong> Du musst nichts Schlimmes erlebt haben, um hier richtig zu sein. Es reicht, wenn Du mit etwas unzufrieden bist und es verändern willst.</p>',
     '<p><strong>And let’s make one thing clear:</strong> you don’t have to have been through something terrible. If you are not happy with yourself or how things are and you want to change it, this work is right for you.</p>'),
    ('<p>„Nicht schlimm genug“ gibt es bei mir nicht, bzw. das schauen wir uns dann liebevoll in der gemeinsamen Arbeit an. Du hast es immer verdient, Dein Leben erfüllt zu leben. ;)</p>',
     '<p>“Not bad enough” does not exist with me, or rather, that is something we will look at lovingly in our work together. You always deserve to live your life fulfilled. ;)</p>'),

    # ── 02 · Meine Arbeit ────────────────────────────────────────────────
    ('<p class="marke">02 — Meine Arbeit</p>', '<p class="marke">02 — My work</p>'),
    ('<p class="szene">Stell Dir vor, Du machst Dir an einem aufregenden Tag zwischendurch Dein Lieblingsgetränk und setzt Dich für einen Moment gemütlich hin.<br>Eine innere Stimme sagt Dir, dafür hättest Du keine Zeit. Du umarmst sie gedanklich, schließt Deine Augen und schenkst Dir einen tiefen Atemzug. Mhhhhhhhhh.<br>Du spürst eine sprudelnde Energie in Deinem Körper, fühlst Dich lebendig, aber dennoch sicher. Es ist aufregend und manchmal herausfordernd, für die Dinge loszugehen, die Dir wichtig sind. Doch gleichzeitig bist Du tief im Vertrauen, dass Du Dich selbst liebevoll durch die Höhen und Tiefen Deines Lebens begleiten kannst. Du bist stolz und dankbar. Du schätzt Deinen Körper und Dein Lebendigsein zutiefst. Und Du freust Dich auf Dein Date mit Dir selbst, das Du Dir für morgen eingeplant hast …</p>',
     '<p class="szene">Imagine, it’s a very exciting day in your life. You make yourself your favourite drink and sit down comfortably for a moment.<br>An inner voice tells you that you have no time for this. You hug it in your mind, close your eyes and give yourself a deep breath. Mhhhhhhhhh.<br>You feel a bubbling energy in your body, you feel alive and yet safe. It is exciting and sometimes challenging to go for the things that matter to you. But at the same time you trust deeply that you can lovingly accompany yourself through the highs and lows of your life. You are proud and grateful. You appreciate your body and being alive deeply.</p>'),
    ('<li class="l1">Körper &amp; Nervensystem</li>', '<li class="l1">Body &amp; nervous system</li>'),
    ('<li class="l2">Somatische Aufarbeitung</li>', '<li class="l2">Somatic processing</li>'),
    ('<li class="l3">Systembewusstsein</li>', '<li class="l3">Systemic awareness</li>'),
    ('<p class="gross">Genau das ist das Ziel meiner Arbeit: Dass Du Dich selbst, Deinen Körper, Dein Nervensystem, Deine Emotionen und Energien kennst und liebst. Dass Du spürst, was Du wirklich brauchst, und danach handelst. Dass Du Dich sicher in Dir fühlst, Dir selbst vertraust und weißt, dass Du Dein Leben von innen heraus kreierst.</p>',
     '<p class="gross">That is exactly the goal of my work: to know and love yourself, your body, your nervous system, your emotions and energies. To sense what you truly need and act accordingly. To feel safe within yourself, trust yourself and know that you are creating your life from within.</p>'),
    ('<h3>Wie machen wir das?</h3>', '<h3>How do we get there?</h3>'),
    ('<p>Meine Arbeit ist kein klassisches Coaching, sondern eine Prozessbegleitung. Das bedeutet, in unseren gemeinsamen Räumen geht es darum, Referenzerfahrungen für Dein System zu kreieren, durch die Du lernst, dass heute neue Wege möglich sind.<br>Diese neuen Wege gilt es dann in realistischen Schritten auch im Alltag zu üben und umzusetzen, sodass Du Dir Stück für Stück eine neue Realität schaffen kannst.</p>',
     '<p>My work is not classic coaching but process facilitation. In our sessions we create reference experiences for your system through which you learn that new ways are possible today.<br>You then practise these new ways in realistic steps in everyday life, so that bit by bit you can create a new reality for yourself.</p>'),
    ('<p class="markiert">Alles darf da sein und gefühlt werden, sodass es sich integrieren kann und seine unterbewusste Macht verliert.</p>',
     '<p class="markiert">Everything is allowed to be there and to be felt, so that it can integrate and lose its unconscious power over us.</p>'),
    ('<p>Du bist genau richtig, wie Du bist, und von dort aus erforschen wir gemeinsam, was es braucht, um das auch zu fühlen und zu verkörpern. Ich halte Dir den Raum, teile mein Wissen und meine Erfahrung, wir begegnen uns auf Augenhöhe.</p>',
     '<p>You are good just the way you are, and from there we explore together what is needed to feel and embody that. I hold the space for you, share my knowledge and experience, and we meet as equals.</p>'),
    ('<p>Ich arbeite trauma-informiert und gerade im 1:1 sehr individuell. Wir schauen, was Du in Deiner Lebensrealität brauchst.<br>Und damit wir eine Richtung haben, habe ich meine eigene Methode entwickelt, „Spirit of Body and Breath“:</p>',
     '<p>I work in a trauma-informed way and, especially 1:1, very individually. We look at what you need in the reality of your life.<br>And to give us some sort of direction, I’ve created my own method “Spirit of Body and Breath”:</p>'),
    ('<p class="methode-hinweis">Tippe auf ein Feld, um zu erfahren, worum es darin geht.</p>',
     '<p class="methode-hinweis">Tap a field to find out what it is about.</p>'),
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
    ('<tspan x="206" dy="0">Du in unserer</tspan><tspan x="206" dy="1.25em">heutigen Welt</tspan>',
     '<tspan x="206" dy="0">You in</tspan><tspan x="206" dy="1.25em">today’s world</tspan>'),
    ('<tspan x="394" dy="0">Deine</tspan><tspan x="394" dy="1.25em">Aufgabe hier</tspan>',
     '<tspan x="394" dy="0">Your purpose</tspan><tspan x="394" dy="1.25em">here</tspan>'),
    ('<tspan x="300" dy="0">Sicherheit &amp;</tspan><tspan x="300" dy="1.25em">Selbstwert</tspan>',
     '<tspan x="300" dy="0">Safety &amp;</tspan><tspan x="300" dy="1.25em">self-worth</tspan>'),
    ('<p class="methode-leer">Wähle ein Feld im Modell.</p>', '<p class="methode-leer">Choose a field in the model.</p>'),
    ('<h4>Körper &amp; Nervensystem</h4>', '<h4>Body &amp; nervous system</h4>'),
    ('<p>Das Fundament besteht darin, überhaupt erstmal wieder eine Verbindung zu Deinem Körper aufzubauen. Du lernst ihn wieder zu spüren und zuzuhören. Außerdem geht es darum, Dein Nervensystem zu verstehen. Du lernst zu erkennen, wo Du mit Deinem Nervensystem gerade stehst, und Dich darin zu navigieren. Dabei geht es nicht darum, immer ruhig zu sein. Regulation heißt, flexibel zu sein und Dir zu geben, was Du gerade wirklich brauchst. Dadurch brauchen wir es mit der Zeit immer weniger, zu ungesunden Mechanismen zu greifen. Wir lernen, unseren Körper anzunehmen, mit all seinen Wegen, uns zu schützen.</p>',
     '<p>The foundation is to rebuild a connection with your body in the first place. You learn to feel it again and to listen to it. It is also about understanding your nervous system. You learn to recognise in which states you are and how to navigate them. This is not about always being calm. Regulation means being flexible and giving yourself what you truly need in the moment. Over time, we then need to reach for unhealthy mechanisms less and less. We learn to accept our bodies and all their ways of protecting us.</p>'),
    ('<h4>Frieden mit Deiner Geschichte</h4>', '<h4>Peace with your story</h4>'),
    ('<p>Ein tiefes Vertrauen, dass Du Dich halten und navigieren kannst. Nichts von dem, was Dir passiert ist, ist Deine Schuld. Und gleichzeitig übernimmst Du heute die Verantwortung dafür und lernst daraus. Du würdigst, was Du erlebt hast und welchen Schmerz es Dir bereitet hat, und lässt Dich nicht mehr davon definieren.</p>',
     '<p>A deep trust that you can hold and navigate yourself, that none of what happened to you is your fault, but you take responsibility for it now and learn from it. You acknowledge yourself for what you’ve experienced and for the pain it causes, and at the same time you don’t let it define you anymore.</p>'),
    ('<h4>Somatische Aufarbeitung</h4>', '<h4>Somatic processing</h4>'),
    ('<p>Hier schauen wir uns Deine Geschichte und Themen an. Deine Verletzungen und Prägungen aus der Kindheit, Deine heutigen Trigger, Bindungsmuster &amp; Co. Wir lernen, alles zu spüren, zu halten und zu integrieren, sodass es seine unterbewusste Macht verliert. Besonders gern arbeite ich mit somatischer Anteilearbeit, Arbeit mit dem inneren Kind und Schattenarbeit, genauso wie mit dem verbundenen Atem. Dazu gehört die Arbeit mit unterdrückten Emotionen, Energien, Deiner Stimme, Chakren und vielem mehr. Immer entsprechend Deiner Wünsche und Bedürfnisse.</p>',
     '<p>Here we look at your story and your topics. Your wounds and imprints from childhood, your triggers today, your belief systems, attachment patterns and so on. We learn to feel, hold and integrate the things that come up, so they lose their unconscious power over us. I especially love working with somatic part-, inner child- and shadow-work just as much as with Conscious Connected Breathwork. That includes working with suppressed emotions, energies, your voice, chakras and much more. Always according to your wishes and needs.</p>'),
    ('<h4>Deine Aufgabe hier</h4>', '<h4>Your purpose here</h4>'),
    ('<p>In unseren Erfahrungen und Schmerzen liegen oft auch Leidenschaft und Potenzial. Wenn wir anschauen, was uns geprägt und was es uns geschenkt hat, können wir eine tiefe Verbindung dazu finden, wer wir wirklich sind und warum wir hier sind.</p>',
     '<p>Our experiences and our pain often hold passion and potential too. By looking at what shaped us and what this gifted us, we can find a deep connection to who we truly are and why we are here.</p>'),
    ('<h4>Systembewusstsein</h4>', '<h4>Systemic awareness</h4>'),
    ('<p>Wir sind eben nicht einfach nur wir, sondern Wesen, die ihr Leben lang in Systemen geprägt werden. Familiensysteme, Schulsysteme, Arbeitskontexte, gesellschaftliche Systeme wie Kapitalismus, Patriarchat, Neokolonialismus, Klassismus, soziale Normen, Medien, Politik und viele mehr. All diese wirken tagtäglich auf uns und werden das auch weiterhin tun. Nur wenn wir lernen, dies zu erkennen, sind wir dem nicht mehr machtlos ausgeliefert.</p>',
     '<p>We are not simply “us” as individuals, we are also beings who have been shaped by many systems we live in from the start of our lives. Family systems, school systems, work contexts, societal systems like capitalism, patriarchy, neocolonialism, classism, social norms, media, politics and many more. All of these affect us every day and will keep doing so. Only when we learn to recognise this are we no longer powerless in the face of it.</p>'),
    ('<h4>Du in unserer heutigen Welt</h4>', '<h4>You in today’s world</h4>'),
    ('<p>Anstatt im Funktionieren und im Überlebensmodus festzustecken, lernst Du, Dich in den Systemen, die Dich prägen, zu halten und zu navigieren. Wir leben nicht im luftleeren Raum, sondern dürfen lernen, mit der Welt um uns herum umzugehen.</p>',
     '<p>Instead of being stuck in functioning and survival mode, you learn to hold yourself and navigate within the systems that shape you. We are not just beings in blank space, but beings who need to know how to cope with the world around us.</p>'),
    ('<h4>Sicherheit &amp; Selbstwert</h4>', '<h4>Inner safety &amp; self-worth</h4>'),
    ('<p>Du in Deiner unantastbaren Verbindung zu Dir. Auch wenn nicht immer alles Friede, Freude, Eierkuchen sein wird: Du weißt, Du kannst Dich liebevoll halten und begleiten. Du liebst Dich, fühlst Dich sicher in Dir und baust Dir von hier aus Dein ganz eigenes Leben.</p>',
     '<p>You, in your untouchable connection with yourself. Even if life will not always be sunshine and rainbows: you know you can lovingly hold and navigate yourself. You love yourself, you feel safe in yourself and you build your very own life from this.</p>'),
    ('<p class="gross">Meine Mission ist es, vom Verstand in den Körper zu kommen, in die Verkörperung.</p>',
     '<p class="gross">My mission is to move from the mind into the body, into embodiment.</p>'),
    ('<p>Oft wissen wir schon so viel. Doch Transformation geschieht, wenn wir lernen, es wirklich im Hier und Jetzt zu leben.<br>Unseren wundervollen Kopf nehmen wir natürlich trotzdem mit, genauso wie alles, was sich jenseits von Worten zeigt, wenn Du dafür offen bist.</p>',
     '<p>We often know so much already. But the transformation happens when we learn to actually live it in the present moment.<br>Of course we bring along our beautiful mind on the journey as well, just like anything beyond words, if you’re open to it.</p>'),
    ('<summary><b>Für die Nerds</b> Somatische Arbeit &amp; Breathwork erklärt</summary>',
     '<summary><b>For the nerds</b> Somatic work &amp; Conscious Connected Breathwork explained</summary>'),
    # Fuer die Nerds (Lillys Text vom 19.11.) als ein Block
    ('        <div class="inhalt nerds-text">\n          <p class="einladung">Mehr als alles andere lade ich dazu ein, diese Arbeit einfach mal auszuprobieren, denn sie will <em>erfahren</em> werden, nicht verstanden. Aber für die, die mehr wissen wollen, hier die Essenz:</p>\n\n          <h4>Somatische Arbeit</h4>\n          <p><b>Soma</b> kommt aus dem Griechischen und bedeutet Körper. Somatische Arbeit ist Arbeit mit und über den Körper.</p>\n          <p>Dein Nervensystem prüft ständig, ob Du sicher bist. Man nennt das <b>Neurozeption</b>. Sie läuft schneller, als Du denken kannst, und ist geprägt von allem, was Du erlebt hast, und bewertet nicht objektiv.<br>Daraus entstehen Muster, die wie von einer unbewussten Festplatte abgespielt werden. Darum kannst Du etwas wissen und trotzdem anders handeln oder fühlen. Deine unbewusste Festplatte hat die Führung.</p>\n          <p class="betont">Das ist kein Fehler, sondern Körperintelligenz: Jedes Muster hatte einmal einen guten Grund, Dein Überleben.</p>\n          <p>Heute lernen Dein Körper und Dein Nervensystem nicht über mehr Argumente, sondern über neue Erfahrungen. Genau hier setzen wir an. Über Empfindungen, Fühlen, Bewegung, Atem und Stimme schaffen wir neue Erfahrungen von Sicherheit, die Dein System nach und nach abspeichert.</p>\n          <p>Möglich macht das die <b>Neuroplastizität</b>, die Fähigkeit des Nervensystems, sich durch Erfahrung zu verändern. Du kannst es Dir vorstellen, als würden wir Deine Festplatte updaten. Durch Wiederholung, in Deinem Tempo, und mit Strategien für Deinen Alltag. Wir trainieren die Kapazität Deines Nervensystems wie einen Muskel, damit Du halten und integrieren kannst, was Du früher unterdrücken oder verdrängen musstest.</p>\n\n          <h4>Conscious Connected Breathwork</h4>\n          <p>Hier atmest Du verbunden, ohne Pause zwischen Ein- und Ausatmen: durch die Nase ein, tief in den Bauch, hoch in die Brust und durch den Mund wieder aus.<br>Klingt simpel, ist es auch, zugleich aber äußerst kraftvoll.</p>\n          <p>Unsere Atemmuster spiegeln die Prägungen unseres Nervensystems. <b>Wir begrenzen uns, indem wir unseren Atem begrenzen.</b> Darf der Atem wieder frei fließen, kommt auch in Bewegung, was lange festgehalten wurde.</p>\n          <p>In der Atemarbeit beschreibt man, dass sich dabei der Zustand verändert: vom alltäglichen Denken (Beta-Wellen) hin zu tieferen Zuständen (Alpha und Theta), in denen der Zugang zu Gefühlen, Bildern und Erinnerungen leichter wird.</p>\n          <p>Der Atem ist eine der wenigen Körperfunktionen, die von allein laufen und die wir gleichzeitig bewusst lenken können. Eine Brücke zwischen Bewusstem und Unbewusstem, zwischen Körper, Geist und Seele. In vielen Traditionen gilt er als der älteste Lehrer, den es gibt: <em>the Spirit of the Breath</em>.</p>\n          <p class="hinweis">Diese Form der Atemarbeit passt nicht in jede Lebensphase, zum Beispiel nicht in der Schwangerschaft oder bei bestimmten Herz-Kreislauf-Themen. Das klären wir vorher gemeinsam ab.</p>\n\n          <h4>Warum beides zusammen?</h4>\n          <p>Die somatische Arbeit baut das Fundament, die Sicherheit im Körper. Der Atem öffnet die Tür zu dem, was darunter liegt.</p>\n          <p class="schluss">Die Intelligenz des Körpers und die Kraft des Atems: <b>Spirit of Body and Breath.</b></p>\n        </div>',
     '        <div class="inhalt nerds-text">\n          <p class="einladung">More than anything, I invite you to just give this work a try, because it wants to be <em>experienced</em>, not understood. But for those who want to know more, here is the essence:</p>\n\n          <h4>Somatic work</h4>\n          <p><b>Soma</b> comes from Greek and means body. Somatic work is work with and through the body.</p>\n          <p>Your nervous system is constantly scanning whether you are safe or not. This is called <b>neuroception</b>. It runs faster than you can think, it is shaped by everything you have experienced, and it does not judge objectively.<br>This creates patterns that play as if from an unconscious hard drive. That is why you can know something and still act or feel differently. Your subconscious hard drive has the lead.</p>\n          <p class="betont">This is not a flaw, it is your body’s intelligence: every pattern once had a good reason, your survival.</p>\n          <p>Today your body and your nervous system don’t learn through more arguments, but through new experiences. That is exactly where we start. Through sensation, feeling, movement, breath and voice we create new experiences of safety that your system recognizes, bit by bit.</p>\n          <p>This is called <b>neuroplasticity</b>, the nervous system’s ability to adapt through experience. You can picture it as updating your hard drive. Through repetition, at your own pace, and with strategies for your everyday life. We train your nervous system’s capacity like a muscle, to hold and integrate the things you once had to suppress or repress.</p>\n\n          <h4>Conscious Connected Breathwork</h4>\n          <p>It is the technique of breathing in a connected way, with no pause between inhale and exhale: in through the nose, deep into the belly, up into the chest and out through the mouth.<br>Sounds simple, and it is, but it is also incredibly powerful.</p>\n          <p>Our breathing patterns mirror the imprints of our nervous system. <b>We limit ourselves by limiting our breath.</b> When the breath is allowed to flow freely again, whatever has been held on to for a long time starts to move as well.</p>\n          <p>In breathwork, this is described as a shift in state: from everyday thinking (beta waves) into deeper states (alpha and theta), where feelings, images and memories become easier to access.</p>\n          <p>The breath is one of the few body functions that run on their own and that we can also steer consciously. A bridge between the conscious and the unconscious, between body, mind and soul. In many traditions it is seen as the oldest teacher there is: <em>the Spirit of the Breath</em>.</p>\n          <p class="hinweis">This form of breathwork doesn’t suit every phase of life, for example not during pregnancy or with certain cardiovascular conditions. We will check this together beforehand.</p>\n\n          <h4>Why both together?</h4>\n          <p>Somatic work builds the foundation, the safety in the body. The breath opens the door to what lies underneath.</p>\n          <p class="schluss">The intelligence of the body and the power of the breath: <b>Spirit of Body and Breath.</b></p>\n        </div>'),
    # „Mein Weg“ (Lilly 20.11.)
    ('    <div class="werdegang reveal" id="werdegang">\n      <div class="lese">\n        <h3>Mein Weg</h3>\n        <p class="weg-einleitung">Seit Anfang 2024 begleite ich Menschen und halte Räume. Das hat mich auf meinem Weg zu dieser Arbeit geprägt:</p>\n        <ul class="weg-liste">\n          <li><b>Coachings und Kurse für meine eigene Entwicklung</b><span>Lernen, vor allem über Erfahrung. Denn jeder Weg beginnt bei uns selbst.</span></li>\n          <li><b>Studium Internationale Beziehungen, Hochschule Rhein-Waal</b><span>Ein tiefes Verständnis dafür, wie sehr uns die Systeme prägen, in denen wir leben.</span></li>\n          <li><b>Reisen in andere Länder und Kulturen</b><span>Die Erfahrung, dass Leben auch ganz anders gehen kann, als wir es im Westen gewohnt sind.</span></li>\n          <li><b>Praktikum als Coachin und Beraterin bei Soul Food, Jackie Freitag</b><span>Erste Erfahrungen als Begleitung, selbst begleitet und im Team.</span></li>\n          <li><b>200 Stunden Multi-Style Yoga und Yin Yoga, Bhagsu Yoga Institute, Indien</b><span>Der Beginn meiner tiefen Reise in den Körper.</span></li>\n          <li><b>Reiki Grad 1, 2a und 2b, Bhagsu Yoga Institute, Indien</b><span>Die energetische und spirituelle Ebene.</span></li>\n          <li class="betont"><b>Ausbildung zur traumainformierten Embodiment-Coachin, Soma Akademie (online)</b><span>Ganzheitliche somatische Arbeit, fundiertes Wissen über das Nervensystem und das Halten von Online-Räumen.</span></li>\n          <li class="betont"><b>Conscious Connected Breathwork Facilitator, Evolution of Breath (300 Stunden, vor Ort in Indien)</b><span>Räume, Sessions und Begleitungen vor Ort halten. Die Kraft des Atems.</span></li>\n        </ul>\n        <p class="weg-schluss">Durch all das ist meine Arbeit heute kein typisches Coaching, sondern eine Reise zurück zu Dir.</p>\n      </div>\n    </div>',
     '    <div class="werdegang reveal" id="werdegang">\n      <div class="lese">\n        <h3>My path</h3>\n        <p class="weg-einleitung">Since early 2024 I have been guiding people and holding space. This is what shaped me on the way to my work:</p>\n        <ul class="weg-liste">\n          <li><b>Various coachings and courses for my own growth</b><span>Learning, above all through experience. Because every path starts with ourselves.</span></li>\n          <li><b>Studies in International Relations, Rhine-Waal University of Applied Sciences</b><span>A deep understanding of how much we are shaped by the systems we live in.</span></li>\n          <li><b>Travelling to other countries and cultures</b><span>Experiencing that life can work completely differently from what we are used to in our part of the world.</span></li>\n          <li><b>Internship as a coach and consultant at Soul Food, Jackie Freitag</b><span>First experiences of coaching others, being coached myself and working in a team.</span></li>\n          <li><b>200 hours of Multi-Style Yoga and Yin Yoga, Bhagsu Yoga Institute, India</b><span>The start of my deep journey into the body.</span></li>\n          <li><b>Reiki levels 1, 2a and 2b, Bhagsu Yoga Institute, India</b><span>The energetic and spiritual level.</span></li>\n          <li class="betont"><b>Training as a trauma-informed embodiment coach, Soma Akademie (online)</b><span>Holistic somatic work, solid knowledge of the nervous system and holding online spaces.</span></li>\n          <li class="betont"><b>Conscious Connected Breathwork Facilitator, Evolution of Breath (300 hours, in person in India)</b><span>Holding spaces, sessions and journeys in person. The power of the breath.</span></li>\n        </ul>\n        <p class="weg-schluss">Through all of this, my work today isn’t typical coaching, but a journey back to yourself.</p>\n      </div>\n    </div>'),
    # Link unter „Lass uns kennenlernen“ in „Meine Arbeit“
    ('<a href="#begleitung">Hier erfährst Du mehr über mein Angebot</a>', '<a href="#begleitung">Find out more about my offers here</a>'),

    # ── 03 · Online-Begleitungen ─────────────────────────────────────────
    ('<p class="marke">03 — Online-Begleitungen</p>', '<p class="marke">03 — Online journeys</p>'),
    ('Meine Online-Begleitungen erstrecken sich über einen längeren Zeitraum und richten sich an Menschen, die wirklich etwas verändern wollen.',
     'My online journeys run over a longer period and are for people who truly want to transform.'),
    ('<p>Es geht darum umzusetzen, auszuprobieren, zu fühlen, Dich selbst zu erfahren.<br>Meine Arbeit ist nicht für Dich, wenn Du Dich berieseln lassen möchtest, auf der Suche nach einem „Quick Fix“ bist oder gerettet werden möchtest.</p>',
     '<p>It is about putting things into practice, trying things out, feeling, experiencing yourself.<br>My work is not for you if you want to be passively entertained, are looking for a “quick fix” or want to be rescued.</p>'),
    ('<blockquote>„Ich will mich meinem Shit stellen. Und ich wünsche mir einen Raum, der mich dabei hält.“</blockquote>',
     '<blockquote>“I want to face my shit. And I want a space that holds me while I do.”</blockquote>'),
    ('<p class="marke">03a — 1:1-Prozessbegleitung</p>', '<p class="marke">03a — 1:1 somatic process journey</p>'),
    ('<p>Meine 1:1-Prozessbegleitung ist perfekt für Dich, wenn Du Dich entscheidest, Dich selbst endlich wirklich ernst zu nehmen.</p>',
     '<p>My 1:1 process journey is perfect for you if you decide to finally take yourself seriously.</p>'),
    ('<p>In regelmäßigen Online-Sessions via Zoom gehen wir anhand meiner Methode „Spirit of Body and Breath“ Deine Themen ganzheitlich an. (<a href="#methode">siehe hier</a>)<br>Zwischen den Sessions bin ich via WhatsApp für Dich da und wir checken regelmäßig miteinander ein.</p>',
     '<p>In regular online sessions via Zoom we approach your themes holistically, based on my method “Spirit of Body and Breath” (<a href="#methode">see here</a>).<br>Between sessions I am there for you on WhatsApp, and we check in with each other regularly.</p>'),
    ('<p>Es gibt zusätzliche Materialien wie Audiotrainings, aufgezeichnete Sessions, Workbooks und andere Aufgaben. Wichtig ist hier: Es gibt kein allgemeines Schema X, das Du durchläufst. Wir erforschen gemeinsam, was Du genau brauchst und in welchem Tempo.</p>',
     '<p>There are additional materials such as audio trainings, recorded sessions, workbooks and other exercises. What matters here: there is no one-size-fits-all scheme you are put through. Together we explore what exactly you need and at what pace.</p>'),
    ('<p class="gross">Mein Anspruch an mich selbst ist es, mit Dir einen Raum zu kreieren, in dem Du Dich wahrhaftig gesehen fühlst und in dem ausnahmslos alles da sein darf. Genau hier liegt oft schon ein riesiger Teil der Transformation.</p>',
     '<p class="gross">What I ask of myself is to create a space with you in which you feel truly seen and in which absolutely everything is allowed to be there. This alone is often a huge part of the transformation.</p>'),
    ('alt="Laptop mit laufender Online-Session, daneben eine brennende Kerze."',
     'alt="Laptop with an online session running, a lit candle beside it."'),
    ('<strong>Für wen das nicht das Richtige ist:</strong> Ich bin keine Therapeutin und mache keine Psychotherapie. Wenn Du gerade in einer akuten Krise steckst, in einer psychischen Erkrankung, die Behandlung braucht, oder in einer akuten Essstörung, bist Du bei einer Ärztin oder einem Psychotherapeuten besser aufgehoben. Sag mir das gern im Gespräch — ich bin da ehrlich zu Dir.',
     '<strong>Who this is not right for:</strong> I am not a therapist and I do not offer psychotherapy. If you are in an acute crisis, living with a mental illness that needs treatment, or in an acute eating disorder, a doctor or psychotherapist is the better place for you. Feel free to tell me in our call — I will be honest with you.'),

    # ── 04 · Community ───────────────────────────────────────────────────
    ('<p class="marke">03b — Online-Community</p>', '<p class="marke">03b — Online community</p>'),

    # ── 04 · Offline: steht seit 20.11. getrennt auf Deutsch (nur-de) und Englisch (nur-en) in index.html

    # ── Hilfe ────────────────────────────────────────────────────────────
    ('<h3>Wenn es gerade akut ist</h3>', '<h3>If things are acute right now</h3>'),
    ('<p>Meine Arbeit ersetzt keine Psychotherapie und keine ärztliche Behandlung. Wenn es Dir gerade sehr schlecht geht, wende Dich bitte an Menschen, die rund um die Uhr für Dich da sind:</p>',
     '<p>My work replaces neither psychotherapy nor medical treatment. If you are in a very bad place right now, please turn to people who are there for you around the clock. These are German services — if you are elsewhere, please look up the helpline for your country:</p>'),
    ('<li><b>Telefonseelsorge</b> — <a href="tel:08001110111">0800 111 0 111</a> und <a href="tel:08001110222">0800 111 0 222</a>, kostenlos, Tag und Nacht</li>',
     '<li><b>Telefonseelsorge</b> (crisis line) — <a href="tel:08001110111">0800 111 0 111</a> and <a href="tel:08001110222">0800 111 0 222</a>, free, day and night</li>'),
    ('<li><b>Bundesweites Info-Telefon Depression</b>', '<li><b>National depression helpline</b>'),
    ('<li><b>Essstörungen</b> — Beratung der BZgA:', '<li><b>Eating disorders</b> — BZgA counselling:'),
    ('<li>Im Notfall: <b>112</b> oder die nächste psychiatrische Klinik</li>',
     '<li>In an emergency: <b>112</b> or the nearest psychiatric hospital</li>'),

    # ── Kontakt ──────────────────────────────────────────────────────────
    ('<p class="marke">Kontakt &amp; Kennenlerncall</p>', '<p class="marke">Contact &amp; introductory call</p>'),
    ('<h2>Lern mich unverbindlich kennen.</h2>', '<h2>Get to know me, no strings attached.</h2>'),
    ('<p class="lese reveal" style="text-align:center">Für Anfragen zu Offline-Sessions, Kooperationen und alle anderen Fragen kannst Du mir hier direkt eine Nachricht schicken.</p>',
     '<p class="lese reveal" style="text-align:center">For in-person sessions, collaborations or any other questions, you can send me a message right here.</p>'),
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
    ('Du interessierst Dich für eine langfristige Begleitung? Dann buch Dir hier gern einen ersten Check-in-Call.',
     'Interested in a longer journey together? Then feel free to book a first check-in call here.'),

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
