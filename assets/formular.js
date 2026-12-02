/* ═══════════════════════════════════════════════════════════════
   formular.js · wiederverwendbare Anmelde-/Wartelisten-Formulare
   (01.12.2026, zuerst für die Community-Anmeldung)

   So benutzt man es für ein neues Formular (z. B. Warteliste Retreat):
   1. <form data-formular="retreat" data-ziel="WEB-APP-ADRESSE" novalidate>
      data-formular = Name, der im Google-Skript unter FORMULARE steht.
   2. Jedes Feld, das ins Sheet soll, bekommt data-frage="Spaltenname".
      Gruppen aus Kreisen/Häkchen: data-frage am umgebenden <div class="frage">.
   3. Pflicht: required. Prüfungen: data-pruefung="telefon" | "email".
   4. Pflicht-Bestätigungen in <div data-bestaetigungen>, jedes Häkchen mit
      required und data-kurz="Spaltenname". Der volle Wortlaut geht mit.
   5. Danke-Ansicht: <section data-danke-fuer="FORMULAR-ID" hidden>,
      optional ein Link mit data-danke-link (Adresse kommt vom Google-Skript).
   6. Mehrere Listen in einem Formular: Bereich mit data-teil="NAME" (siehe einsammeln).
   ═══════════════════════════════════════════════════════════════ */
