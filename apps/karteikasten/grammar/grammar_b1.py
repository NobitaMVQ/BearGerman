# -*- coding: utf-8 -*-
"""B1 extension layers for the grammar page (layers 9-12). Same markup as the A1-B2 source page; build_grammar.py
prefixes the classes. Every example sentence is written for this page."""


def p(t): return f'<p>{t}</p>'
def ex(de, en): return f'<div class="ex"><div class="de">{de}</div><div class="en">{en}</div></div>'
def rule(label, t): return f'<div class="rule"><div class="rule-l">{label}</div>{t}</div>'
def tip(label, t): return f'<div class="tip"><div class="tip-l">{label}</div>{t}</div>'
def see(*pairs): return '<p class="see">See also: ' + ' · '.join(f'<a data-gr="go" data-t="{i}">{l}</a>' for i, l in pairs) + '</p>'


def tbl(head, rows, hl=True):
    h = ''.join(f'<th>{x}</th>' for x in head)
    r = ''.join('<tr>' + ''.join((f'<td class="hl">{c}</td>' if (i == 0 and hl) else f'<td>{c}</td>') for i, c in enumerate(row)) + '</tr>' for row in rows)
    return f'<table><tr>{h}</tr>{r}</table>'


def merge(rows):
    return [[r[0], r[1] + '<br><i>' + r[2] + '</i>'] for r in rows]


def sec(id, title, lv, *blocks):
    return (f'<div class="sec" id="{id}"><div class="sh"><div class="sh-title">{title} <span class="badge {lv.lower()}">{lv}</span></div>'
            f'<span class="chev">▾</span></div><div class="sb2">{"".join(blocks)}</div></div>')


def layer(num, title, sub, *secs):
    return f'<div class="layer" id="layer{num}"><div class="ltitle"><span class="lnum">{num}</span> {title}</div><p class="lsub">{sub}</p>{"".join(secs)}</div>'


V = lambda s: f'<span class="verb">{s}</span>'
P = lambda s: f'<span class="prep">{s}</span>'
C = lambda s: f'<span class="conj">{s}</span>'
N = lambda s: f'<span class="noun">{s}</span>'
A = lambda s: f'<span class="art">{s}</span>'

