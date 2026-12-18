// Phase 2, arm C, batch p2-5 (room transitsieve-p2-5): one table, no comparison. The table accepted version 4 in round 1;
// the batch's check then failed on one value and was changed (deviation 4). What differs from room to room, beside the captions
const R = {
  base: 'B', ver: 4, verdict: 's1', first: 'm:05ab', ask: null, byTable: true,
  // the room's lines: linked to the workspace (not shown), the task, 20 pictures (the first stands for all), the start,
  // the table's acceptance, the source line (not shown), the end of the run
  lines: ['skip', 'L0', 'P0', ...Array(19).fill('skip'), 'L1', 'LA', 'skip', 'L7'],
  look: { P0: 'pics', L7: 'bal' },
  chap: { 'm:05ab': 1, 'm:9530': 2, 'v:B1': 3, 'b:B:1:0': 4, LA: 5, K1: 6 },
  spot: { 'v:B2': 'DHHCL-1 (13) vs KNLPJ-1 (14)' } /* the list item whose sentence transitsieve's check failed on (K1, K2) */, slow: ['v:B4'],
  afterTitle: ['Nach dem Lauf: was aus dem Bericht wurde', 'After the run: what became of the report'],
  // What transitsieve did with the report after the run (phase2/log.md, times there in UTC, here as the film's: CET).
  after: [
    { key: 'K1', clock: ['18.12. 10:05', 'Dec 18, 10:05'], tone: 'bad', chip: ['Rückfall', 'fallback'], text: ['Die Prüfung des Berichts scheitert an einem Wert: `KNLPJ-1: 2.7 σ is not in its dossier`. Für p2-5 gilt die Reihenfolge von Arm B.', 'The check of the report fails on one value: `KNLPJ-1: 2.7 σ is not in its dossier`. For p2-5 the order of arm B stands.'] },
    { key: 'K2', clock: ['18.12.', 'Dec 18'], chip: ['der Satz', 'the sentence'], text: ['Der Satz vergleicht DHHCL-1 und KNLPJ-1 in einem Listenpunkt: `0.6 σ` gehört zu KNLPJ-1, `2.7 σ` zu DHHCL-1, beide wie in ihren Dossiers. Geprüft wurde nur gegen das Signal, das der Satz nennt.', 'The sentence compares DHHCL-1 and KNLPJ-1 in one list item: `0.6 σ` belongs to KNLPJ-1, `2.7 σ` to DHHCL-1, both as their dossiers show them. It was held only to the signal the sentence names.'] },
    { key: 'K3', clock: ['18.12. 10:09', 'Dec 18, 10:09'], chip: ['Abweichung 4', 'deviation 4'], text: ['Die Prüfung hält einen Satz gegen die Signale, die er nennt, die seiner Überschrift und die seines Listenpunkts. Ein Wert, der in keinem dieser Dossiers steht, fällt weiter durch.', 'The check holds a sentence to the signals it names, those of its heading and those of its list item. A value that is in none of these dossiers still fails.'] },
    { key: 'K4', clock: ['18.12.', 'Dec 18'], tone: 'ok', chip: ['bestanden', 'passed'], text: ['`transitsieve batch revise --rule dev4`: der aufbewahrte Bericht, Fassung 4, erneut geprüft: kein Befund.', '`transitsieve batch revise --rule dev4`: the kept report, version 4, checked again: no problem.'] },
    { key: 'K5', clock: ['18.12.', 'Dec 18'], tone: 'ok', chip: ['Arm C', 'arm C'], text: ['Die Reihenfolge von Fassung 4 ist von nun an die Rangliste von Arm C für p2-5. Der Rückfall bleibt im Protokoll.', 'The order of version 4 is from now on arm C’s ranking of p2-5. The fallback stays on record.'] },
  ],
  where: { K3: ['jea', 'jea'] }, // who acts, where it is not transitsieve
  sum: { title: ['Wie es zur Rangliste von Arm C kam', 'How arm C’s ranking came about'], video: ['Der Weg zur Rangliste auf einen Blick.', 'The way to the ranking at a glance.'],
    note: ['Die Schritte nach dem Lauf stehen nicht im Export; sie stammen aus phase2/log.md und den Notizen zum Raum.', 'The steps after the run are not in the export; they are taken from phase2/log.md and the notes on the room.'] },
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json); the steps after the
// run (K1 to K5) from phase2/log.md ("Batch p2-5, continued", "Deviation 4") and the record's hand-written notes.md.
const CAP = {
'L0':['Der Auftrag für Batch p2-5: 20 Transitsignale auf den Rängen 11 bis 30 so ordnen, dass der wahrscheinlichste echte Planetentransit vorn steht. Die Quelle: 22 Dateien mit den Dossiers.','The task for batch p2-5: order 20 transit signals at ranks 11 to 30 so that the most likely real planet transit comes first. The source: 22 files with the dossiers.'],
'P0':['transitsieve lädt zu jedem Signal ein Plot-Blatt als Bild hoch, 20 Bilder. Die Modelle sollen anfordern, was sie ansehen. Die Wiedergabe zeigt keines dieser Bilder.','transitsieve uploads one plot sheet per signal as a picture, 20 pictures. The models are to ask for the ones they inspect. The replay shows none of these pictures.'],
'L1':['Der Lauf startet an Tisch B: drei Modelle, alle schreiben, zwei Prüfrunden. Budget: 5 $.','The run starts at table B: three models, all write, two review rounds. Budget: $5.'],
'm:05ab':['Auftakt: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff: each model first says how it understands the brief, then makes proposals.'],
'm:15ec':['M1 schlägt vor, das Lesen aufzuteilen: M1 die Signale 1 bis 7, M2 die Signale 8 bis 14, M3 die Signale 15 bis 20.','M1 proposes splitting the reading: M1 takes signals 1 to 7, M2 signals 8 to 14, M3 signals 15 to 20.'],
'm:0d8d':['M1 schlägt vor, Gleichstände innerhalb einer Stufe nach der Reihenfolge des ersten Siebs zu entscheiden.','M1 proposes breaking ties within a tier by the order of the first screen.'],
'm:1aaa':['M1 fragt alle: Soll eine sekundäre Bedeckung oder ein Unterschied zwischen geraden und ungeraden Transits ein Signal automatisch in die unterste Stufe setzen?','M1 asks everyone: should a secondary eclipse or a difference between odd and even transits place a signal in the bottom tier automatically?'],
'm:ada4':['M1 notiert: HHGPX-2 und HHGPX-3 sollen zusammen begründet werden.','M1 notes: HHGPX-2 and HHGPX-3 are to be argued together.'],
'm:adac':['M2 schlägt etwas anderes vor: die Reihenfolge des ersten Siebs nur als letzten Ausweg; bei knappen Fällen beide Signale nennen und sagen, was ihre Reihenfolge umkehren würde.','M2 proposes something else: the first screen’s order only as a last resort; for close calls, name both signals and say what would reverse their order.'],
'm:5fcf':['M2 schlägt vor, einen Beleg gegen einen Planetentransit von einem fehlenden Beleg zu unterscheiden.','M2 proposes telling evidence against a planetary transit apart from missing evidence.'],
'm:dd2e':['M2 schlägt vor: je Signal eine vorrangige Beobachtung, mit dem Ergebnis, das für einen Transit spräche, und dem, das für die stärkste andere Erklärung spräche.','M2 proposes: one priority observation per signal, with the result that would favour a transit and the one that would favour its strongest alternative.'],
'm:2a5b':['M3 schlägt vor, alle 20 Plot-Blätter anzusehen, bevor die Rangliste feststeht.','M3 proposes inspecting all 20 plot sheets before the ranking is fixed.'],
'm:04de':['M3 schlägt vor, zu jedem Signal Dossier und Blatt zu zitieren und Messwerte wörtlich mit Einheit zu übernehmen.','M3 proposes citing dossier and sheet for every signal and copying measurements verbatim with their units.'],
'm:5d97':['M3 fragt alle: Wie wiegt eine Verschiebung des Lichtschwerpunkts ohne angegebene Signifikanz gegenüber einer kleinen, aber deutlich signifikanten?','M3 asks everyone: how does a centroid shift with no significance given weigh against a small but highly significant one?'],
'm:9530':['M1 stimmt dem Vorschlag von M2 zu: Er verfeinere den eigenen Vorschlag zur Reihenfolge des ersten Siebs.','M1 agrees with M2’s proposal: it refines M1’s own proposal on the first screen’s order.'],
'm:316e':['M1 antwortet M3: Eine fehlende Signifikanz ist ein fehlender Beleg; sie senkt das Vertrauen. Eine signifikante Verschiebung zählt gegen einen Planeten, auch wenn sie klein ist.','M1 answers M3: a missing significance is missing evidence; it lowers confidence. A significant shift counts against a planet even when it is small.'],
'm:7122':['M3 stimmt gegen den Vorschlag von M1 zum ersten Sieb und verweist auf den von M2.','M3 votes against M1’s proposal on the first screen and points to M2’s.'],
'm:51bb':['Auch M2 stimmt dagegen: Eine gemeinsame Stufe sei noch kein Gleichstand.','M2 votes against it too: a shared tier is not necessarily a tie.'],
'm:c7a1':['M2 antwortet auf die Frage von M1: Nein. Ein Test ohne klares Ergebnis sei kein Beleg gegen einen Planeten.','M2 answers M1’s question: no. An inconclusive check is not evidence against a planet.'],
'd:B:1':['Sechs Beschlüsse, alle einstimmig: die Arbeitsteilung, das erste Sieb nur als letzter Ausweg, Beleg und fehlender Beleg getrennt, eine Beobachtung je Signal, alle Blätter ansehen, wörtlich zitieren. Der Vorschlag von M1 zum ersten Sieb wird kein Beschluss.','Six decisions, all unanimous: the division of work, the first screen only as a last resort, evidence and missing evidence kept apart, one observation per signal, inspect all sheets, cite verbatim. M1’s proposal on the first screen does not become a decision.'],
'v:B1':['M1 legt das Dokument an: drei Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','M1 sets up the document: three sections, at first only stating what each is to say.'],
'v:B2':['M1 schreibt die Rangliste: WTVNT-1 auf Rang 11, LMRGF-1 auf Rang 30, darunter drei Stufen, vier knappe Fälle mit dem, was sie umkehren würde, und vier offene Entscheidungen.','M1 writes the ranking: WTVNT-1 at rank 11, LMRGF-1 at rank 30, below it three tiers, four close calls with what would reverse them, and four open decisions.'],
'v:B3':['M3 schreibt „Next observations“ in der Reihenfolge der Rangliste: je Signal eine Beobachtung und die beiden Ergebnisse, die sie haben kann.','M3 writes “Next observations” in the order of the ranking: per signal one observation and the two results it can have.'],
'v:B4':['M2 schreibt „Evidence“ zu allen 20 Signalen. Fassung 4 ist der erste ganze Entwurf. FORUMs eigene Prüfung ist bestanden.','M2 writes “Evidence” on all 20 signals. Version 4 is the first whole draft. FORUM’s own check is passed.'],
'b:B:1:0':['Prüfrunde 1 über Fassung 4: M3 stimmt zu und sieht alle acht Kriterien erfüllt. Die Zustimmung zählt.','Review round 1 on version 4: M3 approves and sees all eight criteria met. The approval counts.'],
'b:B:1:1':['M2 lehnt ab: Die Kriterien 2, 5, 6 und 8 seien nicht erfüllt. Fünf Einwände, drei zur Rangliste und zwei zu „Next observations“.','M2 rejects: criteria 2, 5, 6 and 8 are not met. Five objections, three on the ranking and two on “Next observations”.'],
'b:B:1:2':['M1 stimmt zu, alle acht Kriterien erfüllt. Auch diese Zustimmung zählt: zwei von drei.','M1 approves, all eight criteria met. This approval counts too: two of three.'],
'm:2bf5':['M1 notiert noch: Die Werte der Signale 1 bis 7 stimmen mit den Dossiers überein; M2 und M3 sollen die übrigen vor der letzten Runde ebenso prüfen. Eine weitere Runde gibt es nicht.','M1 adds a note: the values of signals 1 to 7 match the dossiers; M2 and M3 should check the others in the same way before the final round. There is no further round.'],
'LA':['Der Tisch nimmt Fassung 4 in Runde 1 an: M1 und M3 stimmen zu, zwei von drei. Jeder Abschnitt hat eine Zustimmung von einem Modell, das ihn nicht geschrieben hat.','The table accepts version 4 in round 1: M1 and M3 approve, two of three. Each section has an approval from a model that did not write it.'],
'L7':['Der Lauf endet nach einer Prüfrunde. Die fünf Einwände von M2 bleiben offen. 368.078 Tokens, 1,45 $.','The run ends after one review round. M2’s five objections stay open. 368,078 tokens, $1.45.'],
'end':['Fassung 4 ist das Ergebnis des Tisches: WTVNT-1, RCRWN-1 und DHHCL-1 vorn, LMRGF-1 auf Rang 30.','Version 4 is the table’s result: WTVNT-1, RCRWN-1 and DHHCL-1 in front, LMRGF-1 at rank 30.'],
'K1':['transitsieve prüft den Bericht mit seinem Programm gegen die eingefrorenen Dossiers. Die Prüfung scheitert an einem Wert: 2.7 σ stehe nicht im Dossier von KNLPJ-1. Für p2-5 gilt die Reihenfolge von Arm B, dem einzelnen Modell.','transitsieve checks the report with its program against the frozen dossiers. The check fails on one value: 2.7 σ is not in the dossier of KNLPJ-1. For p2-5 the order of arm B, the single model, stands.'],
'K2':['Der Satz steht im Listenpunkt „DHHCL-1 (13) vs KNLPJ-1 (14)“ und vergleicht die Verschiebung des Lichtschwerpunkts beider Signale. Beide Werte stehen so in den Dossiers. Die Prüfung hielt den Satz nur gegen das eine Signal, das er nennt.','The sentence is in the list item “DHHCL-1 (13) vs KNLPJ-1 (14)” and compares the centroid shift of the two signals. Both values are in the dossiers as written. The check held the sentence only to the one signal it names.'],
'K3':['Abweichung 4, vom Eigentümer entschieden: Die Prüfung hält einen Satz gegen die Signale, die er nennt, die seiner Überschrift und die seines Listenpunkts. Ein Wert, der in keinem dieser Dossiers steht, fällt weiter durch.','Deviation 4, decided by the owner: the check holds a sentence to the signals it names, those of its heading and those of its list item. A value that is in none of these dossiers still fails.'],
'K4':['transitsieve prüft den aufbewahrten Bericht mit der geänderten Prüfung noch einmal: bestanden, kein Befund. In FORUM wird nichts neu angenommen; der Tisch hatte Fassung 4 angenommen.','transitsieve checks the kept report once more with the changed check: passed, no problem. Nothing is accepted anew in FORUM; the table had accepted version 4.'],
'K5':['Damit ist die Reihenfolge von Fassung 4 die Rangliste von Arm C für p2-5. Der frühere Rückfall bleibt im Protokoll stehen.','With that the order of version 4 is arm C’s ranking of p2-5. The earlier fallback stays on record.'],
'sum':['Der Weg zur Rangliste auf einen Blick. Ein Klick auf eine Zeit springt an die Stelle.','The way to the ranking at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 8, L1: 6, 'd:B:1': 8, 'v:B2': 8, 'v:B4': 7, 'b:B:1:0': 6, 'b:B:1:1': 7, 'b:B:1:2': 6, LA: 8, L7: 6, end: 5, K1: 9, K2: 9, K3: 9, K4: 8, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'd:B:1':['Zum Auftakt gibt sich der Tisch sechs Regeln, alle einstimmig, darunter: Ein Beleg gegen einen Planetentransit ist etwas anderes als ein fehlender Beleg.','At the kickoff the table sets itself six rules, all unanimous, among them: evidence against a planetary transit is not the same as missing evidence.'],
'v:B2':['M1 schreibt die Rangliste: WTVNT-1 auf Rang 11, LMRGF-1 auf Rang 30, darunter drei Stufen, vier knappe Fälle und vier offene Entscheidungen.','M1 writes the ranking: WTVNT-1 at rank 11, LMRGF-1 at rank 30, below it three tiers, four close calls and four open decisions.'],
'v:B4':['Mit „Next observations“ von M3 und „Evidence“ von M2 ist Fassung 4 der erste ganze Entwurf. FORUMs eigene Prüfung ist bestanden.','With “Next observations” by M3 and “Evidence” by M2, version 4 is the first whole draft. FORUM’s own check is passed.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:7993', 'm:8c3b', 'm:c0c4'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Verständnis und Vorschläge','Kickoff: understanding and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Der Tisch schreibt','The table writes'],['Prüfrunde 1: zwei Zustimmungen','Review round 1: two approvals'],['Der Tisch nimmt an','The table accepts'],['Die Prüfung durch transitsieve','The check by transitsieve']];
const SUM = [
['d:B:1','Der Tisch gibt sich sechs Regeln, alle einstimmig.','The table sets itself six rules, all unanimous.'],
['v:B2','M1 schreibt die Rangliste mit drei Stufen, vier knappen Fällen und vier offenen Entscheidungen.','M1 writes the ranking with three tiers, four close calls and four open decisions.'],
['v:B4','Fassung 4 ist der erste ganze Entwurf; FORUMs eigene Prüfung ist bestanden.','Version 4 is the first whole draft; FORUM’s own check is passed.'],
['b:B:1:1','Prüfrunde 1: M3 und M1 stimmen zu, M2 lehnt mit fünf Einwänden ab.','Review round 1: M3 and M1 approve, M2 rejects with five objections.'],
['LA','Der Tisch nimmt Fassung 4 in Runde 1 an, zwei von drei.','The table accepts version 4 in round 1, two of three.'],
['L7','Der Lauf endet nach einer Prüfrunde; die fünf Einwände bleiben offen.','The run ends after one review round; the five objections stay open.'],
['K1','Die Prüfung von transitsieve scheitert an einem Wert: Rückfall auf die Reihenfolge von Arm B.','transitsieve’s check fails on one value: fallback to the order of arm B.'],
['K2','Der Wert steht richtig im Dossier des zweiten Signals, das der Listenpunkt nennt.','The value is correct in the dossier of the second signal the list item names.'],
['K3','Abweichung 4: Die Prüfung hält einen Satz auch gegen die Signale seiner Überschrift und seines Listenpunkts.','Deviation 4: the check holds a sentence to the signals of its heading and of its list item as well.'],
['K4','Fassung 4 besteht die geänderte Prüfung und wird die Rangliste von Arm C für p2-5.','Version 4 passes the changed check and becomes arm C’s ranking of p2-5.']];
