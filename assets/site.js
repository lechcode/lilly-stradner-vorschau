(function(){
  'use strict';
  var ruhig = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Diese Datei wird von index.html UND en.html geladen. Die Meldungen
     richten sich deshalb nach dem lang-Attribut der jeweiligen Seite —
     sonst antwortet das englische Formular auf Deutsch. */
  var TEXTE = {
    de: {
      fehlt:   'Mir fehlen noch Dein Name oder Deine E-Mail-Adresse.',
      vorschau:'Das ist noch die Vorschau — hier wird nichts verschickt. '
             + 'Sobald die Seite live geht, landet Deine Nachricht direkt bei Lilly.',
      moment:  'Einen Moment …',
      da:      'Angekommen. Ich melde mich bei Dir.',
      fehler:  'Das hat nicht geklappt — schreib mir gern direkt.',
      offline: 'Das hat gerade nicht geklappt. Versuch es später noch einmal.'
    },
    en: {
      fehlt:   'I still need your name or your email address.',
      vorschau:'This is still the preview — nothing is sent from here. '
             + 'Once the site goes live, your message will reach Lilly directly.',
      moment:  'One moment …',
      da:      'It arrived. I will get back to you.',
      fehler:  'That did not work — feel free to write to me directly.',
      offline: 'That did not work just now. Please try again later.'
    }
  };
  var T = TEXTE[document.documentElement.lang] || TEXTE.de;

  /* ── Ausklapp-Navigation ── */
  var knopf = document.getElementById('menue'),
      nav   = document.getElementById('nav');

  function navSetzen(offen, tastatur){
    nav.dataset.offen = offen ? 'true' : 'false';
    knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
    document.body.style.overflow = offen ? 'hidden' : '';
    /* Kopfleiste liegt dann auf Bordeaux — CSS schaltet sie hell */
    document.documentElement.classList.toggle('nav-offen', offen);
    /* Tastatur: Seite dahinter ist bei offenem Menue nicht erreichbar,
       der Fokus springt auf den ersten Punkt (aus dem Parallel-Commit
       731d407 uebernommen, 26.09.). */
    document.querySelectorAll('main, footer, .rail').forEach(function(el){ el.inert = offen; });
    /* Kurz warten: solange das Menue noch visibility:hidden hat, ignoriert
       der Browser focus() stillschweigend (rAF war dafuer zu frueh). */
    /* 03.12.: Nur bei Tastatur auf den ersten Punkt springen. Beim Tippen
       zeigen manche Handys sonst einen weißen Rahmen unter „Über mich“. */
    if (offen) setTimeout(function(){
      if (tastatur) nav.querySelector('a').focus();
      else { nav.setAttribute('tabindex', '-1'); nav.focus({preventScroll:true}); }
    }, 60);
  }
  /* Ab 1024px steht das Menue dauerhaft links: ein offenes Mobil-Menue schliessen */
  var breit = window.matchMedia('(min-width:1024px)');
  if (breit.addEventListener) breit.addEventListener('change', function(){
    if (breit.matches && nav.dataset.offen === 'true') navSetzen(false);
  });
  knopf.addEventListener('click', function(e){
    navSetzen(nav.dataset.offen !== 'true', e.detail === 0);
  });
  /* Kennenlernen/Sprache in der Kopfleiste schliessen ein offenes Menue */
  document.querySelectorAll('.kopf a').forEach(function(a){
    a.addEventListener('click', function(){ if (nav.dataset.offen === 'true') navSetzen(false); });
  });
  nav.addEventListener('click', function(e){
    var link = e.target.closest('a');
    if (link){
      navSetzen(false);
      /* Fokus mitnehmen, sonst bleibt er nach dem Sprung oben im Kopf */
      var ziel = document.querySelector(link.getAttribute('href'));
      if (ziel){ ziel.setAttribute('tabindex', '-1'); ziel.focus({preventScroll:true}); }
    }
  });
  document.addEventListener('keydown', function(e){
    if (nav.dataset.offen !== 'true') return;
    if (e.key === 'Escape'){ navSetzen(false); knopf.focus(); }
    /* Fokus-Falle: Tab laeuft nur zwischen Kopfleiste und Menue im Kreis */
    if (e.key === 'Tab'){
      var punkte = Array.from(document.querySelectorAll('.kopf a, .kopf button, #nav a')).filter(function(el){
        var css = getComputedStyle(el);
        return el.getClientRects().length && css.visibility !== 'hidden' && css.opacity !== '0';
      });
      var erster = punkte[0], letzter = punkte[punkte.length - 1];
      if (e.shiftKey && document.activeElement === erster){ e.preventDefault(); letzter.focus(); }
      else if (!e.shiftKey && document.activeElement === letzter){ e.preventDefault(); erster.focus(); }
    }
  });

  /* ── Reveals (W21: „die Teile fliegen so ein bisschen rein") ──
     Wichtig: Ein Reveal darf NIEMALS dazu fuehren, dass Inhalt dauerhaft
     unsichtbar bleibt. Der IntersectionObserver allein reicht dafuer nicht —
     in gedrosselten oder nicht malenden Renderern (Hintergrund-Tab,
     bfcache-Rueckkehr, Fernsteuerung) laeuft sein Callback nicht an, und
     die Seite waere leer. Deshalb zusaetzlich eine eigene Pruefung auf
     scroll/resize/pageshow. Genau so beim Bau aufgefallen. */
  var teile = Array.prototype.slice.call(document.querySelectorAll('.reveal'));

  function zeigen(el){ el.classList.add('da'); }

  if (ruhig || !('IntersectionObserver' in window)){
    teile.forEach(zeigen);
  } else {
    var beobachter = new IntersectionObserver(function(eintraege){
      eintraege.forEach(function(e){
        if (e.isIntersecting){ zeigen(e.target); beobachter.unobserve(e.target); }
      });
    }, {rootMargin:'0px 0px -8% 0px', threshold:0.08});
    teile.forEach(function(t){ beobachter.observe(t); });

    /* Zeitdrossel statt requestAnimationFrame: rAF steckt in derselben
       Falle wie der Observer — es laeuft nicht, wenn nicht gemalt wird. */
    var zuletzt = 0;
    function pruefen(){
      zuletzt = Date.now();
      var grenze = window.innerHeight * 0.94;
      teile = teile.filter(function(t){
        if (t.classList.contains('da')) return false;
        /* Nur die Oberkante pruefen, NICHT zusaetzlich `bottom > 0`:
           Wer ueber einen Abschnitt hinwegspringt (Sprungmarke im Menue,
           wiederhergestellte Scrollposition), haette ihn sonst fuer immer
           unsichtbar — beim Hochscrollen waeren dort leere Flaechen. */
        if (t.getBoundingClientRect().top < grenze){ zeigen(t); return false; }
        return true;
      });
      if (!teile.length){
        window.removeEventListener('scroll', anstossen);
        window.removeEventListener('resize', anstossen);
      }
    }
    function anstossen(){
      if (Date.now() - zuletzt > 90) pruefen();
    }
    window.addEventListener('scroll', anstossen, {passive:true});
    window.addEventListener('resize', anstossen);
    window.addEventListener('pageshow', anstossen);
    pruefen();
  }
  /* Beim Drucken ist nichts „im Viewport" — alles sichtbar machen. */
  if (window.matchMedia) {
    var druck = window.matchMedia('print');
    var alleZeigen = function(){ document.querySelectorAll('.reveal').forEach(zeigen); };
    if (druck.addEventListener) druck.addEventListener('change', alleZeigen);
    window.addEventListener('beforeprint', alleZeigen);
  }

  /* ── Seitenreiter markiert das aktuelle Kapitel ── */
  var marken = Array.prototype.slice.call(document.querySelectorAll('.rail a'));
  var ziele  = marken.map(function(a){ return document.querySelector(a.getAttribute('href')); });
  if ('IntersectionObserver' in window){
    var kapitel = new IntersectionObserver(function(eintraege){
      eintraege.forEach(function(e){
        if (!e.isIntersecting) return;
        var i = ziele.indexOf(e.target);
        marken.forEach(function(m, j){ m.classList.toggle('aktiv', i === j); });
      });
    }, {rootMargin:'-45% 0px -45% 0px'});
    ziele.forEach(function(z){ if (z) kapitel.observe(z); });
  }

  /* ── Glut-Linie: Fortschritt als CSS-Variable ── */
  var linie = document.querySelector('.glutlinie');
  function fortschritt(){
    if (!linie) return;
    var moeglich = document.documentElement.scrollHeight - window.innerHeight;
    var wert = moeglich > 0 ? Math.min(1, window.scrollY / moeglich) : 0;
    linie.style.setProperty('--fortschritt', wert.toFixed(4));
  }
  window.addEventListener('scroll', fortschritt, {passive:true});
  window.addEventListener('resize', fortschritt);
  fortschritt();

  /* ── Sprachwechsel behaelt die Stelle (W5, zweite Haelfte) ──
     Beide Fassungen tragen dieselben IDs. Ohne das landet man beim
     Sprachwechsel aus Kapitel 05 wieder ganz oben. */
  document.querySelectorAll('.sprache a').forEach(function(a){
    a.addEventListener('click', function(){
      if (location.hash) a.href = a.getAttribute('href').split('#')[0] + location.hash;
    });
  });

  /* ── Absicht des angeklickten Knopfes ins Formular uebernehmen ──
     Sechs verschiedene Wege enden im selben Formular. Wer sich fuer die
     Warteliste entschieden hat, soll das nicht noch einmal tippen. */
  document.querySelectorAll('a[href="#kontakt"][data-thema]').forEach(function(a){
    a.addEventListener('click', function(){
      var feld = document.getElementById('thema');
      if (feld && !feld.value) feld.value = a.dataset.thema;
    });
  });

  /* ── Methode: interaktives Modell (Runde 2) ──
     Welches Feld getroffen wurde, wird aus der Geometrie berechnet:
     Die Flaechen sind Masken, und Masken zaehlen beim Klicken nicht mit.
     Mittelpunkte und Radius muessen zu den <circle> in index.html passen. */
  var venn = document.querySelector('.venn');
  if (venn){
    var KREISE = [[215,210],[385,210],[300,357]], RADIUS = 165;
    var textBox = document.getElementById('methode-text');
    var lichter = venn.querySelectorAll('.lichter rect');
    var felder  = venn.querySelectorAll('.feld');
    var texte   = textBox.querySelectorAll('.feld-text');

    var feldAn = function(evt){
      var ctm = venn.getScreenCTM();
      if (!ctm) return '';
      var pt = venn.createSVGPoint();
      pt.x = evt.clientX; pt.y = evt.clientY;
      pt = pt.matrixTransform(ctm.inverse());
      var id = '';
      KREISE.forEach(function(k, i){
        var dx = pt.x - k[0], dy = pt.y - k[1];
        if (dx*dx + dy*dy <= RADIUS*RADIUS) id += (i + 1);
      });
      return id;
    };
    var markieren = function(klasse, id){
      lichter.forEach(function(r){ r.classList.toggle(klasse, r.dataset.feld === id); });
    };
    var waehlen = function(id, scrollen){
      if (!id) return;
      markieren('aktiv', id);
      felder.forEach(function(f){ f.setAttribute('aria-pressed', f.dataset.feld === id ? 'true' : 'false'); });
      texte.forEach(function(t){ t.classList.toggle('zeigen', t.dataset.feld === id); });
      textBox.classList.add('gewaehlt');
      /* Am Handy steht der Text UNTER dem Modell — einmal sanft hinschieben,
         sonst merkt man nicht, dass sich etwas getan hat. */
      if (scrollen && window.innerWidth < 900){
        var oben = textBox.getBoundingClientRect().top;
        if (oben > window.innerHeight * 0.7){
          textBox.scrollIntoView({behavior: ruhig ? 'auto' : 'smooth', block:'center'});
        }
      }
    };

    /* Das Fundament ist vorgewaehlt: So sieht man sofort, dass hier
       etwas zu entdecken ist, statt auf ein leeres Feld zu schauen. */
    waehlen('1', false);

    venn.addEventListener('click', function(e){ waehlen(feldAn(e), true); });
    venn.addEventListener('pointermove', function(e){
      if (e.pointerType === 'mouse') markieren('hover', feldAn(e));
    });
    venn.addEventListener('pointerleave', function(){ markieren('hover', ''); });
    felder.forEach(function(f){
      f.addEventListener('keydown', function(e){
        if (e.key === 'Enter' || e.key === ' '){ e.preventDefault(); waehlen(f.dataset.feld, false); }
      });
      f.addEventListener('focus', function(){ markieren('hover', f.dataset.feld); });
      f.addEventListener('blur',  function(){ markieren('hover', ''); });
    });
  }

  /* ── Kennenlernen-Knopf am Handy (Runde 2) ──
     Unter 1024px schwebt er unten, sobald der Hero verlassen ist, und
     macht Platz, wenn das Formular im Bild ist. Die Klasse wirkt nur
     dort (CSS) — auf breiten Schirmen sitzt er fest in der Kopfleiste. */
  var hero = document.querySelector('.hero'),
      kontakt = document.getElementById('kontakt'),
      fuss = document.querySelector('footer');
  function ctaPruefen(){
    var nachHero = hero ? hero.getBoundingClientRect().bottom < window.innerHeight * 0.35 : true;
    var hoehe = window.innerHeight;
    var imKontakt = kontakt && kontakt.getBoundingClientRect().top < hoehe * 0.8;
    var imFuss = fuss && fuss.getBoundingClientRect().top < hoehe;
    var angedockt = Array.prototype.some.call(document.querySelectorAll('.andock'), function(el){
      var r = el.getBoundingClientRect(); return r.bottom > 0 && r.top < hoehe;
    });
    document.body.classList.toggle('cta-zeigen', nachHero && !imKontakt && !imFuss && !angedockt);
  }
  window.addEventListener('scroll', ctaPruefen, {passive:true});
  window.addEventListener('resize', ctaPruefen);
  ctaPruefen();

  /* ── Formular ──
     Verschickt über Lillys Google-Skript (material/google/formulare.gs, Eintrag „kontakt“),
     wie auf der deutschen Kontaktseite. SCHARF = false schaltet den Versand aus. */
  var SCHARF = true;
  var form = document.getElementById('form'),
      meldung = document.getElementById('meldung');

  form.addEventListener('submit', function(e){
    e.preventDefault();
    if (form.botcheck.value) return;
    if (!form.checkValidity()){
      meldung.style.color = '#F6C9C9';
      meldung.textContent = T.fehlt;
      return;
    }
    if (!SCHARF){
      meldung.style.color = '#C9B7A4';
      meldung.textContent = T.vorschau;
      return;
    }
    meldung.style.color = '#C9B7A4';
    meldung.textContent = T.moment;
    fetch('https://script.google.com/macros/s/AKfycbxu4wqUYeg35pvNa4mQlfB65obCKqUgfc02YzerqcwwBrvkfvERK_j0oRrUYC6PMZGFAQ/exec', {
      method:'POST', headers:{'Content-Type':'text/plain;charset=utf-8'},
      body: JSON.stringify({ formular:'kontakt', seite: location.href, bestaetigungen: [], felder: [
        { frage:'Name', antwort: form.elements.name.value.trim() },
        { frage:'E-Mail-Adresse', antwort: form.elements.email.value.trim() },
        { frage:'Worum geht es', antwort: form.elements.thema.value.trim() },
        { frage:'Nachricht', antwort: form.elements.message.value.trim() }
      ] })
    })
    .then(function(r){ return r.json(); })
    .then(function(d){
      meldung.style.color = d.ok ? '#7FD79E' : '#F6C9C9';
      meldung.textContent = d.ok ? T.da : T.fehler;
      if (d.ok) form.reset();
    })
    .catch(function(){
      meldung.style.color = '#F6C9C9';
      meldung.textContent = T.offline;
    });
  });
})();