L9 = layer(9, 'Verbs with Prepositions — Verben mit Präpositionen',
    'Many verbs, nouns and adjectives need one fixed preposition. The preposition decides the case. Learn each pair as one unit.',
    sec('verb-prep', 'Verbs with fixed prepositions', 'B1',
        p('The preposition is part of the verb and is not chosen by meaning. Learn <strong>verb + preposition + case</strong> together. Wrong preposition or wrong case is the most common error in Sprachbausteine.'),
        tbl(['Preposition + case', 'Verbs and example'], merge([
            ['auf + Akk', 'warten auf, sich freuen auf (future), hoffen auf, achten auf, antworten auf, sich verlassen auf, verzichten auf, sich vorbereiten auf', f'Ich {V("warte")} {P("auf")} den Bus.'],
            ['an + Akk', 'denken an, sich erinnern an, sich gewöhnen an, glauben an, sich wenden an, schreiben an', f'Ich {V("denke")} oft {P("an")} dich.'],
            ['über + Akk', 'sich ärgern über, sich freuen über (present, past), sprechen über, nachdenken über, lachen über, sich unterhalten über, sich beschweren über', f'Er {V("ärgert")} sich {P("über")} den Lärm.'],
            ['für + Akk', 'sich interessieren für, sich entscheiden für, danken für, sich bedanken für, sorgen für, sich eignen für', f'Sie {V("interessiert")} sich {P("für")} Geschichte.'],
            ['um + Akk', 'bitten um, sich bewerben um, sich kümmern um, es geht um, sich handeln um', f'Sie {V("bewirbt")} sich {P("um")} eine Stelle.'],
            ['in + Akk', 'sich verlieben in, sich einmischen in', f'Er hat sich {P("in")} sie verliebt.'],
            ['an + Dat', 'teilnehmen an, arbeiten an, leiden an, sich beteiligen an, zweifeln an', f'Wir {V("nehmen")} {P("an")} dem Kurs {V("teil")}.'],
            ['mit + Dat', 'sprechen mit, anfangen mit, aufhören mit, rechnen mit, sich beschäftigen mit, telefonieren mit, sich treffen mit, zufrieden sein mit', f'Ich {V("rechne")} {P("mit")} Regen.'],
            ['von + Dat', 'träumen von, erzählen von, abhängen von, halten von, sich trennen von, hören von', f'Er {V("träumt")} {P("von")} einer Reise.'],
            ['zu + Dat', 'gehören zu, einladen zu, passen zu, gratulieren zu, führen zu, beitragen zu', f'Ich {V("lade")} dich {P("zu")} meinem Geburtstag {V("ein")}.'],
            ['vor + Dat', 'Angst haben vor, warnen vor, sich fürchten vor, schützen vor', f'Sie {V("hat")} Angst {P("vor")} dem Hund.'],
            ['nach + Dat', 'fragen nach, suchen nach, sich erkundigen nach, riechen nach', f'Er {V("fragt")} {P("nach")} dem Weg.'],
            ['bei + Dat', 'sich bedanken bei, sich entschuldigen bei, sich beschweren bei', f'Ich {V("bedanke")} mich {P("bei")} dir.'],
            ['aus + Dat', 'bestehen aus', f'Das Team {V("besteht")} {P("aus")} zehn Personen.'],
        ])),
        tip('Two prepositions, two meanings', 'Some verbs change meaning with the preposition: <em>sich freuen <b>auf</b></em> a future event, <em>sich freuen <b>über</b></em> something present or past. <em>sprechen <b>mit</b></em> a person, <em>sprechen <b>über</b></em> a topic.'),
        ex(f'Wir {V("freuen")} uns {P("auf")} den Urlaub.', 'We are looking forward to the holiday. (future)'),
        ex(f'Wir {V("freuen")} uns {P("über")} das schöne Wetter.', 'We are happy about the nice weather. (present)'),
        see(('da-wo', 'da- and wo-compounds'), ('prepositions', 'Prepositions by case'), ('reflexive', 'Reflexive pronouns'))),
    sec('da-wo', 'da- and wo-compounds — Pronominaladverbien', 'B1',
        p('When a verb with a preposition refers to a <strong>thing, idea or situation</strong> (not a person), the preposition joins <strong>da(r)-</strong>. The question form uses <strong>wo(r)-</strong>. For <strong>people</strong> keep the preposition and use a pronoun.'),
        rule('Rule', f'Before a vowel an <strong>-r-</strong> is inserted: <em>da<b>r</b>auf, da<b>r</b>an, da<b>r</b>über, wo<b>r</b>auf</em>. Before a consonant it is not: <em>dafür, davon, damit, wofür</em>.'),
        tbl(['Preposition', 'da-form (answer)', 'wo-form (question)'], [
            ['auf', 'darauf', 'worauf?'], ['an', 'daran', 'woran?'], ['über', 'darüber', 'worüber?'], ['für', 'dafür', 'wofür?'],
            ['um', 'darum', 'worum?'], ['von', 'davon', 'wovon?'], ['mit', 'damit', 'womit?'], ['zu', 'dazu', 'wozu?'],
            ['bei', 'dabei', 'wobei?'], ['vor', 'davor', 'wovor?'], ['nach', 'danach', 'wonach?'], ['aus', 'daraus', 'woraus?'],
        ]),
        ex(f'Ich {V("denke")} an meinen Urlaub. → Ich denke {P("daran")}.', 'I am thinking of my holiday. → I am thinking of it.'),
        ex(f'{P("Woran")} {V("denkst")} du? / {P("An wen")} denkst du?', 'What are you thinking of? (thing) / Who are you thinking of? (person)'),
        ex(f'Ich {V("warte")} {P("auf")} meinen Freund. → Ich warte {P("auf ihn")}.', 'People: preposition + pronoun, no da-form.'),
        ex(f'Wir {V("freuen")} uns {P("darauf")}, dass ihr kommt.', 'We are looking forward to you coming. (da- announces the dass-clause)'),
        ex(f'Ich {V("ärgere")} mich {P("darüber")}, {C("dass")} er nie anruft.', 'I am annoyed that he never calls.'),
        tip('da- announces a clause', 'If the preposition object is a <em>dass</em>-clause or a <em>zu</em>-infinitive, the verb pair needs the da-word in the main clause: <em>Ich warte <b>darauf</b>, dass …</em>, <em>Ich freue mich <b>darauf</b>, dich zu sehen.</em>'),
        tip('damit has two jobs', '<em>damit</em> can be a conjunction (so that, verb at the end) or a da-compound (with it). <em>Ich helfe dir, damit du fertig wirst.</em> / <em>Ich beginne damit.</em>'),
        see(('verb-prep', 'Verbs with fixed prepositions'), ('connectors', 'damit vs um … zu'))))

