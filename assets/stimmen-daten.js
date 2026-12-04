/* ════════════════════════════════════════════════════════════════════
   STIMMEN (Testimonials) · alle an einer Stelle
   ────────────────────────────────────────────────────────────────────
   Hier stehen alle Kundenstimmen der Website. Neue Stimme ergänzen:
   einfach einen Eintrag { text: '…', zeile: '…' } in die passende Liste
   kopieren. Optional: hinweis: '…' (kleine Zeile darunter).

   Regeln (siehe Skill „lilly-testimonials“):
   · Zitate nie umformulieren. Tippfehler, Kleinschreibung, Emojis bleiben.
   · Kürzen nur mit […] und „gekürzt“ in der Zeile darunter.
   · Zeile: Kürzel · Art der Begleitung · Monat/Jahr (· gekürzt)
   · Nie volle Namen.

   Wo die Listen auf der Seite erscheinen (data-stimmen="…" in index.html):
   start        Startseite, läuft automatisch weiter
   einszueins   03a 1:1-Prozessbegleitung, zum Wischen
   gruppe       03b Gruppenmentoring, zum Wischen
   offline      04 Offline-Angebote, läuft automatisch weiter
   laufband     03c Community, Laufband mit kurzen Sätzen
   ════════════════════════════════════════════════════════════════════ */
