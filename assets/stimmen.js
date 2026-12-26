/* ── Stimmen: Karussell und Laufband (04.12., Lilly) ──────────────────
   Die Texte stehen in assets/stimmen-daten.js. Hier wird nur gebaut.
   Sprache kommt aus <html lang>: Deutsch oder Englisch.
   · <div class="stimmen" data-stimmen="start" data-auto>  → Karussell,
     mit data-auto läuft es von selbst weiter, sonst nur Wischen/Pfeile.
   · <div class="laufband" data-stimmen="laufband">        → Laufband,
     läuft langsam von selbst, mit Pfeilen und Wischen schneller weiter.
   Den Titel über dem Band setzt dieses Skript (aus den Daten).
   Lange Zitate zeigen erst den Vorschau-Satz, „mehr lesen“ klappt auf.
   Bei „Bewegung reduzieren“: nichts bewegt sich von selbst. */
(function(){
  var DATEN = window.STIMMEN || {};
  var EN = /^en/i.test(document.documentElement.lang || '');
  var S = EN ? 1 : 0;
  var T = EN
    ? { kicker:'Voices', mehr:'read more', weniger:'show less', zurueck:'Previous voice', vor:'Next voice', stimme:'Voice', von:' of ', karussell:'carousel', a:'“', z:'”' }
    : { kicker:'Stimmen', mehr:'mehr lesen', weniger:'weniger', zurueck:'Vorherige Stimme', vor:'Nächste Stimme', stimme:'Stimme', von:' von ', karussell:'Karussell', a:'„', z:'“' };
  var ruhig = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TAKT = 6000;   /* so lange bleibt eine Stimme im Karussell stehen (ms) */
  var TEMPO = 26;    /* Laufband: Pixel pro Sekunde */

  function el(tag, klasse, text){
    var e = document.createElement(tag);
    if (klasse) e.className = klasse;
    if (text != null) e.textContent = text;
    return e;
  }
  function zitat(t){ return T.a + t + T.z; }
  var PFEIL = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M10 3L5 8l5 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function pfeilKnopf(klasse, label){
    var b = el('button', 'stimmen-pfeil ' + klasse); b.type = 'button';
    b.setAttribute('aria-label', label); b.innerHTML = PFEIL; return b;
  }
  function titelSetzen(box, ort){
    var band = box.closest('.stimmen-band');
    if (!band || !ort.titel || band.querySelector('.stimmen-titel')) return;
    var p = el('p', 'stimmen-titel');
    p.appendChild(el('span', 'stimmen-kicker', T.kicker));
    p.appendChild(document.createTextNode(ort.titel[S]));
    band.insertBefore(p, box);
  }

  /* ── Unterschrift kurz halten (26.12., Lilly) ──
     Unter dem Zitat steht nur „Art · Datum“. „gekürzt“, „übersetzt“ und
     „kein Heilversprechen“ stehen gesammelt in EINER Zeile unter dem Band. */
  function kurzeZeile(z){
    var t = z.split(' · '), datum = t.filter(function(x){ return /^\d{2}\/\d{4}$|^\d{4}\/\d{2}$/.test(x); })[0];
    /* Nur wenige, immer gleiche Bezeichnungen (26.12., Lilly) */
    if (EN){
      var en = /Group mentoring/i.test(z) ? 'Group mentoring'
        : /1:1 journey|5 sessions/i.test(z) ? '1:1 journey'
        : /1:1|Single session|Somatic session/i.test(z) ? '1:1 session'
        : /group/i.test(z) || /^Rage session/.test(z) ? 'Group session'
        : 'Session';
      return datum ? en + ' · ' + datum : en;
    }
    var art = /Gruppenmentoring/.test(z) ? 'Gruppenmentoring'
      : /1:1 Begleitung|5 Sessions/.test(z) ? '1:1 Begleitung'
      : /1:1|Einzelsession|Somatische Session/.test(z) ? '1:1 Session'
      : /Grupp|Wut-Session/.test(z) ? 'Gruppensession'
      : 'Session';
    return datum ? art + ' · ' + datum : art;
  }
  function sammelZeile(box, ort){
    var alle = ort.liste.map(function(s){ return s.zeile[S]; }).join(' ');
    var teile = [];
    if (EN){
      if (/shortened/.test(alle)) teile.push('some shortened');
      if (/AI-translated/.test(alle)) teile.push('some AI-translated from German');
      var fuss = teile.length ? 'Quotes: ' + teile.join(', ') + '.' : '';
      if (/promise of results/.test(alle)) fuss += ' Individual experiences, not a promise of results.';
      if (fuss) box.closest('.stimmen-band').appendChild(el('p', 'stimmen-fuss', fuss.trim()));
      return;
    }
    if (/gekürzt/.test(alle)) teile.push('teils gekürzt');
    if (/übersetzt/.test(alle)) teile.push('teils mit KI aus dem Englischen übersetzt');
    var text = teile.length ? 'Zitate ' + teile.join(', ') + '.' : '';
    if (/Heilversprechen/.test(alle)) text += ' Individuelle Erfahrungen, kein Heilversprechen.';
    if (text) box.closest('.stimmen-band').appendChild(el('p', 'stimmen-fuss', text.trim()));
  }

  /* ── Karussell ── */
  function karussell(box, ort){
    var liste = ort.liste;
    var auto = box.hasAttribute('data-auto') && !ruhig && liste.length > 1;
    var karte = el('div', 'stimmen-karte');
    var spur = el('div', 'stimmen-spur');
    spur.setAttribute('tabindex', '0');
    spur.setAttribute('aria-roledescription', T.karussell);
    spur.setAttribute('aria-label', T.kicker);

    liste.forEach(function(s, i){
      var f = el('figure', 'stimme');
      f.setAttribute('aria-roledescription', T.stimme);
      f.setAttribute('aria-label', (i + 1) + T.von + liste.length);
      var bq = el('blockquote', 'stimme-text');
      if (s.vorschau){
        f.classList.add('hat-vorschau');
        bq.appendChild(el('p', 'stimme-kurz', zitat(s.vorschau[S])));
      }
      bq.appendChild(el('p', 'stimme-voll', zitat(s.text[S])));
      f.appendChild(bq);
      f.appendChild(el('figcaption', 'stimme-zeile', kurzeZeile(s.zeile[S])));
      var mehr = el('button', 'stimme-mehr');
      mehr.type = 'button';
      mehr.setAttribute('aria-expanded', 'false');
      mehr.innerHTML = '<span>' + T.mehr + '</span>' + PFEIL;
      f.appendChild(mehr);
      spur.appendChild(f);
    });
    karte.appendChild(spur);

    var steuer = el('div', 'stimmen-steuer');
    var zurueck = pfeilKnopf('zurueck', T.zurueck);
    var vor = pfeilKnopf('vor', T.vor);
    var punkte = el('div', 'stimmen-punkte');
    liste.forEach(function(_, i){
      var p = el('button', 'stimmen-punkt'); p.type = 'button';
      p.setAttribute('aria-label', T.stimme + ' ' + (i + 1));
      p.addEventListener('click', function(){ gehe(i); pause(15000); });
      punkte.appendChild(p);
    });
    if (liste.length > 1){
      steuer.appendChild(zurueck); steuer.appendChild(punkte); steuer.appendChild(vor);
      karte.appendChild(steuer);
    }
    box.appendChild(karte);

    var folien = Array.prototype.slice.call(spur.children);
    var punktListe = Array.prototype.slice.call(punkte.children);
    var jetzt = 0;

    function index(){ return Math.round(spur.scrollLeft / Math.max(1, spur.clientWidth)); }
    function markieren(){
      jetzt = Math.min(folien.length - 1, Math.max(0, index()));
      punktListe.forEach(function(p, i){ p.setAttribute('aria-current', i === jetzt ? 'true' : 'false'); });
    }
    function gehe(i){
      i = (i + folien.length) % folien.length;
      spur.scrollTo({ left: i * spur.clientWidth, behavior: ruhig ? 'auto' : 'smooth' });
    }
    zurueck.addEventListener('click', function(){ gehe(jetzt - 1); pause(15000); });
    vor.addEventListener('click', function(){ gehe(jetzt + 1); pause(15000); });
    var warte = 0;
    spur.addEventListener('scroll', function(){ clearTimeout(warte); warte = setTimeout(markieren, 60); }, { passive: true });
    spur.addEventListener('keydown', function(e){
      if (e.key === 'ArrowRight'){ e.preventDefault(); gehe(jetzt + 1); }
      if (e.key === 'ArrowLeft'){ e.preventDefault(); gehe(jetzt - 1); }
    });

    /* Knopf „mehr lesen“: bei Vorschau-Satz immer, sonst nur, wenn der Text abgeschnitten ist */
    function knoepfePruefen(){
      folien.forEach(function(f){
        if (f.classList.contains('hat-vorschau') || f.classList.contains('offen')){ f.classList.add('lang'); return; }
        var p = f.querySelector('.stimme-voll');
        f.classList.toggle('lang', p.scrollHeight > p.clientHeight + 2);
      });
    }
    var offenGesamt = 0;
    folien.forEach(function(f){
      var knopf = f.querySelector('.stimme-mehr');
      knopf.addEventListener('click', function(){
        var unten = karte.getBoundingClientRect().bottom;
        var offen = f.classList.toggle('offen');
        knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
        knopf.querySelector('span').textContent = offen ? T.weniger : T.mehr;
        /* „nach oben aufklappen“: die Unterkante bleibt, wo sie war */
        var neu = karte.getBoundingClientRect().bottom;
        if (neu !== unten) window.scrollBy(0, neu - unten);
        offenGesamt = karte.querySelectorAll('.stimme.offen').length;
      });
    });

    /* Autoplay */
    var pausiertBis = 0, schweben = false, sichtbar = false;
    function pause(ms){ pausiertBis = Date.now() + ms; }
    if (auto){
      /* Nur eine echte Maus hält an. Am Handy meldet ein Antippen sonst
         „Maus darüber“ und das Karussell bliebe für immer stehen (05.12.). */
      karte.addEventListener('pointerenter', function(e){ if (e.pointerType === 'mouse') schweben = true; });
      karte.addEventListener('pointerleave', function(e){ if (e.pointerType === 'mouse') schweben = false; });
      karte.addEventListener('touchstart', function(){ pause(10000); }, { passive: true });
      karte.addEventListener('focusin', function(e){ if (e.target.matches && e.target.matches(':focus-visible')) schweben = true; });
      karte.addEventListener('focusout', function(){ schweben = false; });
      if ('IntersectionObserver' in window){
        new IntersectionObserver(function(e){ sichtbar = e[0].isIntersecting; }, { threshold: 0.3 }).observe(karte);
      } else sichtbar = true;
      setInterval(function(){
        if (!sichtbar || schweben || offenGesamt || Date.now() < pausiertBis || document.hidden) return;
        gehe(jetzt + 1);
      }, TAKT);
    }

    window.addEventListener('resize', function(){ knoepfePruefen(); gehe(jetzt); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(knoepfePruefen);
    setTimeout(knoepfePruefen, 300);
    knoepfePruefen();
    markieren();
  }

  /* ── Laufband ── */
  function laufband(box, ort){
    var liste = ort.liste;
    var bahn = el('div', 'laufband-bahn');
    function reihe(versteckt){
      var ul = el('ul', 'laufband-reihe');
      if (versteckt) ul.setAttribute('aria-hidden', 'true');
      liste.forEach(function(s){
        var li = el('li', 'laufband-stimme');
        li.appendChild(el('p', 'laufband-text', zitat(s.text[S])));
        li.appendChild(el('span', 'laufband-zeile', kurzeZeile(s.zeile[S])));
        ul.appendChild(li);
      });
      return ul;
    }
    var erste = reihe(false);
    bahn.appendChild(erste);
    bahn.appendChild(reihe(true));   /* zweite Reihe, damit es nahtlos weiterläuft */
    box.appendChild(bahn);

    var steuer = el('div', 'stimmen-steuer laufband-steuer');
    var zurueck = pfeilKnopf('zurueck', T.zurueck);
    var vor = pfeilKnopf('vor', T.vor);
    steuer.appendChild(zurueck); steuer.appendChild(vor);
    box.parentNode.insertBefore(steuer, box.nextSibling);
    if (ort.fuss && ort.fuss[S]){
      steuer.parentNode.insertBefore(el('p', 'laufband-fuss', ort.fuss[S]), steuer.nextSibling);
    }

    var x = 0, breite = 1, zuletzt = 0, pausiertBis = 0, schweben = false, sichtbar = true;
    var flug = null;   /* laufende Bewegung nach Pfeil-Klick */
    function messen(){ breite = Math.max(1, erste.getBoundingClientRect().width); }
    function schritt(){
      var li = erste.children[0];
      var gap = parseFloat(getComputedStyle(erste).columnGap) || 14;
      return li ? li.getBoundingClientRect().width + gap : 280;
    }
    function setzen(){
      x = ((x % breite) + breite) % breite;
      bahn.style.transform = 'translate3d(' + (-x) + 'px,0,0)';
    }
    function springen(richtung){
      pausiertBis = Date.now() + 6000;
      var ziel = x + richtung * schritt();
      if (ruhig){ x = ziel; setzen(); return; }
      flug = { von: x, nach: ziel, start: performance.now() };
    }
    zurueck.addEventListener('click', function(){ springen(-1); });
    vor.addEventListener('click', function(){ springen(1); });

    /* mit dem Finger oder der Maus ziehen */
    var zieh = null;
    box.addEventListener('pointerdown', function(e){
      zieh = { start: e.clientX, x: x, bewegt: false }; flug = null;
    });
    window.addEventListener('pointermove', function(e){
      if (!zieh) return;
      var d = e.clientX - zieh.start;
      if (Math.abs(d) > 4) zieh.bewegt = true;
      x = zieh.x - d; setzen();
    });
    function loslassen(){ if (zieh){ zieh = null; pausiertBis = Date.now() + 4000; } }
    window.addEventListener('pointerup', loslassen);
    window.addEventListener('pointercancel', loslassen);

    box.addEventListener('pointerenter', function(e){ if (e.pointerType === 'mouse') schweben = true; });
    box.addEventListener('pointerleave', function(e){ if (e.pointerType === 'mouse') schweben = false; });
    if ('IntersectionObserver' in window){
      new IntersectionObserver(function(e){ sichtbar = e[0].isIntersecting; }).observe(box);
    }

    function lauf(t){
      var dt = zuletzt ? Math.min(0.1, (t - zuletzt) / 1000) : 0;
      zuletzt = t;
      if (flug){
        var p = Math.min(1, (t - flug.start) / 520);
        var e = 1 - Math.pow(1 - p, 3);
        x = flug.von + (flug.nach - flug.von) * e;
        if (p >= 1) flug = null;
        setzen();
      } else if (!zieh && !ruhig && sichtbar && !schweben && !document.hidden && Date.now() > pausiertBis){
        x += TEMPO * dt; setzen();
      }
      requestAnimationFrame(lauf);
    }
    messen();
    window.addEventListener('resize', messen);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(messen);
    requestAnimationFrame(lauf);
  }

  /* Stimmen in einem Reiter (details): beim Aufklappen neu ausrichten */
  document.addEventListener('toggle', function(e){
    if (e.target.open && e.target.querySelector && e.target.querySelector('[data-stimmen]')) window.dispatchEvent(new Event('resize'));
  }, true);

  Array.prototype.slice.call(document.querySelectorAll('[data-stimmen]')).forEach(function(box){
    var ort = DATEN[box.getAttribute('data-stimmen')];
    if (!ort || !ort.liste || !ort.liste.length){
      var band = box.closest('.stimmen-band'); (band || box).hidden = true; return;
    }
    titelSetzen(box, ort);
    if (box.classList.contains('laufband')) laufband(box, ort);
    else karussell(box, ort);
    sammelZeile(box, ort);
  });
})();