L10 = layer(10, 'Connectors &amp; Clause Types',
    'The B1 toolkit for joining sentences: two-part conjunctions, more subordinators, wenn/als/ob, relative clauses with prepositions, indirect questions and a verb-position overview.',
    sec('conj-pairs', 'Two-part conjunctions — Doppelkonjunktionen', 'B1',
        p('Two words that work together. Use both parts and keep the two things in the same form.'),
        tbl(['Pair', 'Meaning', 'Example'], [
            ['nicht nur … sondern auch', 'not only … but also (both true)', f'Er spricht {C("nicht nur")} Deutsch, {C("sondern auch")} Englisch.'],
            ['nicht … sondern', 'not … but (replaces the first)', f'Ich trinke {C("nicht")} Tee, {C("sondern")} Kaffee.'],
            ['sowohl … als auch', 'both … and', f'Sie spricht {C("sowohl")} Deutsch {C("als auch")} Spanisch.'],
            ['weder … noch', 'neither … nor', f'Er hat {C("weder")} Zeit {C("noch")} Geld.'],
            ['entweder … oder', 'either … or', f'{C("Entweder")} kommst du mit, {C("oder")} du bleibst hier.'],
            ['zwar … aber', 'admittedly … but', f'Das Hotel ist {C("zwar")} teuer, {C("aber")} sehr schön.'],
            ['je … desto / umso', 'the more … the more', f'{C("Je")} mehr ich übe, {C("desto")} besser spreche ich.'],
            ['teils … teils', 'partly … partly', f'Das Wetter war {C("teils")} sonnig, {C("teils")} regnerisch.'],
        ]),
        rule('sondern or aber?', f'<strong>sondern</strong> only after a negation and it <em>replaces</em> the first part: <em>Ich bin nicht müde, sondern hungrig.</em> <strong>aber</strong> adds a contrast and both parts stay true: <em>Ich bin nicht reich, aber glücklich.</em> Both take a comma before them.'),
        rule('je … desto', f'Both parts take a <strong>comparative</strong>. The <em>je</em>-clause sends the verb to the end. After <em>desto</em> + comparative the verb is in 2nd position: <em>Je länger ich warte, desto nervöser <b>werde</b> ich.</em>'),
        ex(f'Er ist {C("nicht nur")} nett, {C("sondern auch")} sehr klug.', 'He is not only nice but also very clever.'),
        ex(f'Wir fahren {C("entweder")} mit dem Zug {C("oder")} mit dem Bus.', 'We travel either by train or by bus.'),
        see(('conjunctions', 'Conjunctions'), ('negation', 'Negation'), ('komparativ', 'Komparativ'))),
    sec('connectors', 'More connectors — subordinators and connecting adverbs', 'B1',
        p('Beyond <em>weil, dass, wenn, obwohl</em>. A <strong>subordinator</strong> sends the verb to the end. A <strong>connecting adverb</strong> is a normal sentence part: the verb stays in 2nd position right after it.'),
        tbl(['Subordinator', 'Meaning', 'Example (verb at the end)'], [
            ['indem', 'by doing', f'Man lernt Sprachen, {C("indem")} man viel liest.'],
            ['falls', 'in case, if', f'Ruf mich an, {C("falls")} du Hilfe brauchst.'],
            ['seit / seitdem', 'since', f'{C("Seit")} ich in Berlin wohne, habe ich viele Freunde.'],
            ['bis', 'until', f'Ich warte, {C("bis")} du kommst.'],
            ['solange', 'as long as', f'Du kannst bleiben, {C("solange")} du willst.'],
            ['sobald', 'as soon as', f'Ich rufe an, {C("sobald")} ich angekommen bin.'],
            ['sodass', 'so that (result)', f'Es regnete stark, {C("sodass")} wir drinnen blieben.'],
            ['ohne dass', 'without (+ clause)', f'Er ging, {C("ohne dass")} jemand es bemerkte.'],
            ['(an)statt dass', 'instead of (+ clause)', f'Er schläft, {C("anstatt dass")} er lernt.'],
            ['als ob', 'as if (+ Konjunktiv II)', f'Er tut so, {C("als ob")} er alles wüsste.'],
        ]),
        tbl(['Connecting adverb', 'Meaning', 'Example (verb in 2nd position)'], [
            ['deshalb / deswegen / darum / daher', 'therefore', f'Ich bin krank. {C("Deshalb")} {V("bleibe")} ich zu Hause.'],
            ['trotzdem', 'nevertheless', f'Es regnet. {C("Trotzdem")} {V("gehen")} wir spazieren.'],
            ['außerdem', 'besides', f'Das Zimmer ist günstig. {C("Außerdem")} {V("liegt")} es zentral.'],
            ['sonst', 'otherwise', f'Beeil dich, {C("sonst")} {V("verpasst")} du den Bus.'],
            ['dann / danach', 'then / afterwards', f'Wir essen. {C("Danach")} {V("gehen")} wir ins Kino.'],
        ]),
        rule('damit or um … zu?', f'<strong>um … zu</strong> + infinitive when both clauses have the <em>same subject</em>: <em>Ich lerne, um die Prüfung zu bestehen.</em> <strong>damit</strong> when the subjects differ: <em>Ich helfe dir, damit du die Prüfung bestehst.</em>'),
        rule('obwohl, trotzdem, trotz', f'<em>obwohl</em> = subordinator (verb at the end). <em>trotzdem</em> = adverb (verb in 2nd position). <em>trotz</em> = preposition + Genitiv: <em>Trotz des Regens gehen wir spazieren.</em>'),
        rule('weil, da, denn', f'<em>weil</em> and <em>da</em>: verb at the end (<em>da</em> often starts the sentence and gives a known reason). <em>denn</em> is coordinating: verb in 2nd position, never at the start of the sentence.'),
        see(('conjunctions', 'Conjunctions'), ('wenn-als-ob', 'wenn / als / ob'), ('infinitive', 'zu + Infinitiv'), ('verb-position', 'Verb position overview'))),
    sec('wenn-als-ob', 'wenn, als, wann, ob, da, wie', 'B1',
        p('English has only one word (<em>when / if</em>). Choose by meaning.'),
        tbl(['Word', 'Use', 'Example'], [
            ['als', 'one event in the past (or a period in the past)', f'{C("Als")} ich zehn war, zogen wir nach Wien.'],
            ['wenn', 'repeated events (past or present), conditions, future', f'{C("Wenn")} ich Zeit habe, lese ich. / Immer {C("wenn")} es regnete, blieb er zu Hause.'],
            ['wann', 'question about the time (direct or indirect)', f'{C("Wann")} kommst du? / Ich weiß nicht, {C("wann")} er kommt.'],
            ['ob', 'indirect yes/no question', f'Ich weiß nicht, {C("ob")} er kommt.'],
            ['da', 'reason (known to both), "since"', f'{C("Da")} es regnet, bleiben wir zu Hause.'],
            ['wie', 'manner, or comparison of equals', f'Ich weiß, {C("wie")} das geht. / Er ist so groß {C("wie")} ich.'],
            ['als (comparison)', 'after a comparative', f'Er ist größer {C("als")} ich.'],
        ]),
        rule('Quick test', 'Past and once? → <strong>als</strong>. Repeated, a condition or the future? → <strong>wenn</strong>. A question about the time? → <strong>wann</strong>. Yes/no question inside a sentence? → <strong>ob</strong>.'),
        see(('connectors', 'More connectors'), ('indirect-q', 'Indirect questions'), ('komparativ', 'Komparativ'))),
    sec('rel-ext', 'Relative clauses — with prepositions, Genitiv, wo, was, wer', 'B1',
        p('The relative pronoun takes its <strong>gender and number from the noun</strong> and its <strong>case from its role in the relative clause</strong>. If a preposition belongs in the clause, it goes in front of the pronoun and decides the case.'),
        ex(f'Das ist die Frau, {P("mit")} {A("der")} ich gesprochen habe.', 'That is the woman I spoke with. (mit + Dativ, feminine → der)'),
        ex(f'Das Haus, {P("in")} {A("dem")} wir wohnen, ist alt.', 'The house we live in is old. (in + Dativ, neuter → dem)'),
        ex(f'Der Film, {P("über")} {A("den")} alle sprechen, ist neu.', 'The film everybody is talking about is new. (über + Akkusativ, masculine → den)'),
        tbl(['Case', 'masc', 'fem', 'neut', 'plural'], [['Nom', 'der', 'die', 'das', 'die'], ['Akk', 'den', 'die', 'das', 'die'], ['Dat', 'dem', 'der', 'dem', 'denen'], ['Gen', 'dessen', 'deren', 'dessen', 'deren']]),
        ex(f'Der Mann, {A("dessen")} Auto kaputt ist, wartet auf den Bus.', 'The man whose car is broken is waiting for the bus. (Genitiv: dessen/deren + noun without article)'),
        ex(f'Die Frau, {A("deren")} Kinder hier spielen, ist meine Nachbarin.', 'The woman whose children play here is my neighbour.'),
        tbl(['Pronoun', 'Use', 'Example'], [
            ['wo', 'places and times (instead of in + Dativ)', f'Das ist die Stadt, {C("wo")} ich geboren wurde.'],
            ['was', 'after alles, etwas, nichts, vieles, das, or a neuter superlative', f'Alles, {C("was")} du sagst, stimmt. / Das ist das Beste, {C("was")} ich kenne.'],
            ['wer', 'general "whoever"', f'{C("Wer")} das sagt, hat recht.'],
        ]),
        tip('Commas', 'A relative clause is always separated by commas. The verb is at the end of the relative clause.'),
        see(('rel-pron', 'Relative pronouns'), ('rel-clauses', 'Relative clauses (basics)'), ('prepositions', 'Prepositions by case'))),
    sec('indirect-q', 'Indirect questions — indirekte Fragen', 'B1',
        p('A question inside a statement or a polite question. The word order changes to <strong>verb at the end</strong>.'),
        tbl(['Direct question', 'Indirect question'], [
            ['Wo wohnt er?', f'Ich weiß nicht, {C("wo")} er {V("wohnt")}.'],
            ['Wann kommt der Zug?', f'Können Sie mir sagen, {C("wann")} der Zug {V("kommt")}?'],
            ['Kommst du morgen?', f'Ich frage mich, {C("ob")} du morgen {V("kommst")}.'],
            ['Was hat er gesagt?', f'Weißt du, {C("was")} er gesagt {V("hat")}?'],
        ]),
        rule('Rule', 'W-questions keep their question word. Yes/no questions get <strong>ob</strong>. Always a comma before the indirect question; the verb goes to the end.'),
        see(('questions', 'Questions'), ('wenn-als-ob', 'wenn / als / ob'))),
    sec('verb-position', 'Verb position — the overview', 'B1',
        p('One table for every sentence type. Always find the <em>finite</em> (conjugated) verb first.'),
        tbl(['Sentence type', 'Finite verb', 'Example'], [
            ['Main clause', 'position 2', f'Ich {V("gehe")} heute ins Kino.'],
            ['Main clause, other part first (inversion)', 'position 2', f'Heute {V("gehe")} ich ins Kino.'],
            ['W-question', 'position 2', f'Wohin {V("gehst")} du?'],
            ['Yes/no question', 'position 1', f'{V("Gehst")} du ins Kino?'],
            ['Imperative', 'position 1', f'{V("Komm")} bitte pünktlich!'],
            ['After und, aber, oder, denn, sondern', 'unchanged (position 2)', f'Ich bleibe, {C("denn")} ich {V("bin")} müde.'],
            ['After deshalb, trotzdem, dann …', 'position 2 (inversion)', f'Ich bin müde. {C("Deshalb")} {V("bleibe")} ich.'],
            ['Subordinate clause (weil, dass, wenn, obwohl …)', 'last', f'Ich bleibe, {C("weil")} ich müde {V("bin")}.'],
            ['Relative clause, indirect question', 'last', f'Ich weiß, {C("wo")} er {V("wohnt")}.'],
            ['Modal verb + infinitive', 'modal in 2nd, infinitive last', f'Ich {V("will")} heute früh {V("schlafen")}.'],
            ['Perfekt', 'auxiliary 2nd, participle last', f'Ich {V("habe")} gut {V("geschlafen")}.'],
            ['Separable verb', 'finite verb 2nd, prefix last', f'Ich {V("rufe")} dich morgen {V("an")}.'],
        ]),
        rule('Subordinate clause first', 'If the subordinate clause stands first, the main clause begins with its verb: <em>Weil ich müde bin, <b>bleibe</b> ich zu Hause.</em>'),
        see(('word-order', 'V2 rule'), ('conjunctions', 'Conjunctions'), ('connectors', 'More connectors'))))

