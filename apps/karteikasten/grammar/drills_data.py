# -*- coding: utf-8 -*-
"""Mini drills: one list per grammar topic (id = section id in the grammar page).
Item = (sentence with ___, [three options], index of the right option, short reason).
All sentences are written for this app."""

D = {}

D['def-art'] = ('Articles and case', [
    ('Ich sehe ___ Mann.', ['der', 'den', 'dem'], 1, 'Akkusativ masculine: der → den.'),
    ('Sie hilft ___ Kind.', ['das', 'dem', 'den'], 1, 'helfen takes the Dativ; neuter Dativ is dem.'),
    ('Das ist das Auto ___ Lehrerin.', ['die', 'der', 'den'], 1, 'Genitiv feminine: der.'),
    ('Wir fahren mit ___ Bus.', ['der', 'den', 'dem'], 2, 'mit + Dativ; masculine Dativ is dem.'),
    ('Er kauft ___ Buch für seinen Bruder.', ['ein', 'einen', 'einem'], 0, 'Akkusativ neuter keeps ein.'),
    ('Ich schreibe ___ Freundin eine E-Mail.', ['meine', 'meiner', 'meinen'], 1, 'Dativ feminine: meiner.'),
    ('Der Hund ___ Nachbarn bellt laut.', ['des', 'dem', 'den'], 0, 'Genitiv masculine: des + noun ending -s/-n.'),
])

D['adj-mixed'] = ('Adjective endings', [
    ('Das ist ein ___ Film.', ['interessanter', 'interessante', 'interessanten'], 0, 'After ein, masculine Nominativ shows the case on the adjective: -er.'),
    ('Ich suche eine ___ Wohnung.', ['günstige', 'günstigen', 'günstiger'], 0, 'Feminine Akkusativ after eine: -e.'),
    ('Wir wohnen in einem ___ Haus.', ['kleines', 'kleinen', 'kleinem'], 1, 'Dativ after einem: -en.'),
    ('Mit dem ___ Auto fahre ich zur Arbeit.', ['neue', 'neuen', 'neues'], 1, 'Dativ after the definite article: -en.'),
    ('Sie trägt ein ___ Kleid.', ['rotes', 'rote', 'roten'], 0, 'Neuter Akkusativ after ein: -es.'),
    ('Heute gibt es ___ Brot.', ['frisches', 'frischen', 'frischem'], 0, 'No article, neuter Akkusativ: the adjective carries -es.'),
    ('Wegen des ___ Wetters bleiben wir zu Hause.', ['schlechten', 'schlechtes', 'schlechte'], 0, 'Genitiv after des: -en.'),
    ('Das sind meine ___ Freunde.', ['neuen', 'neue', 'neuer'], 0, 'Plural after a possessive: -en.'),
])

D['personal'] = ('Personal pronouns', [
    ('Ich liebe ___. (Frau)', ['sie', 'ihr', 'ihnen'], 0, 'liebe takes the Akkusativ: sie.'),
    ('Kannst du ___ helfen?', ['mich', 'mir', 'ich'], 1, 'helfen + Dativ: mir.'),
    ('Wir danken ___ für die Einladung. (formal)', ['Ihnen', 'Sie', 'Ihr'], 0, 'danken + Dativ: Ihnen.'),
    ('Der Film gefällt ___. (Peter)', ['ihn', 'ihm', 'er'], 1, 'gefallen + Dativ: ihm.'),
    ('Ich rufe ___ morgen an. (du)', ['dich', 'dir', 'du'], 0, 'anrufen takes the Akkusativ: dich.'),
    ('Das Geschenk ist für ___. (wir)', ['wir', 'uns', 'unser'], 1, 'für + Akkusativ: uns.'),
    ('Ich schenke ___ ein Buch. (meine Mutter)', ['sie', 'ihr', 'ihm'], 1, 'schenken: the person is Dativ, feminine: ihr.'),
])