/* ── Hero Desktop ausrichten (Runde 7, 19.11.) ──────────────────────────
   Ab 1024px. Die linke Spalte endet an der Linie, an der oben
   „Unverbindlich kennenlernen" beginnt (abzueglich --vor-linie).
   1. Die Ueberschrift fuellt die linke Spalte in einer Zeile.
   2. Die Grundlage (zwei Zeilen) beginnt oben buendig mit der Oberkante
      der Ueberschrift; Groesse ca. 1,35vw, hoechstens so gross, dass die
      laengere Zeile in den rechten Streifen passt (Runde 8).
   3. Die Fotos (5:7) werden so hoch, dass der Hero auf einen Bildschirm
      passt, hoechstens 50vh.
   Ohne JavaScript greifen die Ersatzwerte in site.css. */
(function(){
  var hero = document.querySelector('.hero');
  if (!hero || !window.matchMedia) return;
  var breit = window.matchMedia('(min-width:1024px)');
  var h1 = hero.querySelector('h1'),
      grund = hero.querySelector('.grundlage'),
      dipt = hero.querySelector('.dipt'),
      absatz = hero.querySelector('.hero-absatz'),
      wege = hero.querySelector('.hero-wege');
  var VARS = ['--h1-groesse','--grund-groesse','--grund-zeile','--grund-oben','--foto-hoehe'];
  var leinwand = document.createElement('canvas').getContext('2d');

  function masse(el, groesse, zeichen){
    var cs = getComputedStyle(el);
    leinwand.font = cs.fontStyle + ' ' + cs.fontWeight + ' ' + groesse + 'px ' + cs.fontFamily;
    var m = leinwand.measureText(zeichen);
    return {kappe:m.actualBoundingBoxAscent, auf:m.fontBoundingBoxAscent, ab:m.fontBoundingBoxDescent};
  }
  /* Abstand von der Oberkante der Zeile bis zur Oberkante der Grossbuchstaben */
  function kappeOben(m, zeile){ return (zeile - (m.auf + m.ab)) / 2 + m.auf - m.kappe; }
  function breite100(el){
    el.style.fontSize = '100px'; el.style.width = 'max-content';
    var b = el.getBoundingClientRect().width;
    el.style.fontSize = ''; el.style.width = '';
    return b;
  }

  function ausrichten(){
    VARS.forEach(function(v){ hero.style.removeProperty(v); });
    if (!breit.matches) return;

    /* 1. Ueberschrift bis zur Linie */
    var ziel1 = h1.getBoundingClientRect().width,
        g1 = Math.floor(100 * ziel1 / breite100(h1) * 100) / 100;
    hero.style.setProperty('--h1-groesse', g1 + 'px');

    /* 2. Grundlage: oben buendig (entfaellt, wenn die Zeile fehlt) */
    if (grund) {
    var k1 = masse(h1, g1, 'T'),
        zielG = grund.getBoundingClientRect().width,
        wunsch = Math.min(21.6, Math.max(16, window.innerWidth * 0.0135)),
        gG = Math.min(100 * zielG / breite100(grund) * 0.995, wunsch),
        zeile = gG * 1.35;
    hero.style.setProperty('--grund-groesse', gG + 'px');
    hero.style.setProperty('--grund-zeile', zeile + 'px');
    hero.style.setProperty('--grund-oben', (kappeOben(k1, g1) - kappeOben(masse(grund, gG, 'U'), zeile)) + 'px');
    }

    /* 3. Fotohoehe: alles auf einen Bildschirm, hoechstens 50vh,
          und beide Fotos muessen nebeneinander in die Spalte passen */
    var hr = hero.getBoundingClientRect(),
        dr = dipt.getBoundingClientRect(),
        bild = dipt.querySelector('img').getBoundingClientRect(),
        jahr = dr.bottom - bild.bottom,
        /* 03.12.: Skala steht links neben den Fotos, der Text darunter darf
           unter den Bildschirmrand rutschen */
        gitter = hero.querySelector('.hero-gitter').getBoundingClientRect(),
        rest = jahr + 70,
        unten = Math.max(16, window.innerHeight * 0.035),
        frei = window.innerHeight - unten - (dr.top - hr.top) - rest,
        passt = (gitter.width - 368 - 32 - 24 - 24) * 7 / 10,
        hoehe = Math.max(220, Math.min(frei, window.innerHeight * 0.5, passt));
    hero.style.setProperty('--foto-hoehe', Math.floor(hoehe) + 'px');
  }

  /* kurz entprellt; setTimeout statt requestAnimationFrame, damit es auch
     in Hintergrund-Tabs laeuft */
  var zeit = 0;
  function planen(){ clearTimeout(zeit); zeit = setTimeout(ausrichten, 40); }
  window.addEventListener('resize', planen);
  window.addEventListener('load', planen);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(planen);
  if (breit.addEventListener) breit.addEventListener('change', planen);
  planen();
})();