L11 = layer(11, 'Verbs — More Forms &amp; Uses',
    'Imperative, reflexive verbs, the passive with modals, Plusquamperfekt, Konjunktiv II in the past, lassen and werden.',
    sec('imperative', 'Imperative — Imperativ', 'B1',
        p('Three forms: <strong>du</strong>, <strong>ihr</strong>, <strong>Sie</strong>. The imperative verb is in position 1.'),
        tbl(['', 'du', 'ihr', 'Sie'], [
            ['machen', 'Mach!', 'Macht!', 'Machen Sie!'],
            ['kommen', 'Komm!', 'Kommt!', 'Kommen Sie!'],
            ['lesen (e → i)', 'Lies!', 'Lest!', 'Lesen Sie!'],
            ['geben (e → i)', 'Gib!', 'Gebt!', 'Geben Sie!'],
            ['fahren (a → ä: no umlaut)', 'Fahr!', 'Fahrt!', 'Fahren Sie!'],
            ['warten (stem in -t)', 'Warte!', 'Wartet!', 'Warten Sie!'],
            ['sein', 'Sei ruhig!', 'Seid ruhig!', 'Seien Sie ruhig!'],
            ['aufstehen (separable)', 'Steh auf!', 'Steht auf!', 'Stehen Sie auf!'],
            ['sich beeilen (reflexive)', 'Beeil dich!', 'Beeilt euch!', 'Beeilen Sie sich!'],
        ]),
        rule('du-form', 'Stem of the verb, without the pronoun. Verbs with e → i change keep it (<em>Lies!</em>), verbs with a → ä do <strong>not</strong> (<em>Fahr!</em>). Stems ending in -t, -d or a consonant cluster add -e (<em>Warte!</em>).'),
        tip('Politeness', 'Add <em>bitte</em> or use Konjunktiv II: <em>Könnten Sie mir bitte helfen?</em> sounds softer than <em>Helfen Sie mir!</em>'),
        see(('word-order', 'V2 rule'), ('konjunktiv', 'Konjunktiv II'))),
    sec('reflexive-verbs', 'Reflexive verbs — Akkusativ and Dativ', 'B1',
        p('The reflexive pronoun is <strong>Akkusativ</strong> by default. It is <strong>Dativ</strong> when the verb already has an Akkusativ object (usually a thing).'),
        tbl(['', 'Akkusativ', 'Dativ'], [['ich', 'mich', 'mir'], ['du', 'dich', 'dir'], ['er / sie / es', 'sich', 'sich'], ['wir', 'uns', 'uns'], ['ihr', 'euch', 'euch'], ['sie / Sie', 'sich', 'sich']]),
        tbl(['Type', 'Verbs and example'], merge([
            ['Always reflexive (Akk)', 'sich beeilen, sich freuen, sich erinnern, sich entscheiden, sich entschuldigen, sich verabschieden, sich setzen', f'Wir müssen {V("uns")} beeilen.'],
            ['Reflexive with Dativ', 'sich etwas vorstellen, sich etwas kaufen, sich etwas ansehen, sich etwas wünschen, sich Sorgen machen, sich die Zähne putzen', f'Ich stelle {V("mir")} das schwierig vor.'],
            ['Either', 'sich waschen, sich anziehen, sich kämmen', f'Ich wasche {V("mich")}. / Ich wasche {V("mir")} die Hände.'],
        ])),
        ex(f'Er hat {V("sich")} ein neues Auto gekauft.', 'He bought himself a new car. (Akk object "Auto" → Dativ reflexive)'),
        see(('reflexive', 'Reflexive pronouns'), ('verb-prep', 'Verbs with fixed prepositions'), ('imperative', 'Imperative'))),
    sec('passiv-ext', 'Passive — with modals, state passive, no subject', 'B1',
        p('Beyond <em>wird/wurde + Partizip II</em>.'),
        tbl(['Form', 'Pattern', 'Example'], [
            ['Passive with modal (present)', 'modal + P.II + werden', f'Das Problem {V("muss")} gelöst {V("werden")}.'],
            ['Passive with modal (past)', 'modal (Prät.) + P.II + werden', f'Das Problem {V("musste")} gelöst {V("werden")}.'],
            ['State passive (Zustandspassiv)', 'sein + P.II', f'Die Tür {V("ist")} geöffnet.'],
            ['Process passive (Vorgangspassiv)', 'werden + P.II', f'Die Tür {V("wird")} geöffnet.'],
            ['Passive without subject', 'es / (nothing) + werden + P.II', f'Hier {V("wird")} nicht geraucht.'],
        ]),
        rule('Process or result?', '<em>Die Tür wird geöffnet</em> = someone is opening it now. <em>Die Tür ist geöffnet</em> = it is open (result). The state passive answers "What is the situation?".'),
        ex(f'Das Haus {V("wurde")} von einem Architekten geplant.', 'The house was designed by an architect. (von + Dativ = agent)'),
        ex(f'Der Schaden {V("wurde")} durch den Sturm verursacht.', 'The damage was caused by the storm. (durch + Akkusativ = means or cause)'),
        tip('man', '<em>Man spricht hier Deutsch</em> = <em>Hier wird Deutsch gesprochen.</em> The passive removes the doer; <em>man</em> keeps an unnamed doer.'),
        see(('passiv', 'Passiv (basics)'), ('modal', 'Modal verbs'), ('perfekt', 'Perfekt'))),
    sec('plusquam', 'Plusquamperfekt — past perfect', 'B1',
        p('<strong>hatte / war + Partizip II</strong>. It describes an action that happened <em>before</em> another past action. Choose haben or sein like in the Perfekt.'),
        tbl(['Person', 'haben-verbs (machen)', 'sein-verbs (gehen)'], [
            ['ich', f'{V("hatte")} gemacht', f'{V("war")} gegangen'], ['du', f'{V("hattest")} gemacht', f'{V("warst")} gegangen'],
            ['er / sie / es', f'{V("hatte")} gemacht', f'{V("war")} gegangen'], ['wir', f'{V("hatten")} gemacht', f'{V("waren")} gegangen'],
            ['ihr', f'{V("hattet")} gemacht', f'{V("wart")} gegangen'], ['sie / Sie', f'{V("hatten")} gemacht', f'{V("waren")} gegangen'],
        ]),
        ex(f'Als ich ankam, {V("hatte")} der Film schon {V("begonnen")}.', 'When I arrived, the film had already started.'),
        ex(f'Er {V("war")} schon {V("gegangen")}, als ich anrief.', 'He had already left when I called.'),
        rule('nachdem', f'<em>nachdem</em> + Plusquamperfekt in the subordinate clause (the earlier action), Präteritum (or Perfekt) in the main clause: <em>Nachdem er gegessen <b>hatte</b>, ging er spazieren.</em> If the main clause is present or Perfekt, the nachdem-clause is Perfekt: <em>Nachdem ich gegessen <b>habe</b>, gehe ich spazieren.</em>'),
        see(('perfekt', 'Perfekt'), ('praeteritum', 'Präteritum'), ('connectors', 'More connectors'))),
    sec('konj2-past', 'Konjunktiv II in the past — hätte / wäre + Partizip II', 'B1',
        p('For things that did <strong>not</strong> happen in the past. <strong>hätte</strong> or <strong>wäre</strong> + Partizip II (haben or sein as in the Perfekt).'),
        tbl(['Person', 'hätte + Partizip II', 'wäre + Partizip II'], [
            ['ich', f'{V("hätte")} gemacht', f'{V("wäre")} gegangen'], ['du', f'{V("hättest")} gemacht', f'{V("wärst")} gegangen'],
            ['er / sie / es', f'{V("hätte")} gemacht', f'{V("wäre")} gegangen'], ['wir', f'{V("hätten")} gemacht', f'{V("wären")} gegangen'],
            ['ihr', f'{V("hättet")} gemacht', f'{V("wärt")} gegangen'], ['sie / Sie', f'{V("hätten")} gemacht', f'{V("wären")} gegangen'],
        ]),
        ex(f'Wenn ich das gewusst {V("hätte")}, {V("wäre")} ich nicht gekommen.', 'If I had known that, I would not have come.'),
        ex(f'Ich {V("hätte")} gern mitgemacht.', 'I would have liked to join in.'),
        ex(f'Wenn ich doch mehr Zeit gehabt {V("hätte")}!', 'If only I had had more time!'),
        tip('Modals', 'With a modal: <em>Ich hätte kommen können / Du hättest anrufen sollen</em> (double infinitive at the end).'),
        see(('konjunktiv', 'Konjunktiv II (present)'), ('perfekt', 'Perfekt'))),
    sec('lassen-werden', 'lassen and werden — three uses each', 'B1',
        tbl(['Verb', 'Use', 'Example'], [
            ['lassen', 'to allow', f'Er {V("lässt")} die Kinder spielen.'],
            ['lassen', 'to have something done', f'Ich {V("lasse")} mein Auto reparieren.'],
            ['lassen', 'to leave behind', f'Ich habe den Schlüssel zu Hause {V("gelassen")}.'],
            ['sich lassen + Inf', 'it can be done (passive possibility)', f'Das {V("lässt")} sich leicht erklären.'],
            ['werden', 'main verb: to become', f'Er {V("wird")} Arzt. / Es {V("wird")} kalt.'],
            ['werden', 'auxiliary for the future', f'Er {V("wird")} morgen kommen.'],
            ['werden', 'auxiliary for the passive', f'Das Haus {V("wird")} gebaut.'],
        ]),
        tip('Perfekt of lassen', 'With another verb, lassen uses a double infinitive: <em>Ich habe das Auto reparieren <b>lassen</b>.</em> (not <em>gelassen</em>)'),
        see(('passiv', 'Passiv'), ('futur', 'Futur I'), ('modal', 'Modal verbs'))))