D['reflexive-verbs'] = ('Reflexive verbs', [
    ('Ich freue ___ auf den Urlaub.', ['mich', 'mir', 'sich'], 0, 'sich freuen is reflexive in the Akkusativ: mich.'),
    ('Du musst ___ beeilen.', ['dich', 'dir', 'sich'], 0, 'sich beeilen: du → dich.'),
    ('Ich putze ___ die Zähne.', ['mich', 'mir', 'sich'], 1, 'The Akkusativ object is die Zähne, so the reflexive is Dativ: mir.'),
    ('Wir haben ___ gestern getroffen.', ['uns', 'mich', 'sich'], 0, 'wir → uns.'),
    ('Er hat ___ ein neues Handy gekauft.', ['sich', 'ihn', 'mich'], 0, 'er → sich (Dativ reflexive, because of the Akkusativ object Handy).'),
    ('Stell ___ vor: ein Haus am Meer!', ['dich', 'dir', 'sich'], 1, 'sich etwas vorstellen uses the Dativ: dir.'),
    ('Sie erinnert ___ an den Sommer.', ['sich', 'ihr', 'sie'], 0, 'sich erinnern an: sie → sich.'),
])

D['rel-ext'] = ('Relative pronouns', [
    ('Der Mann, ___ dort wohnt, ist Arzt.', ['der', 'den', 'dem'], 0, 'Masculine Nominativ (subject of the relative clause): der.'),
    ('Das Buch, ___ ich lese, ist spannend.', ['das', 'dem', 'dessen'], 0, 'Neuter Akkusativ: das.'),
    ('Die Frau, mit ___ ich spreche, ist meine Chefin.', ['der', 'die', 'den'], 0, 'mit + Dativ, feminine: der.'),
    ('Das ist der Film, über ___ alle sprechen.', ['den', 'dem', 'der'], 0, 'über + Akkusativ, masculine: den.'),
    ('Die Kinder, ___ hier spielen, sind meine Nachbarn.', ['die', 'denen', 'deren'], 0, 'Plural Nominativ: die.'),
    ('Der Mann, ___ Auto kaputt ist, wartet.', ['dessen', 'deren', 'dem'], 0, 'Genitiv masculine ("whose"): dessen.'),
    ('Alles, ___ du sagst, stimmt.', ['was', 'das', 'dass'], 0, 'After alles, etwas, nichts: was.'),
    ('Das ist die Stadt, ___ ich geboren wurde.', ['wo', 'was', 'wer'], 0, 'wo for places.'),
])

D['prep-dat'] = ('Prepositions and case', [
    ('Ich gehe durch ___ Park.', ['den', 'dem', 'der'], 0, 'durch + Akkusativ.', 'prep-akk'),
    ('Sie wohnt bei ___ Eltern.', ['ihren', 'ihre', 'ihrem'], 0, 'bei + Dativ plural: ihren (+n on the noun).'),
    ('Wir warten auf ___ Bus.', ['den', 'dem', 'der'], 0, 'warten auf + Akkusativ.', 'verb-prep'),
    ('Das Buch liegt auf ___ Tisch.', ['dem', 'den', 'der'], 0, 'Wechselpräposition, position (wo?): Dativ.', 'prep-wechsel'),
    ('Ich lege das Buch auf ___ Tisch.', ['den', 'dem', 'der'], 0, 'Wechselpräposition, movement (wohin?): Akkusativ.', 'prep-wechsel'),
    ('Trotz ___ Regens gehen wir spazieren.', ['des', 'dem', 'den'], 0, 'trotz + Genitiv.', 'prep-gen'),
    ('Nach ___ Essen gehen wir spazieren.', ['dem', 'den', 'das'], 0, 'nach + Dativ.'),
    ('Er geht ohne ___ Jacke aus dem Haus.', ['eine', 'einer', 'einem'], 0, 'ohne + Akkusativ.', 'prep-akk'),
])

D['verb-prep'] = ('Verbs with prepositions', [
    ('Ich warte ___ den Bus.', ['auf', 'an', 'für'], 0, 'warten auf + Akkusativ.'),
    ('Er denkt oft ___ seine Familie.', ['an', 'auf', 'über'], 0, 'denken an + Akkusativ.'),
    ('Wir sprechen ___ das Wetter.', ['über', 'auf', 'zu'], 0, 'sprechen über + Akkusativ (a topic).'),
    ('Sie interessiert sich ___ Geschichte.', ['für', 'an', 'auf'], 0, 'sich interessieren für.'),
    ('Ich bedanke mich ___ dir für die Hilfe.', ['bei', 'von', 'zu'], 0, 'sich bedanken bei (+ Person), für (+ Sache).'),
    ('Er träumt ___ einer Reise nach Japan.', ['von', 'über', 'an'], 0, 'träumen von + Dativ.'),
    ('Sie bewirbt sich ___ eine Stelle.', ['um', 'für', 'auf'], 0, 'sich bewerben um + Akkusativ.'),
    ('Wir freuen uns ___ den Sommer.', ['auf', 'über', 'an'], 0, 'sich freuen auf = looking forward to (future).'),
])