/* ── Aufklappfeld über Link öffnen (02.12.) ──────────────────────────────
   Menüpunkt „Thema Essen" (#essen) und andere Links auf ein Aufklappfeld:
   hinspringen und gleich aufklappen. */
(function(){
  function aufklappen(hash){
    if (!hash || hash.length < 2) return;
    var ziel = document.getElementById(hash.slice(1));
    var d = ziel && (ziel.matches('details') ? ziel : ziel.querySelector(':scope > details'));
    if (d) d.open = true;
  }
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a) aufklappen(a.getAttribute('href'));
  });
  window.addEventListener('hashchange', function(){ aufklappen(location.hash); });
  aufklappen(location.hash);
})();

/* ── 02.12. (Lilly): Klick-Hinweis am Modell, schwebender Knopf ────────── */
(function(){
  /* Hand-Symbol wackelt, bis zum ersten Mal ein Feld angetippt wurde */
  var methode = document.querySelector('.methode');
  var venn = document.querySelector('.venn');
  if (methode && venn){
    venn.addEventListener('click', function(){ methode.classList.add('angetippt'); });
    venn.addEventListener('keydown', function(){ methode.classList.add('angetippt'); });
  }

  /* Am Handy: Knopf wird hell auf rotem Hintergrund und heißt im
     Community-Abschnitt „Hier beitreten" */
  var knopf = document.querySelector('.kopf .kennenlernen');
  if (!knopf) return;
  var en = (document.documentElement.lang || '').slice(0, 2) === 'en';
  var original = { text: knopf.textContent, href: knopf.getAttribute('href'), target: knopf.getAttribute('target') };
  var community = { text: en ? 'Put me on the list' : 'Hier beitreten', href: en ? 'english-offers.html?auswahl=i-community' : 'community.html' };
  var schmal = window.matchMedia('(max-width:1023.98px)');
  /* 03.12. (Lilly): in 03 bleibt der Knopf rot bis zur Community,
     und über den hellen Feldern ist er immer rot */
  var rot = Array.prototype.slice.call(document.querySelectorAll('.boden-glut:not(#begleitung)'));
  var felder = Array.prototype.slice.call(document.querySelectorAll('.box, .offline-teil'));
  var comm = document.getElementById('community');
  var zustand = '';
  function pruefen(){
    var y = window.innerHeight - 40;               /* Höhe des Knopfs */
    var drin = function(el){ var r = el.getBoundingClientRect(); return r.top < y && r.bottom > y; };
    var hell = schmal.matches && rot.some(drin) && !felder.some(drin);
    document.body.classList.toggle('cta-hell', hell);
    var neu = (schmal.matches && comm && drin(comm)) ? 'community' : 'normal';
    if (neu === zustand) return;
    zustand = neu;
    if (neu === 'community'){
      knopf.textContent = community.text; knopf.setAttribute('href', community.href); knopf.removeAttribute('target');
    } else {
      knopf.textContent = original.text; knopf.setAttribute('href', original.href);
      if (original.target) knopf.setAttribute('target', original.target);
    }
  }
  window.addEventListener('scroll', pruefen, {passive:true});
  window.addEventListener('resize', pruefen);
  pruefen();
})();

