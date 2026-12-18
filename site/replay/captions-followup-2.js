// Second follow-up review (room transitsieve-review-kepler-5-3). What differs from review to review, beside the captions
const R = {
  base: 'A', ver: 33, verdict: 's7', first: 'm:8f08', ask: null, byTable: true,
  // the first start failed (X1-X4); LA: the table's own acceptance in the final round
  lines: ['L0', 'X1', 'X2', 'X3', 'X4', 'L1', 'L2', 'L3', 'L4', 'L5', 'LA', 'skip', 'L6', 'L7'],
  failed: ['2 von 3 Modellen antworteten · 0,0059 $', '2 of 3 models answered · $0.0059'],
  view: { L2: 'B', L3: 'A', L4: 'A', LA: 'A', L6: 'A', L7: 'A' }, plan: ['L4', 'L5', 'L6', 'L7'],
  look: { L2: 'bal', L3: 'bal', L6: 'cmp' },
  chap: { 'm:8f08': 1, 'm:c418': 2, 'v:B1': 3, 'b:B:1:0': 4, 'm:cfdb': 5, L4: 6, L5: 7, 'b:A:1:3': 8 },
  spot: { 'v:B3': 'Not verified.', 'v:A26': 'REQUIRED CHANGES', 'v:A30': 'ASSENT for', end: 'ASSENT' }, slow: ['v:A26', 'v:A30'],
  checks: [['B', 9, 'b:B:1:0', 1], ['B', 12, 'b:B:2:0', 1], ['B', 14, 'b:B:3:0', 1], ['A', 18, 'b:A:1:0', 1], ['A', 32, 'b:A:2:0', 1], ['A', 33, 'b:A:1:3', 1]],
};
// Captions per recorded event: [de, en]. Every statement is taken from the room's record (export.json); the empty credit
// behind the failed start and the opening of the split from its hand-written notes.md; why 2 of 3 did not suffice at the
// tables from FORUM's rule (codemode-forum/server/ballots.ts, tally).
const CAP = {
'L0':['Der Auftrag ist diesmal eng: Sind die drei offenen Punkte der zweiten Prüfung erledigt? Dann lautet das Urteil ASSENT, und der versiegelte Split darf einmal geöffnet werden.','This time the task is narrow: are the three open items of the second review resolved? Then the verdict is ASSENT, and the sealed split may be opened once.'],
'X1':['Frühmorgens wird der Lauf zum ersten Mal gestartet.','Early in the morning, the run is started for the first time.'],
'X2':['Tisch A hört sofort auf: Nur 2 von 3 Modellen antworten.','Table A stops at once: only 2 of 3 models answer.'],
'X3':['Tisch B ebenso.','So does table B.'],
'X4':['Der erste Start scheitert nach Sekunden: Bei einem Anbieter ist das Guthaben leer, nur 2 von 3 Modellen antworten. FORUM bricht ab, statt zu zweit zu entscheiden.','The first start fails within seconds: the credit at one provider is used up, only 2 of 3 models answer. FORUM stops rather than decide with two.'],
'L1':['Am Nachmittag der zweite Start. Tisch A: die Modelle schreiben reihum. Tisch B: alle schreiben. Budget: 2.000.000 Tokens.','In the afternoon, the second start. Table A: the models take turns. Table B: all write. Budget: 2,000,000 tokens.'],
'm:8f08':['Alle drei sind da. M3 fasst an Tisch A zusammen, was zu klären ist: der saubere Testlauf, vier Hashes und zwei alte Abschnitte.','All three are here. At table A, M3 sums up what is to be settled: the clean test run, four hashes and two old sections.'],
'm:0381':['M2 benennt, worum sich der ganze Streit drehen wird: Passende Hashes beweisen nicht, dass seit dem Testlauf nur Dateien unter reviews/ dazukamen. Gibt es eine Liste der geänderten Pfade?','M2 names what the whole dispute will be about: matching hashes do not prove that only files under reviews/ changed since the test run. Is there a list of the changed paths?'],
'm:090f':['M3 fragt dasselbe an Tisch B: In der Sandbox gibt es kein Git, ein Diff ist nicht möglich. Reichen Hashes und Digest, wenn die Lücke offen benannt wird?','M3 asks the same at table B: the sandbox has no git, so no diff is possible. Are hashes and digest enough if the gap is named openly?'],
's:s547a5332':['Ein Skript rechnet an Tisch A alle vier Hashes und den Evaluator-Digest nach.','At table A, a script recomputes all four hashes and the evaluator digest.'],
'm:5a2f':['M1 meldet: Alles stimmt mit der Herkunftsnotiz und der Präregistrierung überein. Der Digest ist 3b2e054370fe.','M1 reports: everything matches the provenance note and the preregistration. The digest is 3b2e054370fe.'],
'm:36ba':['M2 bremst: ASSENT darf nicht schon in der Gliederung stehen, bevor die Belege geprüft sind.','M2 slows things down: ASSENT must not stand in the outline before the evidence has been checked.'],
'm:ee3b':['M3 gibt M2 recht: Eine solche Liste liegt nicht vor. M3 würde die Lücke als offene Entscheidung führen, die nicht blockiert.','M3 agrees with M2: no such list is at hand. M3 would record the gap as an open decision that does not block.'],
'd:A:1':['Tisch A fasst vier Beschlüsse, alle einstimmig. Der Vorschlag mit ASSENT in der Gliederung fällt durch.','Table A takes four decisions, all unanimous. The proposal with ASSENT in the outline does not pass.'],
'm:5ef0':['Auch an Tisch B lehnt M2 es ab, ASSENT vorwegzunehmen. Bleibt ein Beleg offen, müsse es REQUIRED CHANGES heißen.','At table B too, M2 refuses to settle on ASSENT in advance. If any evidence stays open, it has to be REQUIRED CHANGES.'],
'd:B:1':['Tisch B beschließt einstimmig: Ob nur reviews/ geändert wurde, wird getrennt von den Hashes geprüft.','Table B decides unanimously: whether only reviews/ changed is checked separately from the hashes.'],
'v:B2':['M2 prüft den neuen Testlauf: richtiger Commit, sauberes Verzeichnis, 154 bestanden, nichts übersprungen. Genau das fehlte in der zweiten Prüfung.','M2 checks the new test run: right commit, clean checkout, 154 passed, nothing skipped. Exactly this was missing in the second review.'],
'v:A3':['Tisch A kommt zum selben Schluss: Punkt 1 ist erledigt.','Table A reaches the same conclusion: item 1 is resolved.'],
'v:B3':['Aber M2 hält fest: Dass nur reviews/ geändert wurde, ist nicht geprüft. Empfohlen wird, erst eine Liste der geänderten Pfade zu beschaffen.','But M2 records: that only reviews/ changed is not verified. The advice is to obtain a list of the changed paths first.'],
'v:B5':['M3 belegt Punkt 2: Alle vier Hashes stimmen. Das eigene SHA-256-Skript ist an einem bekannten Testwert geprüft.','M3 shows item 2: all four hashes match. Its own SHA-256 script is checked against a known test value.'],
'v:A5':['Punkt 3 entfällt: Die alten Abschnitte zu den Punkten 11 und 12 enthalten keinen eigenen blockierenden Befund.','Item 3 falls away: the old sections on items 11 and 12 hold no blocking finding of their own.'],
'v:B8':['M1 schreibt das Verdikt von Tisch B: ASSENT. Tisch A wird bald dasselbe schreiben.','M1 writes the verdict of table B: ASSENT. Table A will soon write the same.'],
'b:B:1:0':['Tisch B stimmt ab. M1 stimmt zu.','Table B ballots. M1 approves.'],
'b:B:1:1':['M3 lehnt ab: Das Verdikt lautet ASSENT, die offene Entscheidung verlangt aber vorher noch einen Beleg. Das widerspricht sich.','M3 rejects: the verdict says ASSENT, but the open decision still asks for evidence first. That is a contradiction.'],
'v:A8':['Auch Tisch A schreibt ASSENT in sein Verdikt.','Table A writes ASSENT into its verdict as well.'],
'b:B:1:2':['M2 lehnt ebenfalls ab: Die getrennte Prüfung, die der Tisch beschlossen hat, fehlt. Runde 1 endet 1 von 3.','M2 rejects too: the separate check the table decided on is missing. Round 1 ends 1 of 3.'],
'b:B:2:2':['Runde 2: M3 und M1 stimmen zu, M2 nicht. 2 von 3 reichen hier nicht, denn beide haben die geänderten Abschnitte selbst geschrieben.','Round 2: M3 and M1 approve, M2 does not. 2 of 3 is not enough here, because both wrote the changed sections themselves.'],
'b:B:3:2':['Runde 3 endet genauso. M2 bleibt dabei: Eine Lücke zu benennen, schließt sie nicht.','Round 3 ends the same way. M2 holds on: naming a gap does not close it.'],
'L2':['Tisch B endet damit ohne Einigung.','So table B ends without agreement.'],
'm:cfdb':['Tisch A: M3 will wissen, ob jemand eine zitierte Funktion wirklich gelesen hat. Sonst fliegt die Behauptung raus.','Table A: M3 wants to know whether anyone has really read a function the text cites. If not, the claim goes.'],
'b:A:1:0':['M3 lehnt Fassung 18 ab, nur wegen des Aufbaus: Die offene Entscheidung steckt in einem Unterabschnitt.','M3 rejects version 18 on structure alone: the open decision is tucked away in a subsection.'],
'd:A:2':['Übernommen wird die Unterscheidung aus Tisch B: Der Kernelvergleich ist gelesen, nicht selbst nachgerechnet.','Taken over from table B is the distinction that the kernel comparison was read, not recomputed.'],
'b:A:1:2':['M2 lehnt in der Sache ab: Es sei nicht gezeigt, dass der alte Testlauf auch für den neuen Commit gilt.','M2 rejects on substance: it is not shown that the earlier test run also holds for the new commit.'],
'v:A26':['Nun ist M2 an der Reihe und dreht das Verdikt: REQUIRED CHANGES. Vor jedem ASSENT soll eine Liste der geänderten Pfade vorliegen.','Now it is M2\'s turn, and M2 turns the verdict around: REQUIRED CHANGES. A list of the changed paths has to come before any ASSENT.'],
'm:dfb6':['M3 hält dagegen: Der Auftrag selbst nennt Hashes und Digest als Nachweis, und alle stimmen. So oder so müsse das Dokument zu sich selbst passen.','M3 disagrees: the brief itself names hashes and digest as the proof, and all of them match. Either way, the document has to agree with itself.'],
'v:A30':['M3 stellt ASSENT wieder her, mit einer Auflage: Vor dem Öffnen muss der Betreiber den Git-Diff selbst ausführen.','M3 restores ASSENT, with a condition: before opening, the operator must run the git diff themselves.'],
'b:A:2:2':['Runde 2: M3 und M1 stimmen zu, M2 lehnt ab. Ein ASSENT, das noch von einer Prüfung abhängt, sei nur vorläufig.','Round 2: M3 and M1 approve, M2 rejects. An ASSENT that still depends on a check is only provisional, M2 says.'],
'L3':['Wieder 2 von 3, wieder nur Autoren der geänderten Abschnitte. Auch Tisch A endet ohne Einigung.','Again 2 of 3, again only authors of the changed sections. Table A ends without agreement too.'],
'L4':['Beide Dokumente sagen ASSENT. Blind verglichen wird, welches die bessere Prüfung ist.','Both documents say ASSENT. The blind comparison asks which is the better review.'],
'c:0':['M3 bevorzugt A: Jeder Nachweis ist mit Zeilennummern belegt.','M3 prefers A: each piece of evidence is given with line numbers.'],
'c:1':['Auch M2 bevorzugt A: Es gibt dem Betreiber eine klare Stoppregel vor dem Öffnen.','M2 prefers A as well: it gives the operator a clear stop rule before opening.'],
'c:2':['M1 bevorzugt A, sieht das sauberere Verdikt aber bei B: ASSENT ohne Bedingung.','M1 prefers A, but finds the cleaner verdict in B: ASSENT without a condition.'],
'L5':['3 zu 0 für Tisch A. Drei Punkte aus B kommen in die gemeinsame Schlussrunde.','3 to 0 for table A. Three points from B go to the joint final round.'],
'm:9d32':['M2 stimmt gegen das Verdikt aus B und fordert weiter REQUIRED CHANGES, bis der Git-Nachweis vorliegt.','M2 votes against the verdict from B and still asks for REQUIRED CHANGES until the git evidence is there.'],
'd:A:3':['Übernommen wird nur einer der drei Punkte, mit 2 zu 1: ein klares ASSENT ohne Bedingung.','Only one of the three points is taken over, by 2 to 1: a plain ASSENT without a condition.'],
'v:A33':['M3 schreibt Fassung 33. Der Git-Diff ist jetzt eine empfohlene Kontrolle, keine Bedingung mehr.','M3 writes version 33. The git diff is now a suggested check, no longer a condition.'],
'b:A:1:3':['Die letzte Abstimmung: M3 stimmt zu.','The last ballot: M3 approves.'],
'b:A:1:4':['M1 stimmt zu und hat den geänderten Abschnitt nicht selbst geschrieben. Damit zählt die Mehrheit.','M1 approves and did not write the changed section. So this time the majority counts.'],
'b:A:1:5':['M2 lehnt ab, jetzt nur noch wegen Formulierungen: Die Überschrift verspreche mehr, als geprüft wurde. Das Kriterium zum Verdikt gilt als erfüllt.','M2 rejects, by now over wording only: the heading is said to promise more than was checked. The criterion on the verdict is marked as met.'],
'LA':['17:26:24: Der Tisch nimmt Fassung 33 selbst an, mit 2 von 3 Stimmen. Der Einspruch von M2 bleibt im Protokoll.','17:26:24: the table itself accepts version 33, by 2 of 3 votes. M2\'s objections stay in the record.'],
'L6':['Die gemeinsame Schlussrunde ist beendet.','The joint final round is finished.'],
'L7':['Der Lauf ist zu Ende: 1.486.676 Tokens, 6,88 $. Eine Frage an den Eigentümer gab es nicht.','The run is over: 1,486,676 tokens, $6.88. The owner was not asked anything.'],
'end':['Das Ergebnis: ASSENT für Commit f81893d. Danach lief auch der empfohlene Git-Diff: nur Dateien unter reviews/. Dann wurde der versiegelte Split geöffnet, ein einziges Mal.','The result: ASSENT for commit f81893d. Afterwards the suggested git diff was run as well: only files under reviews/. Then the sealed split was opened, once.'],
'sum':['Der Weg zum Verdikt auf einen Blick. Ein Klick auf eine Uhrzeit springt an die Stelle.','The way to the verdict at a glance. Click a time to jump there.'],
};
// The two-minute cut (#cut): key -> seconds; CUTCAP replaces captions that lean on skipped scenes.
const CUT = { L0: 8, X4: 8, 'm:0381': 8, 'v:B2': 8, 'v:B8': 5, 'b:B:2:2': 8.5, 'v:A26': 9, 'v:A30': 7.5, 'b:A:2:2': 7, L5: 6, 'd:A:3': 6.5, 'b:A:1:5': 8, LA: 7.5, end: 11, sum: 0 };
CUT.sum = 120 - Object.values(CUT).reduce((a, b) => a + b);
const CUTCAP = {
'b:B:2:2':['Tisch B: M1 und M3 stimmen zu, M2 nicht. 2 von 3 reichen hier nicht, denn beide haben die geänderten Abschnitte selbst geschrieben.','Table B: M1 and M3 approve, M2 does not. 2 of 3 is not enough here, because both wrote the changed sections themselves.'],
'v:A26':['An Tisch A dreht M2 das Verdikt: REQUIRED CHANGES. Vor jedem ASSENT soll eine Liste der geänderten Pfade vorliegen.','At table A, M2 turns the verdict around: REQUIRED CHANGES. A list of the changed paths has to come before any ASSENT.'],
'b:A:2:2':['Auch Tisch A endet ohne Einigung: M2 lehnt ab, weil ein ASSENT mit Auflage nur vorläufig sei.','Table A ends without agreement too: M2 rejects, because an ASSENT with a condition is only provisional.'],
'L5':['Der Blindvergleich: 3 zu 0 für Tisch A. Drei Punkte aus B kommen in die gemeinsame Schlussrunde.','The blind comparison: 3 to 0 for table A. Three points from B go to the joint final round.'],
'b:A:1:5':['Die letzte Abstimmung: M1 und M3 stimmen zu. M2 lehnt ab, jetzt nur noch wegen Formulierungen.','The last ballot: M1 and M3 approve. M2 rejects, by now over wording only.'],
};
// Playing takes FIVE seconds in all: these scenes and every uncaptioned vote, answer, note and summary are passed over
// (their records still appear). The arrow keys reach each of them.
const FIVE = 300, PASS = ['X1', 'X2', 'X3', 'L6', 'm:317a', 'm:4b71', 'm:f71b', 'm:50a0', 'm:c5b2', 'm:817a', 'm:6205', 'm:2b22', 'm:3867', 'm:f24c', 'd:A:2', 'm:13be', 'm:4bef', 'b:B:2:0', 'b:B:2:1', 'b:B:3:0', 'b:B:3:1', 'b:A:1:1', 'b:A:2:0', 'b:A:2:1',
  ...['A2', 'A4', 'A6', 'A7', 'A9', 'A10', 'A11', 'A12', 'A13', 'A14', 'A15', 'A16', 'A17', 'A18', 'A19', 'A20', 'A21', 'A22', 'A23', 'A24', 'A25', 'A27', 'A28', 'A29', 'A31', 'A32', 'B4', 'B6', 'B7', 'B9', 'B10', 'B11', 'B12', 'B13', 'B14'].map(v => 'v:' + v)];