D['da-wo'] = ('da- and wo-compounds', [
    ('Ich warte auf den Bus. – Ich warte ___.', ['darauf', 'auf ihn', 'dafür'], 0, 'A thing: da(r)- + auf = darauf.'),
    ('___ denkst du? – An meinen Urlaub.', ['Woran', 'Wofür', 'Worauf'], 0, 'denken an → woran (thing).'),
    ('Ich warte auf meinen Freund. – Ich warte ___.', ['auf ihn', 'darauf', 'worauf'], 0, 'A person: preposition + pronoun.'),
    ('Er ärgert sich ___, dass wir zu spät sind.', ['darüber', 'dafür', 'davon'], 0, 'sich ärgern über → darüber (announces the dass-clause).'),
    ('___ interessierst du dich?', ['Wofür', 'Woran', 'Wovon'], 0, 'sich interessieren für → wofür.'),
    ('Wir freuen uns ___, dich zu sehen.', ['darauf', 'darüber', 'dafür'], 0, 'sich freuen auf (future) → darauf.'),
    ('Ich habe lange ___ nachgedacht.', ['darüber', 'daran', 'damit'], 0, 'nachdenken über → darüber.'),
])

D['connectors'] = ('Conjunctions and connectors', [
    ('Ich bleibe zu Hause, ___ ich krank bin.', ['weil', 'denn', 'deshalb'], 0, 'The verb is at the end (bin): a subordinator, weil.'),
    ('Ich bin krank. ___ bleibe ich zu Hause.', ['Deshalb', 'Weil', 'Obwohl'], 0, 'A connecting adverb: the verb stays in 2nd position.'),
    ('Er geht spazieren, ___ es regnet.', ['obwohl', 'trotzdem', 'trotz'], 0, 'obwohl + verb at the end.'),
    ('Es regnet. ___ gehen wir spazieren.', ['Trotzdem', 'Obwohl', 'Weil'], 0, 'trotzdem is an adverb; the verb follows right after it.'),
    ('Ich lerne Deutsch, ___ in Wien zu arbeiten.', ['um', 'damit', 'dass'], 0, 'Same subject: um … zu + infinitive.'),
    ('Ich helfe dir, ___ du schneller fertig wirst.', ['damit', 'um', 'weil'], 0, 'Different subjects: damit + verb at the end.'),
    ('Ruf mich an, ___ du Hilfe brauchst.', ['falls', 'obwohl', 'bis'], 0, 'falls = in case.'),
    ('Man lernt Sprachen, ___ man viel liest.', ['indem', 'damit', 'sodass'], 0, 'indem = by doing something.'),
])

D['conj-pairs'] = ('Two-part conjunctions', [
    ('Er spricht nicht nur Deutsch, ___ auch Englisch.', ['sondern', 'aber', 'oder'], 0, 'nicht nur … sondern auch.'),
    ('Ich trinke nicht Tee, ___ Kaffee.', ['sondern', 'aber', 'auch'], 0, 'After a negation, sondern replaces the first part.'),
    ('Er hat weder Zeit ___ Geld.', ['noch', 'oder', 'und'], 0, 'weder … noch.'),
    ('___ kommst du mit, oder du bleibst hier.', ['Entweder', 'Weder', 'Sowohl'], 0, 'entweder … oder.'),
    ('Sie spricht sowohl Deutsch ___ Spanisch.', ['als auch', 'noch', 'sondern'], 0, 'sowohl … als auch.'),
    ('Das Hotel ist zwar teuer, ___ sehr schön.', ['aber', 'sondern', 'denn'], 0, 'zwar … aber (both parts true).'),
    ('Je mehr ich übe, ___ besser spreche ich.', ['desto', 'je', 'als'], 0, 'je … desto + comparative.'),
])

