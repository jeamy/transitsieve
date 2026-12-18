// Phase 2, arm C, batch p2-7 (room transitsieve-p2-7): one table, no comparison. No majority; version 10 was checked under
// deviation 2 and accepted in the owner's name by the batch itself. What differs from room to room, beside the captions
const R = {
  base: 'B', ver: 10, verdict: 's1', first: 'm:1cb5', ask: null,
  // the room's lines: linked to the workspace (not shown), the task, 20 pictures (the first stands for all), the start,
  // the end of the run; the acceptance in the owner's name is told in R.after, after the check that preceded it (the batch's
  // steps run "report" before "accept"), and the source line is not shown
  lines: ['skip', 'L0', 'P0', ...Array(19).fill('skip'), 'L1', 'L7', 'skip', 'skip'],
  look: { P0: 'pics', L7: 'bal', 'v:B9': 'chk' }, // version 9: the finding of FORUM's own check
  chap: { 'm:1cb5': 1, 'm:733a': 2, 'v:B1': 3, 'b:B:1:0': 4, 'v:B5': 5, 'm:09ff': 6, 'b:B:3:0': 7, L7: 8, K1: 9 },
  spot: { 'v:B5': 'Review status', 'v:B10': 'Open decisions' }, slow: ['v:B9'],
  afterTitle: ['Nach dem Lauf: was aus dem Bericht wurde', 'After the run: what became of the report'],
  // What transitsieve did with the report (phase2/log.md, the record's notes.md). key L8: the version is accepted in the room;
  // the acceptance is in the export (its line's time, here as the film's: CET).
  after: [
    { key: 'K1', clock: ['18.12.', 'Dec 18'], tone: 'ok', chip: ['bestanden', 'passed'], text: ['Abweichung 2: Ein Tisch ohne Mehrheit wird an seiner neuesten Fassung geprüft. Vor der Annahme hat transitsieve Fassung 10 gegen die eingefrorenen Dossiers geprüft: kein Befund.', 'Deviation 2: a table without a majority is checked on its newest version. Before the acceptance transitsieve checked version 10 against the frozen dossiers: no problem.'] },
    { key: 'K2', clock: ['18.12.', 'Dec 18'], tone: 'ok', chip: ['Arm C', 'arm C'], text: ['Die Reihenfolge von Fassung 10 ist die Rangliste von Arm C für p2-7, vermerkt als neueste Fassung. Kein Rückfall.', 'The order of version 10 is arm C’s ranking of p2-7, recorded as the newest version. No fallback.'] },
    { key: 'L8', clock: ['18.12. 10:43', 'Dec 18, 10:43'], tone: 'ok', chip: ['angenommen', 'accepted'], text: ['transitsieve nimmt Fassung 10 im Raum an, im Namen des Eigentümers. Der Tisch hat sie nicht angenommen.', 'transitsieve accepts version 10 in the room, in the owner’s name. The table has not accepted it.'] },
  ],
  where: {},
  sum: { title: ['Wie es zur Rangliste von Arm C kam', 'How arm C’s ranking came about'], video: ['Der Weg zur Rangliste auf einen Blick.', 'The way to the ranking at a glance.'],
    note: ['Die Prüfung durch transitsieve steht nicht im Export; sie stammt aus phase2/log.md und den Notizen zum Raum. Die Annahme steht im Export.', 'The check by transitsieve is not in the export; it is taken from phase2/log.md and the notes on the room. The acceptance is in the export.'] },
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json); the check under
// deviation 2 and that the batch accepted in the owner's name (K1, K2, L8) from phase2/log.md ("Deviation 2", "Batch p2-7")
// and the record's notes.md.
const CAP = {
'L0':['Der Auftrag für Batch p2-7: 20 Transitsignale auf den Rängen 11 bis 30 so ordnen, dass der wahrscheinlichste echte Planetentransit vorn steht. Die Quelle: 22 Dateien mit den Dossiers.','The task for batch p2-7: order 20 transit signals at ranks 11 to 30 so that the most likely real planet transit comes first. The source: 22 files with the dossiers.'],
'P0':['transitsieve lädt zu jedem Signal ein Plot-Blatt als Bild hoch, 20 Bilder. Die Modelle sollen anfordern, was sie ansehen. Die Wiedergabe zeigt keines dieser Bilder.','transitsieve uploads one plot sheet per signal as a picture, 20 pictures. The models are to ask for the ones they inspect. The replay shows none of these pictures.'],
'L1':['Der Lauf startet an Tisch B: drei Modelle, alle schreiben, zwei Prüfrunden. Budget: 5 $.','The run starts at table B: three models, all write, two review rounds. Budget: $5.'],
'm:1cb5':['Auftakt: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff: each model first says how it understands the brief, then makes proposals.'],
'm:1063':['M2 schlägt vor, die Reihenfolge des ersten Siebs als Ausgangspunkt zu nehmen und nicht als Beleg.','M2 proposes taking the first screen’s order as a starting point and not as evidence.'],
'm:439d':['M2 schlägt vor, eine geprüfte und saubere Messung von einer zu unterscheiden, der Abdeckung oder Empfindlichkeit fehlt. Fehlende Belege sollen nicht für ein Signal zählen.','M2 proposes telling a diagnostic that was checked and found clean apart from one that lacks coverage or sensitivity. Missing evidence is not to count in a signal’s favour.'],
'm:b15e':['M2 schlägt vor, die Blätter ohne Überschneidung zu verteilen und knappe Fälle einem zweiten Modell vorzulegen, bevor die Rangliste feststeht.','M2 proposes assigning the sheets without overlap and putting close calls to a second reviewer before the ranking is locked.'],
'm:cd27':['M1 schlägt die Aufteilung vor: M1 die ersten sieben Signale in der Reihenfolge des ersten Siebs, M2 die nächsten sieben, M3 die letzten sechs.','M1 proposes the split: M1 takes the first seven signals in the first screen’s order, M2 the next seven, M3 the last six.'],
'm:5451':['M1 schlägt ein festes Schema je Signal in „Evidence“ vor und je Signal eine einzige entscheidende Beobachtung.','M1 proposes a fixed template per signal in “Evidence” and a single decisive observation per signal.'],
'm:6864':['M1 fragt alle: Soll die Reihenfolge des ersten Siebs gelten, solange kein konkreter Grund aus Dossier oder Blatt ein Signal verschiebt?','M1 asks everyone: should the first screen’s order stand unless a concrete reason from a dossier or a sheet moves a signal?'],
'm:943b':['M1 notiert: Vor der Abgabe soll ein Skript den Block und jede Zahl mit Einheit prüfen. Ein Skript läuft in diesem Raum nicht.','M1 notes: before handing in, a script is to check the block and every number with a unit. No script is run in this room.'],
'm:0437':['M3 schlägt vor, alle 20 Plot-Blätter anzusehen, bevor die Rangliste feststeht.','M3 proposes inspecting all 20 plot sheets before the ranking is locked.'],
'm:651d':['M3 schlägt vor, sich vor dem Schreiben auf einen Maßstab zu einigen: wie schwer eine Verschiebung des Lichtschwerpunkts, ein Unterschied zwischen geraden und ungeraden Transits und eine sekundäre Bedeckung wiegen.','M3 proposes agreeing on a rubric before drafting: how heavily a centroid shift, a difference between odd and even transits and a secondary eclipse weigh.'],
'm:538d':['M2 antwortet auf die Frage von M1: das erste Sieb nur bei Gleichstand; offene Entscheidungen nur für ungeklärte Fälle, jede mit einer Empfehlung.','M2 answers M1’s question: the first screen only for ties; open decisions only for unresolved calls, each with a recommendation.'],
'd:B:1':['Acht Beschlüsse, alle einstimmig, darunter: alle Blätter ansehen, bevor die Rangliste feststeht, ein Maßstab vor dem Schreiben, ein zweites Modell für knappe Fälle.','Eight decisions, all unanimous, among them: inspect all sheets before the ranking is locked, a rubric before drafting, a second reviewer for close calls.'],
'v:B1':['M1 legt das Dokument an: drei Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','M1 sets up the document: three sections, at first only stating what each is to say.'],
'v:B2':['M1 schreibt die Rangliste: TCLFT-1 auf Rang 11, CNBFV-1 auf Rang 30. Der Text nennt sie einen Entwurf aus den Dossiers: Noch kein Blatt sei dagegen geprüft.','M1 writes the ranking: TCLFT-1 at rank 11, CNBFV-1 at rank 30. The text calls it a draft from the dossiers: no sheet has been checked against it yet.'],
'v:B3':['M2 schreibt „Evidence“, mit Einträgen zu sieben der 20 Signale.','M2 writes “Evidence”, with entries on seven of the 20 signals.'],
'v:B4':['M3 schreibt „Next observations“. FORUMs eigene Prüfung besteht Fassung 4, den ersten Entwurf mit allen drei Abschnitten.','M3 writes “Next observations”. Version 4, the first draft with all three sections, passes FORUM’s own check.'],
'b:B:1:0':['Prüfrunde 1 über Fassung 4: M1 lehnt ab. 13 der 20 Signale haben keinen Eintrag in „Evidence“, und die Rangliste sagt, kein Blatt sei geprüft, während „Evidence“ Blätter zitiert.','Review round 1 on version 4: M1 rejects. 13 of the 20 signals have no entry in “Evidence”, and the ranking says no sheet has been checked while “Evidence” cites sheets.'],
'b:B:1:1':['M3 lehnt ab, mit drei Einwänden: die 13 fehlenden Einträge, der ungeprüfte Eintrag zu VNLXN-1 und die Rangliste, die sich noch vorläufig nennt.','M3 rejects, with three objections: the 13 missing entries, the unverified entry on VNLXN-1 and the ranking that still calls itself provisional.'],
'b:B:1:2':['Auch M2 lehnt ab und sieht fünf der acht Kriterien nicht erfüllt. Runde 1 endet 0 von 3, mit zehn Einwänden.','M2 rejects too and sees five of the eight criteria not met. Round 1 ends 0 of 3, with ten objections.'],
'v:B5':['Fassung 5: M1 ersetzt den Satz über die ungeprüften Blätter durch eine Tabelle „Review status“. Sieben Blätter gelten darin noch als nicht angesehen, die Reihenfolge als nicht festgelegt.','Version 5: M1 replaces the sentence on the unchecked sheets by a table “Review status”. It lists seven sheets as not yet inspected and the order as not yet locked.'],
'v:B6':['Fassung 6: M3 überarbeitet „Next observations“ nach zwei Einwänden von M2: Dossier und Blatt in jedem Eintrag, und eine Beobachtung, die zeigt, welche Quelle dunkler wird.','Version 6: M3 revises “Next observations” after two objections of M2: dossier and sheet in every entry, and an observation that shows which source dims.'],
'v:B7':['Fassung 7: M2 schreibt „Evidence“ zu Ende, jetzt mit allen 20 Signalen. FORUMs eigene Prüfung ist bestanden. In diesem Raum überarbeitet jedes Modell den Abschnitt, den es selbst geschrieben hat.','Version 7: M2 completes “Evidence”, now with all 20 signals. FORUM’s own check is passed. In this room each model revises the section it wrote itself.'],
'b:B:2:0':['Prüfrunde 2 über Fassung 7: M2 lehnt ab, mit fünf Einwänden. Vier betreffen die Rangliste; der erste: „Review status“ widerspricht „Evidence“.','Review round 2 on version 7: M2 rejects, with five objections. Four concern the ranking; the first: “Review status” contradicts “Evidence”.'],
'b:B:2:1':['M3 lehnt ab: „Review status“ und die offene Entscheidung 1 seien veraltet, seit Fassung 7 alle 20 Einträge enthält.','M3 rejects: “Review status” and open decision 1 are stale since version 7 holds all 20 entries.'],
'b:B:2:2':['M1 lehnt ab und nennt einen zweiten Punkt: Die offene Entscheidung 4 empfiehlt, SZZFT-1 hinter ZBZLC-1 zu setzen, der Block führt es aber noch auf Rang 18. Runde 2: wieder 0 von 3.','M1 rejects and names a second point: open decision 4 recommends moving SZZFT-1 below ZBZLC-1, but the block still has it at rank 18. Round 2: again 0 of 3.'],
'm:09ff':['M1 notiert: Sind die beiden Korrekturen an der Rangliste gemacht, sei M1 dafür, die Reihenfolge festzulegen.','M1 notes: once the two fixes to the ranking are made, M1 supports locking the order.'],
'v:B8':['Fassung 8: M3 überarbeitet in „Next observations“ den Eintrag zu SZZFT-1. Er trägt weiter die Angabe „rank 18“.','Version 8: M3 revises the entry on SZZFT-1 in “Next observations”. It still carries the label “rank 18”.'],
'v:B9':['Fassung 9, fünf Sekunden später: M1 setzt SZZFT-1 von Rang 18 auf 22; vier Signale rücken je einen Platz vor. FORUMs eigene Prüfung scheitert: Ein Link führt zu keinem Abschnitt.','Version 9, five seconds later: M1 moves SZZFT-1 from rank 18 to 22; four signals each move up one place. FORUM’s own check fails: a link leads to no section.'],
'v:B10':['Fassung 10: M1 entfernt den Link, die Prüfung ist bestanden. Die offene Entscheidung 1 hält fest, dass „Next observations“ noch die Ränge des vorigen Entwurfs trägt. Es ist die letzte Fassung des Laufs.','Version 10: M1 removes the link, the check is passed. Open decision 1 records that “Next observations” still carries the previous draft’s ranks. It is the last version of the run.'],
'b:B:3:0':['Schlussabstimmung über Fassung 10, FORUM zählt sie als Runde 3: M1 lehnt ab. „Next observations“ führt fünf Signale mit Rängen, die dem Block widersprechen.','Closing ballot on version 10, FORUM counts it as round 3: M1 rejects. “Next observations” labels five signals with ranks that contradict the block.'],
'm:e77a':['M1 merkt an: Der einzige verbleibende Mangel sei diese mechanische Unstimmigkeit. Der Block und „Evidence“ erfüllten den Auftrag.','M1 notes: the only remaining defect is this mechanical inconsistency. The block and “Evidence” meet the brief.'],
'b:B:3:1':['M2 lehnt ab: Kriterien 1, 2 und 8 seien nicht erfüllt. Vier neue Einwände, darunter derselbe zu den Rängen in „Next observations“.','M2 rejects: criteria 1, 2 and 8 are not met. Four new objections, among them the same one on the ranks in “Next observations”.'],
'b:B:3:2':['M3 stimmt zu und sieht alle acht Kriterien erfüllt. Die Zustimmung zählt: eine von drei.','M3 approves and sees all eight criteria met. The approval counts: one of three.'],
'L7':['Der Lauf endet ohne Mehrheit: eine gezählte Zustimmung von drei. FORUM setzt kein Ergebnis. 23 Einwände, sieben davon offen. 551.980 Tokens, 2,56 $.','The run ends without a majority: one counted approval of three. FORUM sets no result. 23 objections, seven of them open. 551,980 tokens, $2.56.'],
'go2':['transitsieve nimmt Fassung 10 im Namen des Eigentümers an.','transitsieve accepts version 10 in the owner’s name.'],
'L8':['Eine Sekunde nach dem Ende des Laufs ist Fassung 10 im Raum angenommen, im Namen des Eigentümers. Der Tisch hat sie nicht angenommen.','One second after the end of the run version 10 is accepted in the room, in the owner’s name. The table has not accepted it.'],
'end':['Fassung 10 ist die neueste: TCLFT-1, LBHVG-2 und ZWSCH-4 vorn, CNBFV-1 auf Rang 30.','Version 10 is the newest: TCLFT-1, LBHVG-2 and ZWSCH-4 in front, CNBFV-1 at rank 30.'],
'K1':['Vor der Annahme hatte transitsieve die neueste Fassung geprüft, wie Abweichung 2 es für einen Tisch ohne Mehrheit vorsieht: Fassung 10 gegen die eingefrorenen Dossiers, bestanden, kein Befund.','Before the acceptance transitsieve had checked the newest version, as deviation 2 provides for a table without a majority: version 10 against the frozen dossiers, passed, no problem.'],
'K2':['Damit ist die Reihenfolge von Fassung 10 die Rangliste von Arm C für p2-7. Es ist der einzige der vier Batches unter der neuen Regel von FORUM, dessen Tisch keine Mehrheit fand.','With that the order of version 10 is arm C’s ranking of p2-7. It is the only one of the four batches under FORUM’s new rule whose table found no majority.'],
'sum':['Der Weg zur Rangliste auf einen Blick. Ein Klick auf eine Zeit springt an die Stelle.','The way to the ranking at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 8, L1: 6, 'd:B:1': 7, 'v:B2': 8, 'v:B4': 6, 'b:B:1:2': 7, 'v:B7': 7, 'b:B:2:2': 9, 'v:B9': 9, 'v:B10': 8, 'b:B:3:0': 7, 'b:B:3:2': 6, L7: 7, L8: 6, K1: 9, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'd:B:1':['Zum Auftakt gibt sich der Tisch acht Regeln, alle einstimmig, darunter: alle Blätter ansehen, bevor die Rangliste feststeht.','At the kickoff the table sets itself eight rules, all unanimous, among them: inspect all sheets before the ranking is locked.'],
'v:B4':['Fassung 4 ist der erste Entwurf mit allen drei Abschnitten. „Evidence“ hat Einträge zu sieben der 20 Signale.','Version 4 is the first draft with all three sections. “Evidence” has entries on seven of the 20 signals.'],
'b:B:1:2':['Prüfrunde 1 über Fassung 4: Alle drei Modelle lehnen ab, mit zehn Einwänden.','Review round 1 on version 4: all three models reject, with ten objections.'],
'v:B7':['Jedes Modell überarbeitet seinen eigenen Abschnitt. In Fassung 7 hat „Evidence“ alle 20 Signale; FORUMs eigene Prüfung ist bestanden.','Each model revises its own section. In version 7 “Evidence” has all 20 signals; FORUM’s own check is passed.'],
'b:B:2:2':['Prüfrunde 2 über Fassung 7: wieder 0 von 3. Die Rangliste nennt Blätter noch als nicht angesehen, und SZZFT-1 steht auf Rang 18, obwohl der Text es weiter hinten empfiehlt.','Review round 2 on version 7: again 0 of 3. The ranking still lists sheets as not inspected, and SZZFT-1 is at rank 18 although the text recommends it lower.'],
'v:B9':['Fassung 9: M1 setzt SZZFT-1 von Rang 18 auf 22. FORUMs eigene Prüfung scheitert: Ein Link führt zu keinem Abschnitt.','Version 9: M1 moves SZZFT-1 from rank 18 to 22. FORUM’s own check fails: a link leads to no section.'],
'b:B:3:2':['M2 lehnt ebenfalls ab, M3 stimmt zu. Die Zustimmung zählt: eine von drei.','M2 rejects as well, M3 approves. The approval counts: one of three.'],
'L8':['transitsieve nimmt Fassung 10 im Namen des Eigentümers an. Der Tisch hat sie nicht angenommen.','transitsieve accepts version 10 in the owner’s name. The table has not accepted it.'],
'K1':['Vor der Annahme hatte transitsieve die neueste Fassung geprüft, wie Abweichung 2 es vorsieht: bestanden, kein Befund. Die Reihenfolge von Fassung 10 ist die Rangliste von Arm C für p2-7.','Before the acceptance transitsieve had checked the newest version, as deviation 2 provides: passed, no problem. The order of version 10 is arm C’s ranking of p2-7.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:f20b'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Verständnis und Vorschläge','Kickoff: understanding and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Der Tisch schreibt','The table writes'],['Prüfrunde 1: Einwände und Abstimmung','Review round 1: objections and ballots'],['Überarbeitung und Prüfrunde 2','Revision and review round 2'],['Letzte Überarbeitung','Last revision'],['Schlussabstimmung','Closing ballot'],['Das Ergebnis des Laufs','The outcome of the run'],['Prüfung und Annahme','Check and acceptance']];
const SUM = [
['d:B:1','Der Tisch gibt sich acht Regeln, alle einstimmig.','The table sets itself eight rules, all unanimous.'],
['v:B2','M1 schreibt die Rangliste aus den Dossiers, bevor ein Blatt dagegen geprüft ist.','M1 writes the ranking from the dossiers, before a sheet has been checked against it.'],
['b:B:1:2','Prüfrunde 1: 0 von 3, zehn Einwände.','Review round 1: 0 of 3, ten objections.'],
['v:B7','Fassung 7: „Evidence“ hat alle 20 Signale.','Version 7: “Evidence” has all 20 signals.'],
['b:B:2:2','Prüfrunde 2: 0 von 3; der Stand der Prüfung in der Rangliste ist veraltet.','Review round 2: 0 of 3; the review status in the ranking is stale.'],
['v:B9','M1 setzt SZZFT-1 von Rang 18 auf 22; FORUMs eigene Prüfung scheitert an einem Link.','M1 moves SZZFT-1 from rank 18 to 22; FORUM’s own check fails on a link.'],
['v:B10','Fassung 10 besteht die Prüfung; „Next observations“ trägt noch die alten Ränge.','Version 10 passes the check; “Next observations” still carries the old ranks.'],
['b:B:3:2','Schlussabstimmung: M1 und M2 lehnen ab, M3 stimmt zu.','Closing ballot: M1 and M2 reject, M3 approves.'],
['L7','Der Lauf endet ohne Mehrheit; FORUM setzt kein Ergebnis.','The run ends without a majority; FORUM sets no result.'],
['K1','Unter Abweichung 2 wird Fassung 10 geprüft, besteht und wird die Rangliste von Arm C für p2-7.','Under deviation 2 version 10 is checked, passes and becomes arm C’s ranking of p2-7.']];