const CH = [['Auftrag und ein Fehlstart','Task and a failed start'],['Auftakt: Fragen und Vorschläge','Kickoff: questions and proposals'],['Abstimmen über die Regeln','Voting on the rules'],['Beide Tische schreiben','Both tables write'],['Tisch B stimmt ab','Table B ballots'],['Tisch A ringt um das Verdikt','Table A struggles over the verdict'],['Blindvergleich','Blind comparison'],['Gemeinsame Schlussrunde','Joint final round'],['Der Tisch entscheidet','The table decides']];
const SUM = [
['X4','Der erste Start bricht ab: Nur 2 von 3 Modellen antworten.','The first start stops: only 2 of 3 models answer.'],
['m:0381','M2 wendet ein: Hashes beweisen nicht, dass nur reviews/ geändert wurde.','M2 objects: hashes do not prove that only reviews/ changed.'],
['v:B2','Der neue Testlauf ist sauber: 154 bestanden, nichts übersprungen.','The new test run is clean: 154 passed, nothing skipped.'],
['b:B:3:2','Tisch B endet bei 2 von 3, aber nur Autoren stimmen zu.','Table B ends at 2 of 3, but only authors approve.'],
['v:A26','M2 dreht das Verdikt von Tisch A auf REQUIRED CHANGES.','M2 turns table A\'s verdict to REQUIRED CHANGES.'],
['v:A30','M3 stellt ASSENT wieder her.','M3 restores ASSENT.'],
['L5','Im Blindvergleich bevorzugen alle drei Modelle Tisch A.','In the blind comparison, all three models prefer table A.'],
['LA','Der Tisch nimmt Fassung 33 an, 2 zu 1: ASSENT.','The table accepts version 33, 2 to 1: ASSENT.']];