D['wenn-als-ob'] = ('wenn, als, ob', [
    ('___ ich zehn war, zogen wir nach Wien.', ['Als', 'Wenn', 'Wann'], 0, 'One event in the past: als.'),
    ('___ ich Zeit habe, lese ich ein Buch.', ['Wenn', 'Als', 'Wann'], 0, 'Repeated or conditional: wenn.'),
    ('Ich weiß nicht, ___ er kommt.', ['ob', 'wenn', 'als'], 0, 'Indirect yes/no question: ob.'),
    ('Immer ___ es regnete, blieb er zu Hause.', ['wenn', 'als', 'ob'], 0, 'Repeated in the past: wenn (not als).'),
    ('___ fährt der nächste Zug?', ['Wann', 'Wenn', 'Als'], 0, 'A question about the time: wann.'),
    ('___ es regnet, bleiben wir zu Hause.', ['Da', 'Wie', 'Wann'], 0, 'da = since (a known reason).'),
    ('Er ist größer ___ ich.', ['als', 'wie', 'wenn'], 0, 'After a comparative: als.'),
    ('Er ist so groß ___ ich.', ['wie', 'als', 'wenn'], 0, 'After so … : wie.'),
])

D['modal'] = ('Modal verbs', [
    ('Ich ___ heute nicht kommen, ich bin krank.', ['kann', 'will', 'soll'], 0, 'kann = am able to / can.'),
    ('Du ___ hier nicht rauchen.', ['darfst', 'magst', 'willst'], 0, 'darfst nicht = are not allowed to.'),
    ('Als Kind ___ ich nicht schwimmen.', ['konnte', 'könnte', 'kann'], 0, 'Past tense of können: konnte (no umlaut).'),
    ('Wir ___ morgen früh aufstehen, der Zug fährt um 6.', ['müssen', 'dürfen', 'mögen'], 0, 'müssen = have to.'),
    ('Du ___ mehr Gemüse essen.', ['solltest', 'wolltest', 'durftest'], 0, 'solltest = you should (advice).'),
    ('Er hat nicht kommen ___.', ['können', 'konnte', 'gekonnt'], 0, 'Perfekt of a modal + infinitive: double infinitive at the end.'),
    ('Ich ___ gern ein Eis, bitte.', ['möchte', 'muss', 'darf'], 0, 'möchte = would like.'),
])

D['konjunktiv'] = ('Konjunktiv II', [
    ('Wenn ich reich ___, würde ich reisen.', ['wäre', 'war', 'bin'], 0, 'Unreal condition: wäre.'),
    ('Ich ___ gern einen Kaffee.', ['hätte', 'habe', 'hatte'], 0, 'Polite wish: hätte gern.'),
    ('Wenn ich mehr Zeit ___, würde ich öfter Sport machen.', ['hätte', 'habe', 'hatte'], 0, 'Unreal condition: hätte.'),
    ('An deiner Stelle ___ ich das nicht machen.', ['würde', 'werde', 'wurde'], 0, 'Advice: würde + infinitive.'),
    ('Wenn ich das gewusst ___, wäre ich nicht gekommen.', ['hätte', 'habe', 'hatte'], 0, 'Past unreal: hätte + Partizip II.', 'konj2-past'),
    ('Er tut so, als ob er alles ___.', ['wüsste', 'weiß', 'wusste'], 0, 'als ob + Konjunktiv II.', 'connectors'),
    ('Ich wünschte, ich ___ mehr Zeit.', ['hätte', 'habe', 'hatte'], 0, 'A wish: Konjunktiv II.'),
])

D['passiv-ext'] = ('Passive', [
    ('Das Haus ___ 1990 gebaut.', ['wurde', 'wird', 'ist'], 0, 'Past passive: wurde + Partizip II.'),
    ('Das Problem muss schnell gelöst ___.', ['werden', 'worden', 'wird'], 0, 'Modal passive: modal + Partizip II + werden.'),
    ('Das Fenster ___ geöffnet. (Now it is open.)', ['ist', 'wird', 'wurde'], 0, 'State passive: sein + Partizip II.'),
    ('Der Brief ist gestern geschrieben ___.', ['worden', 'geworden', 'werden'], 0, 'Perfekt passive uses worden.'),
    ('Hier ___ nicht geraucht.', ['wird', 'ist', 'hat'], 0, 'Passive without a subject.'),
    ('Das Auto wird ___ meinem Bruder repariert.', ['von', 'durch', 'mit'], 0, 'von + Dativ names the person who acts.'),
    ('Der Schaden wurde ___ den Sturm verursacht.', ['durch', 'von', 'mit'], 0, 'durch + Akkusativ names the cause.'),
])

