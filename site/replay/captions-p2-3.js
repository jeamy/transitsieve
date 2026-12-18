// Phase 2, arm C, batch p2-3 (room transitsieve-p2-3): one table, no comparison. No model ever approved (0 of 3 in all
// three ballots); the newest version was checked, passed and was accepted in the owner's name. In the evaluation this is
// the batch where arm C gained most on arm B. What differs from room to room, beside the captions
const R = {
  base: 'B', ver: 9, verdict: 's1', first: 'm:5353', ask: null,
  // the room's lines: linked to the workspace (not shown), the task, 20 pictures (the first stands for all), start and end of
  // the run; the acceptance in the owner's name is told in R.after, after the check that preceded it (the batch's steps
  // run "report" before "accept"), and the line on the source is not shown
  lines: ['skip', 'L0', 'P0', ...Array(19).fill('skip'), 'L1', 'L7', 'skip', 'skip'],
  look: { P0: 'pics', L7: 'bal' },
  chap: { 'm:5353': 1, 'm:e77e': 2, 'v:B1': 3, 'b:B:1:0': 4, 'v:B5': 5, 'v:B8': 6, 'b:B:3:0': 7, L7: 8, K1: 9 },
  spot: { 'v:B4': 'Tier structure and ranking rubric', 'v:B7': 'Review status', 'v:B9': 'Review status' }, slow: ['v:B4', 'v:B9'],
  afterTitle: ['Nach dem Lauf: was aus dem Bericht wurde', 'After the run: what became of the report'],
  // What transitsieve did with the report after the run (phase2/log.md, times there in UTC, here as the film's: CET).
  // The check ran between the end of the run (08:31:57) and the acceptance (08:32:00, in the export). key L8: the version
  // is accepted in the room. K3: the evaluation after the labels were opened (log, "The evaluation"; phase2/result/phase2-result.json).
  after: [
    { key: 'K1', clock: ['18.12. ca. 08:32', 'Dec 18, about 08:32'], tone: 'ok', chip: ['bestanden', 'passed'], text: ['Kein Ergebnis des Tisches. Unter Abweichung 2 prüft transitsieve die neueste Fassung, Fassung 9, gegen die eingefrorenen Dossiers: kein Befund.', 'No result of the table. Under deviation 2 transitsieve checks the newest version, version 9, against the frozen dossiers: no problem.'] },
    { key: 'K2', clock: ['18.12. ca. 08:32', 'Dec 18, about 08:32'], tone: 'ok', chip: ['Arm C', 'arm C'], text: ['Die Reihenfolge von Fassung 9 ist die Rangliste von Arm C für p2-3. Kein Rückfall.', 'The order of version 9 is arm C’s ranking of p2-3. No fallback.'] },
    { key: 'L8', clock: ['18.12. 08:32', 'Dec 18, 08:32'], tone: 'ok', chip: ['angenommen', 'accepted'], text: ['transitsieve nimmt Fassung 9 im Raum an, im Namen des Eigentümers. Der Tisch hat ihr nicht zugestimmt.', 'transitsieve accepts version 9 in the room, in the owner’s name. The table did not agree on it.'] },
    { key: 'K3', clock: ['18.12. 12:22', 'Dec 18, 12:22'], chip: ['Auswertung', 'evaluation'], text: ['Nach dem Öffnen der Labels, Referenztreffer unter den ersten 20 von p2-3: Arm C 11, die Reihenfolge von Arm B 6. Der größte Abstand zwischen C und B in den acht Batches.', 'After the labels were opened, reference positives in the top 20 of p2-3: arm C 11, the order of arm B 6. The largest gap between C and B in the eight batches.'] },
  ],
  where: {},
  sum: { title: ['Wie es zur Rangliste von Arm C kam', 'How arm C’s ranking came about'], video: ['Der Weg zur Rangliste auf einen Blick.', 'The way to the ranking at a glance.'],
    note: ['Die Prüfung und die Auswertung stehen nicht im Export; sie stammen aus phase2/log.md, den Notizen zum Raum und phase2/result/phase2-result.json. Die Annahme steht im Export.', 'The check and the evaluation are not in the export; they are taken from phase2/log.md, the notes on the room and phase2/result/phase2-result.json. The acceptance is in the export.'] },
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json, its hand-written
// notes.md); how the final block differs from the first screen's order is counted from the brief and the block of the
// export. The steps after the run from phase2/log.md ("Deviation 2", "Acceptance of the version used", "Batch p2-3",
// "The evaluation"), what the check covers from src/transitsieve/batch/verify.py, the counts of K3 from
// phase2/result/phase2-result.json. No caption says which signal is a reference positive.
const CAP = {
'L0':['Der Auftrag für Batch p2-3: 20 Transitsignale auf den Rängen 11 bis 30 so ordnen, dass der wahrscheinlichste echte Planetentransit vorn steht. Die Quelle: 22 Dateien mit den Dossiers.','The task for batch p2-3: order 20 transit signals at ranks 11 to 30 so that the most likely real planet transit comes first. The source: 22 files with the dossiers.'],
'P0':['transitsieve lädt zu jedem Signal ein Plot-Blatt als Bild hoch, 20 Bilder. Die Modelle sollen anfordern, was sie ansehen. Die Wiedergabe zeigt keines dieser Bilder.','transitsieve uploads one plot sheet per signal as a picture, 20 pictures. The models are to ask for the ones they inspect. The replay shows none of these pictures.'],
'L1':['Der Lauf startet an Tisch B: drei Modelle, alle schreiben, zwei Prüfrunden. Budget: 5 $.','The run starts at table B: three models, all write, two review rounds. Budget: $5.'],
'm:5353':['Auftakt: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff: each model first says how it understands the brief, then makes proposals.'],
'm:a519':['M3 schlägt vor, die Plot-Blätter aufzuteilen: M1 die ersten acht Signale des ersten Siebs, M2 die nächsten vier, M3 die letzten acht. Jedes Modell schreibt die Einträge zu seinen Signalen.','M3 proposes splitting the plot sheets: M1 the first eight signals of the first screen, M2 the next four, M3 the last eight. Each model writes the entries for its signals.'],
'm:6f20':['M3 schlägt Stufen vor: saubere Transits ohne Unterschied zwischen ungeraden und geraden zuerst, V-förmige und solche mit sekundärer Bedeckung zuletzt.','M3 proposes tiers: clean transits with no odd/even difference first, V-shaped ones and those with a secondary eclipse last.'],
'm:6227':['M3 fragt alle: Soll die Reihenfolge des ersten Siebs Gleichstände innerhalb einer Stufe entscheiden? M3 schlägt vor: ja.','M3 asks everyone: should the first screen’s order break ties within a tier? M3 suggests: yes.'],
'm:af7a':['M3 notiert: Vor der Abgabe soll ein Skript den Block und jede zitierte Zahl gegen die Dossiers prüfen.','M3 notes: before handing in, a script should check the block and every cited number against the dossiers.'],
'm:d370':['M2 schlägt vor, nach der Wahrscheinlichkeit eines Planeten zu ordnen. In knappen Fällen wiegt ein Beleg für einen Fehlalarm schwerer als ein Test, der fehlt oder nichts ergibt.','M2 proposes ranking by planet likelihood. In close calls positive evidence for a false positive weighs more than a diagnostic that is missing or inconclusive.'],
'm:d763':['M1 schlägt einen nachvollziehbaren Maßstab vor: saubere Form, gleiche Tiefe bei ungeraden und geraden Transits, keine sekundäre Bedeckung, geringe Verschiebung des Lichtschwerpunkts.','M1 proposes a transparent rubric: clean shape, odd/even consistency, no secondary eclipse, low centroid shift.'],
'm:9c51':['M2 stimmt gegen die Stufen von M3: Eine V-Form allein müsse ein Signal noch nicht ans Ende setzen.','M2 votes against M3’s tiers: a V-shape alone need not put a signal last.'],
'm:a31d':['M1 stimmt gegen die Aufteilung von M3: acht, vier und acht Blätter seien ungleich. M1 will sieben, sieben und sechs.','M1 votes against M3’s split: eight, four and eight sheets are uneven. M1 wants seven, seven and six.'],
'm:5fa6':['M1 antwortet auf die Frage von M3: ja, bei echten Gleichständen, und jeder so entschiedene Fall kommt auf die Liste der offenen Entscheidungen.','M1 answers M3’s question: yes, for genuine ties, and each case decided this way goes on the list of open decisions.'],
'd:B:1':['Sechs Beschlüsse. Vier sind einstimmig. Die Aufteilung der Blätter und die Stufen gehen mit 2 zu 1 durch.','Six decisions. Four are unanimous. The split of the sheets and the tiers pass 2 to 1.'],
'v:B1':['M1 legt das Dokument an: drei Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','M1 sets up the document: three sections, at first only stating what each is to say.'],
'v:B2':['M2 schreibt „Evidence“ für seine vier Signale. Die anderen 16 fehlen.','M2 writes “Evidence” for its four signals. The other 16 are missing.'],
'v:B3':['M3 schreibt „Next observations“ für alle 20 Signale, allein aus den Dossiers. In den offenen Entscheidungen empfiehlt M3: Signale mit deutlicher Verschiebung des Lichtschwerpunkts unter die sauberen, schwache ohne Warnzeichen über starke mit Warnzeichen.','M3 writes “Next observations” for all 20 signals, from the dossiers alone. In the open decisions M3 recommends: signals with a significant centroid shift below the clean ones, weak ones without a warning flag above strong ones with a flag.'],
'v:B4':['M1 schreibt die Rangliste in drei Stufen: LSWCH-1 auf Rang 11, MBMLX-1 auf Rang 30. Gegenüber dem ersten Sieb rücken sieben Signale aus den Rängen 21 bis 30 in die Ränge 11 bis 20 auf, sieben andere fallen dahinter zurück.','M1 writes the ranking in three tiers: LSWCH-1 at rank 11, MBMLX-1 at rank 30. Compared with the first screen, seven signals move up from ranks 21 to 30 into ranks 11 to 20, and seven others drop behind.'],
'b:B:1:0':['Prüfrunde 1 über Fassung 4: M3 lehnt ab. „Evidence“ begründet nur 4 der 20 Signale; die Ränge der übrigen 16 seien nicht aus einem Blatt begründet.','Review round 1 on version 4: M3 rejects. “Evidence” argues only 4 of the 20 signals; the ranks of the other 16 are not argued from a sheet.'],
'm:da8a':['M3 kündigt an, die Einträge für die eigenen acht Signale zu schreiben, sobald es deren Blätter angesehen hat.','M3 announces that it will write the entries for its own eight signals after viewing their sheets.'],
'b:B:1:1':['M1 lehnt ab: 16 der 20 Signale fehlen in „Evidence“.','M1 rejects: 16 of the 20 signals are missing from “Evidence”.'],
'b:B:1:2':['Auch M2 lehnt ab. Runde 1 endet 0 von 3, mit sechs Einwänden. Keiner verlangt eine andere Reihenfolge.','M2 rejects too. Round 1 ends 0 of 3, with six objections. None asks for another order.'],
'v:B5':['Fassung 5: M1 ergänzt in „Ranking“ eine offene Entscheidung zur Reihenfolge der Ränge 17 bis 19. Der Block bleibt, wie er ist.','Version 5: in “Ranking” M1 adds an open decision on the order of ranks 17 to 19. The block stays as it is.'],
'v:B6':['Fassung 6: M3 überarbeitet „Next observations“ nach den vier Einwänden von M2.','Version 6: M3 revises “Next observations” after M2’s four objections.'],
'v:B7':['Fassung 7: M2 setzt einen Vermerk an den Anfang von „Evidence“: Die übrigen 16 Einträge seien nötig, bevor die Rangliste zur Abstimmung bereit ist.','Version 7: M2 puts a note at the top of “Evidence”: the remaining sixteen entries are required before the ranking is ready for a vote.'],
'd:B:2':['Beschlossen, einstimmig: Vor der nächsten Abstimmung läuft das Prüfskript.','Decided, unanimously: the check script runs before the next ballot.'],
'b:B:2:0':['Prüfrunde 2 über Fassung 7: M3 lehnt ab. Noch immer sind nur 4 von 20 Signalen aus ihrem Blatt begründet.','Review round 2 on version 7: M3 rejects. Still only 4 of 20 signals are argued from their sheet.'],
'm:901c':['M3 merkt an: „I have not viewed my eight sheets this round.“ Die acht Einträge sollen in der nächsten Runde folgen.','M3 notes: “I have not viewed my eight sheets this round.” The eight entries are to follow next round.'],
'b:B:2:1':['M2 lehnt ab: „Ranking“ sage, jedes Blatt sei angesehen und in „Evidence“ beschrieben, dort fehlen aber 16 Einträge.','M2 rejects: “Ranking” says every sheet was inspected and detailed in “Evidence”, yet 16 entries are missing there.'],
'b:B:2:2':['M1 lehnt ab. Runde 2: wieder 0 von 3.','M1 rejects. Round 2: again 0 of 3.'],
'v:B8':['Fassung 8: M3 überarbeitet „Next observations“ und nimmt das Prüfskript dort als offene Entscheidung auf.','Version 8: M3 revises “Next observations” and lists the check script there as an open decision.'],
'v:B9':['Fassung 9: M1 trägt in „Evidence“ seine acht Einträge nach; damit sind 12 von 20 Signalen begründet. Die acht von M3 fehlen, sechs davon stehen auf den Rängen 11 bis 20. Es ist die letzte Fassung des Laufs.','Version 9: M1 adds its eight entries to “Evidence”; with them 12 of 20 signals are argued. M3’s eight are missing, six of them stand at ranks 11 to 20. It is the last version of the run.'],
'b:B:3:0':['Schlussabstimmung über Fassung 9, FORUM zählt sie als Runde 3: M3 lehnt ab. Acht Signale haben keinen Eintrag in „Evidence“.','Closing ballot on version 9, FORUM counts it as round 3: M3 rejects. Eight signals have no entry in “Evidence”.'],
'm:22bb':['M3 schreibt dazu: „The missing entries are my own assignment, and I failed to deliver them.“ Auf dieser Grundlage solle das Dokument nicht durchgehen. Auch das Prüfskript sei nie gelaufen.','M3 adds: “The missing entries are my own assignment, and I failed to deliver them.” The document should not pass on that basis. The check script was never run either.'],
'b:B:3:1':['M1 lehnt ab, aus demselben Grund.','M1 rejects, for the same reason.'],
'b:B:3:2':['M2 lehnt ab. Die Schlussabstimmung endet 0 von 3: In diesem Lauf hat kein Modell je zugestimmt.','M2 rejects. The closing ballot ends 0 of 3: no model has ever approved in this run.'],
'L7':['Der Lauf endet ohne Mehrheit. FORUM setzt kein Ergebnis. 15 Einwände, acht davon offen. 433.674 Tokens, 2,18 $.','The run ends without a majority. FORUM sets no result. 15 objections, eight of them open. 433,674 tokens, $2.18.'],
'end':['Fassung 9 ist die neueste: LSWCH-1, KTVPS-1 und GVRPZ-1 vorn, MBMLX-1 auf Rang 30. Die Reihenfolge steht seit Fassung 4, kein Einwand hat eine andere verlangt. Von den sieben aufgerückten Signalen haben sechs keinen Eintrag in „Evidence“.','Version 9 is the newest: LSWCH-1, KTVPS-1 and GVRPZ-1 in front, MBMLX-1 at rank 30. The order has stood since version 4, and no objection asked for another. Of the seven signals that moved up, six have no entry in “Evidence”.'],
'K1':['Unter Abweichung 2 prüft transitsieve die neueste Fassung wie ein Ergebnis. Fassung 9 besteht: Der Block ist vollständig, jede zitierte Zahl steht im Dossier ihres Signals. Ob jedes Signal begründet ist, gehört nicht zu dieser Prüfung.','Under deviation 2 transitsieve checks the newest version like a result. Version 9 passes: the block is complete, every cited number stands in its signal’s dossier. Whether every signal is argued is not part of this check.'],
'K2':['Damit ist die Reihenfolge von Fassung 9 die Rangliste von Arm C für p2-3. Ein Rückfall auf die Reihenfolge von Arm B, das einzelne Modell, entfällt.','With that the order of version 9 is arm C’s ranking of p2-3. There is no fallback to the order of arm B, the single model.'],
'go2':['transitsieve nimmt Fassung 9 im Namen des Eigentümers an.','transitsieve accepts version 9 in the owner’s name.'],
'L8':['Ab diesem Batch nimmt transitsieve eine solche Fassung selbst im Namen des Eigentümers an; das schließt den Lauf im Raum ab. An dem, was gemessen wird, ändert es nichts.','From this batch on transitsieve itself accepts such a version in the owner’s name; this closes the run in the room. It changes nothing of what is measured.'],
'K3':['Die Auswertung, nach dem Öffnen der Labels: In p2-3 bringt die Rangliste von Arm C 11 Referenztreffer unter die ersten 20, die Reihenfolge von Arm B 6. Das ist die Hälfte des gesamten Vorsprungs von Arm C aus acht Batches.','The evaluation, after the labels were opened: in p2-3 arm C’s ranking places 11 reference positives in the top 20, the order of arm B 6. That is half of arm C’s whole net gain over eight batches.'],
'sum':['Der Weg zur Rangliste auf einen Blick. Ein Klick auf eine Zeit springt an die Stelle.','The way to the ranking at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 8, L1: 6, 'd:B:1': 6, 'v:B3': 9, 'v:B4': 10, 'b:B:1:2': 6, 'b:B:2:2': 6, 'v:B9': 9, 'b:B:3:0': 6, 'm:22bb': 8, 'b:B:3:2': 6, L7: 6, K1: 9, L8: 6, K3: 10, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'd:B:1':['Zum Auftakt gibt sich der Tisch sechs Regeln, darunter: alle 20 Blätter ansehen, und ein Beleg für einen Fehlalarm wiegt schwerer als ein Test, der fehlt.','At the kickoff the table sets itself six rules, among them: inspect all 20 sheets, and positive evidence for a false positive weighs more than a missing diagnostic.'],
'b:B:1:2':['Prüfrunde 1 über Fassung 4: Alle drei Modelle lehnen ab. „Evidence“ begründet nur 4 der 20 Signale. Keiner der sechs Einwände verlangt eine andere Reihenfolge.','Review round 1 on version 4: all three models reject. “Evidence” argues only 4 of the 20 signals. None of the six objections asks for another order.'],
'b:B:2:2':['Prüfrunde 2 über Fassung 7: wieder 0 von 3, noch immer 4 von 20 Signalen begründet.','Review round 2 on version 7: again 0 of 3, still 4 of 20 signals argued.'],
'v:B9':['Fassung 9, die letzte: M1 trägt seine acht Einträge nach, damit sind 12 von 20 Signalen begründet. Die acht Einträge, die M3 übernommen hatte, fehlen; sechs dieser Signale stehen auf den Rängen 11 bis 20.','Version 9, the last: M1 adds its eight entries, so 12 of 20 signals are argued. The eight entries M3 had taken on are missing; six of these signals stand at ranks 11 to 20.'],
'b:B:3:0':['Schlussabstimmung über Fassung 9: M3 lehnt ab. Acht Signale haben keinen Eintrag in „Evidence“.','Closing ballot on version 9: M3 rejects. Eight signals have no entry in “Evidence”.'],
'b:B:3:2':['Auch M1 und M2 lehnen ab. Die Schlussabstimmung endet 0 von 3: In diesem Lauf hat kein Modell je zugestimmt.','M1 and M2 reject too. The closing ballot ends 0 of 3: no model has ever approved in this run.'],
'L7':['Der Lauf endet ohne Mehrheit. FORUM setzt kein Ergebnis. Die Reihenfolge steht seit Fassung 4.','The run ends without a majority. FORUM sets no result. The order has stood since version 4.'],
'K1':['Unter Abweichung 2 prüft transitsieve die neueste Fassung eines Tisches ohne Mehrheit. Fassung 9 besteht und wird die Rangliste von Arm C für p2-3. Ob jedes Signal begründet ist, gehört nicht zu dieser Prüfung.','Under deviation 2 transitsieve checks the newest version of a table without a majority. Version 9 passes and becomes arm C’s ranking of p2-3. Whether every signal is argued is not part of this check.'],
'L8':['transitsieve nimmt Fassung 9 im Namen des Eigentümers an; das schließt den Lauf im Raum ab.','transitsieve accepts version 9 in the owner’s name; this closes the run in the room.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:53df', 'm:b1ee', 'm:2052'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Verständnis und Vorschläge','Kickoff: understanding and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Der Tisch schreibt','The table writes'],['Prüfrunde 1: Einwände und Abstimmung','Review round 1: objections and ballots'],['Überarbeitung und Prüfrunde 2','Revision and review round 2'],['Letzte Überarbeitung','Last revision'],['Schlussabstimmung','Closing ballot'],['Das Ergebnis des Laufs','The outcome of the run'],['Prüfung, Annahme, Auswertung','Check, acceptance, evaluation']];
const SUM = [
['d:B:1','Der Tisch gibt sich sechs Regeln, zwei davon mit 2 zu 1.','The table sets itself six rules, two of them 2 to 1.'],
['v:B3','M3 empfiehlt aus den Dossiers: schwache Signale ohne Warnzeichen über starke mit Warnzeichen.','From the dossiers M3 recommends: weak signals without a warning flag above strong ones with a flag.'],
['v:B4','M1 schreibt die Rangliste; sieben Signale rücken in die Ränge 11 bis 20 auf. Die Reihenfolge bleibt bis zum Ende.','M1 writes the ranking; seven signals move up into ranks 11 to 20. The order stays to the end.'],
['b:B:1:2','Prüfrunde 1: 0 von 3; „Evidence“ begründet 4 von 20 Signalen.','Review round 1: 0 of 3; “Evidence” argues 4 of 20 signals.'],
['b:B:2:2','Prüfrunde 2: 0 von 3; weiter 4 von 20.','Review round 2: 0 of 3; still 4 of 20.'],
['v:B9','Fassung 9: 12 von 20 Signalen begründet; die acht von M3 fehlen.','Version 9: 12 of 20 signals argued; M3’s eight are missing.'],
['m:22bb','M3: „The missing entries are my own assignment, and I failed to deliver them.“','M3: “The missing entries are my own assignment, and I failed to deliver them.”'],
['b:B:3:2','Schlussabstimmung: 0 von 3. Kein Modell stimmt in diesem Lauf je zu.','Closing ballot: 0 of 3. No model ever approves in this run.'],
['K1','Unter Abweichung 2 wird Fassung 9 geprüft, besteht und wird die Rangliste von Arm C für p2-3.','Under deviation 2 version 9 is checked, passes and becomes arm C’s ranking of p2-3.'],
['L8','transitsieve nimmt Fassung 9 im Namen des Eigentümers an.','transitsieve accepts version 9 in the owner’s name.'],
['K3','Auswertung: 11 Referenztreffer unter den ersten 20, bei der Reihenfolge von Arm B 6.','Evaluation: 11 reference positives in the top 20, 6 for the order of arm B.']];
