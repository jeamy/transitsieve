// Follow-up review (room transitsieve-review-kepler-5-2). What differs from review to review, beside the captions
const R = {
  base: 'A', ver: 18, verdict: 's8', first: 'm:5120', ask: null,
  view: { L2: 'B', L3: 'A', L4: 'A', L7: 'A', L8: 'A' }, plan: ['L2', 'L4', 'L5', 'L6', 'L7', 'L8'],
  look: { L2: 'chk', L3: 'bal', L6: 'chk' },
  chap: { 'm:5120': 1, 'm:9e94': 2, 'v:B1': 3, 'b:B:1:0': 4, 'v:A9': 5, L4: 6, L5: 7, L8: 8 },
  spot: { 'v:B6': 'The log is not at the freeze commit', end: 'REQUIRED CHANGES' }, slow: ['v:B9', 'v:A9'],
  checks: [['B', 15, 'b:B:1:0', 1], ['B', 21, 'b:B:2:0', 1], ['B', 26, 'L2', 0], ['A', 18, 'b:A:1:0', 1], ['A', 21, 'L6', 0]],
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json).
const CAP = {
'L0':['Der Auftrag: Sind die zwölf Punkte der ersten Prüfung erledigt? Nur dann lautet das Urteil ASSENT, und der versiegelte Split darf einmal geöffnet werden.','The task: are the twelve items of the first review resolved? Only then is the verdict ASSENT, and the sealed split may be opened once.'],
'L1':['Der Lauf startet wieder an zwei Tischen zugleich. Tisch A: die Modelle schreiben reihum. Tisch B: alle schreiben. Budget: 2.500.000 Tokens.','The run again starts at two tables at once. Table A: the models take turns. Table B: all write. Budget: 2,500,000 tokens.'],
'm:5120':['Auftakt an Tisch A: Jedes Modell sagt zuerst, wie es den Auftrag versteht, und macht dann Vorschläge.','Kickoff at table A: each model first says how it understands the brief, then makes proposals.'],
'm:6adc':['M3 schlägt an Tisch A die Messlatte vor: Bleibt eine Pflichtprüfung offen, gibt es kein ASSENT. Fehlende Belege und Codefehler werden getrennt geführt.','M3 proposes the bar at table A: if a required check stays open, there is no ASSENT. Missing evidence and code defects are kept apart.'],
'm:8dca':['M1 stellt an Tisch B die Frage, an der am Ende alles hängt: Stammt der CUDA-Nachweis überhaupt vom geprüften Commit?','At table B, M1 asks the question on which everything will turn: is the CUDA evidence from the reviewed commit at all?'],
'm:4bda':['M3 schlägt auch Tisch B dieselbe Messlatte vor.','M3 proposes the same bar to table B.'],
'm:d6e3':['M2 sieht es schon am Dateinamen: Das Testprotokoll gehört zu Commit edef683, geprüft wird 53d0bbd.','M2 sees it in the file name already: the test log belongs to commit edef683, under review is 53d0bbd.'],
'd:B:1':['Tisch B fasst sieben Beschlüsse, sechs davon einstimmig. Die Messlatte gilt: Fehlt ein Beleg, gibt es kein ASSENT.','Table B takes seven decisions, six of them unanimous. The bar stands: if evidence is missing, there is no ASSENT.'],
'm:f530':['M1 stimmt an Tisch A dagegen, dass ein einziges Modell alle neun Analysedateien liest. Auch M3 lehnt das ab.','At table A, M1 votes against having a single model read all nine analysis files. M3 rejects that too.'],
'd:A:1':['Tisch A fasst sechs Beschlüsse, mit derselben Messlatte wie Tisch B. In der ersten Prüfung war genau das umstritten.','Table A takes six decisions, with the same bar as table B. In the first review, exactly this was disputed.'],
'v:B1':['Beide Tische beginnen ihr Dokument: acht Abschnitte, zunächst nur mit der Absicht, was sie sagen sollen.','Both tables begin their document: eight sections, at first only stating what each is to say.'],
's:s0ddc26e8':['Ein Skript soll Hashes nachrechnen und liefert nur Fehler: Die Sandbox kennt keinen TextEncoder.','A script is to recompute hashes and returns only errors: the sandbox has no TextEncoder.'],
'v:B5':['M2 prüft die Sperre, an der die erste Prüfung scheiterte: Alle vier Bedingungen werden jetzt erzwungen. Punkte 1 bis 3 sind erledigt.','M2 checks the guard on which the first review failed: all four conditions are enforced now. Items 1 to 3 are resolved.'],
'v:A3':['Tisch A kommt zum selben Schluss: M1 hat run.py und die Tests dazu ganz gelesen und findet nichts Blockierendes.','Table A reaches the same conclusion: M1 has read run.py and its tests in full and finds nothing blocking.'],
'v:B6':['Der entscheidende Fund von M1: 154 Tests bestanden, aber an Commit edef683 statt 53d0bbd, und im Verzeichnis lagen nicht eingecheckte Quelldateien.','The decisive finding by M1: 154 tests passed, but at commit edef683 instead of 53d0bbd, and the checkout held untracked source files.'],
's:s007dd14c':['Tisch A rechnet den Evaluator-Digest nach: 3b2e054370fe, genau wie in der Präregistrierung.','Table A recomputes the evaluator digest: 3b2e054370fe, exactly as in the preregistration.'],
'v:B8':['Laut diesem Abschnitt hat M2 alle neun Analysedateien ganz gelesen: kein blockierender Fehler. Zugeteilt waren sie aber M3.','According to this section, M2 read all nine analysis files in full: no blocking defect. But they were assigned to M3.'],
'v:B9':['M2 schreibt das Verdikt von Tisch B: REQUIRED CHANGES. Kein Codefehler ist nachgewiesen, aber Belege fehlen.','M2 writes the verdict of table B: REQUIRED CHANGES. No code defect is demonstrated, but evidence is missing.'],
'v:A4':['Tisch A vergleicht die Präregistrierung mit dem Code und hält die Punkte 4 bis 8 für erledigt. An Tisch B bleibt dieser Vergleich offen.','Table A compares the preregistration with the code and holds items 4 to 8 resolved. At table B this comparison stays open.'],
'b:B:1:0':['Tisch B stimmt ab, Runde 1: M1 lehnt ab. Die Präregistrierung ist nicht mit dem Evaluator verglichen, kein Digest nachgerechnet.','Table B ballots, round 1: M1 rejects. The preregistration is not compared with the evaluator, no digest is recomputed.'],
'm:d870':['M1 fragt M2: Hast wirklich du die neun Dateien gelesen und nicht M3?','M1 asks M2: was it really you who read the nine files, not M3?'],
'v:A5':['Auch Tisch A hält die Lücke fest: Der Testlauf ist nicht für den geprüften Commit belegt. Das ist ein fehlender Beleg, kein Codefehler.','Table A records the gap too: the test run is not shown to be at the reviewed commit. That is missing evidence, not a code defect.'],
'b:B:1:2':['Auch M2 und M3 lehnen ab. Runde 1 endet 0 von 3.','M2 and M3 reject as well. Round 1 ends 0 of 3.'],
's:s4c83b4a1':['M1 schreibt SHA-256 in reinem JavaScript und prüft es an einem bekannten Testwert. Jetzt stimmt der Digest auch an Tisch B.','M1 writes SHA-256 in plain JavaScript and checks it against a known test value. Now the digest matches at table B too.'],
'v:A6':['Tisch A hält die neun Analysedateien Schlüssel für Schlüssel gegen die Konfiguration: kein Fehler, der blockiert.','Table A holds the nine analysis files against the config, key by key: no defect that blocks.'],
'm:8be7':['M2 antwortet: Nein, die neun Dateien gehören M3. Im Dokument steht weiterhin, M2 habe sie gelesen.','M2 answers: no, the nine files are with M3. The document still says that M2 read them.'],
'b:B:2:0':['Runde 2: M1 lehnt wieder ab. Abschnitte widersprechen einander, und der Vergleich zu den Punkten 4 bis 7 fehlt noch immer.','Round 2: M1 rejects again. Sections contradict each other, and the comparison for items 4 to 7 is still missing.'],
'b:B:2:2':['M3 bemängelt auch, dass nicht belegt ist, wer die neun Dateien gelesen hat. Wieder 0 von 3.','M3 also objects that it is not established who read the nine files. Again 0 of 3.'],
's:sb09eb9d3':['Tisch A hasht nun auch den CUDA-Kernel, das Build-Skript und uv.lock.','Table A now hashes the CUDA kernel, the build script and uv.lock as well.'],
'L2':['Tisch B endet an der automatischen Prüfung: Ein Link führt zu einem Abschnitt, den es nicht gibt. Über Fassung 26 wird nicht abgestimmt.','Table B ends at the automatic check: a link leads to a section that does not exist. There are no ballots on version 26.'],
'v:A9':['M1 schreibt das Verdikt von Tisch A: ebenfalls REQUIRED CHANGES, vor allem wegen des Testlaufs zu Punkt 9.','M1 writes the verdict of table A: REQUIRED CHANGES as well, mainly because of the test run for item 9.'],
'm:7124':['M2 meldet die offenen Prüfungen als erledigt: Dateiliste bestätigt, Hashes verglichen, cuda.py ganz gelesen.','M2 reports the open checks as done: file list confirmed, hashes compared, cuda.py read in full.'],
'v:A18':['Fassung 18: M2 trägt die bestätigten Hashes ein. Das Verdikt führt zwei davon noch als offen. Diese Fassung gilt am Ende.','Version 18: M2 enters the confirmed hashes. The verdict still lists two of them as open. This version stands in the end.'],
'b:A:1:0':['Tisch A stimmt ab: M2 lehnt ab, weil das Verdikt einen Platzhalter und bereits Erledigtes enthält.','Table A ballots: M2 rejects because the verdict contains a placeholder and things already settled.'],
'b:A:1:1':['M3 lehnt ab: Unter anderem fehle der Nachweis, dass die vorab festgelegten Ziele zur Ausgabe des Evaluators passen.','M3 rejects: among other things, the preregistered targets are not traced to the evaluator output.'],
'b:A:1:2':['M1 lehnt das Dokument ab, das es größtenteils selbst schrieb: Es widerspricht sich, ob cuda.py gelesen wurde. 0 von 3.','M1 rejects the document it mostly wrote itself: it contradicts itself on whether cuda.py was read. 0 of 3.'],
'm:6f39':['M1 erwartet zuzustimmen, sobald das bereinigt ist. Übrig bliebe genau eine Pflichtänderung: der Testlauf zu Punkt 9.','M1 expects to approve once this is cleaned up. Exactly one required change would remain: the test run for item 9.'],
'L3':['Dazu kommt es nicht: Das Budget von Tisch A ist verbraucht.','It does not get that far: the budget of table A is used up.'],
'L4':['Diesmal urteilen beide Dokumente gleich: REQUIRED CHANGES. Blind verglichen wird nur noch, welches die bessere Prüfung ist.','This time both documents reach the same verdict: REQUIRED CHANGES. The blind comparison only decides which is the better review.'],
'c:0':['M1 bevorzugt A: Es entscheidet alle zwölf Punkte mit Belegen, während B die Punkte 4 bis 7 ungeprüft lässt.','M1 prefers A: it decides all twelve items with evidence, while B leaves items 4 to 7 unexamined.'],
'c:1':['M3 bevorzugt B: Es sei genauer und in sich stimmiger. A widerspreche sich darin, was gelesen und geprüft wurde.','M3 prefers B: more precise and more consistent. A is said to contradict itself about what was read and verified.'],
'c:2':['M2 bevorzugt A, weil es die Punkte 4 bis 8 wirklich gegen den Code prüft. Das sauberere Verdikt sieht M2 bei B.','M2 prefers A because it really checks items 4 to 8 against the code. The cleaner verdict, M2 says, is in B.'],
'L5':['2 zu 1 für Tisch A: Sein Dokument wird die Basis. Fünf Punkte aus B gehen in die gemeinsame Schlussrunde.','2 to 1 for table A: its document becomes the base. Five points from B go to the joint final round.'],
'd:A:2':['Alle fünf Übernahmen werden einstimmig beschlossen.','All five take-overs are decided unanimously.'],
'v:A20':['M3 schreibt das Verdikt neu, mit einem klaren Status für jeden der zwölf Punkte.','M3 rewrites the verdict, with a clear status for each of the twelve items.'],
'L6':['Fassung 21 fällt durch die automatische Prüfung: Sie nennt drei Dateien, die nicht im Repository stehen. Es sind genau die nicht eingecheckten.','Version 21 fails the automatic check: it names three files that are not in the repository. They are exactly the untracked ones.'],
'L7':['Fassung 21 wurde nicht angenommen, also bleibt die Basis: Tisch A, Fassung 18. Insgesamt 2.480.272 Tokens, 13,03 $.','Version 21 was not accepted, so the base stays: table A, version 18. In all 2,480,272 tokens, $13.03.'],
'L8':['23:29:22: jea nimmt Fassung 18 an. Das hält das Ergebnis der Prüfung fest. Eine Freigabe ist es nicht.','23:29:22: jea accepts version 18. This records the result of the review. It is not a release.'],
'end':['Das Ergebnis: REQUIRED CHANGES. Kein Codefehler ist nachgewiesen, aber der volle Testlauf muss sauber am geprüften Commit wiederholt werden. Der Split bleibt zu.','The result: REQUIRED CHANGES. No code defect is confirmed, but the full test run must be repeated cleanly at the reviewed commit. The split stays closed.'],
'sum':['Der Weg zum Verdikt auf einen Blick. Ein Klick auf eine Uhrzeit springt an die Stelle.','The way to the verdict at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 7.5, L1: 6, 'm:6adc': 7.5, 'm:8dca': 6.5, 'v:B5': 8, 'v:B6': 10, 'v:B9': 7, L2: 8, 'v:A9': 7, 'b:A:1:2': 7.5, L4: 7.5, L5: 6.5, L6: 8, L8: 7, end: 8, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'L2':['Tisch B lehnt sein eigenes Dokument zweimal 0 von 3 ab. Dann fällt die letzte Fassung durch die automatische Prüfung.','Table B rejects its own document twice, 0 of 3. Then its last version fails the automatic check.'],
'b:A:1:2':['Auch Tisch A lehnt sein Dokument 0 von 3 ab: Abschnitte widersprechen einander. Dann ist das Budget verbraucht.','Table A rejects its document 0 of 3 as well: sections contradict each other. Then the budget is used up.'],
'L8':['Also bleibt Tisch A, Fassung 18. jea nimmt sie an. Das hält das Ergebnis fest, eine Freigabe ist es nicht.','So table A, version 18 stays. jea accepts it. This records the result; it is not a release.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['m:4bda', 's:s0ddc26e8', 'b:B:1:1', 'b:B:2:1', 's:sb09eb9d3', 'm:88f9', 'm:59f8', 'm:5f09', 'm:ec2d', 'm:092e', 'm:2a6a', 'm:922f', 'm:0d95', 'm:b251', 'm:49b4', 'm:189b', 'm:4c18', 'v:A17', 'v:A19', 'v:A21', 'v:B22', 'v:B26', 'v:A2', 'v:A7', 'v:A8', 'v:A10', 'v:A11', 'v:A12', 'v:A13', 'v:A14', 'v:A15', 'v:A16', 'v:B2', 'v:B3', 'v:B4', 'v:B7', 'v:B10', 'v:B11', 'v:B12', 'v:B13', 'v:B14', 'v:B15', 'v:B16', 'v:B17', 'v:B18', 'v:B19', 'v:B20', 'v:B21', 'v:B23', 'v:B24', 'v:B25'];
const CH = [['Auftrag und Start','Task and start'],['Auftakt: Fragen und Vorschläge','Kickoff: questions and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Beide Tische schreiben','Both tables write'],['Tisch B stimmt ab','Table B ballots'],['Tisch A überarbeitet und stimmt ab','Table A revises and ballots'],['Blindvergleich','Blind comparison'],['Gemeinsame Schlussrunde','Joint final round'],['Der Mensch entscheidet','The person decides']];
const SUM = [
['d:A:1','Beide Tische beschließen dieselbe Messlatte: Ohne vollständige Belege gibt es kein ASSENT.','Both tables decide on the same bar: without complete evidence there is no ASSENT.'],
['v:B5','Die Sperre, an der die erste Prüfung scheiterte, erzwingt jetzt alle vier Bedingungen.','The guard on which the first review failed now enforces all four conditions.'],
['v:B6','Der Testlauf gehört zum falschen Commit, und im Verzeichnis lagen nicht eingecheckte Dateien.','The test run belongs to the wrong commit, and the checkout held untracked files.'],
['b:B:2:2','Tisch B lehnt sein Dokument zweimal 0 von 3 ab.','Table B rejects its document twice, 0 of 3.'],
['b:A:1:2','Auch Tisch A wird sich nicht einig: 0 von 3, dann ist das Budget verbraucht.','Table A does not agree either: 0 of 3, then the budget is used up.'],
['L5','Beide urteilen REQUIRED CHANGES. Im Blindvergleich bevorzugen 2 von 3 Modellen Tisch A.','Both rule REQUIRED CHANGES. In the blind comparison, 2 of 3 models prefer table A.'],
['L6','Die Schlussrunde fällt durch die automatische Prüfung, es bleibt bei Fassung 18.','The final round fails the automatic check, so version 18 stays.'],
['L8','jea nimmt Fassung 18 an: REQUIRED CHANGES, der Split bleibt versiegelt.','jea accepts version 18: REQUIRED CHANGES, the split stays sealed.']];