D['perfekt'] = ('Verb forms and tenses', [
    ('Ich ___ gestern ins Kino gegangen.', ['bin', 'habe', 'werde'], 0, 'Movement verbs use sein.'),
    ('Sie ___ das Buch gelesen.', ['hat', 'ist', 'wird'], 0, 'lesen uses haben.'),
    ('Wir haben das Museum ___.', ['besucht', 'gebesucht', 'besuchen'], 0, 'Inseparable prefix be-: no ge-.'),
    ('Er hat mich gestern ___.', ['angerufen', 'geanruft', 'anrufen'], 0, 'Separable verb: an + ge + rufen + en.'),
    ('Als wir ankamen, ___ der Film schon begonnen.', ['hatte', 'war', 'wurde'], 0, 'Plusquamperfekt: hatte + Partizip II.', 'plusquam'),
    ('Nachdem er gegessen ___, ging er spazieren.', ['hatte', 'hat', 'wurde'], 0, 'nachdem + Plusquamperfekt.', 'plusquam'),
    ('Ich habe lange Deutsch ___.', ['gelernt', 'lernt', 'lernen'], 0, 'Partizip II of a regular verb: ge- … -t.'),
    ('Sie ist nach Hause ___.', ['gefahren', 'gefahrt', 'fahren'], 0, 'fahren → gefahren (irregular).'),
])

D['questions'] = ('Question words', [
    ('___ wohnst du?', ['Wo', 'Wohin', 'Woher'], 0, 'wo? = position.'),
    ('___ gehst du heute Abend?', ['Wohin', 'Wo', 'Woher'], 0, 'wohin? = direction.'),
    ('___ kommst du?', ['Woher', 'Wohin', 'Wo'], 0, 'woher? = origin.'),
    ('___ Buch ist das?', ['Wessen', 'Wem', 'Wen'], 0, 'wessen? = whose (Genitiv).'),
    ('___ hilfst du?', ['Wem', 'Wen', 'Wer'], 0, 'helfen + Dativ: wem?'),
    ('___ siehst du?', ['Wen', 'Wem', 'Wer'], 0, 'sehen + Akkusativ: wen?'),
    ('___ Film hast du gesehen?', ['Welchen', 'Welcher', 'Welches'], 0, 'Masculine Akkusativ: welchen.'),
])

D['komparativ'] = ('Comparison', [
    ('Mein Bruder ist ___ als ich.', ['älter', 'alter', 'ältere'], 0, 'Komparativ of alt: älter (umlaut).'),
    ('Dieses Auto ist ___ als das andere.', ['besser', 'guter', 'gutter'], 0, 'Irregular: gut → besser.'),
    ('Er läuft so schnell ___ ich.', ['wie', 'als', 'wenn'], 0, 'so … wie for equal degree.'),
    ('Sie ist ___ als ihre Schwester.', ['größer', 'größte', 'am größten'], 0, 'Komparativ + als.'),
    ('Das ist ___ Berg der Welt.', ['der höchste', 'höher', 'am höchsten'], 0, 'Attributive superlative: der höchste.', 'superlativ'),
    ('Von allen Sportarten spiele ich ___ Tennis.', ['am liebsten', 'lieber', 'gerner'], 0, 'Superlative of gern: am liebsten.', 'superlativ'),
    ('In Wien ist es ___ als in Berlin.', ['wärmer', 'warmer', 'am wärmsten'], 0, 'Komparativ of warm: wärmer.'),
])

D['negation'] = ('Negation', [
    ('Ich habe ___ Auto.', ['kein', 'keine', 'nicht'], 0, 'kein before a neuter noun.'),
    ('Er ist ___ müde.', ['nicht', 'kein', 'keine'], 0, 'nicht negates an adjective.'),
    ('Sie hat ___ Zeit.', ['keine', 'nicht', 'kein'], 0, 'keine before a feminine noun.'),
    ('Ich kenne ___ Mann.', ['keinen', 'kein', 'keine'], 0, 'Masculine Akkusativ: keinen.'),
    ('Er kommt heute ___.', ['nicht', 'kein', 'nichts'], 0, 'nicht negates the verb.'),
    ('Ich möchte ___ trinken.', ['nichts', 'nicht', 'kein'], 0, 'nichts = nothing.'),
    ('Wir haben ___ Kinder.', ['keine', 'nicht', 'kein'], 0, 'Plural: keine.'),
])