window.STIMMEN = {

  start: [
    { text: '„Ich habe meinen Körper sehr gehasst und mich so für ihn geschämt […]. Nach unserer Zusammenarbeit fühlt es sich leichter an. Ich bin sanfter zu mir, liebevoller, verständnisvoller.“',
      zeile: 'Ch. · Online 1:1 · 05/2026 · gekürzt' },
    { text: '„Ich kam zu dir mit einer sehr großen Ablehnung gegen mich selbst und meinem Körper. Deine eigene Erfahrung zu dem Thema hat mich total abgeholt und mir gezeigt, das ich mit dem Gefühl nicht alleine bin. Das ich mich dafür nicht schämen muss. […] Wenn nun der Widerstand da ist, begegne ich ihm mit Weichheit anstatt mit Härte wie zuvor und das fühlt sich wirklich gut an.“',
      zeile: 'Fr. · Online 1:1 · 03/2026 · gekürzt' },
    { text: '„Ich durfte mit all dem da sein. Mit meiner Angst. Mit meinem Kontrollbedürfnis. Mit meiner Verletzlichkeit.“',
      zeile: 'Va. · Offline-Gruppe · 09/2026 · gekürzt' },
    { text: '„Deine Breathwork-Session war mit Abstand die schönste, die ich je erleben durfte.“',
      zeile: 'La. · Offline-Gruppe · 09/2026 · gekürzt' },
    { text: '„Diese Mischung aus Wärme, Intuition und Professionalität ist etwas ganz Besonderes.“',
      zeile: 'M. · Einzelsession · 08/2026 · gekürzt' }
  ],

  einszueins: [
    { text: '„Ich habe meinen Körper sehr gehasst und mich so für ihn geschämt, und ich wünschte mir so sehr eine Veränderung. Jedes Mal, wenn ich in Gesellschaft war, habe ich mich mit anderen Frauen verglichen […]. Und ich habe mich als Versagerin gefühlt. Nach unserer Zusammenarbeit fühlt es sich leichter an. Ich bin sanfter zu mir, liebevoller, verständnisvoller. Klar, die Trigger kommen hin und wieder mal auf, aber dennoch nicht mehr so mit dieser Intensität und ich registriere sie bewusster. […] Ich war abends immer sehr unruhig und habe dann gerne zu Schokolade gegriffen. Das hat sich tatsächlich verändert. Ich fühle diese abendliche Unruhe nicht mehr so stark. […] Und gerade dieser liebevolle Umgang und die Sanftmut mit mir selbst ist die größte Errungenschaft aus diesem Coaching.“',
      zeile: 'Ch. · Online 1:1 · 05/2026 · gekürzt' },
    { text: '„Ich kam zu dir mit einer sehr großen Ablehnung gegen mich selbst und meinem Körper. Deine eigene Erfahrung zu dem Thema hat mich total abgeholt und mir gezeigt, das ich mit dem Gefühl nicht alleine bin. Das ich mich dafür nicht schämen muss. […] Als wir dann in diese Anteile und den Widerstand gegangen sind, habe ich mich von dir sehr gut gehalten gefühlt und es war nicht so beängstigend, weil ich wusste dass du mit mir da bist. […] Wenn nun der Widerstand da ist, begegne ich ihm mit Weichheit anstatt mit Härte wie zuvor und das fühlt sich wirklich gut an.“',
      zeile: 'Fr. · Online 1:1 · 03/2026 · gekürzt' },
    { text: '„Meine Beziehung zum Atmen hat sich schon verändert, ich atme mittlerweile mit mehr Volumen und bin auch nicht mehr so schnell außer Atem. […] Und gerade die Session, wo wir beide im Vorfeld nicht wussten, was dran kommt, hat Lilly super gehalten, mich dort hingeführt, was gerade Raum braucht und gesehen werden möchte. […] Lilly gab mir immer das Gefühl sicher zu sein, auch wenn sie nicht im gleichen Raum ist wie ich. Ich konnte alles teilen, es gab kein Thema, das Tabu war und auch wenn im Nachgang etwas kam, konnte ich immer in unserem Austausch schreiben oder Lilly hat nochmal bei mir eingecheckt. […] Lilly steckt sehr viel Liebe in ihre Arbeit und das spürt man zu 100%.“',
      zeile: 'Je. · Online 1:1 · 07/2026 · gekürzt' },
    { text: '„Ich habe mein ganzes Leben lang gekämpft und versucht eine Rolle einzunehmen, in eine Form zu passen und alles für die Menschen in meinem Umfeld zu tun, um Anerkennung und Liebe zu erfahren. […] Lilly ist ein super geduldiger, herzlicher Mensch, die so gut zuhören und dir auch das Gefühl geben kann gesehen zu werden. Sie schenkt dir ihr Mitgefühl und sagt mit einer Bestimmtheit, die weder Druck noch Stress auslöst, was du für dich tun kannst, damit es dir besser geht. […] Die Essanfälle sind verschwunden und ich bin achtsam und bewusst, kann für mich selbst einstehen und muss nicht mehr für alles Anerkennung oder Aufmerksamkeit bekommen, denn ich schenke sie mir selbst. […] Es gibt keine Schublade oder Form mehr in die ich passen muss oder eine Rolle, die ich spielen soll.“',
      zeile: 'Ca. · 1:1, 12 Wochen · 12/2024 · gekürzt',
      hinweis: 'Individuelle Erfahrung, kein Heilversprechen' },
    { text: '„Es fiel mir richtig leicht dir zu erzählen was mich aktuell beschäftigt und ich hatte einfach voll das Gefühl, dass ich da sein darf mit allen Gefühlen und Gedanken ☺️ […] Und auch die Erfahrung, dass mein Körper von ganz allein diese kleinen Bewegungen machen wollte, war mega. […] Das jetzt zu erfahren, hat voll das Vertrauen in mich gestärkt 🥰“',
      zeile: 'Sab. · Online 1:1 · 03/2026 · gekürzt' },
    { text: '„Vom ersten Moment an habe ich mich bei ihr unglaublich sicher, gesehen und gehalten gefühlt. […] Diese Mischung aus Wärme, Intuition und Professionalität ist etwas ganz Besonderes. […] Sie hat nicht versucht, diesen Widerstand zu übergehen oder mich irgendwohin zu drängen. […] Ich hätte vorher nicht gedacht, dass sich in einer einzigen Session etwas so tiefes bewegen kann.“',
      zeile: 'M. · Einzelsession · 08/2026 · gekürzt' }
  ],

  gruppe: [
    { text: '„Vor dem Mentoring habe ich mich und meinen Körper eher als getrennt voneinander erlebt, wir hatten keine Beziehung zueinander beziehungsweise keine sehr positive. Jetzt habe ich viel mehr Verständnis für mich und meinen Körper und kann ihn mit liebevollem Blick betrachten. Natürlich fällt das nicht jeden Tag leicht, aber zum ersten Mal kann ich es ab und an. […] Durch die Begleitung und auch die tolle Frauenrunde habe ich mich in den Räumen unendlich wohl und angenommen gefühlt. Egal wie es mir ging, wie ich aussah oder wie fit ich mich gefühlt habe, ich habe mich immer so willkommen gefühlt. […] Außerdem fand ich die Kombination aus Audios und Live-Sessions richtig gut und hilfreich.“',
      zeile: 'Te. · Online-Gruppe · 03/2026 · gekürzt' },
    { text: '„Ehrlich gesagt kann ich jeder Frau empfehlen sich von Lilly begleiten zu lassen. Egal ob man einen konkreten Anlass hat oder einfach Teil einer tollen Frauenrunde sein will, Lillys Mentoring bereichert einen unfassbar.“',
      zeile: 'Te. · Online-Gruppe · 03/2026 · gekürzt' }
  ],

  offline: [
    { text: '„Ich war über die letzten Jahre wirklich schon in sehr, sehr vielen Live-Sessions und ich kann ganz ehrlich sagen: Deine Breathwork-Session war mit Abstand die schönste, die ich je erleben durfte. […] Ich habe mich bei dir so unglaublich sicher, gehalten und aufgehoben gefühlt. […] Du hast diesen Raum mit so viel Ruhe, Liebe und Sicherheit gehalten, dass ich mich wirklich komplett fallen lassen konnte. Ich konnte so viel loslassen, durcharbeiten und vor allem auch wirklich durchfühlen und durchleben.“',
      zeile: 'La. · Offline-Gruppe · 09/2026 · gekürzt' },
    { text: '„Ein Teil von mir wollte da eigentlich gar nicht hin. Ich hatte im Vorfeld richtig Widerstand. Die Vorstellung, beim Atmen die Kontrolle abzugeben, hat in mir sofort etwas ausgelöst. […] Sie hat einen Raum geschaffen, in dem ich meinen Widerstand nicht überwinden oder wegdrücken musste. Ich durfte mit all dem da sein. Mit meiner Angst. Mit meinem Kontrollbedürfnis. Mit meiner Verletzlichkeit. Durch ihre unglaubliche Präsenz und die Art, wie sie den Raum gehalten hat, konnte etwas in mir langsam weicher werden. Ich konnte atmen. […] Und obwohl wir mehrere Menschen in der Session waren, habe ich mich die ganze Zeit unglaublich gesehen und gehalten gefühlt.“',
      zeile: 'Va. · Offline-Gruppe · 09/2026 · gekürzt' },
    { text: '„Sie hat die Rage Session so wunderschön gehalten und einen Raum geschaffen, der sich zutiefst sicher, liebevoll und gehalten angefühlt hat. Ich habe eine tiefe Katharsis erlebt, als ob festsitzende Emotionen und stagnierende Energie sich endlich bewegen durften. Ich bin leichter, freier und verbundener mit mir selbst gegangen.“',
      zeile: 'Ra. · Female Rage Session vor Ort · 07/2026 · gekürzt',
      hinweis: 'Aus dem Englischen übersetzt (KI)' },
    { text: '„Diese erste Breathwork-Session mit dir hat mich auf so vielen Ebenen berührt. Du hast einen Raum geschaffen, in dem ich mich von Anfang bis Ende gesehen, gehalten und vollkommen sicher gefühlt habe. Ich hätte mir mein erstes Breathwork-Erlebnis wirklich nicht schöner vorstellen können. Deine ruhige, achtsame und gleichzeitig so präsente Art hat es mir ermöglicht, mich ganz auf den Prozess einzulassen […].“',
      zeile: 'Sar. · Offline 1:1 · 12/2026 · gekürzt' }
  ],

  laufband: [
    { text: '„Ich hab das Gefühl ich könnte Bäume ausreißen“', zeile: 'Teilnehmerin · Gruppensession · 08/2025' },
    { text: '„Konnte echt zum ersten mal schreien und weinen.“', zeile: 'Teilnehmerin · Gruppensession · 08/2025' },
    { text: '„danke dass du uns fühlen lässt was ich (wir) so oft "gerne" wegdrücken“', zeile: 'Teilnehmerin · Gruppensession · 08/2025' },
    { text: '„TAUSEND DANK, dass endlich das raus darf, was wir Jahrzehte schon herunterschlucken“', zeile: 'Teilnehmerin · Gruppensession · 08/2025' },
    { text: '„Ich konnte mich vollkommen fallen lassen und so tief fühlen.“', zeile: 'Teilnehmerin · Session · 04/2026' },
    { text: '„Ich habe mich noch nie so wohl und gut aufgehoben gefühlt“', zeile: 'Teilnehmerin · Session · 02/2026' },
    { text: '„Ich habe erkannt, dass ich noch mehr Grenzen setzen und für mich einstehen darf.“', zeile: 'Teilnehmerin · Online-Gruppe, Wut-Session · 08/2025' },
    { text: '„Diese Räume sind so wertvoll!“', zeile: 'Teilnehmerin · Online-Gruppe, Wut-Session · 08/2025' },
    { text: '„Ich bin immer wieder fasziniert, was alles in diesen Sessions passieren kann. Magisch!“', zeile: 'Teilnehmerin · Online-Gruppe, Wut-Session · 08/2025' },
    { text: '„Und am Schluss bin ich wie der Phönix aus der Asche raus.“', zeile: 'Teilnehmerin · Online-Gruppe, Wut-Session · 08/2025' },
    { text: '„Die Musik war so kraftvoll und hat mich so so gut getragen.“', zeile: 'Teilnehmerin · Gruppensession · 12/2025' },
    { text: '„Alleine deine ganze Art, wie du den Raum hältst ist sooo schön, berührend und wahnsinnig warm, haltend und toll.“', zeile: 'Teilnehmerin · Gruppensession · 12/2025' },
    { text: '„Ich habe absolut nicht damit gerechnet, dass ich so tief in das Thema einsteigen kann“', zeile: 'Teilnehmerin · Gruppensession · 12/2025' },
    { text: '„Ich bin mit einem ganz anderen Gedanken rein, aber es überkam mich ruck zuck mit meinem eigenen Schmerz.“', zeile: 'Teilnehmerin · Gruppensession · 08/2025' },
    { text: '„Ich hätte mir mein erstes Breathwork-Erlebnis wirklich nicht schöner vorstellen können.“', zeile: 'Sar. · Offline 1:1 · 12/2026' }
  ]
};
