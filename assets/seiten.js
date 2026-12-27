/* Verhalten aller Seiten, Deutsch und Englisch (27.12.2026). Sprache kommt aus <html lang>. */
(function(){
  'use strict';
  var ruhig = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s){ return document.querySelector(s); }
  function alle(s){ return Array.prototype.slice.call(document.querySelectorAll(s)); }

  var EN = /^en/i.test(document.documentElement.lang || '');
  function t(de, en){ return EN ? en : de; }

  /* ── Alte Links (…/#arbeit usw.) auf die neuen Unterseiten führen ── */
  var ALT = {
    'ueber-mich':'ueber-mich', arbeit:'meine-arbeit', methode:'meine-arbeit#methode', nerds:'meine-arbeit#nerds',
    essen:'meine-arbeit#essen', begleitung:'1-zu-1-angebot', einszueins:'1-zu-1-angebot', gruppen:'gruppenmentoring',
    community:'online-community', offline:'weitere-angebote', gruppenangebote:'gruppen-sessions',
    'offline-1zu1':'1-zu-1-vor-ort', retreat:'retreat', kontakt:'kontakt', hilfe:'hilfe'
  };
  if (EN) ALT = {
    'ueber-mich':'about-me', arbeit:'my-work', methode:'my-work#methode', nerds:'my-work#nerds',
    essen:'my-work#essen', begleitung:'1-1-journey', einszueins:'1-1-journey', gruppen:'more-offers',
    community:'more-offers', offline:'more-offers', gruppenangebote:'group-sessions',
    'offline-1zu1':'1-1-in-person', retreat:'more-offers', kontakt:'contact', hilfe:'help'
  };
  if ($('.hero')){
    var alt = ALT[location.hash.slice(1)];
    if (alt) location.replace(alt);
  }

  /* ── Menü ── */
  var knopf = $('#menue'), nav = $('#nav');
  function navSetzen(offen, tastatur){
    nav.dataset.offen = offen;
    knopf.setAttribute('aria-expanded', offen);
    document.body.style.overflow = offen ? 'hidden' : '';
    document.documentElement.classList.toggle('nav-offen', offen);
    alle('main, footer').forEach(function(el){ el.inert = offen; });
    if (offen && tastatur) setTimeout(function(){ nav.querySelector('a').focus(); }, 60);
  }
  knopf.addEventListener('click', function(e){ navSetzen(nav.dataset.offen !== 'true', e.detail === 0); });
  alle('.kopf a, .nav a').forEach(function(a){ a.addEventListener('click', function(){ navSetzen(false); }); });
  document.addEventListener('keydown', function(e){
    if (nav.dataset.offen !== 'true') return;
    if (e.key === 'Escape'){ navSetzen(false); knopf.focus(); }
    if (e.key === 'Tab'){
      var p = alle('.kopf a, .kopf button, .nav a').filter(function(el){
        var c = getComputedStyle(el); return el.getClientRects().length && c.visibility !== 'hidden' && c.opacity !== '0';
      });
      if (e.shiftKey && document.activeElement === p[0]){ e.preventDefault(); p[p.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === p[p.length - 1]){ e.preventDefault(); p[0].focus(); }
    }
  });
  window.addEventListener('pageshow', function(e){ if (e.persisted) navSetzen(false); });

  /* ── Einblenden. Prüft zusätzlich zum Observer selbst, damit nie etwas unsichtbar bleibt. ── */
  var teile = alle('.reveal');
  function zeigen(el){ el.classList.add('da'); }
  function einblenden(){
    var grenze = window.innerHeight * .94;
    teile = teile.filter(function(t){
      if (ruhig || t.getBoundingClientRect().top < grenze){ zeigen(t); return false; }
      return true;
    });
  }
  window.addEventListener('beforeprint', function(){ alle('.reveal').forEach(zeigen); });

  /* ── Lesefortschritt, schwebender Knopf, Foto-Fenster ── */
  var linie = $('.glutlinie'), ab = $('[data-cta-ab]') || $('.fenster'), fenster = alle('[data-fenster]');
  function beimScrollen(){
    var h = window.innerHeight, weg = document.documentElement.scrollHeight - h;
    linie.style.setProperty('--fortschritt', weg > 0 ? Math.min(1, window.scrollY / weg).toFixed(4) : 0);
    var imBild = alle('.einladung, footer').some(function(el){ var r = el.getBoundingClientRect(); return r.top < h && r.bottom > 0; });
    document.body.classList.toggle('cta-zeigen', !!ab && ab.getBoundingClientRect().bottom < h * .35 && !imBild);
    if (!ruhig) fenster.forEach(function(f){
      var r = f.getBoundingClientRect();
      if (r.bottom < -100 || r.top > h + 100) return;
      f.querySelector('.fenster-bild').style.transform = 'translate3d(0,' + ((r.top + r.height / 2 - h / 2) / (h + r.height) * -22).toFixed(2) + '%,0)';
    });
    einblenden();
  }
  ['scroll', 'resize', 'pageshow', 'load'].forEach(function(ev){ window.addEventListener(ev, beimScrollen, { passive: true }); });
  beimScrollen();

  /* ── Aufklappfeld über einen Link öffnen ── */
  function aufklappen(){
    var ziel = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    if (ziel && ziel.matches('details')) ziel.open = true;
  }
  window.addEventListener('hashchange', aufklappen);
  aufklappen();

  /* ── Regler 0 bis 10 ── */
  var skala = $('#skala');
  if (skala){
    var regler = $('#skala-wert'), zahl = skala.querySelector('.skala-zahl');
    var antworten = skala.querySelectorAll('[data-bereich]');
    var setzen = function(){
      zahl.textContent = regler.value;
      skala.style.setProperty('--wert', regler.value / 10);
    };
    var antwortZeigen = function(){
      var w = +regler.value, b = w >= 9 ? 'hoch' : w >= 6 ? 'gut' : w >= 3 ? 'mitte' : 'tief';
      antworten.forEach(function(a){ a.hidden = a.dataset.bereich !== b; });
    };
    ['pointerdown', 'keydown'].forEach(function(ev){ regler.addEventListener(ev, function(){ skala.classList.add('beruehrt'); }); });
    regler.addEventListener('input', function(){ skala.classList.add('beruehrt'); setzen(); });
    regler.addEventListener('change', antwortZeigen);
    regler.addEventListener('pointerup', antwortZeigen);   /* auch wer die 5 bestätigt, bekommt eine Antwort */
    regler.value = 5; setzen();
  }

  /* ── Methode: Welches Feld getroffen wurde, wird aus den Kreisen berechnet ── */
  var venn = $('.venn');
  if (venn){
    /* Wer von der 1:1-Seite zur Methode springt, bekommt darunter einen Weg zurück (Lilly 27.12.) */
    var zurueck = $('#zurueck-1-1');
    if (zurueck && new URLSearchParams(location.search).get('von') === '1-1') zurueck.hidden = false;
    var KREISE = [[215,210],[385,210],[300,357]], box = $('#methode-text');
    var lichter = venn.querySelectorAll('.lichter rect'), felder = venn.querySelectorAll('.feld'), texte = box.querySelectorAll('.feld-text');
    var feldAn = function(e){
      var m = venn.getScreenCTM(); if (!m) return '';
      var p = venn.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; p = p.matrixTransform(m.inverse());
      return KREISE.map(function(k, i){ return Math.hypot(p.x - k[0], p.y - k[1]) <= 165 ? i + 1 : ''; }).join('');
    };
    var markieren = function(k, id){ lichter.forEach(function(r){ r.classList.toggle(k, r.dataset.feld === id); }); };
    var waehlen = function(id, scrollen){
      if (!id) return;
      markieren('aktiv', id);
      felder.forEach(function(f){ f.setAttribute('aria-pressed', f.dataset.feld === id); });
      texte.forEach(function(t){ t.classList.toggle('zeigen', t.dataset.feld === id); });
      box.classList.add('gewaehlt');
      if (scrollen && box.getBoundingClientRect().top > window.innerHeight * .7)
        box.scrollIntoView({ behavior: ruhig ? 'auto' : 'smooth', block: 'center' });
    };
    waehlen('1');
    venn.addEventListener('click', function(e){ waehlen(feldAn(e), true); });
    venn.addEventListener('pointermove', function(e){ if (e.pointerType === 'mouse') markieren('hover', feldAn(e)); });
    venn.addEventListener('pointerleave', function(){ markieren('hover', ''); });
    felder.forEach(function(f){
      f.addEventListener('keydown', function(e){ if (e.key === 'Enter' || e.key === ' '){ e.preventDefault(); waehlen(f.dataset.feld); } });
    });
  }

  /* ── Kontaktformular ──
     Verschickt über Lillys Google-Skript (material/google/formulare.gs, Eintrag „kontakt“),
     Adresse steht als data-ziel am Formular in kontakt.html.
     Eingeschaltet am 26.12.2026. SCHARF = false schaltet den Versand wieder aus. */
  var SCHARF = true, form = $('#form');
  if (form){
    var meldung = $('#meldung'), danke = $('#danke'), thema = new URLSearchParams(location.search).get('thema');
    if (thema) form.thema.value = thema;
    form.addEventListener('submit', function(e){
      e.preventDefault();
      if (form.botcheck.value) return;
      if (!form.checkValidity()){ meldung.textContent = t('Mir fehlen noch Dein Name oder Deine E-Mail-Adresse.', 'I’m still missing your name or your email address.'); return; }
      if (!SCHARF){ meldung.textContent = t('Das Formular ist noch nicht aktiv. Schreib mir gern direkt per E-Mail.', 'The form isn’t active yet. Feel free to email me directly.'); return; }
      var knopf = form.querySelector('[type=submit]');
      knopf.disabled = true;
      meldung.textContent = t('Einen Moment …', 'One moment …');
      /* text/plain: so nimmt das Google-Skript die Daten ohne Zusatz-Anfrage an */
      fetch(form.dataset.ziel, {
        method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify({ formular: 'kontakt', seite: location.href, bestaetigungen: [], felder: [
          { frage: 'Name', antwort: form.elements.name.value.trim() },
          { frage: 'E-Mail-Adresse', antwort: form.elements.email.value.trim() },
          { frage: 'Worum geht es', antwort: form.elements.thema.value.trim() },
          { frage: 'Nachricht', antwort: form.elements.message.value.trim() }
        ] })
      }).then(function(r){ return r.json(); }).then(function(d){
        if (!d || !d.ok) throw new Error((d && d.fehler) || 'unbekannt');
        meldung.textContent = '';
        form.reset();
        form.hidden = true;
        danke.hidden = false;
        danke.scrollIntoView({ block: 'center' });
        danke.focus({ preventScroll: true });
      }).catch(function(){
        meldung.textContent = t('Das hat gerade nicht geklappt. Schreib mir gern direkt per E-Mail.', 'That didn’t work just now. Feel free to email me directly.');
      }).then(function(){ knopf.disabled = false; });
    });
  }
})();