D['nouns-plural'] = ('Plural forms', [
    ('Die ___ spielen im Garten. (das Kind)', ['Kinder', 'Kinden', 'Kinde'], 0, 'das Kind → die Kinder.'),
    ('Wir haben zwei ___. (das Auto)', ['Autos', 'Autoen', 'Auter'], 0, 'Foreign words often take -s.'),
    ('Ich kenne viele ___. (die Frau)', ['Frauen', 'Fraue', 'Fraus'], 0, 'Feminine nouns often add -en.'),
    ('Die ___ sind im Sommer lang. (der Tag)', ['Tage', 'Täge', 'Tags'], 0, 'der Tag → die Tage.'),
    ('Mit den ___ spiele ich gern. (das Kind)', ['Kindern', 'Kinder', 'Kinden'], 0, 'Dativ plural adds -n.'),
    ('Die ___ sind schön. (die Stadt)', ['Städte', 'Stadte', 'Städten'], 0, 'die Stadt → die Städte (umlaut + -e).'),
    ('Die ___ sind alt. (das Haus)', ['Häuser', 'Hause', 'Hausen'], 0, 'das Haus → die Häuser.'),
])

D['n-decl'] = ('N-Deklination', [
    ('Ich kenne den ___.', ['Studenten', 'Student', 'Studentes'], 0, 'der Student takes -en in the Akkusativ.'),
    ('Er hilft dem ___.', ['Kollegen', 'Kollege', 'Kollegs'], 0, 'Weak noun, Dativ: -n.'),
    ('Das ist das Auto des ___.', ['Kunden', 'Kunde', 'Kunds'], 0, 'Weak noun, Genitiv: -n.'),
    ('Der ___ kommt morgen.', ['Junge', 'Jungen', 'Jungem'], 0, 'Nominativ singular has no ending.'),
    ('Ich sehe den ___.', ['Jungen', 'Junge', 'Jungem'], 0, 'Akkusativ: -n.'),
    ('Wir fragen den ___.', ['Herrn', 'Herr', 'Herren'], 0, 'Akkusativ singular of Herr: Herrn.'),
])

D['imperative'] = ('Imperative', [
    ('___ bitte pünktlich! (kommen, du)', ['Komm', 'Kommst', 'Kommt'], 0, 'du-form: the stem.'),
    ('___ bitte leise! (sein, ihr)', ['Seid', 'Sei', 'Seien'], 0, 'ihr-form of sein: seid.'),
    ('___ Sie bitte hier! (warten)', ['Warten', 'Wartet', 'Warte'], 0, 'Sie-form: infinitive + Sie.'),
    ('___ das Buch! (lesen, du)', ['Lies', 'Lese', 'Liest'], 0, 'e → i verbs keep the change: lies.'),
    ('___ dich! (sich beeilen, du)', ['Beeil', 'Beeilt', 'Beeilen'], 0, 'du-form: Beeil dich!'),
    ('___ nicht so laut! (sprechen, du)', ['Sprich', 'Sprech', 'Sprichst'], 0, 'e → i verb: sprich.'),
])

D['plusquam'] = ('Plusquamperfekt', [
    ('Als ich ankam, ___ der Zug schon abgefahren.', ['war', 'hatte', 'wurde'], 0, 'abfahren uses sein: war abgefahren.'),
    ('Nachdem sie gegessen ___, gingen sie spazieren.', ['hatten', 'haben', 'waren'], 0, 'nachdem + hatten + Partizip II.'),
    ('Er ___ schon gegangen, als ich anrief.', ['war', 'hatte', 'ist'], 0, 'gehen uses sein: war gegangen.'),
    ('Ich ___ den Film schon gesehen, deshalb wollte ich nicht mit.', ['hatte', 'war', 'habe'], 0, 'sehen uses haben: hatte gesehen.'),
    ('Sie ___ nie zuvor in Berlin gewesen, als sie dort ankam.', ['war', 'hatte', 'ist'], 0, 'sein uses sein: war gewesen.'),
])

D['time-expr'] = ('Time expressions', [
    ('Ich wohne ___ drei Jahren hier.', ['seit', 'vor', 'für'], 0, 'seit + Dativ: still going on.'),
    ('___ drei Jahren bin ich umgezogen.', ['Vor', 'Seit', 'Für'], 0, 'vor + Dativ = ago.'),
    ('Ich bleibe ___ zwei Wochen in Wien.', ['für', 'seit', 'vor'], 0, 'für = planned duration.'),
    ('___ drei Tagen fahre ich weg.', ['In', 'Seit', 'Vor'], 0, 'in = from now, in the future.'),
    ('Ich arbeite ___ Freitag.', ['bis', 'seit', 'vor'], 0, 'bis = until.'),
    ('___ des Urlaubs habe ich viel gelesen.', ['Während', 'Seit', 'Bis'], 0, 'während + Genitiv = during.'),
    ('Wir treffen uns ___ Montag.', ['am', 'im', 'um'], 0, 'Days take am.'),
    ('Der Kurs beginnt ___ Juli.', ['im', 'am', 'um'], 0, 'Months take im.'),
])