(function(){
  'use strict';

  var TEXT = {
    pflicht:   'Bitte fülle dieses Feld aus.',
    haken:     'Bitte bestätige diesen Punkt.',
    auswahl:   'Bitte wähle eine Antwort aus.',
    telefon:   'Bitte gib Deine Nummer mit Ländervorwahl an, zum Beispiel +49 151 2345678.',
    email:     'Diese E-Mail-Adresse sieht noch nicht ganz richtig aus.',
    braucht:   'Damit ich Dir schreiben kann, gib bitte noch Deine E-Mail-Adresse an.',
    sonst:     'Magst Du kurz schreiben, was Du mit „Sonstiges“ meinst?',
    zusammen:  'Fast geschafft: Bitte schau noch einmal auf die markierten Stellen.',
    senden:    'Wird gesendet …',
    fehler:    'Das hat gerade leider nicht geklappt. Deine Eingaben sind noch da, versuch es bitte gleich noch einmal. Wenn es weiter hakt, schreib mir über das Kontaktformular.',
    offline:   'Gerade scheint keine Internetverbindung zu bestehen. Deine Eingaben sind noch da, versuch es bitte gleich noch einmal.',
    nochNicht: 'Vorschau: Das Formular ist noch nicht mit Google verbunden. In der fertigen Fassung kommt jetzt die Danke-Ansicht.'
  };

  /* 02.12.: englische Seiten (<html lang="en">) bekommen englische Meldungen */
  if ((document.documentElement.lang || '').slice(0, 2) === 'en'){
    TEXT = {
      pflicht:   'Please fill in this field.',
      haken:     'Please confirm this point.',
      auswahl:   'Please choose one answer.',
      telefon:   'Please enter your number with country code, for example +44 7700 900123.',
      email:     'This email address doesn’t look quite right yet.',
      braucht:   'So I can write to you, please add your email address.',
      sonst:     'Could you briefly say what you mean by “other”?',
      zusammen:  'Almost there: please have another look at the marked fields.',
      senden:    'Sending …',
      fehler:    'Sorry, that didn’t work just now. Your answers are still here, please try again in a moment. If it keeps failing, send me a message on Instagram.',
      offline:   'There seems to be no internet connection right now. Your answers are still here, please try again in a moment.',
      nochNicht: 'Preview: this form is not connected to Google yet.'
    };
  }

  function text(el){ return (el.textContent || '').replace(/\s+/g, ' ').trim(); }

  /* Fehlermeldung direkt am Feld (bzw. am Häkchen) anzeigen */
  function markieren(ziel, nachricht){
    var zu = ziel.closest('details');
    if (zu) zu.open = true;               /* Fehler im zugeklappten Bereich sichtbar machen */
    var halter = ziel.closest('.feld, .haken, .frage') || ziel;
    halter.classList.add('fehlerhaft');
    var id = (ziel.id || ziel.name) + '-fehler';
    var p = document.getElementById(id);
    if (!p){
      p = document.createElement('span');   /* span, weil es auch in einem <label> stehen kann */
      p.className = 'fehlertext';
      p.id = id;
      halter.appendChild(p);
    }
    p.textContent = nachricht;
    ziel.setAttribute('aria-invalid', 'true');
    ziel.setAttribute('aria-describedby', id);
  }
  function aufraeumen(form){
    form.querySelectorAll('.fehlerhaft').forEach(function(h){ h.classList.remove('fehlerhaft'); });
    form.querySelectorAll('.fehlertext').forEach(function(p){ p.remove(); });
    form.querySelectorAll('[aria-invalid]').forEach(function(f){ f.removeAttribute('aria-invalid'); f.removeAttribute('aria-describedby'); });
  }

  function pruefen(form){
    aufraeumen(form);
    var fehler = [];
    form.querySelectorAll('input, textarea, select').forEach(function(f){
      if (f.name === 'botcheck' || f.disabled) return;
      var wert = (f.value || '').trim();
      if (f.type === 'checkbox'){
        if (f.required && !f.checked){ markieren(f, TEXT.haken); fehler.push(f); }
        var braucht = f.dataset.braucht && form.querySelector('[name="' + f.dataset.braucht + '"]');
        if (f.checked && braucht && !braucht.value.trim()){ markieren(braucht, TEXT.braucht); fehler.push(braucht); }
        var sonst = f.dataset.sonst && document.getElementById(f.dataset.sonst);
        if (f.checked && sonst && !sonst.value.trim()){ markieren(sonst, TEXT.sonst); fehler.push(sonst); }
        return;
      }
      if (f.type === 'radio') return;
      if (f.required && !wert){ markieren(f, TEXT.pflicht); fehler.push(f); return; }
      if (wert && f.dataset.pruefung === 'telefon'){
        var ziffern = wert.replace(/[^\d]/g, '');
        if (!/^(\+|00)/.test(wert) || ziffern.length < 7 || /[^\d+\s()\/.-]/.test(wert)){ markieren(f, TEXT.telefon); fehler.push(f); }
      }
      if (wert && f.dataset.pruefung === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(wert)){ markieren(f, TEXT.email); fehler.push(f); }
    });
    /* 02.12.: Pflicht-Auswahl bei Kreisen: <div class="frage" data-pflicht> */
    form.querySelectorAll('.frage[data-pflicht]').forEach(function(g, i){
      if (!g.querySelector('input:checked')){
        if (!g.id) g.id = 'pflichtgruppe-' + i;
        markieren(g, TEXT.auswahl);
        var erstes = g.querySelector('input');
        if (erstes) fehler.push(erstes);
      }
    });
    return fehler;
  }

  /* Alles einsammeln, was ins Sheet und in die E-Mail soll.
     02.12.: Ein Formular kann mehrere Listen füttern (z. B. Warteliste
     Gruppenmentoring + Retreat). Felder in einem Bereich mit data-teil="NAME"
     gehören nur zu dieser Liste, alle anderen Felder (Name, Nummer, E-Mail,
     Bestätigungen) gehen in jede Liste. Ein Zusatz-Bereich wird nur
     mitgeschickt, wenn darin mindestens eine Angabe gemacht wurde. */
  function antwortVon(el){
    if (el.matches('input[type=checkbox]')) return el.checked ? 'Ja' : '';
    if (el.matches('input, textarea, select')) return el.value.trim();
    var teile = [];
    el.querySelectorAll('input:checked').forEach(function(c){
      var t = c.value;
      var sonst = c.dataset.sonst && document.getElementById(c.dataset.sonst);
      if (sonst && sonst.value.trim()) t += ': ' + sonst.value.trim();
      teile.push(t);
    });
    return teile.join(', ');
  }
  function einsammeln(form){
    var haupt = form.dataset.formular;
    var gemeinsam = [], bestaetigungen = [], eigene = {}, reihe = [];
    form.querySelectorAll('[data-frage]').forEach(function(el){
      var eintrag = { frage: el.dataset.frage, antwort: antwortVon(el) };
      var bereich = el.closest('[data-teil]');
      if (!bereich){ gemeinsam.push(eintrag); return; }
      var n = bereich.dataset.teil;
      if (!eigene[n]){ eigene[n] = { felder: [], angaben: false }; reihe.push(n); }
      eigene[n].felder.push(eintrag);
      if (eintrag.antwort) eigene[n].angaben = true;
    });
    form.querySelectorAll('[data-bestaetigungen] input[type=checkbox]').forEach(function(c){
      if (c.checked) bestaetigungen.push({ titel: c.dataset.kurz || c.name, text: text(c.closest('label')) });
    });
    var daten = {
      formular: haupt,
      felder: gemeinsam.concat(eigene[haupt] ? eigene[haupt].felder : []),
      bestaetigungen: bestaetigungen,
      seite: location.href.split('#')[0],
      botcheck: (form.querySelector('[name=botcheck]') || {}).value || ''
    };
    if (reihe.length){
      daten.teile = [{ formular: haupt, felder: daten.felder, bestaetigungen: bestaetigungen }];
      reihe.forEach(function(n){
        if (n !== haupt && eigene[n].angaben){
          daten.teile.push({ formular: n, felder: gemeinsam.concat(eigene[n].felder), bestaetigungen: bestaetigungen });
        }
      });
    }
    return daten;
  }

  function dankeZeigen(form, link){
    var danke = document.querySelector('[data-danke-fuer="' + form.id + '"]');
    if (!danke) return;
    var a = danke.querySelector('[data-danke-link]');
    if (a){
      if (link){ a.href = link; }
      else { a.closest('p').hidden = true; }
    }
    form.hidden = true;
    danke.hidden = false;
    danke.focus();
    danke.scrollIntoView({ block: 'start' });
  }

  /* 02.12.: Vorauswahl über die Adresse, z. B. english-offers.html?auswahl=retreat */
  var vorauswahl = new URLSearchParams(location.search).getAll('auswahl');

  document.querySelectorAll('form[data-formular]').forEach(function(form){
    vorauswahl.forEach(function(n){
      var feld = form.querySelector('input[type=checkbox][name="' + n.replace(/[^\w-]/g, '') + '"]');
      if (feld) feld.checked = true;
    });
    var knopf = form.querySelector('[type=submit]');
    var meldung = form.querySelector('.formular-meldung');
    var knopfInhalt = knopf ? knopf.innerHTML : '';

    /* Fehlermarkierung verschwindet, sobald man das Feld korrigiert */
    form.addEventListener('input', function(e){
      var h = e.target.closest('.fehlerhaft');
      if (h){ h.classList.remove('fehlerhaft'); var p = h.querySelector('.fehlertext'); if (p) p.remove(); e.target.removeAttribute('aria-invalid'); }
    });

    form.addEventListener('submit', function(e){
      e.preventDefault();
      meldung.textContent = '';
      var fehler = pruefen(form);
      if (fehler.length){
        meldung.textContent = TEXT.zusammen;
        fehler[0].focus();
        return;
      }
      var daten = einsammeln(form);
      if (daten.botcheck){ dankeZeigen(form, ''); return; }   /* Spam: so tun, als ob */

      var ziel = form.dataset.ziel;
      if (!ziel){ meldung.textContent = TEXT.nochNicht; return; }

      knopf.disabled = true;
      knopf.textContent = TEXT.senden;
      /* text/plain: so akzeptiert das Google-Skript die Daten ohne Zusatz-Anfrage */
      fetch(ziel, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(daten) })
        .then(function(r){ return r.json(); })
        .then(function(d){
          if (d && d.ok){ dankeZeigen(form, d.link || ''); }
          else { throw new Error((d && d.fehler) || 'unbekannt'); }
        })
        .catch(function(){
          meldung.textContent = navigator.onLine === false ? TEXT.offline : TEXT.fehler;
          knopf.disabled = false;
          knopf.innerHTML = knopfInhalt;
        });
    });
  });
})();
