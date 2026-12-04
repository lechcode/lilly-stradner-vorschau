/* ── Stimmen: Karussell und Laufband (04.12., Lilly) ──────────────────
   Die Texte stehen in assets/stimmen-daten.js. Hier wird nur gebaut:
   · <div class="stimmen" data-stimmen="start" data-auto>  → Karussell,
     läuft mit data-auto von selbst weiter, sonst nur per Wischen/Pfeil.
   · <div class="laufband" data-stimmen="laufband">        → Laufband.
   Lange Zitate sind gekürzt sichtbar; „ganz lesen“ klappt sie auf.
   Autoplay hält an bei Maus darüber, Antippen, Fokus und aufgeklapptem
   Zitat. Bei „Bewegung reduzieren“: kein Autoplay, kein laufendes Band. */
(function(){
  var DATEN = window.STIMMEN || {};
  var ruhig = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TAKT = 7000;   /* so lange bleibt eine Stimme stehen (Millisekunden) */

  function el(tag, klasse, text){
    var e = document.createElement(tag);
    if (klasse) e.className = klasse;
    if (text != null) e.textContent = text;
    return e;
  }
  var PFEIL = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M10 3L5 8l5 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  /* ── Karussell ── */
  function karussell(box, liste){
    var auto = box.hasAttribute('data-auto') && !ruhig && liste.length > 1;
    var karte = el('div', 'stimmen-karte');
    var spur = el('div', 'stimmen-spur');
    spur.setAttribute('tabindex', '0');
    spur.setAttribute('aria-roledescription', 'Karussell');
    spur.setAttribute('aria-label', 'Stimmen');

    liste.forEach(function(s, i){
      var f = el('figure', 'stimme');
      f.setAttribute('aria-roledescription', 'Stimme');
      f.setAttribute('aria-label', (i + 1) + ' von ' + liste.length);
      var bq = el('blockquote', 'stimme-text');
      bq.appendChild(el('p', null, s.text));
      f.appendChild(bq);
      var unten = el('figcaption', 'stimme-zeile', s.zeile);
      if (s.hinweis) unten.appendChild(el('span', 'stimme-hinweis', s.hinweis));
      f.appendChild(unten);
      var mehr = el('button', 'stimme-mehr');
      mehr.type = 'button';
      mehr.setAttribute('aria-expanded', 'false');
      mehr.innerHTML = '<span>ganz lesen</span>' + PFEIL;
      f.appendChild(mehr);
      spur.appendChild(f);
    });
    karte.appendChild(spur);

    var steuer = el('div', 'stimmen-steuer');
    var zurueck = el('button', 'stimmen-pfeil zurueck'); zurueck.type = 'button';
    zurueck.setAttribute('aria-label', 'Vorherige Stimme'); zurueck.innerHTML = PFEIL;
    var vor = el('button', 'stimmen-pfeil vor'); vor.type = 'button';
    vor.setAttribute('aria-label', 'Nächste Stimme'); vor.innerHTML = PFEIL;
    var punkte = el('div', 'stimmen-punkte');
    liste.forEach(function(_, i){
      var p = el('button', 'stimmen-punkt'); p.type = 'button';
      p.setAttribute('aria-label', 'Stimme ' + (i + 1));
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

    /* gekürzte Ansicht: Knopf nur, wenn wirklich etwas abgeschnitten ist */
    function knoepfePruefen(){
      folien.forEach(function(f){
        var p = f.querySelector('.stimme-text p');
        var offen = f.classList.contains('offen');
        f.classList.toggle('lang', offen || p.scrollHeight > p.clientHeight + 2);
      });
    }
    folien.forEach(function(f){
      var knopf = f.querySelector('.stimme-mehr');
      knopf.addEventListener('click', function(){
        var unten = karte.getBoundingClientRect().bottom;
        var offen = f.classList.toggle('offen');
        knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
        knopf.querySelector('span').textContent = offen ? 'weniger' : 'ganz lesen';
        /* „nach oben aufklappen“: die Unterkante bleibt, wo sie war */
        var neu = karte.getBoundingClientRect().bottom;
        if (offen && neu > unten) window.scrollBy(0, neu - unten);
        offenZaehlen();
      });
    });
    var offenGesamt = 0;
    function offenZaehlen(){ offenGesamt = karte.querySelectorAll('.stimme.offen').length; }

    /* Autoplay */
    var pausiertBis = 0, schweben = false, sichtbar = false;
    function pause(ms){ pausiertBis = Date.now() + ms; }
    if (auto){
      karte.addEventListener('mouseenter', function(){ schweben = true; });
      karte.addEventListener('mouseleave', function(){ schweben = false; });
      karte.addEventListener('touchstart', function(){ pause(12000); }, { passive: true });
      karte.addEventListener('focusin', function(){ schweben = true; });
      karte.addEventListener('focusout', function(){ schweben = false; });
      if ('IntersectionObserver' in window){
        new IntersectionObserver(function(e){ sichtbar = e[0].isIntersecting; }, { threshold: 0.5 }).observe(karte);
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
  function laufband(box, liste){
    var bahn = el('div', 'laufband-bahn');
    function reihe(versteckt){
      var ul = el('ul', 'laufband-reihe');
      if (versteckt) ul.setAttribute('aria-hidden', 'true');
      liste.forEach(function(s){
        var li = el('li', 'laufband-stimme');
        li.appendChild(el('q', null, s.text.replace(/^„|“$/g, '')));
        li.appendChild(el('span', 'laufband-zeile', s.zeile));
        ul.appendChild(li);
      });
      return ul;
    }
    bahn.appendChild(reihe(false));
    if (!ruhig) bahn.appendChild(reihe(true));
    box.appendChild(bahn);
  }

  Array.prototype.slice.call(document.querySelectorAll('[data-stimmen]')).forEach(function(box){
    var liste = DATEN[box.getAttribute('data-stimmen')];
    if (!liste || !liste.length) { box.hidden = true; return; }
    if (box.classList.contains('laufband')) laufband(box, liste);
    else karussell(box, liste);
  });
})();