D['dative-verbs'] = ('Verbs with Dativ', [
    ('Ich helfe ___ Bruder.', ['meinem', 'meinen', 'mein'], 0, 'helfen + Dativ, masculine: meinem.'),
    ('Das Buch gehört ___.', ['mir', 'mich', 'ich'], 0, 'gehören + Dativ.'),
    ('Der Film gefällt ___.', ['uns', 'wir', 'euer'], 0, 'gefallen + Dativ.'),
    ('Wir gratulieren ___ zum Geburtstag.', ['dir', 'dich', 'du'], 0, 'gratulieren + Dativ.'),
    ('Die Suppe schmeckt ___ gut.', ['ihm', 'ihn', 'er'], 0, 'schmecken + Dativ.'),
    ('Ich schenke ___ Mutter Blumen.', ['meiner', 'meine', 'meinen'], 0, 'schenken: the person is Dativ, feminine: meiner.'),
])

D['infinitive'] = ('zu + Infinitiv', [
    ('Ich habe vergessen, die Tür ___.', ['abzuschließen', 'zuabschließen', 'abschließen zu'], 0, 'With a separable verb zu goes between prefix and verb.'),
    ('Es ist wichtig, genug ___.', ['zu schlafen', 'schlafen', 'schlafen zu'], 0, 'zu comes right before the infinitive.'),
    ('Er geht, ohne ___.', ['zu fragen', 'gefragt', 'fragen'], 0, 'ohne … zu + infinitive.'),
    ('Ich lerne, ___ besser zu werden.', ['um', 'damit', 'dass'], 0, 'um … zu = in order to.'),
    ('Du brauchst nicht ___ kommen.', ['zu', 'um', 'mit'], 0, 'brauchen nicht zu + infinitive.'),
    ('Ich habe keine Lust, heute ___.', ['zu arbeiten', 'arbeiten', 'arbeiten zu'], 0, 'zu + infinitive after Lust haben.'),
])

D['indirect-q'] = ('Indirect questions', [
    ('Kannst du mir sagen, ___?', ['wo der Bahnhof ist', 'wo ist der Bahnhof', 'ist wo der Bahnhof'], 0, 'Indirect question: the verb goes to the end.'),
    ('Ich frage mich, ___ du morgen kommst.', ['ob', 'wenn', 'als'], 0, 'Yes/no question inside a sentence: ob.'),
    ('Weißt du, ___?', ['was er gesagt hat', 'was hat er gesagt', 'was er hat gesagt'], 0, 'The conjugated verb (hat) is last.'),
    ('Er fragt, ___ wir kommen können.', ['ob', 'dass', 'wenn'], 0, 'A question about yes/no: ob.'),
    ('Ich möchte wissen, ___.', ['wann der Zug kommt', 'wann kommt der Zug', 'der Zug kommt wann'], 0, 'W-word first, verb last.'),
    ('Sie weiß nicht, ___.', ['wie das Wort heißt', 'wie heißt das Wort', 'das Wort wie heißt'], 0, 'Subject before the verb, verb last.'),
])

D['gender'] = ('Recognising der / die / das', [
    ('___ Zeitung liegt auf dem Tisch.', ['der', 'die', 'das'], 1, '-ung is a feminine ending: die Zeitung.'),
    ('___ Mädchen spielt im Garten.', ['der', 'die', 'das'], 2, '-chen makes a noun neuter, even for a girl: das Mädchen.'),
    ('___ Frühling ist meine Lieblingsjahreszeit.', ['der', 'die', 'das'], 0, 'Seasons are masculine, and -ling is masculine too.'),
    ('___ Bäckerei öffnet um sechs Uhr.', ['der', 'die', 'das'], 1, '-ei is a feminine ending: die Bäckerei.'),
    ('___ Ergebnis war überraschend.', ['der', 'die', 'das'], 2, '-nis is mostly neuter: das Ergebnis (but die Erlaubnis, so check the word).'),
    ('___ Computer ist kaputt.', ['der', 'die', 'das'], 0, '-er for devices and doers is mostly masculine: der Computer.'),
    ('___ Gold ist sehr teuer.', ['der', 'die', 'das'], 2, 'Metals are neuter: das Gold.'),
    ('___ Universität ist groß.', ['der', 'die', 'das'], 1, '-tät is a feminine ending: die Universität.'),
    ('___ Handbuch liegt im Regal.', ['der', 'die', 'das'], 2, 'Compounds take the gender of the last part: das Buch → das Handbuch.'),
    ('___ Montag ist mein freier Tag.', ['der', 'die', 'das'], 0, 'Days of the week are masculine.'),
    ('___ Haustür ist offen.', ['der', 'die', 'das'], 1, 'Compounds take the gender of the last part: die Tür → die Haustür.'),
    ('___ Kind schläft noch.', ['der', 'die', 'das'], 2, 'Young people and animals are neuter: das Kind.'),
])

