/* ── Mehr Bewegung beim Scrollen (04.12., Lilly) ──────────────────────
   Läuft VOR site.js: Hier bekommen Elemente nur ihre Effekt-Klasse und
   die Klasse „reveal“. Das Einblenden selbst steuert site.js (Klasse „da“),
   inklusive der Sicherung, dass nie etwas unsichtbar bleibt.
   Wer im System „Bewegung reduzieren“ eingestellt hat, sieht alles sofort
   (siehe site.css, prefers-reduced-motion). */
(function(){
  function alle(sel){ return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function geben(el, klasse){ el.classList.add('reveal', klasse); }

  /* Helle Felder auf Rot fliegen abwechselnd von links und rechts herein */
  alle('.box, .offline-teil, .gruppe-teaser, .nur-deutsch-teaser').forEach(function(el, i){
    geben(el, i % 2 ? 'eff-rechts' : 'eff-links');
  });

  /* Rot hinterlegte Kästen (z. B. „Alles darf da sein …“, Zitate) fliegen
     ebenfalls von der Seite herein, abwechselnd links und rechts (05.12.) */
  alle('.markiert, .pergament, .andock').forEach(function(el, i){
    geben(el, i % 2 ? 'eff-rechts' : 'eff-links');
  });

  /* Diagramme fliegen von der Seite herein und wachsen dabei (05.12.: mehr Bewegung) */
  alle('.methode-bild, .methode-mini, .venn').forEach(function(el){
    if (el.closest('.eff-tiefe')) return;
    geben(el.closest('figure') || el, 'eff-tiefe');
  });

  /* Bilder wischen von der Seite herein */
  alle('figure.bild, .box-bild, .teaser-bild, .weg-bild, .reihe-bild').forEach(function(el, i){
    geben(el, i % 2 ? 'eff-wisch-rechts' : 'eff-wisch');
  });

  /* Listenpunkte kommen nacheinander */
  alle('.punkte, .community-liste, .schritte, .formate').forEach(function(el){
    geben(el, 'eff-liste');
  });

  /* Überschriften in den Foto-Fenstern steigen sanft auf */
  alle('.fenster-inhalt .kapitel-kopf, .fenster-inhalt > h2, .fenster-inhalt .fenster-satz').forEach(function(el){
    geben(el, 'eff-aufstieg');
  });
})();
