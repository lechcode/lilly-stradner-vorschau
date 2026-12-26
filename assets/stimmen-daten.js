/* ── Stimmen: alle Testimonials an EINER Stelle (Stand 04.12.2026) ─────
   Regeln (Lilly):
   · Zitate nie umformulieren. Kürzen nur mit […], dann „gekürzt“ / „shortened“.
     Tippfehler und Emojis bleiben.
   · Keine Namen, keine Kürzel. Unterschrift: Art der Session · Monat/Jahr.
   · Übersetzungen kennzeichnen: „Aus dem Englischen übersetzt (KI)“ /
     „AI-translated from German“.
   · Caros Zitat immer mit „Individuelle Erfahrung, kein Heilversprechen“ /
     „Individual experience, not a promise of results“.

   Aufbau: jede Stelle (start, arbeit …) hat einen Titel und eine Liste.
   Jede Stimme: text, zeile (Unterschrift) und, bei langen Zitaten,
   vorschau (der Satz, der zuerst zu sehen ist). Immer [Deutsch, Englisch].
   Die Anführungszeichen setzt stimmen.js selbst, also hier ohne „“.
   Welche Stelle auf der Seite welche Liste zeigt: data-stimmen="…" in index.html. */
(function(){
  var Z = {   /* Unterschriften, die mehrfach vorkommen */
    c1:   [`1:1 Begleitung online · 5 Sessions · 05/2026 · gekürzt`, `1:1 online · 5 sessions · 05/2026 · shortened · AI-translated from German`],
    s07:  [`Somatische Session online · 03/2026 · gekürzt`, `Somatic session online · 03/2026 · shortened · AI-translated from German`],
    bwg:  [`Breathwork-Gruppe vor Ort · 09/2026 · gekürzt`, `Breathwork group in person · 09/2026 · shortened · AI-translated from German`],
    einz: [`Einzelsession · 08/2026 · gekürzt`, `Single session · 08/2026 · shortened · AI-translated from German`],
    wut:  [`Wut-Session online, Gruppe · 08/2025 · gekürzt`, `Rage session online, group · 08/2025 · shortened · AI-translated from German`],
    grm:  [`Gruppenmentoring online · 12 Wochen · 2025/26 · gekürzt`, `Group mentoring online · 12 weeks · 2025/26 · shortened · AI-translated from German`],
    gs:   [`Gruppensession · 08/2025`, `Group session · 08/2025`],
    gso:  [`Gruppensession online · 12/2025`, `Group session online · 12/2025`],
    wso:  [`Wut-Session online · 08/2025`, `Rage session online · 08/2025`]
  };

  var LAUFBAND = {
    titel: [`Direkt nach der Session`, `Right after the session`],
    fuss:  [null, `AI-translated from German`],
    liste: [
      { text: [`Ich hab das Gefühl ich könnte Bäume ausreißen`, `I feel like I could pull up trees`], zeile: Z.gs },
      { text: [`Konnte echt zum ersten mal schreien und weinen.`, `I was really able to scream and cry for the first time.`], zeile: Z.gs },
      { text: [`danke dass du uns fühlen lässt was ich (wir) so oft "gerne" wegdrücken`, `thank you for letting us feel what I (we) so often "like" to push away`], zeile: Z.gs },
      { text: [`TAUSEND DANK, dass endlich das raus darf, was wir Jahrzehte schon herunterschlucken`, `A THOUSAND THANKS that what we have been swallowing for decades is finally allowed out`], zeile: Z.gs },
      { text: [`Ich bin mit einem ganz anderen Gedanken rein, aber es überkam mich ruck zuck mit meinem eigenen Schmerz.`, `I went in with a completely different thought, but in no time my own pain washed over me.`], zeile: Z.gs },
      { text: [`Ich konnte mich vollkommen fallen lassen und so tief fühlen.`, `I could let go completely and feel so deeply.`], zeile: [`Session · 04/2026`, `Session · 04/2026`] },
      { text: [`Ich habe mich noch nie so wohl und gut aufgehoben gefühlt`, `I have never felt so comfortable and so well taken care of`], zeile: [`Session · 02/2026`, `Session · 02/2026`] },
      { text: [`Diese Räume sind so wertvoll!`, `These spaces are so valuable!`], zeile: Z.wso },
      { text: [`Ich bin immer wieder fasziniert, was alles in diesen Sessions passieren kann. Magisch!`, `I'm fascinated again and again by everything that can happen in these sessions. Magical!`], zeile: Z.wso },
      { text: [`Die Musik war so kraftvoll und hat mich so so gut getragen.`, `The music was so powerful and carried me so, so well.`], zeile: Z.gso },
      { text: [`Alleine deine ganze Art, wie du den Raum hältst ist sooo schön, berührend und wahnsinnig warm, haltend und toll.`, `Just the whole way you hold the space is sooo beautiful, touching and incredibly warm, holding and wonderful.`], zeile: Z.gso },
      { text: [`Ich habe absolut nicht damit gerechnet, dass ich so tief in das Thema einsteigen kann`, `I absolutely didn't expect to be able to go so deep into the topic`], zeile: Z.gso }
    ]
  };

  window.STIMMEN = {

    /* 02 Meine Arbeit: was im Körper passiert */
    arbeit: {
      titel: [`Was im Körper passiert`, `What happens in the body`],
      liste: [
        { text: [`Die Erfahrung der emotionalen Verkörperung war etwas ganz Neues. Eine Situation, die ich vorher sage und schreibe 30 Jahren erlebt habe, durfte sich in einer Session nach außen hin verkörpern und sich in Bewegung wie zum Beispiel zittern etc. zeigen. […] Das war unglaublich und es hat eine intensiven Kontakt zu meinem Körper hergestellt, der sich vorher immer wie abgeschnitten von mir angefühlt hat.`,
                 `The experience of emotional embodiment was something completely new. A situation I had experienced a full 30 years ago was allowed to become embodied in a session and show itself in movement, for example shaking. […] It was incredible, and it created an intense contact with my body, which had always felt cut off from me before.`],
          vorschau: [`Eine Situation, die ich vorher sage und schreibe 30 Jahren erlebt habe, durfte sich in einer Session nach außen hin verkörpern und sich in Bewegung wie zum Beispiel zittern etc. zeigen.`,
                     `A situation I had experienced a full 30 years ago was allowed to become embodied in a session and show itself in movement, for example shaking.`],
          zeile: Z.c1 },
        { text: [`Und auch die Erfahrung, dass mein Körper von ganz allein diese kleinen Bewegungen machen wollte, war mega. […] Das jetzt zu erfahren, hat voll das Vertrauen in mich gestärkt 🥰`,
                 `And the experience that my body wanted to make these small movements all by itself was amazing. […] Experiencing this now has really strengthened my trust in myself 🥰`],
          zeile: Z.s07 }
      ]
    },

    /* 03a 1:1 Begleitung online */
    einszueins: {
      titel: [`Aus der 1:1 Begleitung`, `From the 1:1 journey`],
      liste: [
        { text: [`Ich habe meinen Körper sehr gehasst und mich so für ihn geschämt, und ich wünschte mir so sehr eine Veränderung. Jedes Mal, wenn ich in Gesellschaft war, habe ich mich mit anderen Frauen verglichen […]. Und ich habe mich als Versagerin gefühlt. Nach unserer Zusammenarbeit fühlt es sich leichter an. Ich bin sanfter zu mir, liebevoller, verständnisvoller. Klar, die Trigger kommen hin und wieder mal auf, aber dennoch nicht mehr so mit dieser Intensität und ich registriere sie bewusster. […] Ich war abends immer sehr unruhig und habe dann gerne zu Schokolade gegriffen. Das hat sich tatsächlich verändert. Ich fühle diese abendliche Unruhe nicht mehr so stark. […] Und gerade dieser liebevolle Umgang und die Sanftmut mit mir selbst ist die größte Errungenschaft aus diesem Coaching.`,
                 `I really hated my body and was so ashamed of it, and I wished so much for a change. Every time I was around other people, I compared myself to other women […]. And I felt like a failure. After our work together, it feels lighter. I am gentler with myself, more loving, more understanding. Sure, the triggers still come up now and then, but no longer with that intensity, and I notice them more consciously. […] In the evenings I was always very restless and would reach for chocolate. That has actually changed. I don't feel that evening restlessness as strongly anymore. […] And it is exactly this loving way of treating myself, this gentleness with myself, that is the biggest achievement of this coaching.`],
          vorschau: [`Ich bin sanfter zu mir, liebevoller, verständnisvoller.`, `I am gentler with myself, more loving, more understanding.`],
          zeile: Z.c1 },
        { text: [`Ich habe mein ganzes Leben lang gekämpft und versucht eine Rolle einzunehmen, in eine Form zu passen und alles für die Menschen in meinem Umfeld zu tun, um Anerkennung und Liebe zu erfahren. […] Lilly ist ein super geduldiger, herzlicher Mensch, die so gut zuhören und dir auch das Gefühl geben kann gesehen zu werden. Sie schenkt dir ihr Mitgefühl und sagt mit einer Bestimmtheit, die weder Druck noch Stress auslöst, was du für dich tun kannst, damit es dir besser geht. […] Die Essanfälle sind verschwunden und ich bin achtsam und bewusst, kann für mich selbst einstehen und muss nicht mehr für alles Anerkennung oder Aufmerksamkeit bekommen, denn ich schenke sie mir selbst. […] Es gibt keine Schublade oder Form mehr in die ich passen muss oder eine Rolle, die ich spielen soll.`,
                 `My whole life I fought and tried to take on a role, to fit into a mould and to do everything for the people around me in order to receive recognition and love. […] Lilly is a super patient, warm-hearted person who listens so well and can give you the feeling of being seen. She gives you her compassion and tells you, with a firmness that causes neither pressure nor stress, what you can do for yourself so that you feel better. […] The binge-eating episodes have disappeared, and I am mindful and aware, can stand up for myself and no longer need recognition or attention for everything, because I give it to myself. […] There is no longer a box or mould I have to fit into, or a role I have to play.`],
          vorschau: [`Es gibt keine Schublade oder Form mehr in die ich passen muss oder eine Rolle, die ich spielen soll.`, `There is no longer a box or mould I have to fit into, or a role I have to play.`],
          zeile: [`1:1 Begleitung · 12 Wochen · 12/2024 · gekürzt · Individuelle Erfahrung, kein Heilversprechen`, `1:1 journey · 12 weeks · 12/2024 · shortened · AI-translated from German · Individual experience, not a promise of results`] },
        { text: [`Meine Beziehung zum Atmen hat sich schon verändert, ich atme mittlerweile mit mehr Volumen und bin auch nicht mehr so schnell außer Atem. […] Und gerade die Session, wo wir beide im Vorfeld nicht wussten, was dran kommt, hat Lilly super gehalten, mich dort hingeführt, was gerade Raum braucht und gesehen werden möchte. […] Lilly gab mir immer das Gefühl sicher zu sein, auch wenn sie nicht im gleichen Raum ist wie ich. Ich konnte alles teilen, es gab kein Thema, das Tabu war und auch wenn im Nachgang etwas kam, konnte ich immer in unserem Austausch schreiben oder Lilly hat nochmal bei mir eingecheckt. […] Lilly steckt sehr viel Liebe in ihre Arbeit und das spürt man zu 100%.`,
                 `My relationship with breathing has already changed: I now breathe with more volume and don't get out of breath so quickly anymore. […] And especially the session where neither of us knew beforehand what would come up, Lilly held beautifully and guided me to what needed space and wanted to be seen. […] Lilly always gave me the feeling of being safe, even though she wasn't in the same room as me. I could share everything, there was no topic that was taboo, and even if something came up afterwards, I could always write to her or Lilly checked in with me again. […] Lilly puts so much love into her work, and you feel it 100%.`],
          vorschau: [`Lilly gab mir immer das Gefühl sicher zu sein, auch wenn sie nicht im gleichen Raum ist wie ich.`, `Lilly always gave me the feeling of being safe, even though she wasn't in the same room as me.`],
          zeile: [`1:1 Breathwork online · 5 Sessions · 07/2026 · gekürzt`, `1:1 breathwork online · 5 sessions · 07/2026 · shortened · AI-translated from German`] },
        { text: [`Ich kam zu dir mit einer sehr großen Ablehnung gegen mich selbst und meinem Körper. Deine eigene Erfahrung zu dem Thema hat mich total abgeholt und mir gezeigt, das ich mit dem Gefühl nicht alleine bin. Das ich mich dafür nicht schämen muss. […] Als wir dann in diese Anteile und den Widerstand gegangen sind, habe ich mich von dir sehr gut gehalten gefühlt und es war nicht so beängstigend, weil ich wusste dass du mit mir da bist. […] Wenn nun der Widerstand da ist, begegne ich ihm mit Weichheit anstatt mit Härte wie zuvor und das fühlt sich wirklich gut an.`,
                 `I came to you with a very strong rejection of myself and my body. Your own experience with the topic really reached me and showed me that I am not alone with this feeling. That I don't have to be ashamed of it. […] When we then went into these parts and the resistance, I felt very well held by you and it wasn't so frightening, because I knew you were there with me. […] Now, when the resistance is there, I meet it with softness instead of harshness like before, and that feels really good.`],
          vorschau: [`Wenn nun der Widerstand da ist, begegne ich ihm mit Weichheit anstatt mit Härte wie zuvor und das fühlt sich wirklich gut an.`, `Now, when the resistance is there, I meet it with softness instead of harshness like before, and that feels really good.`],
          zeile: Z.s07 },
        { text: [`Vom ersten Moment an habe ich mich bei ihr unglaublich sicher, gesehen und gehalten gefühlt. […] Diese Mischung aus Wärme, Intuition und Professionalität ist etwas ganz Besonderes. […] Sie hat nicht versucht, diesen Widerstand zu übergehen oder mich irgendwohin zu drängen. […] Ich hätte vorher nicht gedacht, dass sich in einer einzigen Session etwas so tiefes bewegen kann.`,
                 `From the very first moment I felt incredibly safe, seen and held with her. […] This mix of warmth, intuition and professionalism is something very special. […] She didn't try to override this resistance or push me anywhere. […] I wouldn't have thought beforehand that something so deep could move in a single session.`],
          vorschau: [`Ich hätte vorher nicht gedacht, dass sich in einer einzigen Session etwas so tiefes bewegen kann.`, `I wouldn't have thought beforehand that something so deep could move in a single session.`],
          zeile: Z.einz }
      ]
    },

    /* 03b Gruppenmentoring „Verkörpert Unperfekt“ */
    gruppe: {
      titel: [`Aus dem Gruppenmentoring`, `From the group journey`],
      liste: [
        { text: [`Vor dem Mentoring habe ich mich und meinen Körper eher als getrennt voneinander erlebt, wir hatten keine Beziehung zueinander beziehungsweise keine sehr positive. Jetzt habe ich viel mehr Verständnis für mich und meinen Körper und kann ihn mit liebevollem Blick betrachten. Natürlich fällt das nicht jeden Tag leicht, aber zum ersten Mal kann ich es ab und an. […] Durch die Begleitung und auch die tolle Frauenrunde habe ich mich in den Räumen unendlich wohl und angenommen gefühlt. Egal wie es mir ging, wie ich aussah oder wie fit ich mich gefühlt habe, ich habe mich immer so willkommen gefühlt. […] Außerdem fand ich die Kombination aus Audios und Live-Sessions richtig gut und hilfreich.`,
                 `Before the mentoring, I experienced myself and my body as rather separate; we had no relationship with each other, or at least not a very positive one. Now I have much more understanding for myself and my body and can look at it with loving eyes. Of course it isn't easy every day, but for the first time I can do it now and then. […] Through the guidance and also the wonderful circle of women, I felt endlessly comfortable and accepted in the spaces. No matter how I was doing, how I looked or how fit I felt, I always felt so welcome. […] I also found the combination of audios and live sessions really good and helpful.`],
          vorschau: [`Egal wie es mir ging, wie ich aussah oder wie fit ich mich gefühlt habe, ich habe mich immer so willkommen gefühlt.`, `No matter how I was doing, how I looked or how fit I felt, I always felt so welcome.`],
          zeile: Z.grm },
        { text: [`Ehrlich gesagt kann ich jeder Frau empfehlen sich von Lilly begleiten zu lassen. Egal ob man einen konkreten Anlass hat oder einfach Teil einer tollen Frauenrunde sein will, Lillys Mentoring bereichert einen unfassbar.`,
                 `Honestly, I can recommend to every woman to be accompanied by Lilly. Whether you have a specific reason or simply want to be part of a wonderful circle of women, Lilly's mentoring enriches you incredibly.`],
          zeile: Z.grm }
      ]
    },

    /* 03c Community: Laufband */
    laufband: LAUFBAND,

    /* Breathwork (online und vor Ort): wird im Reiter „Feedback“ in 04a gezeigt (sessions) */
    breathwork: {
      titel: [`Aus den Breathwork-Sessions`, `From the breathwork sessions`],
      liste: [
        { text: [`Ich war über die letzten Jahre wirklich schon in sehr, sehr vielen Live-Sessions und ich kann ganz ehrlich sagen: Deine Breathwork-Session war mit Abstand die schönste, die ich je erleben durfte. […] Ich habe mich bei dir so unglaublich sicher, gehalten und aufgehoben gefühlt. […] Du hast diesen Raum mit so viel Ruhe, Liebe und Sicherheit gehalten, dass ich mich wirklich komplett fallen lassen konnte. Ich konnte so viel loslassen, durcharbeiten und vor allem auch wirklich durchfühlen und durchleben.`,
                 `Over the last few years I have really been to many, many live sessions, and I can honestly say: your breathwork session was by far the most beautiful one I have ever experienced. […] I felt so incredibly safe, held and taken care of with you. […] You held this space with so much calm, love and safety that I could truly let go completely. I was able to release so much, work through it and above all really feel it and live through it.`],
          vorschau: [`Deine Breathwork-Session war mit Abstand die schönste, die ich je erleben durfte.`, `Your breathwork session was by far the most beautiful one I have ever experienced.`],
          zeile: Z.bwg },
        { text: [`Ein Teil von mir wollte da eigentlich gar nicht hin. Ich hatte im Vorfeld richtig Widerstand. Die Vorstellung, beim Atmen die Kontrolle abzugeben, hat in mir sofort etwas ausgelöst. […] Sie hat einen Raum geschaffen, in dem ich meinen Widerstand nicht überwinden oder wegdrücken musste. Ich durfte mit all dem da sein. Mit meiner Angst. Mit meinem Kontrollbedürfnis. Mit meiner Verletzlichkeit. Durch ihre unglaubliche Präsenz und die Art, wie sie den Raum gehalten hat, konnte etwas in mir langsam weicher werden. Ich konnte atmen. […] Und obwohl wir mehrere Menschen in der Session waren, habe ich mich die ganze Zeit unglaublich gesehen und gehalten gefühlt.`,
                 `Part of me didn't actually want to go. I had real resistance beforehand. The idea of giving up control while breathing immediately triggered something in me. […] She created a space in which I didn't have to overcome or push away my resistance. I was allowed to be there with all of it. With my fear. With my need for control. With my vulnerability. Through her incredible presence and the way she held the space, something in me could slowly soften. I could breathe. […] And even though there were several people in the session, I felt incredibly seen and held the whole time.`],
          vorschau: [`Ich durfte mit all dem da sein. Mit meiner Angst. Mit meinem Kontrollbedürfnis. Mit meiner Verletzlichkeit.`, `I was allowed to be there with all of it. With my fear. With my need for control. With my vulnerability.`],
          zeile: Z.bwg },
        { text: [`Du hast mich die ganze Zeit super abgeholt und ich habe mich sehr gehalten gefühlt. Du bist sehr einfühlsam auf meine Bedürfnisse und Wünsche eingegangen. Die angeleitete Erdung am Anfang und die Integration am Ende waren wunderbar entspannend […].`,
                 `You were with me the whole time and I felt very held. You responded to my needs and wishes with great sensitivity. The guided grounding at the beginning and the integration at the end were wonderfully relaxing […].`],
          vorschau: [`Du bist sehr einfühlsam auf meine Bedürfnisse und Wünsche eingegangen.`, `You responded to my needs and wishes with great sensitivity.`],
          zeile: [`Breathwork 1:1 online · 06/2026 · gekürzt`, `Breathwork 1:1 online · 06/2026 · shortened · AI-translated from German`] }
      ]
    },

    /* Female Rage Sessions: wird im Reiter „Feedback“ in 04a gezeigt (sessions) */
    rage: {
      titel: [`Aus den Female Rage Sessions`, `From the Female Rage Sessions`],
      liste: [
        { text: [`Sie hat die Rage Session so wunderschön gehalten und einen Raum geschaffen, der sich zutiefst sicher, liebevoll und gehalten angefühlt hat. Ich habe eine tiefe Katharsis erlebt, als ob festsitzende Emotionen und stagnierende Energie sich endlich bewegen durften. Ich bin leichter, freier und verbundener mit mir selbst gegangen.`,
                 `She held the rage session so beautifully, creating a space that felt deeply safe, loving, and held. I experienced a profound catharsis, like stuck emotions and stagnant energy were finally able to move. I left feeling lighter, freer, and more connected to myself.`],
          vorschau: [`Ich habe eine tiefe Katharsis erlebt, als ob festsitzende Emotionen und stagnierende Energie sich endlich bewegen durften.`, `I experienced a profound catharsis, like stuck emotions and stagnant energy were finally able to move.`],
          zeile: [`Female Rage Session vor Ort · 07/2026 · gekürzt · Aus dem Englischen übersetzt (KI)`, `Female Rage Session in person · 07/2026 · shortened`] },
        { text: [`Ich fühl mich so befreit. Die Übungen zusammen mit der Musik waren so stimmig und es durfte so viel durchfühlt werden. Ich habe erkannt, dass ich noch mehr Grenzen setzen und für mich einstehen darf. Ich habe mich so sicher und verstanden von den anderen wundervollen Frauen in der Runde gefühlt.`,
                 `I feel so liberated. The exercises together with the music felt so right, and so much was allowed to be felt through. I realised that I'm allowed to set even more boundaries and stand up for myself. I felt so safe and understood by the other wonderful women in the circle.`],
          vorschau: [`Ich habe erkannt, dass ich noch mehr Grenzen setzen und für mich einstehen darf.`, `I realised that I'm allowed to set even more boundaries and stand up for myself.`],
          zeile: Z.wut },
        { text: [`Es ist so viel hochgekommen und ich hab alles verbrannt. Ich bin vor mir selbst erschrocken was für ein Schrei da raus kam, während ich alles verbrannt hab. Und am Schluss bin ich wie der Phönix aus der Asche raus.`,
                 `So much came up and I burned everything. I was startled by myself at the scream that came out of me while I burned it all. And in the end I came out like the phoenix from the ashes.`],
          vorschau: [`Und am Schluss bin ich wie der Phönix aus der Asche raus.`, `And in the end I came out like the phoenix from the ashes.`],
          zeile: [`Wut-Session online, Gruppe · 08/2025`, `Rage session online, group · 08/2025 · AI-translated from German`] }
      ]
    },

    /* 04b 1:1 Session vor Ort */
    vorort: {
      titel: [`Aus meinen 1:1 Sessions`, `From my 1:1 sessions`],
      liste: [
        { text: [`Diese erste Breathwork-Session mit dir hat mich auf so vielen Ebenen berührt. Du hast einen Raum geschaffen, in dem ich mich von Anfang bis Ende gesehen, gehalten und vollkommen sicher gefühlt habe. Ich hätte mir mein erstes Breathwork-Erlebnis wirklich nicht schöner vorstellen können. Deine ruhige, achtsame und gleichzeitig so präsente Art hat es mir ermöglicht, mich ganz auf den Prozess einzulassen und mich auf das einzulassen, was gerade da sein wollte. Danke für diesen wundervollen ersten Einstieg ins Breathwork, deine Begleitung und vor allem für diesen absoluten Safe Space. 🙏🏼`,
                 `This first breathwork session with you touched me on so many levels. You created a space in which I felt seen, held and completely safe from beginning to end. I truly couldn't have imagined a more beautiful first breathwork experience. Your calm, mindful and at the same time so present way made it possible for me to fully engage in the process and to open up to whatever wanted to be there. Thank you for this wonderful first introduction to breathwork, your guidance and above all for this absolute safe space. 🙏🏼`],
          vorschau: [`Ich hätte mir mein erstes Breathwork-Erlebnis wirklich nicht schöner vorstellen können.`, `I truly couldn't have imagined a more beautiful first breathwork experience.`],
          zeile: [`Breathwork 1:1 vor Ort · erste Session · 12/2026 · gekürzt`, `Breathwork 1:1 in person · first session · 12/2026 · shortened · AI-translated from German`] }
      ]
    },

    /* 04c Retreat: Schwesternschaft */
    retreat: {
      titel: [`Schwesternschaft`, `Sisterhood`],
      liste: [
        { text: [`Ein Raum zum Heilen, zum Teilen, zum Wachsen. Ein Raum voller Schwesternschaft`, `A space for healing, for sharing, for growing. A space full of sisterhood`], zeile: Z.wut },
        { text: [`Ich habe mich so sicher und verstanden von den anderen wundervollen Frauen in der Runde gefühlt.`, `I felt so safe and understood by the other wonderful women in the circle.`], zeile: Z.wut },
        { text: [`Was du entstehen lässt, ist kaum in Worte zu fassen: so viel Tiefe, so viel Emotion und Befreiung, auch mit den wunderbaren Frauen, die jeweils dabei sind.`, `What you allow to emerge can hardly be put into words: so much depth, so much emotion and liberation, also with the wonderful women who are there each time.`], zeile: Z.wut },
        { text: [`Durch die Begleitung und auch die tolle Frauenrunde habe ich mich in den Räumen unendlich wohl und angenommen gefühlt. Egal wie es mir ging, wie ich aussah oder wie fit ich mich gefühlt habe, ich habe mich immer so willkommen gefühlt.`, `Through the guidance and also the wonderful circle of women, I felt endlessly comfortable and accepted in the spaces. No matter how I was doing, how I looked or how fit I felt, I always felt so welcome.`], zeile: Z.grm },
        { text: [`Und obwohl wir mehrere Menschen in der Session waren, habe ich mich die ganze Zeit unglaublich gesehen und gehalten gefühlt.`, `And even though there were several people in the session, I felt incredibly seen and held the whole time.`], zeile: Z.bwg },
        { text: [`Du hast echt eine ganz besondere Gabe und ich hoffe für alle Frauen da draußen, dass die dich und deine Räume finden.`, `You truly have a very special gift, and I hope for all the women out there that they find you and your spaces.`], zeile: [`Session · 04/2026 · gekürzt`, `Session · 04/2026 · shortened · AI-translated from German`] },
        { text: [`Egal ob man einen konkreten Anlass hat oder einfach Teil einer tollen Frauenrunde sein will, Lillys Mentoring bereichert einen unfassbar.`, `Whether you have a specific reason or simply want to be part of a wonderful circle of women, Lilly's mentoring enriches you incredibly.`], zeile: Z.grm }
      ]
    }
  };

  /* Startseite (26.12., Lilly): die stärksten Stimmen für Ari, vor allem aus dem 1:1.
     Die langen Texte kommen von oben, hier steht nur der Satz, der zuerst zu sehen ist. */
  var E = window.STIMMEN.einszueins.liste;
  /* Eine Breathwork-Session vor Ort (08/2026): je nach Seite eine andere Passage, stärkster Satz zuerst (Lilly 27.12.) */
  var M = {
    start: { text: [`Vom ersten Moment an habe ich mich bei ihr unglaublich sicher, gesehen und gehalten gefühlt. […] Mit ihren Fragen, ihrer ruhigen, einfühlsamen Stimme und ihrer ganzen Energie hat sie mir von Anfang an das Gefühl gegeben, wirklich zuzuhören. Ich habe mich nicht nur gehört, sondern wirklich gesehen und verstanden gefühlt. […] Ich hätte vorher nicht gedacht, dass sich in einer einzigen Session etwas so tiefes bewegen kann.`,
                    `From the very first moment I felt incredibly safe, seen and held with her. […] With her questions, her calm, empathetic voice and her whole energy, she gave me the feeling from the start that she was really listening. I didn't just feel heard, but truly seen and understood. […] I wouldn't have thought beforehand that something so deep could move in a single session.`],
             vorschau: [`Ich habe mich nicht nur gehört, sondern wirklich gesehen und verstanden gefühlt.`, `I didn't just feel heard, but truly seen and understood.`], zeile: Z.einz },
    arbeit: { text: [`Während der Session kam ich an einen Anteil in mir, bei dem ich einen unglaublich starken Widerstand gespürt habe. […] Sie hat nicht versucht, diesen Widerstand zu übergehen oder mich irgendwohin zu drängen. Stattdessen hat sie mit ihren Fragen und ihrer Art immer wieder neue, sanfte Zugänge geschaffen. So konnte ich mich Stück für Stück immer weiter öffnen, wie es sich für mich natürlich angefühlt hat. […] Dieser Anteil, der sich vorher so traurig, schwer und niederdrückend angefühlt hat, durfte wieder zurück in mein Herz kommen. […] Seitdem fühlt es sich tatsächlich ein bisschen so an, als würde ein leichteres, verbundeneres, fröhlicheres Leben auf mich warten. Nicht, weil dieser Teil von mir verschwunden ist, sondern weil er die Kontrolle abgegeben hat.`,
                     `During the session I came to a part of me where I felt an incredibly strong resistance. […] She didn't try to override this resistance or push me anywhere. Instead, with her questions and her way of being, she kept creating new, gentle ways in. So I could open up more and more, bit by bit, in the way that felt natural to me. […] This part, which had felt so sad, heavy and oppressive before, was allowed to come back into my heart. […] Since then it actually feels a little as if a lighter, more connected, happier life is waiting for me. Not because this part of me has disappeared, but because it has given up control.`],
              vorschau: [`Dieser Anteil, der sich vorher so traurig, schwer und niederdrückend angefühlt hat, durfte wieder zurück in mein Herz kommen.`, `This part, which had felt so sad, heavy and oppressive before, was allowed to come back into my heart.`], zeile: Z.einz },
    vorort: { text: [`Vom ersten Moment an habe ich mich bei ihr unglaublich sicher, gesehen und gehalten gefühlt. […] Ich hatte zu jeder Zeit das Gefühl: Ich darf hier wirklich loslassen. Ich darf mich zeigen. Und alles, was kommt, darf da sein. […] Schon die Vorbereitung war so liebevoll. Lilly hatte den Raum wunderschön gestaltet, einen kleinen Altar vorbereitet […] und sich viel Zeit genommen, mir zu erklären, was mich erwartet. […] Zu keinem Zeitpunkt hatte ich das Gefühl, dass irgendein Zeitplan wichtiger wäre als mein Prozess. […] Sie hat mich in meinem ganz eigenen Tempo wieder zurückkommen lassen und mir genau die Zeit gegeben, die ich gebraucht habe.`,
                     `From the very first moment I felt incredibly safe, seen and held with her. […] At every moment I had the feeling: I can really let go here. I can show myself. And everything that comes is allowed to be there. […] Even the preparation was so loving. Lilly had arranged the space beautifully, prepared a small altar […] and taken a lot of time to explain to me what to expect. […] At no point did I have the feeling that any schedule was more important than my process. […] She let me come back at my very own pace and gave me exactly the time I needed.`],
              vorschau: [`Ich darf hier wirklich loslassen. Ich darf mich zeigen. Und alles, was kommt, darf da sein.`, `I can really let go here. I can show myself. And everything that comes is allowed to be there.`], zeile: Z.einz },
    koop: { text: [`Schon die Vorbereitung war so liebevoll. Lilly hatte den Raum wunderschön gestaltet, einen kleinen Altar vorbereitet […] und sich viel Zeit genommen, mir zu erklären, was mich erwartet. […] Was mich besonders beeindruckt hat, ist Lillys feines Gespür dafür, was es gerade braucht. […] Man spürt einfach, dass sie sehr genau weiß, was sie tut. Diese Mischung aus Wärme, Intuition und Professionalität ist etwas ganz Besonderes.`,
                   `Even the preparation was so loving. Lilly had arranged the space beautifully, prepared a small altar […] and taken a lot of time to explain to me what to expect. […] What impressed me most is Lilly's fine sense for what is needed right now. […] You can simply feel that she knows very well what she is doing. This mix of warmth, intuition and professionalism is something very special.`],
            vorschau: [`Man spürt einfach, dass sie sehr genau weiß, was sie tut. Diese Mischung aus Wärme, Intuition und Professionalität ist etwas ganz Besonderes.`, `You can simply feel that she knows very well what she is doing. This mix of warmth, intuition and professionalism is something very special.`], zeile: Z.einz }
  };
  function mitVorschau(s, de, en){ return { text: s.text, zeile: s.zeile, vorschau: [de, en] }; }
  window.STIMMEN.start = {
    titel: [`Du bist damit nicht allein.`, `You’re not alone in this.`],
    liste: [
      mitVorschau(E[0], `Ich habe meinen Körper sehr gehasst und mich so für ihn geschämt […]. Nach unserer Zusammenarbeit fühlt es sich leichter an. Ich bin sanfter zu mir, liebevoller, verständnisvoller.`,
        `I really hated my body and was so ashamed of it […]. After our work together, it feels lighter. I am gentler with myself, more loving, more understanding.`),
      mitVorschau(E[3], `Deine eigene Erfahrung zu dem Thema hat mich total abgeholt und mir gezeigt, das ich mit dem Gefühl nicht alleine bin.`,
        `Your own experience with the topic really reached me and showed me that I am not alone with this feeling.`),
      E[1],
      mitVorschau(window.STIMMEN.gruppe.liste[0], `Jetzt habe ich viel mehr Verständnis für mich und meinen Körper und kann ihn mit liebevollem Blick betrachten.`,
        `Now I have much more understanding for myself and my body and can look at it with loving eyes.`),
      E[2],
      window.STIMMEN.breathwork.liste[1],
      M.start
    ]
  };

  /* Online Community (27.12., Lilly): gleiches Karussell wie überall, neun kurze Stimmen, damit die Punkte in eine Zeile passen */
  window.STIMMEN.community = {
    titel: LAUFBAND.titel, fuss: LAUFBAND.fuss,
    /* zwei längere Stimmen aus Online-Gruppen vorn, damit das Feld aussieht wie auf den anderen Seiten */
    liste: [window.STIMMEN.rage.liste[1], LAUFBAND.liste[1], window.STIMMEN.rage.liste[2]]
      .concat([5, 3, 6, 0, 8, 10].map(function(i){ return LAUFBAND.liste[i]; }))
  };

  /* 1:1 vor Ort (27.12., Lilly): nur Stimmen, die wirklich aus Sessions vor Ort sind */
  window.STIMMEN.vorort.titel = [`Aus meinen Sessions vor\u00a0Ort`, `From my in-person sessions`];
  window.STIMMEN.vorort.liste.unshift(M.vorort);
  window.STIMMEN.vorort.liste.push(
    window.STIMMEN.breathwork.liste[1],
    window.STIMMEN.breathwork.liste[0],
    window.STIMMEN.rage.liste[0]
  );

  /* Kooperationen (27.12., Lilly): die stärksten Stimmen für Veranstalterinnen, vor allem aus Gruppensessions */
  var K = window.STIMMEN.breathwork.liste, G = window.STIMMEN.rage.liste;
  window.STIMMEN.kooperationen = {
    titel: [`Aus meinen Sessions`, `From my sessions`],
    liste: [
      { text: [K[0].text[0] + ` […] Und ich habe nicht nur persönlich unglaublich viel für mich mitgenommen, sondern konnte auch nochmal ganz viel lernen und Inspiration für meine eigenen Circles mitnehmen. Gerade zu erleben, wie sicher und liebevoll ein Raum gehalten werden kann, war für mich total wertvoll.`,
               K[0].text[1] + ` […] And I not only took away an incredible amount for myself personally, but was also able to learn a lot and gather inspiration for my own circles. Experiencing how safely and lovingly a space can be held was really valuable for me.`],
        vorschau: K[0].vorschau, zeile: K[0].zeile },
      M.koop,
      { text: [`Und obwohl wir mehrere Menschen in der Session waren, habe ich mich die ganze Zeit unglaublich gesehen und gehalten gefühlt.`, `And even though there were several people in the session, I felt incredibly seen and held the whole time.`], zeile: Z.bwg },
      G[0],
      { text: [`Die Art wie du den Raum hältst und leitest, hab ich vorher noch nicht erlebt. So frei und authentisch.`, `I had never experienced the way you hold and guide the space before. So free and authentic.`], zeile: [`Session · 04/2026 · gekürzt`, `Session · 04/2026 · shortened · AI-translated from German`] },
      LAUFBAND.liste[8]
    ]
  };

  /* Meine Arbeit (26.12., Lilly): Stimmen, die zeigen, was sich im Körper bewegt. */
  var A = window.STIMMEN.arbeit.liste;
  window.STIMMEN.arbeit.liste = [
    A[0],
    M.arbeit,
    mitVorschau(window.STIMMEN.gruppe.liste[0], `Vor dem Mentoring habe ich mich und meinen Körper eher als getrennt voneinander erlebt […]. Jetzt habe ich viel mehr Verständnis für mich und meinen Körper und kann ihn mit liebevollem Blick betrachten.`,
      `Before the mentoring, I experienced myself and my body as rather separate […]. Now I have much more understanding for myself and my body and can look at it with loving eyes.`),
    E[3],
    mitVorschau(window.STIMMEN.breathwork.liste[0], `Ich konnte so viel loslassen, durcharbeiten und vor allem auch wirklich durchfühlen und durchleben.`,
      `I was able to release so much, work through it and above all really feel it and live through it.`),
    A[1],
    window.STIMMEN.rage.liste[0]
  ];

  /* 04a unter dem Anfrage-Knopf (05.12.): Stimmen aus Sessions gemischt, läuft von selbst.
     Breathwork und Female Rage von oben, dazu kurze Sätze aus dem Laufband.
     Bei den kurzen Sätzen kommt auf Englisch der Übersetzungshinweis in die Unterschrift. */
  var B = window.STIMMEN.breathwork.liste, R = window.STIMMEN.rage.liste;
  function kurz(i){
    var s = LAUFBAND.liste[i];
    return { text: s.text, zeile: [s.zeile[0], s.zeile[1] + ` · AI-translated from German`] };
  }
  window.STIMMEN.sessions = {
    titel: [`Aus den Sessions`, `From the sessions`],
    liste: [B[0], R[0], kurz(5), B[1], R[1], kurz(6), B[2], kurz(1), R[2], kurz(10)]
  };
})();