D['tekamolo'] = ('Word order after the verb', [
    ('Which order is the default?', ['Ich fahre morgen mit dem Bus in die Stadt.', 'Ich fahre in die Stadt mit dem Bus morgen.', 'Ich fahre mit dem Bus morgen in die Stadt.'], 0, 'Time (morgen), manner (mit dem Bus), place (in die Stadt).'),
    ('Which order is the default?', ['Er arbeitet im Büro den ganzen Tag.', 'Er arbeitet den ganzen Tag im Büro.', 'Er arbeitet im Büro den ganzen Tag.'], 1, 'Time before place.'),
    ('Wir bleiben ___ zu Hause.', ['wegen des Regens heute', 'heute wegen des Regens', 'zu Hause heute wegen'], 1, 'Time (heute) comes before the reason (wegen des Regens).'),
    ('Sie fährt ___.', ['gern mit dem Rad zur Schule', 'zur Schule gern mit dem Rad', 'mit dem Rad gern zur Schule'], 0, 'Manner (gern, mit dem Rad) before place (zur Schule).'),
    ('Ich habe ___ gesehen.', ['ihn gestern im Park', 'gestern ihn im Park', 'im Park gestern ihn'], 0, 'The pronoun comes first, then time, then place.'),
    ('Heute ___ ich im Büro.', ['arbeite', 'ich arbeite', 'im Büro arbeite'], 0, 'Position 1 is Heute, so the verb must be 2nd and the subject follows it.'),
    ('Er hat ___ geschenkt.', ['heute seiner Mutter Blumen', 'Blumen seiner Mutter heute', 'seiner Mutter Blumen heute'], 0, 'Time first, then Dativ (the person) before Akkusativ (the thing).'),
    ('Ich gebe ___ das Buch.', ['es ihm', 'ihm es', 'es das ihm'], 0, 'Pronoun is replacing das Buch: es ihm. Two pronouns: Akkusativ before Dativ.'),
    ('Ich habe ___ gegeben.', ['ihm das Buch gestern im Café', 'gestern ihm das Buch im Café', 'im Café ihm das Buch gestern'], 0, 'Perfekt: the participle (gegeben) goes last. In between: Wem, Was, Wann, Wo.'),
    ('Das Auto ___ verkauft.', ['wurde gestern in Berlin', 'gestern wurde in Berlin', 'in Berlin gestern wurde'], 0, 'Passiv: wurde is 2nd, then time, then place, and the participle is last.'),
    ('Ich muss ___ bleiben.', ['heute lange im Büro', 'im Büro lange heute', 'lange heute im Büro'], 0, 'Modal verb: the infinitive (bleiben) goes last. Wann, Wie, Wo in between.'),
    ('Welche Reihenfolge stimmt?', ['Ich gehe heute nicht ins Kino.', 'Ich gehe nicht heute ins Kino.', 'Ich nicht gehe heute ins Kino.'], 0, 'Time, then nicht, then place. The verb stays 2nd.'),
])

# tag used on Sprachbausteine gaps -> drill id
TAG_DRILL = {
    'art-case': 'def-art', 'adj-ending': 'adj-mixed', 'pers-pron': 'personal', 'reflexive': 'reflexive-verbs', 'rel-pron': 'rel-ext',
    'prep': 'prep-dat', 'da-compound': 'da-wo', 'conj': 'connectors', 'conj-pair': 'conj-pairs', 'wenn-als': 'wenn-als-ob',
    'modal': 'modal', 'konj2': 'konjunktiv', 'aux': 'perfekt', 'verb-form': 'perfekt', 'question-word': 'questions',
    'comparison': 'komparativ', 'negation': 'negation', 'noun-form': 'nouns-plural',
}
