// Phase 2, arm C, batch p2-1 (room transitsieve-p2-1): one table, no comparison. What differs from room to room, beside the captions
const R = {
  base: 'B', ver: 10, verdict: 's1', first: 'm:02ca', ask: null,
  // the room's lines: linked to the workspace (not shown), the task, 20 pictures (the first stands for all), start and end of the run
  lines: ['skip', 'L0', 'P0', ...Array(19).fill('skip'), 'L1', 'L7'],
  look: { P0: 'pics', L7: 'bal' },
  chap: { 'm:02ca': 1, 'm:fc29': 2, 'v:B1': 3, 'b:B:1:0': 4, 'v:B5': 5, 's:s685389da': 6, 'b:B:3:0': 7, L7: 8, K1: 9 },
  spot: { 'v:B4': '18. TCCLV-1', 'v:B9': 'Open decisions' }, slow: ['v:B10'],
  afterTitle: ['Nach dem Lauf: was aus dem Bericht wurde', 'After the run: what became of the report'],
  // What transitsieve did with the report after the run (phase2/log.md, times there in UTC, here as the film's: CET).
  // key L8: the version is accepted in the room.
  after: [
    { key: 'K1', clock: ['17.12. 23:49', 'Dec 17, 23:49'], tone: 'bad', chip: ['Rückfall', 'fallback'], text: ['Kein Ergebnis des Tisches. Nach der unterschriebenen Regel ein Fehlschlag von Arm C: Für p2-1 gilt die Reihenfolge von Arm B.', 'No result of the table. By the rule as signed a failure of arm C: for p2-1 the order of arm B stands.'] },
    { key: 'K2', clock: ['18.12. 07:37', 'Dec 18, 07:37'], chip: ['Abweichung 1', 'deviation 1'], text: ['FORUM liest Zitate, die über mehrere Zeilen laufen, ganz. Gilt ab p2-2; p2-1 bleibt wie aufgezeichnet.', 'FORUM reads quotes that run over several lines whole. Applies from p2-2 on; p2-1 stands as recorded.'] },
    { key: 'K3', clock: ['18.12.', 'Dec 18'], chip: ['Abweichung 2', 'deviation 2'], text: ['Ein Tisch ohne Mehrheit wird an seiner neuesten Fassung geprüft. Besteht sie, ist sie der Bericht von Arm C.', 'A table without a majority is checked on its newest version. If it passes, it is the report of arm C.'] },
    { key: 'K4', clock: ['18.12. 07:47', 'Dec 18, 07:47'], tone: 'ok', chip: ['bestanden', 'passed'], text: ['`transitsieve batch revise`: Fassung 10 erneut aus FORUM gelesen und gegen die eingefrorenen Dossiers geprüft: kein Befund.', '`transitsieve batch revise`: version 10 read again from FORUM and checked against the frozen dossiers: no problem.'] },
    { key: 'K5', clock: ['18.12. 07:47', 'Dec 18, 07:47'], tone: 'ok', chip: ['Arm C', 'arm C'], text: ['Die Reihenfolge von Fassung 10 ist von nun an die Rangliste von Arm C für p2-1. Der Rückfall bleibt im Protokoll.', 'The order of version 10 is from now on arm C’s ranking of p2-1. The fallback stays on record.'] },
    { key: 'L8', clock: ['18.12. ca. 08:10', 'Dec 18, about 08:10'], tone: 'ok', chip: ['angenommen', 'accepted'], text: ['Fassung 10 im Raum angenommen, auf Wunsch des Eigentümers, damit der Lauf abgeschlossen ist.', 'Version 10 accepted in the room, at the owner’s request, so that the run is closed.'] },
  ],
  where: { K2: ['FORUM', 'FORUM'], K3: ['jea', 'jea'], go2: ['jea', 'jea'], L8: ['jea', 'jea'] }, // who acts, where it is not transitsieve
  sum: { title: ['Wie es zur Rangliste von Arm C kam', 'How arm C’s ranking came about'], video: ['Der Weg zur Rangliste auf einen Blick.', 'The way to the ranking at a glance.'],
    note: ['Die Schritte nach dem Lauf stehen nicht im Export; sie stammen aus phase2/log.md.', 'The steps after the run are not in the export; they are taken from phase2/log.md.'] },
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json; why M2's approval did
// not count also from its hand-written notes.md); the steps after the run (K1 to K5, L8) from phase2/log.md and the paper
// (docs/zenodo-phase2-0.1.0, "Deviations from the signed protocol", "How the reports of arm C came about").
const CAP = {
'L0':['Der Auftrag für Batch p2-1: 20 Transitsignale auf den Rängen 11 bis 30 so ordnen, dass der wahrscheinlichste echte Planetentransit vorn steht. Die Quelle: 22 Dateien mit den Dossiers.','The task for batch p2-1: order 20 transit signals at ranks 11 to 30 so that the most likely real planet transit comes first. The source: 22 files with the dossiers.'],
'P0':['transitsieve lädt zu jedem Signal ein Plot-Blatt als Bild hoch, 20 Bilder. Die Modelle sollen anfordern, was sie ansehen. Die Wiedergabe zeigt keines dieser Bilder.','transitsieve uploads one plot sheet per signal as a picture, 20 pictures. The models are to ask for the ones they inspect. The replay shows none of these pictures.'],
'L1':['Der Lauf startet an Tisch B: drei Modelle, alle schreiben, zwei Prüfrunden. Budget: 5 $.','The run starts at table B: three models, all write, two review rounds. Budget: $5.'],
'm:02ca':['Auftakt: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff: each model first says how it understands the brief, then makes proposals.'],
'm:cac3':['M1 schlägt eine Regel für Zweifelsfälle vor: Ein Beleg für einen Fehlalarm wiegt schwerer als eine fehlende Messung.','M1 proposes a tie-break rule: positive evidence for a false positive weighs more than a missing diagnostic.'],
'm:a69b':['M3 will das Lesen aufteilen: Jedes Modell darf nur eine begrenzte Zahl von Bildern ansehen.','M3 wants to split the reading: there is a limit on picture views per model.'],
'm:4a64':['M3 fragt alle: Zählen DHSRC-2, -3 und -4 als System oder jedes Signal für sich? M3 empfiehlt: jedes für sich.','M3 asks everyone: do DHSRC-2, -3 and -4 count as a system, or each signal on its own? M3 recommends: each on its own.'],
'm:a8c3':['M3 notiert: Vor der Abgabe soll ein Skript jede Zahl mit Einheit gegen die Dossiers prüfen.','M3 notes: before handing in, a script is to check every number with a unit against the dossiers.'],
'm:9960':['M2 schlägt vor, alle 20 Plot-Blätter anzusehen, bevor die Ränge feststehen.','M2 proposes inspecting all 20 plot sheets before the ranks are final.'],
'm:7d08':['M2 schlägt drei Stufen vor: saubere Kandidaten, unklare oder schwache Signale, starke Hinweise auf einen Bedeckungsdoppelstern oder einen Blend.','M2 proposes three tiers: clean candidates, ambiguous or weak signals, strong signs of an eclipsing binary or a blend.'],
'm:b2a8':['M1 übernimmt die Signale 1 bis 7 und bittet um ihre Plot-Blätter, darunter BGMRP-1 und RXRST-1.','M1 takes signals 1 to 7 and asks for their plot sheets, among them BGMRP-1 and RXRST-1.'],
'm:4f68':['M1 antwortet auf die Frage von M3: einzeln ranken; ein Bonus für mehrere Signale bleibt eine offene Entscheidung.','M1 answers M3’s question: rank them individually; a bonus for several signals stays an open decision.'],
'd:B:1':['Sieben Beschlüsse, alle einstimmig: die Regel für Zweifelsfälle, die Arbeitsteilung, ein festes Schema je Signal, alle Blätter ansehen, drei Stufen, Reihenfolge nach Rang.','Seven decisions, all unanimous: the tie-break rule, the division of work, a fixed template per signal, inspect all sheets, three tiers, order by rank.'],
'v:B1':['M1 legt das Dokument an: drei Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','M1 sets up the document: three sections, at first only stating what each is to say.'],
'v:B2':['M1 schreibt die Rangliste: GTWPX-1 auf Rang 11, RXRST-1 auf Rang 30, darunter die drei Stufen.','M1 writes the ranking: GTWPX-1 at rank 11, RXRST-1 at rank 30, with the three tiers below.'],
'v:B3':['M3 schreibt „Next observations“: je Signal eine Beobachtung, die Erklärung, die sie prüft, und das Ergebnis, das für diese Erklärung spräche.','M3 writes “Next observations”: per signal one observation, the explanation it tests and the result that would favour that explanation.'],
'v:B4':['M2 schreibt „Evidence“. Der Text bricht mitten im Eintrag zu TCCLV-1 ab, die Ränge 19 bis 30 fehlen. FORUMs eigene Prüfung besteht die Fassung trotzdem.','M2 writes “Evidence”. The text breaks off in the middle of the TCCLV-1 entry, ranks 19 to 30 are missing. The version passes FORUM’s own check all the same.'],
'b:B:1:0':['Prüfrunde 1 über Fassung 4: M3 lehnt ab. „Evidence“ endet bei TCCLV-1, und „Next observations“ folgt einer anderen Reihenfolge als die Rangliste.','Review round 1 on version 4: M3 rejects. “Evidence” ends at TCCLV-1, and “Next observations” follows another order than the ranking.'],
'b:B:1:1':['M2 lehnt ab: Zwölf der 20 Signale haben keine Begründung.','M2 rejects: twelve of the 20 signals are left unargued.'],
'b:B:1:2':['Auch M1 lehnt ab. Runde 1 endet 0 von 3, mit zehn Einwänden.','M1 rejects too. Round 1 ends 0 of 3, with ten objections.'],
'v:B5':['Fassung 5: M3 ordnet „Next observations“ nach der Rangliste und erledigt zwei Einwände von M1.','Version 5: M3 orders “Next observations” by the ranking and settles two objections of M1.'],
'v:B6':['Fassung 6: M2 ändert die Rangliste selbst. DLZLV-1 rückt von Rang 22 auf 24, MWCKX-1 von 27 auf den letzten Platz.','Version 6: M2 changes the ranking itself. DLZLV-1 moves from rank 22 to 24, MWCKX-1 from 27 to last place.'],
'v:B7':['Fassung 7: M1 schreibt „Evidence“ zu Ende, jetzt mit allen 20 Signalen, aber noch in der alten Reihenfolge.','Version 7: M1 completes “Evidence”, now with all 20 signals, but still in the old order.'],
'b:B:2:0':['Prüfrunde 2 über Fassung 7: M1 lehnt ab. „Evidence“ und „Next observations“ nennen eine andere Reihenfolge als der Block.','Review round 2 on version 7: M1 rejects. “Evidence” and “Next observations” give another order than the block.'],
'b:B:2:1':['M2 lehnt ab: Die Ränge 22 bis 24 und 27 bis 30 stimmen in „Evidence“ nicht mit dem Block überein.','M2 rejects: ranks 22 to 24 and 27 to 30 in “Evidence” do not match the block.'],
'b:B:2:2':['M3 lehnt ab: Ab Rang 22 enthalte das Dokument zwei Reihenfolgen, die einander widersprechen. Runde 2: wieder 0 von 3.','M3 rejects: from rank 22 down the document holds two orders that contradict each other. Round 2: again 0 of 3.'],
'm:3853':['M3 schlägt vor, vor der nächsten Fassung das Prüfskript laufen zu lassen, das auch die Reihenfolge der Überschriften mit dem Block vergleicht.','M3 proposes running the check script before the next version and having it compare the order of the headings with the block as well.'],
's:s685389da':['M3 liest per Skript Zeilen aus zwölf Dossiers. Bei GTWPX-1 stehen zwei verschiedene Anteile am Fluss, 0.988 und 0.739: die beiden Werte, die M3 als Widerspruch beanstandet hatte.','M3 reads lines from twelve dossiers by script. For GTWPX-1 there are two different flux shares, 0.988 and 0.739: the two values M3 had objected to as a contradiction.'],
'v:B8':['Fassung 8: M2 begründet im Text der Stufen, warum MWCKX-1 auf dem letzten Platz steht. Die Reihenfolge im Block bleibt.','Version 8: in the text of the tiers M2 argues why MWCKX-1 is in last place. The order in the block stays.'],
'v:B9':['Fassung 9: M3 ordnet „Next observations“ nach dem Block und listet fünf offene Entscheidungen, jede mit einer Empfehlung.','Version 9: M3 orders “Next observations” by the block and lists five open decisions, each with a recommendation.'],
'v:B10':['Fassung 10: M1 ordnet „Evidence“ nach dem Block. FORUMs eigene Prüfung ist bestanden. Es ist die letzte Fassung des Laufs.','Version 10: M1 orders “Evidence” by the block. FORUM’s own check is passed. It is the last version of the run.'],
'b:B:3:0':['Schlussabstimmung über Fassung 10, FORUM zählt sie als Runde 3: M3 stimmt zu und sieht alle acht Kriterien erfüllt. Diese Zustimmung zählt.','Closing ballot on version 10, FORUM counts it as round 3: M3 approves and sees all eight criteria met. This approval counts.'],
'm:ca74':['M3 merkt an: Die offene Entscheidung 4 verlangt noch eine Umordnung, die in Fassung 10 schon erledigt ist. Ein Kriterium verletze das nicht.','M3 notes: open decision 4 still asks for a reordering that version 10 has already done. It does not fail a criterion.'],
'b:B:3:1':['Auch M2 stimmt zu, aber FORUM zählt die Zustimmung nicht: M2 zitiert den Ranking-Block über mehrere Zeilen, geprüft wird nur die erste, „11 GTWPX-1“.','M2 approves too, but FORUM does not count the approval: M2 quotes the ranking block over several lines, and only the first, “11 GTWPX-1”, is checked.'],
'b:B:3:2':['M1 lehnt ab: Kriterien 3, 5 und 8 seien nicht erfüllt. Drei neue Einwände, zu SWNBT-1, zur offenen Entscheidung 4 und zu MWCKX-1.','M1 rejects: criteria 3, 5 and 8 are not met. Three new objections, on SWNBT-1, on open decision 4 and on MWCKX-1.'],
'L7':['Der Lauf endet ohne Mehrheit: eine gezählte Zustimmung von drei. FORUM setzt kein Ergebnis. 499.625 Tokens, 2,35 $.','The run ends without a majority: one counted approval of three. FORUM sets no result. 499,625 tokens, $2.35.'],
'end':['Fassung 10 ist die neueste: GTWPX-1, PVSXR-1 und BGMRP-1 vorn, MWCKX-1 auf Rang 30. Angenommen hat der Tisch sie nicht.','Version 10 is the newest: GTWPX-1, PVSXR-1 and BGMRP-1 in front, MWCKX-1 at rank 30. The table has not accepted it.'],
'K1':['Nach den Regeln, wie sie unterschrieben waren, ist das ein Fehlschlag von Arm C. transitsieve nimmt nichts an; für p2-1 gilt die Reihenfolge von Arm B, dem einzelnen Modell.','By the rules as signed this is a failure of arm C. transitsieve accepts nothing; for p2-1 the order of arm B, the single model, stands.'],
'K2':['Am nächsten Morgen ändert FORUM, wie es Zitate liest (Abweichung 1): Mehrzeilige Zitate werden ganz gelesen. Das gilt ab p2-2; angenommen wäre Fassung 10 auch damit nicht.','The next morning FORUM changes how it reads quotes (deviation 1): quotes over several lines are read whole. This applies from p2-2 on; version 10 would not have been accepted with it either.'],
'K3':['Abweichung 2, vom Eigentümer entschieden: Endet ein Tisch ohne Mehrheit, prüft transitsieve seine neueste Fassung wie ein Ergebnis. Besteht sie, ist sie der Bericht von Arm C.','Deviation 2, decided by the owner: when a table ends without a majority, transitsieve checks its newest version like a result. If it passes, it is the report of arm C.'],
'K4':['transitsieve liest Fassung 10 noch einmal aus FORUM und prüft sie mit seinem Programm gegen die eingefrorenen Dossiers: bestanden, kein Befund. Kein Modellaufruf, keine Kosten.','transitsieve reads version 10 once more from FORUM and checks it with its program against the frozen dossiers: passed, no problem. No model call, no cost.'],
'K5':['Damit ist die Reihenfolge von Fassung 10 die Rangliste von Arm C für p2-1. Der frühere Rückfall bleibt im Protokoll stehen.','With that the order of version 10 is arm C’s ranking of p2-1. The earlier fallback stays on record.'],
'go2':['Fassung 10 wird im Namen des Eigentümers angenommen.','Version 10 is accepted in the owner’s name.'],
'L8':['Auf Wunsch des Eigentümers wird Fassung 10 im Raum angenommen, damit der Lauf abgeschlossen ist. An dem, was gemessen wird, ändert das nichts.','At the owner’s request version 10 is accepted in the room, so that the run is closed. This changes nothing of what is measured.'],
'sum':['Der Weg zur Rangliste auf einen Blick. Ein Klick auf eine Zeit springt an die Stelle.','The way to the ranking at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 8, L1: 6, 'd:B:1': 7, 'v:B4': 8, 'b:B:1:2': 6, 'v:B6': 7, 'b:B:2:2': 8, 'v:B10': 7, 'b:B:3:0': 7, 'b:B:3:1': 9, 'b:B:3:2': 7, L7: 7, end: 6, K1: 8, K4: 10, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'd:B:1':['Zum Auftakt gibt sich der Tisch sieben Regeln, alle einstimmig, darunter: Ein Beleg für einen Fehlalarm wiegt schwerer als eine fehlende Messung.','At the kickoff the table sets itself seven rules, all unanimous, among them: positive evidence for a false positive weighs more than a missing diagnostic.'],
'v:B4':['Fassung 4 ist der erste ganze Entwurf. „Evidence“ bricht mitten im Eintrag zu TCCLV-1 ab, die Ränge 19 bis 30 fehlen.','Version 4 is the first whole draft. “Evidence” breaks off in the middle of the TCCLV-1 entry, ranks 19 to 30 are missing.'],
'b:B:1:2':['Prüfrunde 1 über Fassung 4: Alle drei Modelle lehnen ab, mit zehn Einwänden.','Review round 1 on version 4: all three models reject, with ten objections.'],
'b:B:2:2':['Prüfrunde 2 über Fassung 7: wieder 0 von 3. Ab Rang 22 enthält das Dokument zwei Reihenfolgen, die einander widersprechen.','Review round 2 on version 7: again 0 of 3. From rank 22 down the document holds two orders that contradict each other.'],
'v:B10':['Fassung 10 bringt alle drei Abschnitte in die Reihenfolge des Blocks. FORUMs eigene Prüfung ist bestanden.','Version 10 brings all three sections into the order of the block. FORUM’s own check is passed.'],
'K4':['Am nächsten Morgen gilt eine neue Regel (Abweichung 2): transitsieve prüft die neueste Fassung eines Tisches ohne Mehrheit. Fassung 10 besteht und wird die Rangliste von Arm C für p2-1.','The next morning a new rule applies (deviation 2): transitsieve checks the newest version of a table without a majority. Version 10 passes and becomes arm C’s ranking of p2-1.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:0de8', 'm:3beb', 'm:0c0d', 'm:1363', 'd:B:2', 'd:B:3'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Verständnis und Vorschläge','Kickoff: understanding and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Der Tisch schreibt','The table writes'],['Prüfrunde 1: Einwände und Abstimmung','Review round 1: objections and ballots'],['Überarbeitung und Prüfrunde 2','Revision and review round 2'],['Letzte Überarbeitung','Last revision'],['Schlussabstimmung','Closing ballot'],['Das Ergebnis des Laufs','The outcome of the run'],['Die Prüfung durch transitsieve','The check by transitsieve']];
const SUM = [
['d:B:1','Der Tisch gibt sich sieben Regeln, alle einstimmig.','The table sets itself seven rules, all unanimous.'],
['v:B4','Fassung 4 ist der erste ganze Entwurf; „Evidence“ bricht bei TCCLV-1 ab.','Version 4 is the first whole draft; “Evidence” breaks off at TCCLV-1.'],
['b:B:1:2','Prüfrunde 1: 0 von 3, zehn Einwände.','Review round 1: 0 of 3, ten objections.'],
['v:B6','M2 ändert die Rangliste; die beiden anderen Abschnitte folgen noch der alten.','M2 changes the ranking; the two other sections still follow the old one.'],
['b:B:2:2','Prüfrunde 2: 0 von 3, das Dokument enthält zwei Reihenfolgen.','Review round 2: 0 of 3, the document holds two orders.'],
['v:B10','Fassung 10 bringt alle drei Abschnitte in die Reihenfolge des Blocks.','Version 10 brings all three sections into the order of the block.'],
['b:B:3:1','Schlussabstimmung: M3 stimmt zu, die Zustimmung von M2 wird nicht gezählt, M1 lehnt ab.','Closing ballot: M3 approves, the approval of M2 is not counted, M1 rejects.'],
['L7','Der Lauf endet ohne Mehrheit; FORUM setzt kein Ergebnis.','The run ends without a majority; FORUM sets no result.'],
['K1','Nach der unterschriebenen Regel: Rückfall auf die Reihenfolge von Arm B.','By the rule as signed: fallback to the order of arm B.'],
['K4','Unter Abweichung 2 wird Fassung 10 geprüft, besteht und wird die Rangliste von Arm C für p2-1.','Under deviation 2 version 10 is checked, passes and becomes arm C’s ranking of p2-1.']];