L12 = layer(12, 'Nouns, Adjectives &amp; Participles',
    'Noun forms, participles used as adjectives, nominalisation, time prepositions and the verbs that take the Dativ.',
    sec('n-decl', 'N-Deklination — weak masculine nouns', 'B1',
        p('A group of masculine nouns (mostly people and animals) takes <strong>-(e)n</strong> in <em>every case except the Nominativ singular</em>.'),
        tbl(['', 'Singular', 'Plural'], [['Nom', 'der Student', 'die Studenten'], ['Akk', 'den Studenten', 'die Studenten'], ['Dat', 'dem Studenten', 'den Studenten'], ['Gen', 'des Studenten', 'der Studenten']]),
        p('Typical nouns: <em>der Junge, Kollege, Kunde, Nachbar, Mensch, Herr (den Herrn), Polizist, Praktikant, Experte, Name (des Namens)</em>.'),
        ex(f'Ich kenne den {N("Studenten")}.', 'I know the student.'),
        ex(f'Er hilft dem {N("Kollegen")}.', 'He helps the colleague.'),
        ex(f'Das ist das Auto des {N("Kunden")}.', 'That is the customer\'s car.'),
        see(('akkusativ', 'Akkusativ'), ('dativ', 'Dativ'), ('genitiv', 'Genitiv'))),
    sec('nouns-plural', 'Plural and noun gender — hints', 'B1',
        tbl(['Plural type', 'Examples'], [
            ['-e (often with umlaut)', 'der Tag → die Tage, die Stadt → die Städte'],
            ['-er (with umlaut)', 'das Kind → die Kinder, das Haus → die Häuser'],
            ['-n / -en', 'die Frau → die Frauen, die Straße → die Straßen, der Student → die Studenten'],
            ['-s', 'das Auto → die Autos, das Handy → die Handys'],
            ['no change (maybe umlaut)', 'der Lehrer → die Lehrer, die Mutter → die Mütter'],
        ]),
        tbl(['Gender', 'Endings that signal it'], [
            ['die (feminine)', '-ung, -heit, -keit, -schaft, -ion, -tät, -ur'],
            ['das (neuter)', '-chen, -lein, -ment, -um'],
            ['der (masculine)', '-ling, -ismus, most agents in -er; days, months, seasons'],
        ]),
        tip('Dative plural', 'Dativ plural adds <strong>-n</strong> (except plurals ending in -n or -s): <em>mit den Kindern, mit den Freunden</em>.'),
        see(('def-art', 'Definite articles'), ('dativ', 'Dativ'))),
    sec('participles', 'Participles as adjectives — Partizip I and II', 'B1',
        p('<strong>Partizip I</strong> = infinitive + <em>-d</em>: active, happening now. <strong>Partizip II</strong> = completed or passive meaning. Both take normal adjective endings.'),
        tbl(['Form', 'Meaning', 'Example'], [
            ['Partizip I (laufend, spielend)', 'happening at the same time (active)', f'die {A("spielenden")} Kinder = die Kinder, die spielen'],
            ['Partizip II (gekocht, geöffnet)', 'completed or passive', f'das {A("gekochte")} Ei = das Ei, das gekocht wurde'],
            ['Partizip II (gebraucht)', 'completed or passive', f'ein {A("gebrauchtes")} Auto'],
        ]),
        ex(f'Die {A("laufende")} Arbeit muss noch heute fertig werden.', 'The current work must be finished today.'),
        ex(f'Wir sitzen in einem {A("geöffneten")} Café.', 'We are sitting in an open café.'),
        see(('adj-endings', 'Adjective endings'), ('perfekt', 'Partizip II'), ('rel-clauses', 'Relative clauses'))),
    sec('nominalisation', 'Nominalisation — verbs and adjectives as nouns', 'B1',
        p('Verbs become neuter nouns (capital letter). Adjectives become nouns after <em>etwas, nichts, viel, alles</em>.'),
        tbl(['Pattern', 'Example', 'Meaning'], [
            ['beim + infinitive', f'{P("Beim")} Durchsehen der Zeitschrift …', 'while looking through'],
            ['zum + infinitive', f'{P("Zum")} Lernen braucht man Ruhe.', 'for learning'],
            ['im + infinitive', f'Sie sitzt {P("im")} Warten.', 'while waiting (state)'],
            ['etwas / nichts + adjective (-es)', 'etwas Neues, nichts Besonderes, viel Gutes', 'something new, nothing special, much good'],
            ['alles + adjective (-e)', 'alles Gute, alles Liebe', 'all the best'],
            ['der / die + adjective (adjective endings)', 'der Alte, die Kranke, das Neue', 'the old man, the sick woman, the new'],
        ]),
        see(('adj-endings', 'Adjective endings'), ('connectors', 'More connectors'))),
    sec('time-expr', 'Time prepositions and expressions', 'B1',
        tbl(['Preposition', 'Case', 'Meaning', 'Example'], [
            ['seit', 'Dat', 'since / for (still going on)', f'Ich wohne {P("seit")} drei Jahren hier.'],
            ['vor', 'Dat', 'ago', f'{P("Vor")} drei Jahren bin ich umgezogen.'],
            ['in', 'Dat', 'in (from now)', f'{P("In")} drei Tagen fahre ich weg.'],
            ['für', 'Akk', 'for (planned duration)', f'Ich bleibe {P("für")} zwei Wochen.'],
            ['während', 'Gen', 'during', f'{P("Während")} des Urlaubs habe ich viel gelesen.'],
            ['bis', 'Akk (often no article)', 'until', f'Ich arbeite {P("bis")} Freitag.'],
            ['ab', 'Dat', 'from (a point onward)', f'{P("Ab")} nächster Woche gelten neue Zeiten.'],
            ['um / am / im', 'Akk / Dat / Dat', 'clock time / day, date / month, season', f'{P("Um")} 8 Uhr, {P("am")} Montag, {P("im")} Juli'],
            ['innerhalb', 'Gen', 'within', f'{P("Innerhalb")} einer Woche antworten wir.'],
        ]),
        rule('seit + present tense', 'An action that started in the past and is still going on uses the <strong>present tense</strong> with <em>seit</em>: <em>Ich lerne seit einem Jahr Deutsch.</em> (not Perfekt)'),
        see(('prep-dat', 'Dativ prepositions'), ('prep-gen', 'Genitiv prepositions'), ('prep-akk', 'Akkusativ prepositions'))),
    sec('dative-verbs', 'Verbs with Dativ', 'B1',
        p('These verbs take a <strong>Dativ</strong> object (a person) and no Akkusativ.'),
        tbl(['Verb', 'Example'], [
            ['helfen', f'Ich {V("helfe")} meinem Bruder.'], ['danken', f'Wir {V("danken")} Ihnen für Ihre Hilfe.'],
            ['gratulieren', f'Sie {V("gratuliert")} ihm zum Geburtstag.'], ['gehören', f'Das Buch {V("gehört")} mir.'],
            ['gefallen', f'Der Film {V("gefällt")} mir.'], ['schmecken', f'Die Suppe {V("schmeckt")} uns gut.'],
            ['passen', f'Die Jacke {V("passt")} dir.'], ['fehlen', f'Du {V("fehlst")} mir.'],
            ['zuhören', f'Hör mir bitte {V("zu")}.'], ['antworten', f'Er {V("antwortet")} dem Lehrer.'],
        ]),
        rule('Two objects', 'Verbs like <em>geben, schenken, zeigen, schicken, erklären</em> take Dativ (person) <em>and</em> Akkusativ (thing). Two nouns: Dativ first (<em>Ich schenke meiner Mutter Blumen</em>). Pronouns: Akkusativ first (<em>Ich schenke sie ihr</em>).'),
        see(('dativ', 'Dativ'), ('personal', 'Personal pronouns'))))

B1_LAYERS = L9 + L10 + L11 + L12
