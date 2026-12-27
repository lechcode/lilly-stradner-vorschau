/* Zählt nur auf den Link-Seiten (alle-links.html, all-links.html): Seite geöffnet und welcher Link angetippt wurde.
   Kein Cookie, nichts wird auf dem Gerät gespeichert, keine Angaben zur Person im Sheet. */
(function () {
  var ZIEL = 'https://script.google.com/macros/s/AKfycbxu4wqUYeg35pvNa4mQlfB65obCKqUgfc02YzerqcwwBrvkfvERK_j0oRrUYC6PMZGFAQ/exec';
  function zaehle(was) {
    if (location.hostname !== 'lillystradner.de') return;   // Vorschau zählt nicht mit
    try {
      fetch(ZIEL, { method: 'POST', mode: 'no-cors', keepalive: true, credentials: 'omit', referrerPolicy: 'no-referrer',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ zaehler: was }) }).catch(function () {});
    } catch (e) { /* Zählen darf den Link nie aufhalten */ }
  }
  zaehle((document.documentElement.lang === 'en' ? 'EN' : 'DE') + ' · Seite geöffnet');
  document.querySelectorAll('a[data-zaehl]').forEach(function (a) {
    a.addEventListener('click', function () { zaehle(a.dataset.zaehl); });
  });
})();