/* ── Abschnitts-Pfeile zum Ausprobieren (02.12.) ─────────────────────────
   Zwei runde Knöpfe unten rechts: zum vorherigen / nächsten Abschnitt. */
(function(){
  var ids = ['ueber-mich', 'arbeit', 'begleitung', 'gruppen', 'community', 'offline', 'kontakt', 'hilfe'];
  var teile = ids.map(function(id){ return document.getElementById(id); }).filter(Boolean);
  var hero = document.querySelector('.hero');
  if (!teile.length) return;
  var en = (document.documentElement.lang || '').slice(0, 2) === 'en';
  var pfeil = function(d){ return '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="' + d + '" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'; };
  var nav = document.createElement('nav');
  nav.className = 'abschnitt-nav';
  nav.setAttribute('aria-label', en ? 'Sections' : 'Abschnitte');
  nav.innerHTML =
    '<button type="button" class="an-zurueck" aria-label="' + (en ? 'Previous section' : 'Vorheriger Abschnitt') + '">' + pfeil('M6 15l6-6 6 6') + '</button>' +
    '<button type="button" class="an-weiter" aria-label="' + (en ? 'Next section' : 'Nächster Abschnitt') + '">' + pfeil('M6 9l6 6 6-6') + '</button>';
  document.body.appendChild(nav);
  var zurueck = nav.querySelector('.an-zurueck'), weiter = nav.querySelector('.an-weiter');

  function aktuell(){
    var i = -1;
    teile.forEach(function(t, n){ if (t.getBoundingClientRect().top <= 130) i = n; });
    return i;   /* -1 = noch im Startbereich */
  }
  /* Während des Scrollens zählt das Ziel des letzten Klicks, damit schnelles
     Mehrfach-Tippen sauber Abschnitt für Abschnitt weitergeht. */
  var ziel = null, zielZeit = 0;
  function stand(){ return (ziel !== null && Date.now() - zielZeit < 700) ? ziel : aktuell(); }
  function hin(n){
    ziel = n; zielZeit = Date.now();
    if (n < 0) window.scrollTo({ top: 0, behavior: 'smooth' });
    else teile[n].scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  weiter.addEventListener('click', function(){ hin(Math.min(stand() + 1, teile.length - 1)); });
  zurueck.addEventListener('click', function(){ hin(Math.max(stand() - 1, -1)); });
  window.addEventListener('scroll', function(){ if (ziel !== null) zielZeit = Date.now(); }, { passive: true });

  function pruefen(){
    var i = aktuell();
    var sichtbar = hero ? hero.getBoundingClientRect().bottom < window.innerHeight * 0.4 : true;
    nav.classList.toggle('zeigen', sichtbar);
    weiter.disabled = i >= teile.length - 1;
  }
  window.addEventListener('scroll', pruefen, { passive: true });
  window.addEventListener('resize', pruefen);
  pruefen();
})();


/* ── Skala auf der Startseite (Großer Website-Check) ─────────────────────
   Die Zahl bleibt nur auf diesem Gerät im Browser. Sie wird nirgends
   gespeichert oder gesendet. */
(function(){
  var skala = document.getElementById('skala');
  if (!skala) return;
  var regler = skala.querySelector('#skala-wert'),
      anzeige = skala.querySelector('.skala-anzeige'),
      knopf = skala.querySelector('.skala-knopf'),
      zahlen = skala.querySelectorAll('.skala-zahl'),
      teile = skala.querySelectorAll('.skala-antwort > div');
  function setzen(w){
    regler.value = w;
    anzeige.textContent = w;
    regler.style.setProperty('--wert', (w * 10) + '%');
    zahlen.forEach(function(z){ z.classList.toggle('an', +z.dataset.zahl === +w); });
  }
  /* Bis zur ersten Berührung wandert der Schieber sanft hin und her,
     damit klar ist: Hier kann man etwas machen. */
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var t0 = Date.now(), wandern = still ? 0 : setInterval(function(){
    var w = 5 + 2.5 * Math.sin((Date.now() - t0) / 700);
    regler.step = 'any'; regler.value = w;
    regler.style.setProperty('--wert', (w * 10) + '%');
  }, 30);
  function anhalten(){
    if (!wandern) return;
    clearInterval(wandern); wandern = 0;
    regler.step = 1; skala.classList.add('beruehrt');
    setzen(Math.round(+regler.value));
  }
  ['pointerdown', 'keydown', 'focus', 'touchstart'].forEach(function(ev){ regler.addEventListener(ev, anhalten, { passive: true }); });
  zahlen.forEach(function(z){ z.addEventListener('pointerdown', anhalten); });
  knopf.addEventListener('pointerdown', anhalten);
  regler.addEventListener('input', function(){ anhalten(); setzen(regler.value); });
  zahlen.forEach(function(z){ z.addEventListener('click', function(){ setzen(z.dataset.zahl); regler.focus(); }); });
  knopf.addEventListener('click', function(){
    anhalten();
    var w = +regler.value, bereich = w >= 9 ? 'hoch' : (w >= 7 ? 'gut' : (w >= 4 ? 'mitte' : 'tief'));   /* 04.12.: vier Stufen */
    teile.forEach(function(t){ t.hidden = t.dataset.bereich !== bereich; });
    skala.classList.add('beantwortet');
  });
  setzen(regler.value);
})();

/* ── Foto-Fenster: Bild wandert beim Scrollen langsamer mit (03.12.) ── */
(function(){
  var fenster = Array.prototype.slice.call(document.querySelectorAll('[data-fenster]'));
  if (!fenster.length) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var laeuft = false;
  function bewegen(){
    laeuft = false;
    var h = window.innerHeight;
    fenster.forEach(function(f){
      var r = f.getBoundingClientRect();
      if (r.bottom < -100 || r.top > h + 100) return;
      var anteil = (r.top + r.height / 2 - h / 2) / (h + r.height);   /* -0,5 … 0,5 */
      f.querySelector('.fenster-bild').style.transform = 'translate3d(0,' + (anteil * -22).toFixed(2) + '%,0)';
    });
  }
  function planen(){ if (!laeuft){ laeuft = true; (window.requestAnimationFrame || setTimeout)(bewegen); } }
  window.addEventListener('scroll', planen, { passive: true });
  window.addEventListener('resize', planen);
  setTimeout(bewegen, 50);
})();
